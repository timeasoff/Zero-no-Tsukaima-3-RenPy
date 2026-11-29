# Verification of PS2 extraction

Recomputed by `TOOLS/extraction/verify_extraction.py` from read-only BIN records and generated files.

## Control numbers

| Quantity | Value |
|---|---|
| archive records | `600` |
| deinterleave factors | `{1: 11, 8: 525, 16: 64}` |
| signed streams | `600` |
| string literals (strict CP932) | `134131` |
| instructions | `1707765` |
| events | `291087` |
| ch events with text | `44235` |
| events with voice | `20699` |
| opcodes | `{'0x01': 38965, '0x02': 24163, '0x04': 514548, '0x13': 1200, '0x14': 2, '0x1E': 291087, '0x1F': 600, '0x20': 291087, '0x3C': 546113}` |

## Checks

| Check | Result | Detail |
|---|---|---|
| records parsed | PASS | expected 600 |
| unique scene ids | PASS | 0..599 |
| all literals decoded strictly | PASS | 134131 literals, 0 U+FFFD |
| scripts files | PASS | 600 files |
| scripts cover every event | PASS | 291087 lines vs 291087 decoded |
| chapter files in both trees | PASS | 101 expected (201 / 201 entries; extra files ignored) |
| every scene assigned once | PASS | 600 assigned |
| ch_events count | PASS | 44235 vs 44235 |
| voice_events count | PASS | 20699 vs 20699 |
| dialogue lines total | PASS | 44235 vs 44235 |
| dialogue lines non-empty | PASS | 44235 lines |
| voice tags present | PASS | 20682 tagged |
| voice ids have STV tracks | PASS | 20616 used, 0 missing |
| no U+FFFD in generated text | PASS | 1013 files, 0 bad |
| deterministic re-parse | PASS | 1bb892303166de79 |

## Verdict

ALL CHECKS PASSED

Any mismatch is evidence for DETECT -> ... -> RECORD, never permission to edit JA text.
