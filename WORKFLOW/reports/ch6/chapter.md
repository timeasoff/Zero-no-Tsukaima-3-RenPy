# Аудит главы 6 (chapter scope) — сводка

Дата: 2026-11-30. Охват: `script-ch6_1.rpy` … `script-ch6_4.rpy`
(426 голосовых, 4 отчёта `WORKFLOW/reports/ch6/{1..4}.md`).

## Результаты слоёв

| Слой | Итог |
|---|---|
| Независимый аудит A | 13 findings (2 ERROR, 7 WARNING, 4 CANDIDATE), `WORKFLOW/reports/sma/ch6/chapter/a/20261130-023343-d2b7.md` |
| Независимый аудит B | 10 findings (1 ERROR, 7 WARNING, 2 CANDIDATE), `.../b/20261130-023343-8429.md` |
| Прагматический аудит C | 5 findings (все PRAGMATIC_SHIFT/WARNING), `.../c/20261130-023343-d0b3.md` |
| Analyzer, фаза 1 (blind) | 6 предварительных находок, `.../analysis/20261130-023343-d4d9.phase1.md` |
| Analyzer, фаза 2 | 29 кандидатов (25 смысловых + 4 группы pre-check из 510 находок): 11 `CONFIRMED_ERROR`→`FIXED`, 6 `DISPUTED` + 8 `OPTIONAL`→`REPORT_ONLY`, 4 `FALSE_POSITIVE`→`PRESERVED`, `.../analysis/20261130-023343-93a9.md` |
| Полный аудит S10 | 1 новая правка RU (`это`→`эти` при JA `このつぶつぶ`), остальные 17 кандидатов REPORT_ONLY; разделы 12 во всех отчётах частей |

Все кандидаты получили classification и disposition по `AGENTS.md` §5.
Пречек дал системный false positive (сравнение PS2 voice-id с проектными
именами голосов). Дополнительные проверки аудиторов подтвердили: 0 латинских
кодов и 0 служебных токенов в тегах `show_sprites`, 13/13 BGM-событий
портированы символическими именами, выдуманных `tK` нет.

## Контрольные проверки

- `check_project` → `RESULT: OK` (errors=0, warnings=3);
- `check_renpy_syntax.py --chapter 6` → OK;
- `check_typography.py --chapter 6 --lang ru|en|ja` → OK;
- `renpy_gui_smoke.py compile` → rc=0;
- `audio_converter check` → 3113/3113 ogg; 426/426 голосов JA ↔ EN;
- 535 пар `old/new` на месте, 0 U+FFFD.

## Открытые вопросы (OPEN/DEFERRED)

- соответствие глава 6 ↔ `chapter_06` — PROVISIONAL до эталона;
- реальные ассеты BGM/SE/CG/спрайтов (символические id не доказаны);
- `-сан`, `ツンデレパラメータ`, режим после `ch7`, судьба `BK3A_M00..M03`;
- расхождение JA `tav -?` / код `-20` зафиксировано в отчёте и журнале.

Все вопросы — в `WORKFLOW/reports/log.md`; субагенты коммит не делали.
