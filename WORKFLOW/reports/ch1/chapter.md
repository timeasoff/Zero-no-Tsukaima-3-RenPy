# Аудит главы 1 (chapter scope) — сводка

Дата: 2026-11-29. Охват: `script-ch1_1.rpy` … `script-ch1_5.rpy`
(649 голосовых, 5 отчётов частей `WORKFLOW/reports/ch1/{1..5}.md`).

## Результаты слоёв

| Слой | Итог |
|---|---|
| Независимый аудит A (`a/`) | 17 findings (8 WARNING, 9 CANDIDATE), evidence в `WORKFLOW/reports/sma/ch1/chapter/a/20261129-115327-a07b.md` |
| Независимый аудит B (`b/`) | 6 findings (4 ERROR, 2 WARNING), evidence в `.../b/20261129-115327-6b2c.md` |
| Прагматический аудит C (`c/`) | 8 findings (5 WARNING, 3 CANDIDATE), evidence в `.../c/20261129-115327-c651.md` |
| Analyzer, фаза 1 (blind) | 10 предварительных находок, `.../analysis/20261129-120007-7f84.phase1.md` |
| Analyzer, фаза 2 | 271 кандидат: 10 `CONFIRMED_ERROR`→`FIXED`, 3 `DISPUTED`+20 `OPTIONAL`→`REPORT_ONLY`, 238 `FALSE_POSITIVE`→`PRESERVED`, `.../analysis/20261129-115245-0b88.md` |
| Полный аудит S13 (смысл → prose → humanizer → grammar → style) | 0 новых правок; все кандидаты получили classification/disposition; разделы 11 в отчётах `1.md`…`5.md` |

## Контрольные проверки

- `python TOOLS/check_project.py` → `RESULT: OK` (errors=0, warnings=3, info=5);
- `python TOOLS/check_renpy_syntax.py --chapter 1` → OK;
- `python TOOLS/check_typography.py --chapter 1 --lang ru|en|ja` → OK;
- `python TOOLS/renpy_gui_smoke.py compile` → rc=0, parse_errors=0;
- `python WORKFLOW/agent_workflow.py --action voice-check --chapter 1` → 649/649 ogg, `RESULT: OK`;
- JA `new` дословно по канону: 763/763; `old`-дублей нет (E11).

## Отдельно закрыто после аудитов

Масштаб `update_sympathy` в `1_1`: `1` → `10` (`tef`) и `5` (`cat`) по
`events_full` (`f.like_tef+=10`, `f.like_cat+=5`), lifecycle и запись —
в `WORKFLOW/reports/log.md`. Все проверки после правки зелёные.

## Открытые вопросы (OPEN/DEFERRED)

- ассеты BGM/SE/CG/спрайтов: символические id не сопоставлены с записями архива — `PROVISIONAL`, подстановки «на глазок» нет;
- форма `-сан` в game 2; отдельная механика `ツンデレパラメータ ±80`;
- переход после главы 1 (`jump project_entry`) — согласования режима нет, `PROVISIONAL`;
- соответствие проектной главы 1 ↔ `chapter_01` — `PROVISIONAL` до появления эталона.

Гит-коммит канонической порции — по правилам `AGENTS.md` §5; субагенты коммит не делали.
