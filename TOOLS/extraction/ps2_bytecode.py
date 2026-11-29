#!/usr/bin/env python3
"""Shared, deterministic parser of the PS2 scene-archive bytecode.

Format (see WORKFLOW/EXTRACTION_METHOD.md §1–§3 and .agents/skills/ps2-extraction/SKILL.md §3):

  record = deinterleave(raw, k) with the unique k that yields the signature
  signature: FA FA 'RIQS' (reversed 'SQIR') + u32 version
  prototype: 'TRAP' (reversed 'PART')
             object(source name), object(function name)
             'TRAP', 7 x u32 (nliterals, nparameters, noutervalues,
                              nlocalvarinfos, nlineinfos, ninstructions,
                              nfunctions)
             'TRAP', nliterals objects, 'TRAP', ...
             'TRAP', ninstructions x 8 bytes, 'TRAP'
  object: u32 tag (type << 24 | 0x10), u32 len, CP932 bytes
  instruction: u32 operand | u8 op | u8 arg1 | u8 arg2 | u8 arg3

Events: fields accumulate; the `tagname` field closes an event.
Nothing here edits SOURCE: every string is decoded strictly from bytecode.
"""

from __future__ import annotations

import os
import struct
from collections import Counter
from dataclasses import dataclass, field
from typing import Any, Iterator

SIGNATURE = b"\xfa\xfaRIQS"
TRAP = b"TRAP"
TAIL = b"LIAT"
OBJECT_STRING_TAG_TYPE = 0x08

# opcodes confirmed from this image (empirical, see reports/extraction/)
OP_LOAD = 0x01       # operand = literal index (field key)
OP_LOADINT = 0x02    # operand = immediate integer (field value)
OP_DLOAD = 0x04      # operand = literal key index, arg3 = literal value index
OP_CLOSE = 0x3C      # closes a key/value pair
KNOWN_OPCODES = {OP_LOAD, OP_LOADINT, OP_DLOAD, OP_CLOSE, 0x00, 0x13, 0x14,
                 0x1E, 0x1F, 0x20}

INTERLEAVE_CANDIDATES = (1, 2, 4, 8, 16, 32)


class BytecodeError(ValueError):
    """Raised when a record cannot be decoded strictly."""


def deinterleave(data: bytes, k: int) -> bytes:
    """EXTRACTION_METHOD.md §1: round-robin over k contiguous chunks."""
    if k < 1:
        raise BytecodeError("k must be >= 1")
    n = len(data)
    nsteps = n // k
    loop = nsteps * k
    out = bytearray()
    for i in range(nsteps):
        for j in range(i, loop, nsteps):
            out.append(data[j])
    out.extend(data[loop:])
    return bytes(out)


def detect_factor(raw: bytes, candidates=INTERLEAVE_CANDIDATES) -> int | None:
    """Return the unique deinterleave factor that yields the RIQS signature."""
    good = [k for k in candidates if deinterleave(raw, k)[:6] == SIGNATURE]
    return good[0] if len(good) == 1 else None


def u32(data: bytes, pos: int) -> int:
    if pos + 4 > len(data):
        raise BytecodeError("u32 read out of bounds at %d" % pos)
    return struct.unpack_from("<I", data, pos)[0]


def read_object(data: bytes, pos: int) -> tuple[int, str | int]:
    """Read one serialized Squirrel object; only strings occur in literals."""
    tag = u32(data, pos)
    typ = (tag >> 24) & 0xFF
    if typ == OBJECT_STRING_TAG_TYPE:
        length = u32(data, pos + 4)
        end = pos + 8 + length
        if end > len(data):
            raise BytecodeError("string object out of bounds at %d" % pos)
        raw = data[pos + 8:end]
        try:
            text = raw.decode("cp932", errors="strict")
        except UnicodeDecodeError as exc:
            raise BytecodeError("strict CP932 decode failed at %d: %s" % (pos, exc))
        if "\ufffd" in text:
            raise BytecodeError("U+FFFD in decoded string at %d" % pos)
        return end, text
    if typ in (0x01, 0x02, 0x04):
        return pos + 8, u32(data, pos + 4)
    raise BytecodeError("unsupported object tag 0x%08X at %d" % (tag, pos))


@dataclass
class Scene:
    """One decompiled scene record."""

    index: int
    filename: str
    factor: int
    source_name: str
    func_name: str
    counts: dict[str, int]
    literals: list[str]
    instructions: list[tuple[int, int, int, int, int]]
    events: list[dict[str, Any]] = field(default_factory=list)
    opcode_counts: Counter = field(default_factory=Counter)
    anomalies: list[str] = field(default_factory=list)

    @property
    def dialogue_events(self) -> list[dict[str, Any]]:
        return [e for e in self.events if e.get("tagname") == "ch" and "text" in e]

    @property
    def voice_event_count(self) -> int:
        return sum(1 for e in self.events if "voice" in e)


