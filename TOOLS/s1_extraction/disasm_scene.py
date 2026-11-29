#!/usr/bin/env python3
"""
disasm_scene.py -- <PROJECT> PS2 scene records -> readable bytecode dumps.

Usage (from the project root):

    python TOOLS/s1_extraction/disasm_scene.py [--root ROOT] [--source DIR]
                                               [--out DIR] [--stats FILE]

Defaults are relative to ROOT (the repository root, derived from this file):

    input   SOURCE/original_resources/DECOMPILED/scene_id.bin/*.BIN   (read-only)
    output  SOURCE/decoded_resourses/text/scripts/SCENE_NNNN.txt
    stats   WORKFLOW/reports/extraction/disasm_stats.json
    anomalies SOURCE/decoded_resourses/text/_diagnostics/disasm_anomalies.txt

The record decoder lives in ps2_decoder.py (same directory). This tool only
writes derived text; it never modifies the source BIN files or the JA canon.
Console output is ASCII only.

scripts/SCENE_NNNN.txt format (one field per line, escaped with backslash):

    # SCENE 0000 source=<...> function=<...> factor=8 ...
    [000] tagname=label
      count = 0                  [int]
      page = BK1A_00             [literal]

build_ps2_source.py parses this exact layout, so the two tools stay in sync.
"""

from __future__ import annotations

import argparse
import collections
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ps2_decoder as pb  # noqa: E402


def root_default():
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def esc(value) -> str:
    """Escape a field value for a one-line-per-field dump."""
    if value is None:
        return "<null>"
    s = str(value)
    s = s.replace("\\", "\\\\").replace("\n", "\\n").replace("\r", "\\r")
    s = s.replace("\t", "\\t")
    return s


def unesc(s: str):
    """Inverse of esc(); used by build_ps2_source.py."""
    if s == "<null>":
        return None
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            nxt = s[i + 1]
            out.append({"n": "\n", "r": "\r", "t": "\t", "\\": "\\"}.get(nxt, nxt))
            i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def write_text(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=root_default(), help="repository root")
    ap.add_argument("--source", default=None, help="scene_id.bin directory")
    ap.add_argument("--out", default=None, help="output scripts directory")
    ap.add_argument("--stats", default=None, help="disasm_stats.json path")
    args = ap.parse_args()

    root = os.path.abspath(args.root)
    source = os.path.abspath(args.source or os.path.join(
        root, "SOURCE", "original_resources", "DECOMPILED", "scene_id.bin"))
    out_dir = os.path.abspath(args.out or os.path.join(
        root, "SOURCE", "decoded_resourses", "text", "scripts"))
    stats_path = os.path.abspath(args.stats or os.path.join(
        root, "WORKFLOW", "reports", "extraction", "disasm_stats.json"))
    diag_dir = os.path.join(os.path.dirname(out_dir), "_diagnostics")

    files = sorted(glob.glob(os.path.join(source, "*.BIN")),
                   key=lambda p: int(os.path.basename(p).rsplit("_", 1)[-1].split(".")[0]))
    if not files:
        print("ERROR: no scene records in %s" % source)
        return 2

    factors = collections.Counter()
    opcode_hist = collections.Counter()
    per_scene = {}
    anomalies = []
    total_events = 0
    total_fields = 0

    for path in files:
        idx = int(os.path.basename(path).rsplit("_", 1)[-1].split(".")[0])
        diag = []
        scene = pb.parse_scene(open(path, "rb").read())
        events = pb.scene_events(scene, diag)
        factors[scene["factor"]] += 1
        for proto in scene["prototypes"]:
            for ins in proto["instructions"]:
                opcode_hist["0x%02x" % ins["opcode"]] += 1
        lines = []
        proto = scene["prototypes"][0] if scene["prototypes"] else None
        src = proto["source"] if proto else "<none>"
        fn = proto["function"] if proto else "<none>"
        lines.append("# SCENE %04d source=%s function=%s factor=%d version=%d "
                     "stream_bytes=%d literals=%d instructions=%d events=%d" % (
                         idx, src, fn, scene["factor"], scene["version"],
                         scene["stream_length"],
                         len(proto["literals"]) if proto else 0,
                         len(proto["instructions"]) if proto else 0, len(events)))
        for number, ev in enumerate(events):
            lines.append("[%03d] tagname=%s" % (number, esc(ev["tagname"])))
            for f in ev["fields"]:
                lines.append("  %s = %s  [%s]" % (
                    esc(f["key"]), esc(f["value"]), f["kind"] or "?"))
        lines.append("# END SCENE %04d" % idx)
        write_text(os.path.join(out_dir, "SCENE_%04d.txt" % idx), "\n".join(lines) + "\n")
        per_scene["%04d" % idx] = {
            "factor": scene["factor"],
            "source": src,
            "function": fn,
            "events": len(events),
            "fields": sum(len(e["fields"]) for e in events),
        }
        total_events += len(events)
        total_fields += sum(len(e["fields"]) for e in events)
        for note in diag:
            anomalies.append("SCENE %04d: %s" % (idx, note))

    stats = {
        "records": len(files),
        "factor_distribution": {str(k): v for k, v in sorted(factors.items())},
        "signatures_ok": len(files),
        "events_total": total_events,
        "fields_total": total_fields,
        "opcode_histogram": dict(sorted(opcode_hist.items())),
        "scenes": per_scene,
    }
    write_text(stats_path, json.dumps(stats, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    write_text(os.path.join(diag_dir, "disasm_anomalies.txt"),
               "\n".join(anomalies) if anomalies else "NO ANOMALIES\n")

    print("disasm_scene: records=%d events=%d fields=%d factors=%s anomalies=%d" % (
        len(files), total_events, total_fields,
        dict(sorted(factors.items())), len(anomalies)))
    print("disasm_scene: scripts=%s stats=%s" % (out_dir, stats_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
