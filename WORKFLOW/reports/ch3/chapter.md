# Аудит главы 3 (chapter scope) — сводка

Дата: 2026-11-29. Охват: `script-ch3_1.rpy` … `script-ch3_5.rpy`
(611 голосовых, 5 отчётов `WORKFLOW/reports/ch3/{1..5}.md`).

## Результаты слоёв

| Слой | Итог |
|---|---|
| Независимый аудит A | 7 findings (1 ERROR, 1 WARNING, 5 CANDIDATE), `WORKFLOW/reports/sma/ch3/chapter/a/20261129-160531-24c6.md` |
| Независимый аудит B | 7 findings, `.../b/20261129-160531-48dd.md` (OWN SKILL отсутствовал, процедура из задания; файл скилла добавлен после аудита) |
| Прагматический аудит C | 17 findings (4 ERROR/HIGH, 13 WARNING), `.../c/20261129-160531-f8f7.md` |
| Analyzer, фаза 1 (blind) | 11 предварительных находок, `.../analysis/20261129-160532-0b18.phase1.md` |
| Analyzer, фаза 2 | 40 логических кандидатов (36 смысловых + 4 группы pre-check из 738 finding): 31 `CONFIRMED_ERROR`→`FIXED`, 1 `DISPUTED` + 4 `OPTIONAL`→`REPORT_ONLY`, 4 группы `FALSE_POSITIVE`→`PRESERVED`, `.../analysis/20261129-162104-3a2d.md` |
| Полный аудит S11 | 1 правка в RU `choices.rpy` (восстановлена литота `気持ちは分からないでもないけどさ`); остальные 64 сигнала — `FALSE_POSITIVE`/`PRESERVED — FUNCTIONAL`; разделы 11 во всех отчётах частей |

Все кандидаты получили classification и disposition по `AGENTS.md` §5.
Pre-check дал системный false positive: сравнивал PS2 voice-id с проектными
именами голосов и частично читал неканонический `chapter_03_bk1c.txt`.

## Контрольные проверки

- `python TOOLS/check_project.py` → `RESULT: OK` (errors=0, warnings=3);
- `python TOOLS/check_renpy_syntax.py --chapter 3` → OK;
- `python TOOLS/check_typography.py --chapter 3 --lang ru|en|ja` → OK;
- `python TOOLS/renpy_gui_smoke.py compile` → rc=0;
- `audio_converter check` → 1734/1734 ogg;
- 611/611 `[voice N]` JA ↔ EN, JA `new` дословно по канону, 699 пар `old/new` на язык.

Отдельно закрыты две ошибки канона имён: RU `Илуккуку` → `Ирукуку` и EN
`Ilukukuu` → `Irukukuu` — по `TRANSLATION/dictionary.md`; обе записаны в журнал.

## Открытые вопросы (OPEN/DEFERRED)

- соответствие глава 3 ↔ `chapter_03` — PROVISIONAL до эталона;
- прямая переадресация `ch3_2_map_00..03` (сквозной проход реализован);
- ассеты BGM/SE/CG/спрайтов/title-bg — символические id не доказаны;
- `-сан`, `ツンデレパラメータ ±80`;
- следующий режим после главы 3 (`jump project_entry`) — PROVISIONAL.

Все вопросы — в `WORKFLOW/reports/log.md`; субагенты коммит не делали.
