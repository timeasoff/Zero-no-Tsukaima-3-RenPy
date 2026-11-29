#!/usr/bin/env python3
"""Build the readable JA source (canon) from disassembled PS2 scenes.

Usage (from the project root):

    python TOOLS/extraction/build_ps2_source.py
    python TOOLS/extraction/build_ps2_source.py --help

Outputs under SOURCE/decoded_resourses/text/:

    chapters/chapter_NN_<slug>.txt     readable JA source (canon, do not edit)
    events_full/chapter_NN_<slug>.txt  every event with raw arguments
    all_dialogues.txt                  all dialogue lines with [voice N]
    chapter_map.txt                    chapter -> scene ranges
    chapter_stats.json                 machine-readable counters
    _diagnostics/chapter_grouping.txt  PROVISIONAL grouping by unique title()
    _diagnostics/anomalies.txt         structural anomalies found in bytecode
    _diagnostics/tag_inventory.txt     every tagname with its count

Chapters are defined by the unique `title()` of a scene; scenes without a
title go to the service group chapter_00_service (not ported directly).
No line is invented: every JA character comes from a decoded literal.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter, OrderedDict, defaultdict

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from TOOLS.extraction.ps2_bytecode import (  # noqa: E402
    BytecodeError,
    extraction_reports_dir,
    iter_scenes,
    project_root,
    scene_archive_dir,
    text_dir,
)

SEP = "=" * 72
SERVICE_DIR = "chapter_00_service"


def esc(text: str, limit: int | None = None) -> str:
    """Escape non-ASCII and quotes so the caller can embed text in a line."""
    s = text[:limit] if limit is not None else text
    return "".join(ch if 0x20 <= ord(ch) < 0x7F else "\\u%04X" % ord(ch)
                   for ch in s).replace("\\", "\\\\").replace('"', '\\"')


def lit(text: str) -> str:
    """File-safe literal: keep real Japanese, escape only syntax characters."""
    return (str(text).replace("\\", "\\\\").replace('"', '\\"')
            .replace("\n", "\\n").replace("\r", "\\r"))


def as_text(value) -> str:
    if value is None:
        return "null"
    return str(value)


def q(value) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    return '"%s"' % lit(value)


def slug_from_source(source_name: str) -> str:
    stem = os.path.basename(source_name)
    stem = re.sub(r"\.(nut|ks)$", "", stem, flags=re.IGNORECASE)
    prefix = stem.rsplit("_", 1)[0] if "_" in stem else stem
    return re.sub(r"[^a-z0-9]", "", prefix.lower()) or "scene"


def scene_id_from_storage(storage: str, storage_map: dict[str, int]) -> str:
    stem = os.path.basename(str(storage))
    stem = re.sub(r"\.(ks|nut)$", "", stem, flags=re.IGNORECASE).lower()
    if stem in storage_map:
        return "%d" % storage_map[stem]
    return "?%s" % esc(storage, 60)


def build_chapters(scenes):
    """Return (ordered chapters, service scenes) keyed by unique title()."""
    by_title: "OrderedDict[str, list]" = OrderedDict()
    service = []
    for scene in scenes:
        title = None
        for event in scene.events:
            if event.get("tagname") == "title" and isinstance(event.get("name"), str):
                title = event["name"]
                break
        if title is None:
            service.append(scene)
        else:
            by_title.setdefault(title, []).append(scene)
    return by_title, service


def render_dialogue(scene):
    """Yield (kind, payload) entities in source order.

    kind == 'dialogue' -> payload is a list of physical lines (last has [voice N])
    kind == 'event'    -> payload is a raw event dict
    """
    pending = None  # {'speaker', 'voice', 'chunks', 'breaks'}
    for event in scene.events:
        tag = event.get("tagname")
        if tag == "dispname":
            if pending and pending["chunks"]:
                yield "dialogue", pending
            pending = {
                "speaker": event.get("name"),
                "voice": event.get("voice"),
                "chunks": [],
                "breaks": 0,
            }
        elif tag == "entryvoice":
            if pending and pending["voice"] is None:
                pending["voice"] = event.get("voice")
        elif tag == "ch":
            if pending is None:
                pending = {"speaker": None, "voice": None, "chunks": [], "breaks": 0}
            text = event.get("text")
            if text is not None:
                pending["chunks"].append(str(text))
            if "disp" in event and event["disp"] is not None:
                pending["speaker"] = event["disp"]
        elif tag == "r":
            if pending is not None:
                pending["breaks"] += 1
        elif tag in ("p", "msgoff"):
            if pending and pending["chunks"]:
                # A trailing `r` before `p` is a structural line break with no
                # text: emit no empty physical line (no invented dialogue).
                # The `r` event itself remains in events_full/.
                yield "dialogue", pending
            pending = None
        else:
            if pending and pending["chunks"]:
                yield "dialogue", pending
                pending = None
            yield "event", event
    if pending and pending["chunks"]:
        yield "dialogue", pending


def dialogue_lines(pending):
    """Render one source dialogue (possibly multi-line) as physical lines."""
    chunks = pending["chunks"]
    voice = pending["voice"]
    tag = "  [voice %d]" % voice if isinstance(voice, int) and voice >= 0 else ""
    if chunks and str(chunks[0]).startswith("（"):
        # Thought/narration: no speaker prefix, parentheses come from bytecode.
        lines = list(chunks)
        lines[-1] = lines[-1] + tag
        return lines
    speaker = pending["speaker"]
    prefix = "%s：" % speaker if speaker else "null："
    lines = []
    for i, chunk in enumerate(chunks):
        lines.append((prefix if i == 0 else "") + str(chunk)
                     + (tag if i == len(chunks) - 1 else ""))
    return lines


CALL_PREFIX = {
    "ch": "DIALOGUE", "dispname": "VOICE", "title": "TITLE",
    "goto": "GOTO", "next": "GOTO", "select": "CHOICE", "seladd": "CHOICE",
    "move": "MAPDEST", "moveadd": "MAPDEST", "好感度": "LIKE", "eval": "EVAL",
    "bgm": "SET", "se": "SE", "stage": "SET", "ev": "SET", "allchar": "SET",
    "wait": "WAIT", "wact": "WAIT", "movie": "MOVIE", "vibrate": "VIBRATE",
    "begintrans": "TRANS", "endtrans": "TRANS", "entryvoice": "VOICE",
}


def call_arguments(tag, fields, context):
    """Render raw call arguments; all values are decoded literals or integers."""
    if tag == "title":
        return "title(%s)" % q(fields.get("name"))
    if tag == "dispname":
        return "voice(%s,%s)" % (q(fields.get("voice")), q(fields.get("name")))
    if tag == "entryvoice":
        return "entryvoice(%s,%s)" % (q(fields.get("voice")), q(fields.get("name")))
    if tag == "ch":
        return "talk(%s, %s, %s, %s)" % (
            q(context.get("name")), q(fields.get("disp")),
            q(fields.get("text")), q(context.get("voice")))
    if tag == "goto":
        return "goto(%s)" % q(fields.get("target"))
    if tag == "next":
        return "next(%s)" % q(fields.get("storage"))
    if tag == "select":
        return "select()"
    if tag == "seladd":
        return "selectItem(%s, %s, null, true)" % (
            q(fields.get("text")), q(fields.get("target")))
    if tag == "moveadd":
        return "moveItem(%s, %s, %s)" % (
            q(fields.get("text")), q(fields.get("pose")), q(fields.get("storage")))
    if tag == "好感度":
        return "like(%s, %s)" % (q(fields.get("name")), q(fields.get("if")))
    if tag == "eval":
        return "eval(%s)" % q(fields.get("exp"))
    if tag == "wait":
        return "waitTime(%s, true)" % q(fields.get("time"))
    if tag == "movie":
        return "movie(%s)" % q(fields.get("no"))
    if tag == "vibrate":
        return "vibrate(%s)" % q(fields.get("level"))
    if tag in ("bgm", "se", "stage", "ev", "allchar"):
        payload = ", ".join("%s=%s" % (lit(k), q(v))
                            for k, v in fields.items())
        return "set(\"%s\", {%s})" % (tag, payload)
    # Generic, lossless fallback: the raw tagname and every raw field survive.
    payload = ", ".join("%s=%s" % (lit(k), q(v)) for k, v in fields.items())
    return "%s(%s)" % (lit(tag), payload)


def readable_event(tag, fields, storage_map):
    """Render one non-dialogue event for the readable JA source."""
    if tag == "title":
        return '  [TITLE title("%s")]' % lit(fields.get("name", ""))
    if tag == "goto":
        return "  → scene %s" % q(fields.get("target"))
    if tag == "next":
        return "  → next scene %s" % scene_id_from_storage(
            fields.get("storage", ""), storage_map)
    if tag == "seladd":
        return "  【選択肢】%s → scene %s" % (
            as_text(fields.get("text")), q(fields.get("target")))
    if tag == "moveadd":
        return "  【移動】%s → scene %s" % (
            as_text(fields.get("text")),
            scene_id_from_storage(fields.get("storage", ""), storage_map))
    if tag == "好感度":
        return "  【好感度】%s %s" % (
            as_text(fields.get("name")), as_text(fields.get("if")))
    if tag == "bgm" and "stop" in fields:
        return "  [BGM bgm stop=%s]" % fields["stop"]
    if tag == "bgm":
        key = next((k for k in fields if k != "tagname"), "play")
        return "  [BGM bgm play=%s]" % lit(key)
    if tag in ("stage", "ev", "allchar") and fields.get("hide"):
        return "  [BG %s hide]" % tag
    if tag == "movie":
        return "  [MOVIE movie(%s)]" % q(fields.get("no"))
    if tag == "vibrate":
        return "  [VIBRATE vibrate(%s)]" % q(fields.get("level"))
    if tag == "wait" and "time" in fields:
        return "  [WAIT waitTime(%s, true)]" % fields["time"]
    if tag == "endtrans":
        return '  [TRANS trans(%s, %s)]' % (
            q(fields.get("trans")), q(fields.get("time")))
    payload = ", ".join("%s=%s" % (lit(k), q(v))
                        for k, v in fields.items() if k != "tagname")
    return "  [%s %s]" % (lit(tag), payload) if payload else "  [%s]" % lit(tag)


def build_scene_files(scenes, storage_map, include_dialogues=True):
    """Return (readable lines, events_full lines, dialogue lines) for scenes."""
    readable: list[str] = []
    full: list[str] = []
    dialogues: list[str] = []
    context = {}
    for scene in scenes:
        readable.append("---- SCENE %04d ----" % scene.index)
        full.append("## SCENE %04d" % scene.index)
        full.append("; source=%s factor=%d events=%d" % (
            lit(scene.source_name), scene.factor, len(scene.events)))
        context = {}
        for kind, payload in render_dialogue(scene):
            if kind == "dialogue":
                lines = dialogue_lines(payload)
                if include_dialogues:
                    readable.extend(lines)
                    dialogues.extend(lines)
                voice = payload.get("voice")
                speaker = payload.get("speaker")
                context = {"voice": voice, "name": speaker}
                # The voice context is consumed by the following ch events;
                # render_dialogue yields ch inside the dialogue, so also
                # mirror the dispname/talk calls below when building events_full.
            else:
                tag = payload.get("tagname", "?")
                readable.append(readable_event(tag, payload, storage_map))
    return readable, full, dialogues


def build_scene_events_full(scenes):
    """events_full keeps every event, including those folded into dialogues."""
    out: list[str] = []
    for scene in scenes:
        out.append("## SCENE %04d" % scene.index)
        out.append("; source=%s factor=%d events=%d" % (
            lit(scene.source_name), scene.factor, len(scene.events)))
        context = {}
        for event in scene.events:
            tag = event.get("tagname", "?")
            fields = {k: v for k, v in event.items() if k != "tagname"}
            prefix = CALL_PREFIX.get(tag, "EVENT")
            line = "%-10s %s" % (prefix, call_arguments(tag, fields, context))
            out.append(line)
            if tag == "dispname":
                context = {"name": fields.get("name"), "voice": fields.get("voice")}
        out.append("")
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Build readable JA source, events_full and statistics from PS2 bytecode.")
    parser.add_argument("--source", default=None, help="scene archive directory")
    parser.add_argument("--text", default=None, help="output text directory")
    args = parser.parse_args(argv)

    root = project_root()
    archive = args.source or scene_archive_dir(root)
    base = args.text or text_dir(root)
    chapters_dir = os.path.join(base, "chapters")
    events_dir = os.path.join(base, "events_full")
    diagnostics_dir = os.path.join(base, "_diagnostics")
    for directory in (chapters_dir, events_dir, diagnostics_dir):
        os.makedirs(directory, exist_ok=True)

    try:
        scenes = list(iter_scenes(archive))
    except BytecodeError as exc:
        print("ERROR: %s" % exc)
        return 2

    storage_map = {}
    for scene in scenes:
        stem = os.path.basename(scene.source_name)
        stem = re.sub(r"\.(nut|ks)$", "", stem, flags=re.IGNORECASE).lower()
        storage_map[stem] = scene.index

    by_title, service = build_chapters(scenes)
    chapters = []
    for number, (title, group) in enumerate(by_title.items(), start=1):
        slug = slug_from_source(group[0].source_name)
        chapters.append({
            "number": number,
            "dir": "chapter_%02d_%s" % (number, slug),
            "title": title,
            "scenes": group,
            "core": "%d..%d" % (group[0].index, group[-1].index),
        })
    chapters.append({
        "number": 0,
        "dir": SERVICE_DIR,
        "title": None,
        "scenes": service,
        "core": "%d..%d" % (service[0].index, service[-1].index) if service else "none",
    })

    all_dialogues: list[str] = []
    stats_chapters = []
    total_lines = 0
    for chapter in chapters:
        readable, _unused, dialogues = build_scene_files(chapter["scenes"], storage_map)
        title = chapter["title"] or "(service group - not ported)"
        header = [
            SEP,
            "CHAPTER %02d : %s" % (chapter["number"], lit(title)),
            "core scenes : %s  (%d scenes)" % (chapter["core"], len(chapter["scenes"])),
            "extra scenes: none (0)  [PROVISIONAL grouping by unique title()]",
            SEP,
            "",
        ]
        path = os.path.join(chapters_dir, chapter["dir"] + ".txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(header + readable))

        full = build_scene_events_full(chapter["scenes"])
        path = os.path.join(events_dir, chapter["dir"] + ".txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(full) + "\n")

        all_dialogues.extend(dialogues)
        n_ch = sum(len(s.dialogue_events) for s in chapter["scenes"])
        n_voice = sum(s.voice_event_count for s in chapter["scenes"])
        stats_chapters.append({
            "number": chapter["number"],
            "dir": chapter["dir"],
            "title_escaped": esc(title, 400),
            "core_scenes": chapter["core"],
            "scene_count": len(chapter["scenes"]),
            "ch_events": n_ch,
            "voice_events": n_voice,
            "dialogue_lines": len(dialogues),
        })
        total_lines += len(dialogues)

    with open(os.path.join(base, "all_dialogues.txt"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(all_dialogues) + ("\n" if all_dialogues else ""))

    with open(os.path.join(base, "chapter_map.txt"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write("# chapter -> scene ranges (PROVISIONAL: grouping by unique title())\n")
        for chapter in chapters:
            fh.write("%02d\t%s\tscenes %s\t%d scenes\ttitle=%s\n" % (
                chapter["number"], chapter["dir"], chapter["core"],
                len(chapter["scenes"]),
                lit(chapter["title"] or "(service)")))

    stats = {
        "generated_by": "TOOLS/extraction/build_ps2_source.py",
        "grouping": "PROVISIONAL: one chapter per unique title(); untitled -> service",
        "chapters": stats_chapters,
        "totals": {
            "scenes": len(scenes),
            "chapters": len(chapters) - 1,
            "service_chapters": 1,
            "chapter_files": len(chapters),
            "events_full_files": len(chapters),
            "ch_events": sum(c["ch_events"] for c in stats_chapters),
            "voice_events": sum(c["voice_events"] for c in stats_chapters),
            "dialogue_lines": total_lines,
        },
    }
    with open(os.path.join(base, "chapter_stats.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(stats, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")

    tag_counts: Counter = Counter(
        event.get("tagname", "?") for scene in scenes for event in scene.events)
    with open(os.path.join(diagnostics_dir, "tag_inventory.txt"), "w",
              encoding="utf-8", newline="\n") as fh:
        for tag, count in tag_counts.most_common():
            fh.write("%d\t%s\n" % (count, lit(tag)))
    with open(os.path.join(diagnostics_dir, "chapter_grouping.txt"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write("PROVISIONAL grouping by first unique title() per scene.\n")
        fh.write("Overlapping ranges are expected (branches / extra events).\n")
        fh.write("Scenes without title() belong to the service group and are not ported.\n\n")
        for chapter in chapters:
            fh.write("%s\tscenes %s\t%s\n" % (
                chapter["dir"], chapter["core"], lit(chapter["title"] or "(service)")))
    anomalies = []
    for scene in scenes:
        for note in scene.anomalies:
            anomalies.append("SCENE %04d: %s" % (scene.index, note))
        for i, event in enumerate(scene.events):
            if event.get("tagname") == "ch" and "text" not in event:
                anomalies.append("SCENE %04d event %d: ch without text" % (scene.index, i))
        for i, event in enumerate(scene.events):
            if event.get("tagname") == "next":
                storage = str(event.get("storage", ""))
                stem = re.sub(r"\.(ks|nut)$", "", os.path.basename(storage),
                              flags=re.IGNORECASE).lower()
                if stem not in storage_map:
                    anomalies.append("SCENE %04d: unresolved next storage %s"
                                     % (scene.index, lit(storage)))
    with open(os.path.join(diagnostics_dir, "anomalies.txt"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(anomalies) + ("\n" if anomalies else ""))

    # A machine-readable copy in the report area is used by verify_extraction.
    report_dir = extraction_reports_dir(root)
    os.makedirs(report_dir, exist_ok=True)
    with open(os.path.join(report_dir, "build_stats.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(stats, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")

    print("build: scenes=%d chapters=%d+service files=%d dialogue_lines=%d" % (
        len(scenes), len(chapters) - 1, len(chapters), total_lines))
    print("ch_events=%d voice_events=%d anomalies=%d" % (
        stats["totals"]["ch_events"], stats["totals"]["voice_events"], len(anomalies)))
    print("text=%s" % base)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
