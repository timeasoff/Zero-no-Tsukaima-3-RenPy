#!/usr/bin/env python3
"""
ps2_decoder.py -- structural bytecode decoder used by the three extraction tools.

This is a private, stable decoder for disasm_scene.py / build_ps2_source.py /
verify_extraction.py. It parses every section structurally (including the
footer), so it does not depend on heuristic TRAP scanning. It never writes to
SOURCE and never invents text.

Format confirmed on all 600 records (see WORKFLOW/reports/extraction/):

  record      = deinterleave(raw, k), k in {1, 8, 16}, chosen by signature
  signature   = FA FA 'RIQS', u32 version, 'TRAP'
  prototype   = 'TRAP', string(source), string(func), 'TRAP', 7*u32,
                'TRAP', literals, 'TRAP', parameters, 'TRAP', outer values,
                'TRAP', localvars, 'TRAP', lineinfos, 'TRAP', instructions,
                'TRAP'  (nested functions would sit before instructions)
  string      = u32 tag 0x08000010, u32 length, CP932 bytes
  instruction = u32 operand, u8 op, u8 arg1, u8 arg2, u8 arg3(line)
  field pairs = DLOAD(key lit, value lit) or LOAD+LOAD/LOADINT, then CLOSE
  events      = array elements delimited by opcode 0x20 (one per event)
"""

from __future__ import annotations

import struct

TRAP = b"TRAP"
TAIL = b"LIAT"
SIGNATURE = b"RIQS"
STRING_TAG = 0x08000010

OP_LOAD = 0x01
OP_LOADINT = 0x02
OP_DLOAD = 0x04
OP_ARRAY_BOUNDARY = 0x20
OP_ARRAY_HELPER = 0x1E
OP_CLOSE = 0x3C


class BytecodeError(Exception):
    """Raised when a record does not match the established bytecode format."""


def deinterleave(data: bytes, k: int) -> bytes:
    n = len(data)
    nsteps = n // k
    loop = nsteps * k
    out = bytearray()
    for i in range(nsteps):
        for j in range(i, loop, nsteps):
            out.append(data[j])
    out.extend(data[loop:])
    return bytes(out)


def detect_stream(data: bytes, max_k: int = 32):
    """Return (k, deinterleaved_bytes, signature_offset), signature-checked."""
    for k in range(1, max_k + 1):
        x = deinterleave(data, k)
        pos = x.find(SIGNATURE, 0, 8)
        while 0 <= pos <= 4:
            if pos + 12 <= len(x) and x[pos + 8:pos + 12] == TRAP:
                version = struct.unpack_from("<I", x, pos + 4)[0]
                if version in (1, 2, 3):
                    return k, x, pos
            pos = x.find(SIGNATURE, pos + 1, 8)
    raise BytecodeError("no RIQS signature for k=1..%d" % max_k)


def read_string(x: bytes, off: int):
    """Read a tagged CP932 string object; strict decoding (no U+FFFD)."""
    if off + 8 > len(x):
        raise BytecodeError("truncated string header at 0x%x" % off)
    tag, length = struct.unpack_from("<II", x, off)
    if tag != STRING_TAG:
        raise BytecodeError("unexpected object tag 0x%08x at 0x%x" % (tag, off))
    end = off + 8 + length
    if end > len(x):
        raise BytecodeError("truncated string body at 0x%x" % off)
    text = x[off + 8:end].decode("cp932")  # strict: 0x5C inside 0x81 0x5C is data
    if "\ufffd" in text:
        raise BytecodeError("U+FFFD in decoded string at 0x%x" % off)
    return text, end


def _expect_trap(x: bytes, off: int, what: str) -> int:
    if x[off:off + 4] != TRAP:
        raise BytecodeError("missing TRAP before %s at 0x%x" % (what, off))
    return off + 4


