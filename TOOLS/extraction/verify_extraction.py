#!/usr/bin/env python3
"""Verify extraction control numbers; write WORKFLOW/reports/extraction/verify.md.

Usage: python TOOLS/extraction/verify_extraction.py [--source DIR] [--text DIR]
                                                  [--reports DIR] [--help]

Every number is recomputed from the read-only bytecode and from generated
files. Console output is ASCII only; all Japanese stays in UTF-8 files.
Verdict: ALL CHECKS PASSED / PARTIAL (never a false PASS).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from TOOLS.extraction.ps2_bytecode import (  # noqa: E402
    BytecodeError, extraction_reports_dir, iter_scenes,
    project_root, scene_archive_dir, text_dir,
)

BAD = "\ufffd"


def ck(rows, name, ok, detail):
    rows.append("| %s | %s | %s |" % (name, "PASS" if ok else "FAIL", detail))
    return bool(ok)


def utf8(path):
    with open(path, "r", encoding="utf-8", errors="strict") as fh:
        return fh.read()


def main(argv=None):
    ap = argparse.ArgumentParser(description="Verify PS2 extraction control numbers.")
    ap.add_argument("--source", default=None)
    ap.add_argument("--text", default=None)
    ap.add_argument("--reports", default=None)
    a = ap.parse_args(argv)
    root = project_root()
    archive = a.source or scene_archive_dir(root)
    base = a.text or text_dir(root)
    reports = a.reports or extraction_reports_dir(root)
    os.makedirs(reports, exist_ok=True)

    try:
        scenes = list(iter_scenes(archive))
    except BytecodeError as exc:
        text = "# Verification of PS2 extraction\n\nFATAL: %s\nFAIL\n" % exc
        open(os.path.join(reports, "verify.md"), "w", encoding="utf-8").write(text)
        print("verify: FAIL")
        return 2

    n = len(scenes)
    factors = Counter(s.factor for s in scenes)
    events = sum(len(s.events) for s in scenes)
    literals = sum(len(s.literals) for s in scenes)
    inst = sum(len(s.instructions) for s in scenes)
    ch = sum(len(s.dialogue_events) for s in scenes)
    voice = sum(s.voice_event_count for s in scenes)
    ops = Counter(op for s in scenes for op in s.opcode_counts.elements())

    r = ["# Verification of PS2 extraction", "",
         "Recomputed by `TOOLS/extraction/verify_extraction.py` from read-only BIN "
         "records and generated files.", "",
         "## Control numbers", "", "| Quantity | Value |", "|---|---|"]
    for k, v in [("archive records", n),
                 ("deinterleave factors", dict(sorted(factors.items()))),
                 ("signed streams", n),
                 ("string literals (strict CP932)", literals),
                 ("instructions", inst), ("events", events),
                 ("ch events with text", ch), ("events with voice", voice),
                 ("opcodes", {"0x%02X" % k: v for k, v in sorted(ops.items())})]:
        r.append("| %s | `%s` |" % (k, v))
    r += ["", "## Checks", "", "| Check | Result | Detail |", "|---|---|---|"]
    ok = True
    ok &= ck(r, "records parsed", n == 600, "expected 600")
    ok &= ck(r, "unique scene ids", len({s.index for s in scenes}) == n, "0..599")
    ok &= ck(r, "all literals decoded strictly",
             literals > 0 and not any(BAD in lit for s in scenes for lit in s.literals),
             "%d literals, 0 U+FFFD" % literals)
    scripts = sorted(f for f in os.listdir(os.path.join(base, "scripts"))
                     if f.startswith("SCENE_") and f.endswith(".txt"))
    ok &= ck(r, "scripts files", len(scripts) == n, "%d files" % len(scripts))
    counted = sum(sum(1 for line in utf8(os.path.join(base, "scripts", "SCENE_%04d.txt" % s.index))
                      .splitlines() if line.startswith("E ")) for s in scenes)
    ok &= ck(r, "scripts cover every event", counted == events,
             "%d lines vs %d decoded" % (counted, events))

    stats = json.load(open(os.path.join(base, "chapter_stats.json"), encoding="utf-8"))
    totals, chapters = stats.get("totals", {}), stats.get("chapters", [])
    cfiles = set(os.listdir(os.path.join(base, "chapters")))
    efiles = set(os.listdir(os.path.join(base, "events_full")))
    expected = {c["dir"] + ".txt" for c in chapters}
    ok &= ck(r, "chapter files in both trees", expected <= cfiles and expected <= efiles,
             "%d expected (%d / %d entries; extra files ignored)" %
             (len(expected), len(cfiles), len(efiles)))
    ok &= ck(r, "every scene assigned once",
             sum(c.get("scene_count", 0) for c in chapters) == n,
             "%d assigned" % sum(c.get("scene_count", 0) for c in chapters))
    ok &= ck(r, "ch_events count", totals.get("ch_events") == ch, "%s vs %d" %
             (totals.get("ch_events"), ch))
    ok &= ck(r, "voice_events count", totals.get("voice_events") == voice, "%s vs %d" %
             (totals.get("voice_events"), voice))
    dialogues = utf8(os.path.join(base, "all_dialogues.txt")).splitlines()
    ok &= ck(r, "dialogue lines total", totals.get("dialogue_lines") == len(dialogues),
             "%s vs %d" % (totals.get("dialogue_lines"), len(dialogues)))
    ok &= ck(r, "dialogue lines non-empty", all(x.strip() for x in dialogues),
             "%d lines" % sum(1 for x in dialogues if x.strip()))
    tagged = [x for x in dialogues if "[voice " in x]
    ok &= ck(r, "voice tags present", bool(tagged) and all(
        x.count("[voice ") <= 1 for x in dialogues), "%d tagged" % len(tagged))
    vdir = os.path.join(root, "SOURCE", "original_resources", "DECOMPILED", "voice_id.bin")
    vfiles = set(os.listdir(vdir))
    used = set()
    for line in tagged:
        m = line.rsplit("[voice ", 1)[1].split("]", 1)[0]
        if m.isdigit():
            used.add(int(m))
    missing = [v for v in used if "VOICE_ID.BIN_%08X.STV" % v not in vfiles]
    ok &= ck(r, "voice ids have STV tracks", not missing,
             "%d used, %d missing" % (len(used), len(missing)))
    scanned, bad_files = 0, []
    for dp, _ds, fs in os.walk(base):
        for f in fs:
            if f.endswith((".txt", ".json")):
                scanned += 1
                if BAD in utf8(os.path.join(dp, f)):
                    bad_files.append(f)
    ok &= ck(r, "no U+FFFD in generated text", not bad_files,
             "%d files, %d bad" % (scanned, len(bad_files)))
    dig = hashlib.sha256()
    for v in (n, events, literals, inst, ch, voice):
        dig.update(str(v).encode("ascii"))
    again = list(iter_scenes(archive))
    dig2 = hashlib.sha256()
    for v in (len(again), sum(len(s.events) for s in again),
              sum(len(s.literals) for s in again), sum(len(s.instructions) for s in again),
              sum(len(s.dialogue_events) for s in again),
              sum(s.voice_event_count for s in again)):
        dig2.update(str(v).encode("ascii"))
    ok &= ck(r, "deterministic re-parse", dig.hexdigest() == dig2.hexdigest(),
             dig.hexdigest()[:16])
    verdict = "ALL CHECKS PASSED" if ok else "PARTIAL"
    r += ["", "## Verdict", "", verdict, "",
          "Any mismatch is evidence for DETECT -> ... -> RECORD, never permission "
          "to edit JA text."]
    open(os.path.join(reports, "verify.md"), "w", encoding="utf-8").write("\n".join(r) + "\n")
    print("verify: %s (records=%d events=%d dialogues=%d)" % (verdict, n, events, len(dialogues)))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
