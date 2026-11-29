# Аудит главы 2 (chapter scope) — сводка

Дата: 2026-11-29. Охват: `script-ch2_1.rpy` … `script-ch2_4.rpy`
(474 голосовых, 4 отчёта частей `WORKFLOW/reports/ch2/{1..4}.md`).

## Результаты слоёв

| Слой | Итог |
|---|---|
| Независимый аудит A | 7 findings (3 WARNING, 4 CANDIDATE), `WORKFLOW/reports/sma/ch2/chapter/a/20261129-134318-47ac.md` |
| Независимый аудит B | 2 findings (1 ERROR, 1 WARNING), `.../b/20261129-134319-44e5.md` |
| Прагматический аудит C | 4 findings (2 WARNING, 2 CANDIDATE), `.../c/20261129-134319-ef76.md` |
| Analyzer, фаза 1 (blind) | 5 предварительных находок, `.../analysis/20261129-134319-546c.phase1.md` |
| Analyzer, фаза 2 | 154 записи evidence (17 смысловых + пречек): 7 `CONFIRMED_ERROR`→`FIXED`, 10 `OPTIONAL`→`REPORT_ONLY`, 1 `FALSE_POSITIVE`→`PRESERVED`, `.../analysis/20261129-135857-f314.md` |
| Полный аудит S10 | 2 правки в RU `new` (канон имени по `dictionary.md`, орфография); остальные сигналы — `PRESERVED`/`REPORT_ONLY`; разделы 12 в отчётах `1.md`…`4.md` |

Все кандидаты получили classification и disposition по `AGENTS.md` §5.

## Контрольные проверки

- `python TOOLS/check_project.py` → `RESULT: OK` (errors=0, warnings=3);
- `python TOOLS/check_renpy_syntax.py --chapter 2` → OK;
- `python TOOLS/check_typography.py --chapter 2 --lang ru|en|ja` → OK;
- `python TOOLS/renpy_gui_smoke.py compile` → rc=0;
- `audio_converter check` → 1123/1123 ogg;
- 474/474 `[voice N]`JA ↔ `voice` EN, JA `new` дословно по канону.

## Открытые вопросы (OPEN/DEFERRED)

- переадресация `ch2_1_map_01 → ch2_3_s3` (нужна ли;evidence точки перехода нет);
- ассеты BGM/SE/CG/спрайтов/title-bg — символические id не доказаны;
- форма `-сан` (`Tabitha-san`) — PROVISIONAL;
- механика `ツンデレパラメータ ±80`;
- переход после главы 2 (`jump project_entry`) — PROVISIONAL;
- соответствие глава 2 ↔ `chapter_02` — PROVISIONAL до эталона.

Все вопросы записаны в `WORKFLOW/reports/log.md`; гит-коммит субагентами не выполнялся.
