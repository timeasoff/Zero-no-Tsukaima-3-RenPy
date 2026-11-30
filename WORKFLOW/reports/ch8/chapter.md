# Аудит главы 8 (chapter scope) — сводка

Дата: 2026-11-30. Охват: `script-ch8_1.rpy` … `script-ch8_4.rpy`
(506 голосовых, 4 отчёта `WORKFLOW/reports/ch8/{1..4}.md`).

## Результаты слоёв

| Слой | Итог |
|---|---|
| Независимый аудит A | 11 findings (9 смысловых + 2 ресурсные), `WORKFLOW/reports/sma/ch8/chapter/a/20261130-065358-6722.md` |
| Независимый аудит B | 6 findings (1 ERROR по `【移動】`, 3 WARNING, 2 CANDIDATE), `.../b/20261130-065358-e65c.md` |
| Прагматический аудит C | 8 findings (4 WARNING, 4 CANDIDATE), `.../c/20261130-065358-01a9.md` |
| Analyzer, фаза 1 (blind) | 4 предварительных находки, `.../analysis/20261130-065358-25a8.phase1.md` |
| Analyzer, фаза 2 | 25 смысловых/структурных кандидатов: 13 CONFIRMED_ERROR (12 FIXED в RU), 5 DISPUTED, 3 OPTIONAL, 4 FALSE_POSITIVE; пречек 506 → FALSE_POSITIVE/PRESERVED, `.../analysis/20261130-065359-279f.md` |
| Структурный фикс S11 | пустые цели `【移動】` заменены на обёртки с `ch8_move_state`; сцены 94–97 играются по выбору без дублей; 506/506 голосов достижимы, отчёт `ch8/move_fix.md` |
| Полный аудит S10 | 0 новых правок; 9 CANDIDATE REPORT_ONLY, 8 PASS; разделы 11 во всех отчётах частей |

Все кандидаты получили classification и disposition по `AGENTS.md` §5.
Находки про символические `ev37`/`bgma03` классифицированы FALSE_POSITIVE:
имена из JA допустимы PROVISIONAL по `AGENTS.md` §6, выдуманные `tK` запрещены.

## Контрольные проверки

- `check_project` → `RESULT: OK` (errors=0, warnings=3);
- `check_renpy_syntax.py --chapter 8` → OK;
- `check_typography.py --chapter 8 --lang ru|en` → OK;
- `renpy_gui_smoke.py compile` → rc=0;
- `audio_converter check` → 4096/4096 ogg; 506/506 голосов JA ↔ EN;
- Reachability 506/506 при каждом из 4 вариантов move, 0 дублей.

## Открытые вопросы (OPEN/DEFERRED)

- соответствие глава 8 ↔ `chapter_08` — PROVISIONAL до эталона;
- реальные алиасы/файлы для символических ассетов; `-сан`, цундэрэ;
- режим после `ch9` (заглушка в `chapters/9/script-ch9_1.rpy`).

Все вопросы — в `WORKFLOW/reports/log.md`; субагенты коммит не делали.
