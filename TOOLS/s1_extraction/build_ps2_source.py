#!/usr/bin/env python3
"""
build_ps2_source.py -- assemble the JA source from disasm_scene.py output.

Usage (from the project root):

    python TOOLS/extraction/build_ps2_source.py [--root ROOT] [--scripts DIR]
                                                [--out DIR] [--reports DIR]

Reads:  SOURCE/decoded_resourses/text/scripts/SCENE_NNNN.txt  (from disasm_scene)
Writes: SOURCE/decoded_resourses/text/
          chapters/chapter_NN_scenesAAAA-BBBB.txt
          events_full/chapter_NN_scenesAAAA-BBBB.txt
          all_dialogues.txt, chapter_map.txt, chapter_stats.json
          _diagnostics/{chapter_grouping,unresolved_refs,unmapped_tags,omitted_tags}.txt

This tool NEVER invents text: every dialogue line and every argument comes
from a decoded bytecode field. Scene -> chapter grouping is deterministic but
PROVISIONAL (by first title(); untitled scenes inherit the preceding chapter).
Console output is ASCII only.
"""

from __future__ import annotations

import argparse
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from disasm_scene import unesc, write_text  # noqa: E402

SYSTEM_TAGS = {
    "label", "savepoint", "er", "msgon", "msgoff", "p", "afterpage", "r",
    "wact", "wait", "beginskip", "endskip", "init", "deffont", "msgwin",
    "defstyle", "selopt", "select", "eval", "coffee_storage",
}
SPRITE_MARKERS = {
    "出", "消去", "ポーズＡ", "ポーズＢ", "平常", "呆れ", "笑い", "怒り",
    "悲しみ", "照れ", "疑念", "基本服", "水着", "貴族服", "学生服", "スーツ",
    "ＲＰＧ服", "メイド服", "魔法少女", "中央", "左", "右", "左画面外",
    "右画面外", "nosync", "notrans", "nocync", "standard",
}
TIME_TAGS = {"昼", "夜", "夕", "夕方"}
LAYER_TAGS = {"blackbase", "whitebase", "flashbase", "layblackbase",
              "laytitlebase", "laytitle", "laylesson01", "laylesson02",
              "hidebase", "redbase"}

PREFIX = {
    "title": "TITLE", "next": "GOTO", "goto": "GOTO",
    "seladd": "CHOICE", "select": "CHOICE",
    "moveinit": "MAPDEST", "moveadd": "MAPDEST", "move": "MAPDEST",
    "好感度": "LIKE", "ツンデレパラメータ": "LIKE", "eval": "LIKE",
    "wait": "WAIT", "wact": "WAIT",
    "movie": "MOVIE", "coffee": "COFFEE", "vibrate": "VIBRATE",
    "msgon": "MSGON", "msgoff": "MSGOFF", "er": "RESET", "p": "PAGE",
    "afterpage": "PAGE", "savepoint": "SAVEPOINT", "beginskip": "SKIP",
    "endskip": "SKIP", "label": "DECL", "init": "DECL",
    "deffont": "DECL", "msgwin": "DECL", "defstyle": "DECL", "selopt": "DECL",
    "r": "LINEBREAK",
}