def parse_prototype(x: bytes, off: int):
    off = _expect_trap(x, off, "source")
    source, off = read_string(x, off)
    function, off = read_string(x, off)
    off = _expect_trap(x, off, "counts")
    if off + 28 > len(x):
        raise BytecodeError("truncated prototype counts")
    (nliterals, nparameters, noutervalues, nlocalvarinfos,
     nlineinfos, ninstructions, nfunctions) = struct.unpack_from("<7I", x, off)
    off += 28
    off = _expect_trap(x, off, "literals")
    literals = []
    for _ in range(nliterals):
        s, off = read_string(x, off)
        literals.append(s)
    off = _expect_trap(x, off, "parameters")
    parameters = []
    for _ in range(nparameters):
        s, off = read_string(x, off)
        parameters.append(s)
    off = _expect_trap(x, off, "outervalues")
    outer_values = []
    outer_start = off
    while x[off:off + 4] != TRAP:
        if off + 4 > len(x):
            raise BytecodeError("unterminated outer values")
        outer_values.append(x[off:off + 4].hex())
        off += 4
    if off != outer_start and noutervalues == 0:
        raise BytecodeError("unexpected outer value bytes")
    off = _expect_trap(x, off, "localvarinfos")
    localvars = []
    for _ in range(nlocalvarinfos):
        name, off = read_string(x, off)
        pos, start, end = struct.unpack_from("<3i", x, off)
        off += 12
        localvars.append({"name": name, "pos": pos, "start": start, "end": end})
    off = _expect_trap(x, off, "lineinfos")
    lineinfos = []
    for _ in range(nlineinfos):
        line, op = struct.unpack_from("<2i", x, off)
        off += 8
        lineinfos.append((line, op))
    # This TRAP closes lineinfos and opens the nested-function / instruction area.
    off = _expect_trap(x, off, "functions/instructions")
    children = []
    for _ in range(nfunctions):
        child, off = parse_prototype(x, off)
        children.append(child)
    instructions = []
    for i in range(ninstructions):
        if off + 8 > len(x):
            raise BytecodeError("truncated instruction %d" % i)
        operand, packed = struct.unpack_from("<II", x, off)
        off += 8
        instructions.append({"index": i, "operand": operand,
                             "opcode": packed & 0xFF,
                             "arg1": (packed >> 8) & 0xFF,
                             "arg2": (packed >> 16) & 0xFF,
                             "arg3": (packed >> 24) & 0xFF})
    off = _expect_trap(x, off, "prototype end")
    proto = {
        "source": source, "function": function, "literals": literals,
        "parameters": parameters, "outer_values": outer_values,
        "localvars": localvars, "lineinfos": lineinfos,
        "children": children, "instructions": instructions,
    }
    return proto, off


def parse_scene(data: bytes):
    k, x, sig = detect_stream(data)
    off = sig + 8  # prototype starts with its own TRAP
    version = struct.unpack_from("<I", x, sig + 4)[0]
    prototypes = []
    while x[off:off + 4] == TRAP:
        proto, off = parse_prototype(x, off)
        prototypes.append(proto)
    footer_end = x.find(TAIL, off, off + 32)
    if footer_end < 0:
        raise BytecodeError("missing TAIL at 0x%x" % off)
    footer = x[off:footer_end]
    if len(footer) > 16:
        raise BytecodeError("unexpected long TAIL footer")
    return {
        "factor": k, "stream_length": len(x), "version": version,
        "signature_offset": sig, "prototypes": prototypes,
        "footer": footer, "tail_offset": footer_end,
    }


def lit_value(literals, index):
    if 0 <= index < len(literals):
        return literals[index]
    return None


def extract_events(proto: dict, diagnostics=None):
    """Ordered array elements. Fields are key/value/kind triples."""
    events = []
    current = []
    pending = None
    note = diagnostics.append if diagnostics is not None else (lambda _m: None)

    def flush():
        if current:
            tags = [f["value"] for f in current if f["key"] == "tagname"]
            events.append({"fields": current, "tagname": tags[-1] if tags else None})
            return []
        return []

    for ins in proto["instructions"]:
        op = ins["opcode"]
        if op == OP_ARRAY_BOUNDARY:
            current = flush()
            pending = None
        elif op == OP_DLOAD:
            key = lit_value(proto["literals"], ins["operand"])
            value = lit_value(proto["literals"], ins["arg3"])
            if key is None or value is None:
                note("DLOAD index out of range in %s/%s" %
                     (proto["source"], proto["function"]))
                pending = None
            else:
                pending = (key, value, "literal")
        elif op == OP_LOAD:
            value = lit_value(proto["literals"], ins["operand"])
            if value is None:
                note("LOAD index out of range in %s/%s" %
                     (proto["source"], proto["function"]))
                pending = None
            elif pending is None:
                pending = (value, None, None)
            else:
                pending = (pending[0], value, "literal")
        elif op == OP_LOADINT:
            if pending is None or pending[2] is not None:
                note("LOADINT without pending key in %s/%s" %
                     (proto["source"], proto["function"]))
            else:
                pending = (pending[0], ins["operand"], "int")
        elif op == OP_CLOSE:
            if pending is not None:
                current.append({"key": pending[0], "value": pending[1],
                                "kind": pending[2] or "?"})
            else:
                note("CLOSE without pending key in %s/%s" %
                     (proto["source"], proto["function"]))
            pending = None
        elif op in (OP_ARRAY_HELPER, 0x00, 0x13, 0x1F):
            pass  # VM helpers, not fields
        else:
            note("unhandled opcode 0x%02x in %s/%s" %
                 (op, proto["source"], proto["function"]))
    flush()
    return events


def scene_events(scene: dict, diagnostics=None):
    out = []
    for proto in scene["prototypes"]:
        out.extend(extract_events(proto, diagnostics))
        for child in proto["children"]:
            out.extend(extract_events(child, diagnostics))
    return out


def field_map(event: dict):
    return {f["key"]: f["value"] for f in event["fields"]}
