# Extraction verification -- <PROJECT>

Source: read-only PS2 scene records; all numbers re-derived from BIN.

| Check | Result | Detail |
|---|---|---|
| BIN records with RIQS signature | PASS | 600 parsed, 0 errors |
| scripts/ scene count | PASS | 600 files vs 600 records |
| scripts/ event count | PASS | 291087 vs 291087 |
| scripts/ field count | PASS | 546113 vs 546113 |
| scripts/ U+FFFD | PASS | [] |
| generated files are strict UTF-8 | PASS | [] |
| generated files contain no U+FFFD | PASS | [] |
| chapters/ == events_full/ | PASS | 100 / 100 files |
| chapter_stats.json chapters | PASS | chapters=100 files=100 |
| chapter_stats.json scenes | PASS | 600 vs 600 |
| chapter_stats.json events | PASS | 291087 vs 291087 |
| all_dialogues.txt count | PASS | 25033 vs 25033 expected |
| all_dialogues.txt stats match | PASS | 25033 vs 25033 |
| voiced dialogue lines | PASS | 20682 vs 20682 expected |
| voice ids are from bytecode | PASS | 20682 tags, 20616 distinct ids |
| dialogue text grounded in BIN literals | PASS | 0 ungrounded |
| chapter_map.txt rows | PASS | 100 rows vs 100 files |
| scene targets in range | PASS | [] |
| unresolved refs are documented | PASS | 38 documented vs 38 in stats |
| deinterleave distribution | PASS | {'8': 525, '16': 64, '1': 11} vs {'1': 11, '16': 64, '8': 525} |

## Control numbers

| Value | Result |
|---|---|
| scene records | 600 |
| deinterleave factors | 1:11, 16:64, 8:525 |
| records with RIQS signature | 600 |
| events (BIN / scripts) | 291087 / 291087 |
| fields (BIN / scripts) | 546113 / 546113 |
| dialogue lines (derived / all_dialogues) | 25033 / 25033 |
| voiced dialogue lines (derived / written) | 20682 / 20682 |
| voice ids in bytecode | 20633 |
| chapters / chapters files | 100 / 100 |
| events_full files | 100 |
| unresolved references (documented) | 38 |
| generated text files checked | 1013 |
| U+FFFD | 0 |

## Result

ALL CHECKS PASSED
