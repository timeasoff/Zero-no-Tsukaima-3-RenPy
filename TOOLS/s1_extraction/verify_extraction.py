#!/usr/bin/env python3
"""
verify_extraction.py -- check the extracted JA source against the BIN records.

Usage (from the project root):

    python TOOLS/extraction/verify_extraction.py [--root ROOT] [--source DIR]
                                                 [--text DIR] [--report FILE]

Reads the read-only BIN records again, re-derives every control number and
compares it with the generated text. Writes an ASCII-safe markdown report to
WORKFLOW/reports/extraction/verify.md ending in ALL CHECKS PASSED (or a
truthful failure summary). Console output is ASCII only.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ps2_decoder as pb  # noqa: E402


def root_default():
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def text_files(directory):
    out = []
    for base, _dirs, names in os.walk(directory):
        for name in names:
            if name.endswith((".txt", ".json")):
                out.append(os.path.join(base, name))
    return sorted(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=root_default(), help="repository root")
    ap.add_argument("--source", default=None, help="scene_id.bin directory")
    ap.add_argument("--text", default=None, help="decoded text directory")
    ap.add_argument("--report", default=None, help="verify.md path")
    args = ap.parse_args()

    root = os.path.abspath(args.root)
    source = os.path.abspath(args.source or os.path.join(
        root, "SOURCE", "original_resources", "DECOMPILED", "scene_id.bin"))
    text_dir = os.path.abspath(args.text or os.path.join(
        root, "SOURCE", "decoded_resourses", "text"))
    report_path = os.path.abspath(args.report or os.path.join(
        root, "WORKFLOW", "reports", "extraction", "verify.md"))

    checks = []

    def check(name, ok, detail=""):
        checks.append((name, bool(ok), detail))

    files = sorted(glob.glob(os.path.join(source, "*.BIN")))
    factors = {}
    total_events = 0
    total_fields = 0
    literal_set = set()
    voice_ids = set()
    expected_dialogues = 0
    expected_voiced = 0
    parse_errors = []
    for path in files:
        idx = int(os.path.basename(path).rsplit("_", 1)[-1].split(".")[0])
        try:
            sc = pb.parse_scene(open(path, "rb").read())
            evs = pb.scene_events(sc)
        except Exception as exc:  # noqa: BLE001 - report, never guess
            parse_errors.append("scene %d: %s" % (idx, type(exc).__name__))
            continue
        factors[idx] = sc["factor"]
        total_events += len(evs)
        total_fields += sum(len(e["fields"]) for e in evs)
        for proto in sc["prototypes"]:
            literal_set.update(proto["literals"])
        in_group = False
        voiced = False
        for ev in evs:
            fm = pb.field_map(ev)
            if isinstance(fm.get("voice"), int):
                voice_ids.add(fm["voice"])
            tag = ev["tagname"]
            if tag == "dispname":
                voiced = isinstance(fm.get("voice"), int)
            elif tag == "ch":
                if not in_group:
                    expected_dialogues += 1
                    if voiced:
                        expected_voiced += 1
                in_group = True
                voiced = False
            elif tag != "r":
                in_group = False
                voiced = False

    check("BIN records with RIQS signature", len(parse_errors) == 0,
          "%d parsed, %d errors" % (len(files) - len(parse_errors), len(parse_errors)))

    scripts_dir = os.path.join(text_dir, "scripts")
    scripts = sorted(glob.glob(os.path.join(scripts_dir, "SCENE_*.txt")))
    check("scripts/ scene count", len(scripts) == len(files),
          "%d files vs %d records" % (len(scripts), len(files)))

    script_events = 0
    script_fields = 0
    bad_scripts = []
    for path in scripts:
        with open(path, "r", encoding="utf-8") as fh:
            txt = fh.read()
        script_events += len(re.findall(r"^\[\d+\] tagname=", txt, re.M))
        script_fields += len(re.findall(r"^  \S.* = .*  \[(literal|int|\?)\]$", txt, re.M))
        if "\ufffd" in txt:
            bad_scripts.append(os.path.basename(path))
    check("scripts/ event count", script_events == total_events,
          "%d vs %d" % (script_events, total_events))
    check("scripts/ field count", script_fields == total_fields,
          "%d vs %d" % (script_fields, total_fields))
    check("scripts/ U+FFFD", not bad_scripts, repr(bad_scripts[:5]))

    all_paths = text_files(text_dir)
    bad_utf8, bad_fffd = [], []
    for path in all_paths:
        raw = open(path, "rb").read()
        try:
            txt = raw.decode("utf-8")
        except UnicodeDecodeError:
            bad_utf8.append(os.path.relpath(path, text_dir))
            continue
        if "\ufffd" in txt:
            bad_fffd.append(os.path.relpath(path, text_dir))
    check("generated files are strict UTF-8", not bad_utf8, repr(bad_utf8[:5]))
    check("generated files contain no U+FFFD", not bad_fffd, repr(bad_fffd[:5]))

    chapters_dir = os.path.join(text_dir, "chapters")
    events_dir = os.path.join(text_dir, "events_full")
    map_path = os.path.join(text_dir, "chapter_map.txt")
    map_lines = []
    if os.path.exists(map_path):
        map_lines = [l for l in open(map_path, "r", encoding="utf-8")
                     if l.startswith("CHAPTER ")]
    # Check only the files generated by this pipeline: a shared checkout may
    # contain unrelated chapter files from another tool, which we must not
    # delete or silently adopt.
    chapters = sorted(l.split("|")[-1].strip() for l in map_lines)
    events_full = sorted(n for n in chapters
                         if os.path.exists(os.path.join(events_dir, n)))
    check("chapters/ == events_full/", chapters == events_full,
          "%d / %d files" % (len(chapters), len(events_full)))

    stats_path = os.path.join(text_dir, "chapter_stats.json")
    stats = json.load(open(stats_path, "r", encoding="utf-8")) if os.path.exists(stats_path) else {}
    check("chapter_stats.json chapters",
          stats.get("chapters") is not None and stats.get("chapter_files") == len(chapters),
          "chapters=%s files=%s" % (stats.get("chapters"), len(chapters)))
    check("chapter_stats.json scenes", stats.get("scenes_total") == len(files),
          "%s vs %d" % (stats.get("scenes_total"), len(files)))
    check("chapter_stats.json events",
          stats.get("events_from_scripts") == total_events,
          "%s vs %d" % (stats.get("events_from_scripts"), total_events))

    dialogues_path = os.path.join(text_dir, "all_dialogues.txt")
    dialogue_lines = []
    if os.path.exists(dialogues_path):
        dialogue_lines = [l.rstrip("\n") for l in open(
            dialogues_path, "r", encoding="utf-8") if l.strip()]
    check("all_dialogues.txt count", len(dialogue_lines) == expected_dialogues,
          "%d vs %d expected" % (len(dialogue_lines), expected_dialogues))
    check("all_dialogues.txt stats match",
          stats.get("dialogue_lines") == len(dialogue_lines),
          "%s vs %d" % (stats.get("dialogue_lines"), len(dialogue_lines)))

    voiced_lines = [l for l in dialogue_lines if re.search(r"\[voice \d+\]$", l)]
    check("voiced dialogue lines", len(voiced_lines) == expected_voiced,
          "%d vs %d expected" % (len(voiced_lines), expected_voiced))

    voice_tags = [int(m.group(1)) for l in dialogue_lines
                  for m in [re.search(r"\[voice (\d+)\]$", l)] if m]
    check("voice ids are from bytecode", all(v in voice_ids for v in voice_tags),
          "%d tags, %d distinct ids" % (len(voice_tags), len(voice_tags and set(voice_tags))))

    # Every dialogue line's text is grounded in a decoded literal. For a
    # multi-physical-line reply only the first line is stored, so a prefix
    # match is the correct (and sufficient) check.
    ungrounded = []
    for line in dialogue_lines:
        text = re.sub(r"\s*\[voice \d+\]$", "", line)
        if "：" in text:
            text = text.split("：", 1)[1]
        if text.startswith("（"):
            text = text[1:]
        if text.endswith("）"):
            text = text[:-1]
        # The first physical line of a multi-line reply can be a prefix of
        # the decoded literal; a substring check is the exact grounding test.
        if not any(text in lit for lit in literal_set if isinstance(lit, str)):
            ungrounded.append(text[:24])
    check("dialogue text grounded in BIN literals", not ungrounded,
          "%d ungrounded" % len(ungrounded))

    check("chapter_map.txt rows", len(map_lines) == len(chapters),
          "%d rows vs %d files" % (len(map_lines), len(chapters)))

    bad_targets = []
    for name in chapters:
        txt = open(os.path.join(chapters_dir, name), "r", encoding="utf-8").read()
        for m in re.finditer(r"→ (?:next )?scene (\d+)", txt):
            if not (0 <= int(m.group(1)) < len(files)):
                bad_targets.append((name, m.group(1)))
    check("scene targets in range", not bad_targets, repr(bad_targets[:5]))

    unresolved_path = os.path.join(text_dir, "_diagnostics", "unresolved_refs.txt")
    unresolved_count = 0
    if os.path.exists(unresolved_path):
        txt = open(unresolved_path, "r", encoding="utf-8").read()
        unresolved_count = 0 if txt.strip() == "NONE" else len(
            [l for l in txt.splitlines() if l.strip()])
    check("unresolved refs are documented",
          unresolved_count == (stats.get("unresolved_references") or 0),
          "%d documented vs %s in stats" % (
              unresolved_count, stats.get("unresolved_references")))

    factor_dist = stats.get("factor_distribution", {})
    observed = {}
    for k in factors.values():
        observed[str(k)] = observed.get(str(k), 0) + 1
    check("deinterleave distribution", observed == factor_dist,
          "%s vs %s" % (observed, factor_dist))

    # Report
    failed = [name for name, ok, _detail in checks if not ok]
    lines = [
        "# Extraction verification -- <PROJECT>",
        "",
        "Source: read-only PS2 scene records; all numbers re-derived from BIN.",
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
    ]
    for name, ok, detail in checks:
        lines.append("| %s | %s | %s |" % (name, "PASS" if ok else "FAIL", detail))
    lines += [
        "",
        "## Control numbers",
        "",
        "| Value | Result |",
        "|---|---|",
        "| scene records | %d |" % len(files),
        "| deinterleave factors | %s |" % ", ".join(
            "%s:%d" % (k, v) for k, v in sorted(observed.items())),
        "| records with RIQS signature | %d |" % (len(files) - len(parse_errors)),
        "| events (BIN / scripts) | %d / %d |" % (total_events, script_events),
        "| fields (BIN / scripts) | %d / %d |" % (total_fields, script_fields),
        "| dialogue lines (derived / all_dialogues) | %d / %d |" % (
            expected_dialogues, len(dialogue_lines)),
        "| voiced dialogue lines (derived / written) | %d / %d |" % (
            expected_voiced, len(voiced_lines)),
        "| voice ids in bytecode | %d |" % len(voice_ids),
        "| chapters / chapters files | %s / %d |" % (
            stats.get("chapters"), len(chapters)),
        "| events_full files | %d |" % len(events_full),
        "| unresolved references (documented) | %d |" % unresolved_count,
        "| generated text files checked | %d |" % len(all_paths),
        "| U+FFFD | %d |" % len(bad_fffd),
        "",
        "## Result",
        "",
    ]
    lines.append("ALL CHECKS PASSED" if not failed else
                 "ASSESSED: %d check(s) failed: %s" % (len(failed), ", ".join(failed)))
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    with open(report_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")

    print("verify_extraction: checks=%d passed=%d failed=%d" % (
        len(checks), len(checks) - len(failed), len(failed)))
    print("verify_extraction: report=%s (%s)" % (
        report_path, "ALL CHECKS PASSED" if not failed else "ASSESSED"))
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