def parse_record(raw: bytes, index: int, filename: str,
                 known_opcodes=frozenset(KNOWN_OPCODES)) -> Scene:
    """Strictly deinterleave and decode one archive record."""
    k = detect_factor(raw)
    if k is None:
        raise BytecodeError("no unique deinterleave factor for %s" % filename)
    data = deinterleave(raw, k)
    if data[:6] != SIGNATURE:
        raise BytecodeError("bad signature for %s" % filename)
    version = u32(data, 6)
    pos = 10

    def expect_trap(p: int) -> int:
        if data[p:p + 4] != TRAP:
            raise BytecodeError("TRAP expected at %d in %s" % (p, filename))
        return p + 4

    pos = expect_trap(pos)
    pos, source_name = read_object(data, pos)
    pos, func_name = read_object(data, pos)
    pos = expect_trap(pos)
    names = ("nliterals", "nparameters", "noutervalues", "nlocalvarinfos",
             "nlineinfos", "ninstructions", "nfunctions")
    values = struct.unpack_from("<7I", data, pos)
    counts = dict(zip(names, values))
    pos += 28
    pos = expect_trap(pos)

    literals: list[str] = []
    for i in range(counts["nliterals"]):
        pos, value = read_object(data, pos)
        if not isinstance(value, str):
            raise BytecodeError("non-string literal %d in %s" % (i, filename))
        literals.append(value)
    pos = expect_trap(pos)

    # Sections between literals and instructions carry no dialogue text.
    # They are skipped *structurally* (using the declared counts), never by
    # guessing a TRAP byte position: stub scenes contain byte patterns that
    # look like a false instruction block.
    pos, _this_outer = read_object(data, pos)
    pos = expect_trap(pos)
    if data[pos:pos + 4] == TRAP:  # empty outer-values section
        pos += 4
    for _ in range(counts["nlocalvarinfos"]):
        pos, _ = read_object(data, pos)
        pos += 12  # start_op, end_op, pos
    pos = expect_trap(pos)
    pos += counts["nlineinfos"] * 8  # line, op pairs
    pos = expect_trap(pos)
    inst_start = pos
    ninst = counts["ninstructions"]

    instructions: list[tuple[int, int, int, int, int]] = []
    opcode_counts: Counter = Counter()
    events: list[dict[str, Any]] = []
    anomalies: list[str] = []
    current: dict[str, Any] = {}
    pending_key: str | None = None
    pending_value: Any = None
    for i in range(ninst):
        p = inst_start + i * 8
        operand = u32(data, p)
        op, arg1, arg2, arg3 = data[p + 4], data[p + 5], data[p + 6], data[p + 7]
        instructions.append((operand, op, arg1, arg2, arg3))
        opcode_counts[op] += 1
        if op not in known_opcodes:
            anomalies.append("unknown opcode 0x%02X at instruction %d" % (op, i))
        key: str | None = None
        value: Any = None
        if op == OP_LOAD:
            if operand >= len(literals):
                raise BytecodeError("LOAD literal index out of range in %s" % filename)
            if pending_key is not None:
                # LOAD key + LOAD value + CLOSE: second literal is the string value.
                pending_value = literals[operand]
            else:
                pending_key, pending_value = literals[operand], None
        elif op == OP_LOADINT:
            pending_value = operand
        elif op == OP_DLOAD:
            if operand >= len(literals) or arg3 >= len(literals):
                raise BytecodeError("DLOAD literal index out of range in %s" % filename)
            key, value = literals[operand], literals[arg3]
            current[key] = value
            pending_key = pending_value = None
        elif op == OP_CLOSE:
            if pending_key is not None:
                current[pending_key] = pending_value
            pending_key = pending_value = None
        if "tagname" in current:
            events.append(current)
            current = {}

    if current:
        anomalies.append("unterminated event fields at end of %s" % filename)
    if version != 1:
        anomalies.append("unexpected bytecode version %d" % version)
    if counts["nfunctions"]:
        anomalies.append("nested functions present (%d), not decoded" % counts["nfunctions"])

    return Scene(
        index=index,
        filename=filename,
        factor=k,
        source_name=source_name,
        func_name=func_name,
        counts=counts,
        literals=literals,
        instructions=instructions,
        events=events,
        opcode_counts=opcode_counts,
        anomalies=anomalies,
    )


def project_root() -> str:
    return os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def scene_archive_dir(root: str | None = None) -> str:
    root = root or project_root()
    return os.path.join(root, "SOURCE", "original_resources", "DECOMPILED", "scene_id.bin")


def text_dir(root: str | None = None) -> str:
    """Actual project spelling is `decoded_resourses`; accept the normalized one too."""
    root = root or project_root()
    source = os.path.join(root, "SOURCE")
    for spelling in ("decoded_resourses", "decoded_resources"):
        candidate = os.path.join(source, spelling, "text")
        if os.path.isdir(candidate):
            return candidate
    return os.path.join(source, "decoded_resourses", "text")


def extraction_reports_dir(root: str | None = None) -> str:
    root = root or project_root()
    return os.path.join(root, "WORKFLOW", "reports", "extraction")


def scene_index_from_filename(filename: str) -> int:
    stem = os.path.basename(filename)
    digits = stem.split("_")[-1]
    if not digits.upper().endswith(".BIN") or not digits[:-4].isdigit():
        raise BytecodeError("cannot derive scene index from %s" % filename)
    return int(digits[:-4])


def iter_scenes(source_dir: str) -> Iterator[Scene]:
    """Parse every record of the scene archive, in deterministic id order."""
    if not os.path.isdir(source_dir):
        raise BytecodeError("scene archive directory not found: %s" % source_dir)
    for filename in sorted(os.listdir(source_dir)):
        if not filename.upper().endswith(".BIN"):
            continue
        path = os.path.join(source_dir, filename)
        if not os.path.isfile(path):
            continue
        index = scene_index_from_filename(filename)
        yield parse_record(open(path, "rb").read(), index, filename)