def root_default():
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def load_scripts(scripts_dir):
    """Parse the exact text layout produced by disasm_scene.py."""
    scenes = {}
    for name in sorted(os.listdir(scripts_dir)):
        if not (name.startswith("SCENE_") and name.endswith(".txt")):
            continue
        idx = int(name[6:10])
        events = []
        meta = {}
        with open(os.path.join(scripts_dir, name), "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.rstrip("\n")
                if line.startswith("# SCENE "):
                    for part in line.split()[3:]:
                        if "=" in part:
                            k, v = part.split("=", 1)
                            meta[k] = v
                elif line.startswith("[") and "] tagname=" in line:
                    number, tag = line[1:].split("] tagname=", 1)
                    events.append({"tagname": unesc(tag),
                                   "fields": [], "number": int(number)})
                elif line.startswith("  ") and " = " in line and events:
                    body = line.strip()
                    body, kind = body.rsplit("  [", 1)
                    kind = kind.rstrip("]")
                    key, value = body.split(" = ", 1)
                    events[-1]["fields"].append({
                        "key": unesc(key), "value": unesc(value),
                        "kind": kind if kind in ("literal", "int") else None})
        scenes[idx] = {"events": events, "meta": meta}
    return scenes


def fmap(ev):
    return {f["key"]: f["value"] for f in ev["fields"]}


def q(value):
    """Exact argument formatting: strings quoted, integers bare, null explicit."""
    if value is None:
        return "null"
    if isinstance(value, int):
        return str(value)
    return '"%s"' % str(value).replace("\\", "\\\\").replace('"', '\\"')


def page_key(s):
    if not isinstance(s, str):
        return None
    s = s.strip()
    if not s:
        return None
    if s.lower().endswith(".ks"):
        s = s[:-3]
    return s.upper()


def resolve_page(storage, page_map, unresolved, current):
    key = page_key(storage)
    if key is None:
        unresolved.append("page storage=%r from scene %d" % (storage, current))
        return None
    if key in page_map:
        return page_map[key]
    unresolved.append("page storage=%s (scene %d) not in label pages" % (key, current))
    return None


def resolve_label(target, label_map, unresolved, current):
    if not isinstance(target, str) or not target.strip():
        unresolved.append("empty label target in scene %d" % current)
        return None
    candidates = label_map.get(target.strip(), [])
    if not candidates:
        unresolved.append("label %s (scene %d) has no label event" % (target, current))
        return None
    after = [s for s in candidates if s >= current]
    return after[0] if after else candidates[0]


def build_maps(scenes):
    page_map = {}
    label_map = collections.defaultdict(list)
    for idx in sorted(scenes):
        for ev in scenes[idx]["events"]:
            fm = fmap(ev)
            if ev["tagname"] == "label":
                page = page_key(fm.get("page"))
                if page and page not in page_map:
                    page_map[page] = idx
                label = fm.get("label")
                if isinstance(label, str) and label.strip() and label.strip() != "*start":
                    label_map[label.strip()].append(idx)
    for v in label_map.values():
        v.sort()
    return page_map, label_map


def build_chapters(scenes):
    """First title() defines a chapter; untitled scenes inherit the previous one."""
    chapter_by_scene = {}
    titles = collections.OrderedDict()
    current = 0
    for idx in sorted(scenes):
        title = None
        for ev in scenes[idx]["events"]:
            if ev["tagname"] == "title":
                title = fmap(ev).get("name")
                if title:
                    break
        if title:
            if title not in titles:
                titles[title] = len(titles) + 1
            current = titles[title]
        chapter_by_scene[idx] = current
    return titles, chapter_by_scene


def like_amount(last_eval, name):
    if not last_eval or not name:
        return None
    m = re.search(r"like_%s\s*([+-]=)\s*(\d+)" % re.escape(str(name)), last_eval)
    if not m:
        return None
    return ("+" if m.group(1) == "+=" else "-") + m.group(2)


def render_chapter(scene_idx, events, page_map, label_map, unresolved, unmapped):
    """Return (readable_lines, dialogue_lines, raw_lines)."""
    readable, dialogues, raw = [], [], []
    pending = None
    buffer = []
    choices = []
    moves = []
    last_eval = None

    def target_text(target, kind):
        if kind == "page":
            n = resolve_page(target, page_map, unresolved, scene_idx)
        else:
            n = resolve_label(target, label_map, unresolved, scene_idx)
        if n is None:
            unresolved.append("render %s %r (scene %d) -> ?" % (kind, target, scene_idx))
            return "?"
        return str(n)

    def flush():
        nonlocal buffer, pending
        if not buffer:
            return
        texts = buffer
        voice = (pending or {}).get("voice")
        name = (pending or {}).get("name")
        disp = (pending or {}).get("disp")
        speaker = disp if disp is not None else name
        thought = str(texts[0]).startswith("（")
        tag = "  [voice %s]" % voice if voice is not None else ""
        first = texts[0]
        if thought:
            readable.append(first)
        else:
            readable.append("%s：%s" % (speaker if speaker is not None else "null", first))
        for t in texts[1:]:
            readable.append(t)
        if tag:
            readable[-1] += tag
        dialogues.append((first if thought else "%s：%s" % (
            speaker if speaker is not None else "null", first)) + tag)
        raw.append("DIALOGUE talk(%s, %s, %s, %s)" % (
            q(name), q(disp), q("\\n".join(texts)), q(voice)))
        buffer = []
        pending = None

    for ev in events:
        tag = ev["tagname"]
        fm = fmap(ev)
        if tag == "dispname":
            flush()
            pending = dict(fm)
            raw.append("DIALOGUE dispname(%s)" % raw_args(ev))
        elif tag == "ch":
            text = fm.get("text")
            if text is not None:
                buffer.append(str(text))
            raw.append("DIALOGUE ch(%s)" % raw_args(ev))
        elif tag == "r":
            raw.append("LINEBREAK r(%s)" % raw_args(ev))
        elif tag in SYSTEM_TAGS and tag != "eval":
            flush()
            raw.append("%s %s(%s)" % (PREFIX.get(tag, "EVENT"), tag, raw_args(ev)))
            if tag == "eval":
                last_eval = fm.get("exp")
            if tag == "select" and choices:
                for text, target in choices:
                    readable.append("  【選択肢】%s → scene %s" % (
                        text, target_text(target, "label")))
                choices = []
            if tag == "move" and moves:
                for text, storage in moves:
                    readable.append("  【移動】%s → scene %s" % (
                        text, target_text(storage, "page")))
                moves = []
        elif tag == "eval":
            last_eval = fm.get("exp")
            raw.append("LIKE eval(%s)" % raw_args(ev))
        elif tag == "title":
            flush()
            readable.append('  [TITLE title("%s")]' % fm.get("name", ""))
            raw.append("TITLE title(%s)" % raw_args(ev))
        elif tag == "bgm":
            flush()
            for f in ev["fields"]:
                k = f["key"]
                if k == "tagname":
                    continue
                if k == "stop":
                    readable.append("  [BGM bgm stop=%s]" % f["value"])
                elif str(k).startswith("bgm"):
                    readable.append("  [BGM bgm play=%s]" % k)
            raw.append("SET bgm(%s)" % raw_args(ev))
        elif tag == "se":
            flush()
            for f in ev["fields"]:
                k = f["key"]
                if k == "tagname":
                    continue
                if k == "stop":
                    readable.append("  [SE se stop=%s]" % f["value"])
                elif str(k).startswith("se"):
                    readable.append("  [SE se play=%s, buf=%s]" % (
                        k, fm.get("buf", "0")))
            raw.append("SET se(%s)" % raw_args(ev))
        elif tag == "ev":
            flush()
            if fm.get("hide") is not None:
                readable.append("  [EVENT_CG event hide]")
            if fm.get("file"):
                readable.append("  [EVENT_CG event image=%s, level=%s]" % (
                    fm["file"], fm.get("time", "0")))
            raw.append("SET ev(%s)" % raw_args(ev))
        elif (tag == "stage" or tag in TIME_TAGS
              or any(f["key"] in TIME_TAGS for f in ev["fields"])):
            flush()
            if fm.get("hide") is not None:
                readable.append("  [BG stage hide]")
            elif tag in TIME_TAGS or tag == "stage":
                level = next((f["key"] for f in ev["fields"]
                              if f["key"] in TIME_TAGS), "200")
                readable.append("  [BG stage image=%s, level=%s]" % (tag, level))
            raw.append("SET %s(%s)" % (tag, raw_args(ev)))
        elif tag in LAYER_TAGS or tag in ("newlay", "dellay"):
            flush()
            if tag == "newlay":
                readable.append("  [LAYER %s image=%s, level=%s]" % (
                    fm.get("name", "?"), fm.get("file", "?"), fm.get("level", "0")))
            elif tag == "dellay" or fm.get("hide") is not None:
                readable.append("  [LAYER %s hide]" % (fm.get("name", tag)))
            else:
                readable.append("  [LAYER %s opacity=%s, time=%s]" % (
                    tag, fm.get("opacity", "0"), fm.get("time", "0")))
            raw.append("SET %s(%s)" % (tag, raw_args(ev)))
        else:
            # character sprite events: tagname is the character code.
            # Special tags below emit their own raw line later in this loop.
            flush()
            special = tag in {"好感度", "ツンデレパラメータ", "next", "goto",
                              "movie", "vibrate", "coffee", "seladd", "moveinit",
                              "moveadd", "move"}
            if special:
                pass
            elif any(f["key"] in SPRITE_MARKERS for f in ev["fields"]):
                if fm.get("消去") is not None:
                    readable.append("  [SPRITE %s hide]" % tag)
                else:
                    parts = [f["key"] for f in ev["fields"]
                             if f["key"] != "tagname" and f["key"] not in
                             ("nosync", "notrans", "nocync")]
                    readable.append("  [SPRITE %s image=%s]" % (tag, ",".join(parts)))
            else:
                unmapped.add(tag)
            if not special:
                raw.append("SET %s(%s)" % (tag, raw_args(ev)))

        if tag == "seladd":
            choices.append((fm.get("text", "?"), fm.get("target")))
            raw.append("CHOICE seladd(%s)" % raw_args(ev))
        if tag in ("moveinit", "moveadd", "move"):
            raw.append("MAPDEST %s(%s)" % (tag, raw_args(ev)))
        if tag == "moveadd":
            moves.append((fm.get("text", "?"), fm.get("storage")))
        if tag == "好感度":
            sign = like_amount(last_eval, fm.get("name"))
            amount = sign if sign else ("+" if fm.get("action") == "up" else "-?")
            readable.append("  【好感度】%s %s" % (fm.get("name"), amount))
            raw.append("LIKE 好感度(%s)" % raw_args(ev))
        if tag == "ツンデレパラメータ":
            readable.append("  【好感度】tundere %s" % fm.get("param"))
            raw.append("LIKE ツンデレパラメータ(%s)" % raw_args(ev))
        if tag == "next":
            readable.append("→ next scene %s" % target_text(fm.get("storage"), "page"))
            raw.append("GOTO next(%s)" % raw_args(ev))
        if tag == "goto":
            n = target_text(fm.get("target"), "label")
            if fm.get("if"):
                readable.append("  【条件分岐】%s → scene %s" % (fm["if"], n))
            else:
                readable.append("→ next scene %s" % n)
            raw.append("GOTO goto(%s)" % raw_args(ev))
        if tag == "movie":
            readable.append("  [MOVIE movie(%s)]" % fm.get("no", "0"))
            raw.append("MOVIE movie(%s)" % raw_args(ev))
        if tag == "vibrate":
            level = fm.get("level")
            if level is None:
                level = next((f["key"] for f in ev["fields"]
                              if str(f["key"]).isdigit()), "1")
            readable.append("  [VIBRATE vibrate(%s)]" % level)
            raw.append("VIBRATE vibrate(%s)" % raw_args(ev))
        if tag == "coffee":
            readable.append("  [COFFEE]")
            raw.append("COFFEE coffee(%s)" % raw_args(ev))

    flush()
    if choices:
        for text, target in choices:
            readable.append("  【選択肢】%s → scene %s" % (
                text, target_text(target, "label")))
    if moves:
        for text, storage in moves:
            readable.append("  【移動】%s → scene %s" % (
                text, target_text(storage, "page")))
    return readable, dialogues, raw


def raw_args(ev):
    return ", ".join("%s=%s" % (f["key"], q(f["value"])) for f in ev["fields"])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=root_default(), help="repository root")
    ap.add_argument("--scripts", default=None, help="scripts directory from disasm")
    ap.add_argument("--out", default=None, help="decoded text directory")
    args = ap.parse_args()

    root = os.path.abspath(args.root)
    scripts = os.path.abspath(args.scripts or os.path.join(
        root, "SOURCE", "decoded_resourses", "text", "scripts"))
    out_dir = os.path.abspath(args.out or os.path.join(
        root, "SOURCE", "decoded_resourses", "text"))
    if not os.path.isdir(scripts):
        print("ERROR: run disasm_scene.py first (%s missing)" % scripts)
        return 2

    scenes = load_scripts(scripts)
    if not scenes:
        print("ERROR: no decoded scenes found")
        return 2
    page_map, label_map = build_maps(scenes)
    titles, chapter_by_scene = build_chapters(scenes)

    chapters_dir = os.path.join(out_dir, "chapters")
    events_dir = os.path.join(out_dir, "events_full")
    diag_dir = os.path.join(out_dir, "_diagnostics")
    for d in (chapters_dir, events_dir, diag_dir):
        os.makedirs(d, exist_ok=True)

    grouped = collections.defaultdict(list)
    for idx in sorted(scenes):
        grouped[chapter_by_scene[idx]].append(idx)

    unresolved, unmapped = [], set()
    chapter_rows = []
    dialogues_all = []
    rendered_chapter_lines = 0
    rendered_dialogues = 0
    raw_events = 0
    file_names = {}

    for cid in sorted(grouped):
        idxs = grouped[cid]
        if cid == 0:
            label = "SERVICE"
            fname = "chapter_00_service.txt"
            title_name = "<service>"
        else:
            title_name = next(t for t, n in titles.items() if n == cid)
            fname = "chapter_%02d_scenes%04d-%04d.txt" % (cid, idxs[0], idxs[-1])
        file_names[cid] = fname
        core = [i for i in idxs if any(e["tagname"] == "title"
                                       for e in scenes[i]["events"])]
        extra = [i for i in idxs if i not in core]
        header = [
            "=" * 72,
            "CHAPTER %02d : %s" % (cid, title_name),
            "core scenes : %d .. %d  (%d scenes)" % (
                core[0] if core else 0, core[-1] if core else 0, len(core)),
            "extra scenes: %s  (%d)" % (
                ",".join("%04d" % i for i in extra) if extra else "none", len(extra)),
            "=" * 72,
        ]
        chap_lines = list(header)
        event_lines = []
        for idx in idxs:
            readable, dialogues, raw = render_chapter(
                idx, scenes[idx]["events"], page_map, label_map, unresolved, unmapped)
            chap_lines.append("---- SCENE %04d ----" % idx)
            chap_lines.extend(readable)
            event_lines.append("## SCENE %04d" % idx)
            event_lines.extend(raw)
            rendered_chapter_lines += len(readable)
            rendered_dialogues += len(dialogues)
            dialogues_all.extend(dialogues)
            raw_events += len(raw)
        write_text(os.path.join(chapters_dir, fname), "\n".join(chap_lines) + "\n")
        write_text(os.path.join(events_dir, fname), "\n".join(event_lines) + "\n")
        chapter_rows.append((cid, title_name, core, extra, fname))

    # all_dialogues.txt -- exactly the lines collected from render_chapter()
    write_text(os.path.join(out_dir, "all_dialogues.txt"),
               "\n".join(dialogues_all) + "\n")

    map_lines = ["# chapter | title | core scenes | extra scenes | file"]
    for cid, title_name, core, extra, fname in chapter_rows:
        map_lines.append("CHAPTER %02d | %s | %d..%d (%d) | %s (%d) | %s" % (
            cid, title_name, core[0] if core else 0, core[-1] if core else 0,
            len(core), ",".join("%04d" % i for i in extra), len(extra), fname))
    write_text(os.path.join(out_dir, "chapter_map.txt"), "\n".join(map_lines) + "\n")

    total_events = sum(len(s["events"]) for s in scenes.values())
    factors = collections.Counter(s["meta"].get("factor", "?") for s in scenes.values())
    stats = {
        "scenes_total": len(scenes),
        "records": len(scenes),
        "factor_distribution": {str(k): v for k, v in sorted(factors.items())},
        "chapters": len(titles),
        "chapter_files": len(chapter_rows),
        "events_full_lines": raw_events,
        "events_from_scripts": total_events,
        "dialogue_lines": len(dialogues_all),
        "unique_titles": len(titles),
        "pages_resolved": len(page_map),
        "labels_resolved": sum(len(v) for v in label_map.values()),
        "unresolved_references": len(unresolved),
        "unmapped_tags": sorted(unmapped),
        "chapter_ranges": {
            "%02d" % cid: {"core": [core[0] if core else None,
                                    core[-1] if core else None],
                           "extra": extra, "file": fname}
            for cid, _t, core, extra, fname in chapter_rows},
    }
    write_text(os.path.join(out_dir, "chapter_stats.json"),
               json.dumps(stats, ensure_ascii=False, indent=2, sort_keys=True) + "\n")

    grouping = ["CHAPTER GROUPING (PROVISIONAL: first title() per scene)",
                "Scenes without title inherit the previous chapter (extra scenes).",
                "Scenes before the first title form the service group (not ported).",
                ""]
    for cid, title_name, core, extra, fname in chapter_rows:
        grouping.append("CHAPTER %02d %s core=%d extra=%d" % (
            cid, title_name, len(core), len(extra)))
    write_text(os.path.join(diag_dir, "chapter_grouping.txt"),
               "\n".join(grouping) + "\n")
    write_text(os.path.join(diag_dir, "unresolved_refs.txt"),
               "\n".join(unresolved) if unresolved else "NONE\n")
    write_text(os.path.join(diag_dir, "unmapped_tags.txt"),
               "\n".join(sorted(unmapped)) if unmapped else "NONE\n")
    write_text(os.path.join(diag_dir, "omitted_tags.txt"),
               "Readable chapters omit system events (kept in events_full):\n"
               + "\n".join(sorted(SYSTEM_TAGS)) + "\n")

    print("build_ps2_source: chapters=%d files=%d dialogues=%d raw_lines=%d unresolved=%d" % (
        len(titles), len(chapter_rows), len(dialogues_all), raw_events,
        len(unresolved)))
    print("build_ps2_source: out=%s" % out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
