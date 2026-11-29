#!/usr/bin/env python3
"""Deinterleave and disassemble every record of the PS2 scene archive.

Usage (from the project root):

    python TOOLS/extraction/disasm_scene.py
    python TOOLS/extraction/disasm_scene.py --help

Outputs (all UTF-8, Japanese only inside files, never on the console):

    SOURCE/decoded_resourses/text/scripts/SCENE_NNNN.txt
    WORKFLOW/reports/extraction/disasm_stats.json
    WORKFLOW/reports/extraction/opcodes.txt
    WORKFLOW/reports/extraction/anomalies.txt

The archive is read-only: no .BIN is modified.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from TOOLS.extraction.ps2_bytecode import (  # noqa: E402
    BytecodeError,
    extraction_reports_dir,
    iter_scenes,
    project_root,
    scene_archive_dir,
    text_dir,
)


def ascii_preview(text: str, limit: int = 60) -> str:
    """Escape every non-ASCII code point so console output stays ASCII-only."""
    return "".join(ch if 0x20 <= ord(ch) < 0x7F else "\\u%04X" % ord(ch)
                   for ch in str(text)[:limit])


def file_text(text: str) -> str:
    """Keep real Japanese in UTF-8 files; escape only syntax-significant chars."""
    return (str(text).replace("\\", "\\\\").replace('"', '\\"')
            .replace("\n", "\\n").replace("\r", "\\r"))


def fmt_value(value) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    return '"%s"' % file_text(value)


def render_scene(scene) -> str:
    out = [
        "; SCENE %04d" % scene.index,
        "; source=%s" % file_text(scene.source_name),
        "; func=%s  factor=%d  version-prototype" % (scene.func_name, scene.factor),
        "; counts=%s" % json.dumps(scene.counts, sort_keys=True),
        "; events=%d  literals=%d  instructions=%d" % (
            len(scene.events), len(scene.literals), len(scene.instructions)),
        "; FORMAT: <index> <tagname>(<field>=<value>, ...)",
        "",
    ]
    for i, event in enumerate(scene.events):
        tagname = event.get("tagname", "?")
        fields = ["%s=%s" % (file_text(k), fmt_value(v))
                  for k, v in event.items() if k != "tagname"]
        out.append("E %04d %s(%s)" % (i, file_text(tagname), ", ".join(fields)))
    if not scene.events:
        out.append("; (no events - stub or system scene)")
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Deinterleave + disassemble all PS2 scene records into readable scripts/.")
    parser.add_argument("--source", default=None,
                        help="scene archive directory (default: SOURCE/.../scene_id.bin)")
    parser.add_argument("--scripts", default=None,
                        help="output scripts directory (default: SOURCE/.../text/scripts)")
    parser.add_argument("--reports", default=None,
                        help="extraction report directory (default: WORKFLOW/reports/extraction)")
    args = parser.parse_args(argv)

    root = project_root()
    archive = args.source or scene_archive_dir(root)
    scripts = args.scripts or os.path.join(text_dir(root), "scripts")
    reports = args.reports or extraction_reports_dir(root)
    os.makedirs(scripts, exist_ok=True)
    os.makedirs(reports, exist_ok=True)

    factor_counts: Counter = Counter()
    opcode_counts: Counter = Counter()
    tag_counts: Counter = Counter()
    total_events = 0
    total_literals = 0
    total_instructions = 0
    anomalies: list[str] = []
    written = 0
    scenes = 0

    try:
        for scene in iter_scenes(archive):
            scenes += 1
            factor_counts[scene.factor] += 1
            opcode_counts.update(scene.opcode_counts)
            total_events += len(scene.events)
            total_literals += len(scene.literals)
            total_instructions += len(scene.instructions)
            for event in scene.events:
                tag_counts[event.get("tagname", "?")] += 1
            path = os.path.join(scripts, "SCENE_%04d.txt" % scene.index)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(render_scene(scene))
            written += 1
            for note in scene.anomalies:
                anomalies.append("SCENE %04d: %s" % (scene.index, note))
    except BytecodeError as exc:
        print("ERROR: %s" % exc)
        return 2

    stats = {
        "records": scenes,
        "scripts_written": written,
        "deinterleave_factor_counts": {str(k): v for k, v in sorted(factor_counts.items())},
        "streams_with_signature": scenes,
        "literals": total_literals,
        "instructions": total_instructions,
        "events": total_events,
        "opcode_counts": {"0x%02X" % k: v for k, v in sorted(opcode_counts.items())},
        "top_tagnames": [{"tagname": ascii_preview(t, 80), "count": n}
                         for t, n in tag_counts.most_common(40)],
        "anomalies": anomalies,
    }
    with open(os.path.join(reports, "disasm_stats.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(stats, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    with open(os.path.join(reports, "opcodes.txt"), "w",
              encoding="utf-8", newline="\n") as fh:
        for opcode, count in sorted(opcode_counts.items()):
            fh.write("0x%02X\t%d\n" % (opcode, count))
    with open(os.path.join(reports, "anomalies.txt"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(anomalies) + ("\n" if anomalies else ""))

    print("disasm: records=%d scripts=%d events=%d literals=%d instructions=%d" %
          (scenes, written, total_events, total_literals, total_instructions))
    print("factors: %s" % dict(sorted(factor_counts.items())))
    print("anomalies=%d  reports=%s" % (len(anomalies), reports))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
