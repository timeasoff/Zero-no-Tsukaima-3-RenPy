# Аудит главы 9 (chapter scope) — сводка

Дата: 2026-11-30. Охват: `script-ch9_1.rpy` … `script-ch9_4.rpy`
(367 голосовых, 4 отчёта `WORKFLOW/reports/ch9/{1..4}.md`).

## Результаты слоёв

| Слой | Итог |
|---|---|
| Независимый аудит A | 13 findings (11 смысловых + 2 INFRA), `WORKFLOW/reports/sma/ch9/chapter/a/20261130-090749-502e.md` |
| Независимый аудит B | 9 findings (1 ERROR по `【移動】`, 7 WARNING, 1 CANDIDATE), `.../b/20261130-090749-c3d7.md` |
| Прагматический аудит C | 10 findings (6 WARNING, 4 CANDIDATE), `.../c/20261130-090749-9011.md` |
| Analyzer, фаза 1 (blind) | 7 предварительных находок, `.../analysis/20261130-090749-c93c.phase1.md` |
| Analyzer, фаза 2 | 34 кандидата: 8 CONFIRMED_ERROR (7 FIXED, 1 структурный → LEAD FIX), 8 DISPUTED, 13 OPTIONAL, 5 FALSE_POSITIVE; пречек 381 → FALSE_POSITIVE, `.../analysis/20261130-090750-8a45.md` |
| Структурный фикс S11 | пустые цели `【移動】` → обёртки с `ch9_move_state`, лейблы `scene108..111_ch9_4`, 367/367 голосов, 0 дублей, отчёт `ch9/move_fix.md` |
| Полный аудит S10 | 0 новых правок; 16 расхождений RU↔EN классифицированы PRESERVED по JA; разделы 11 во всех отчётах частей |

Inline-теги `{#ch9_*}` в RU признаны допустимыми дизамбигуаторами E11,
не ошибка. BGM/символические имена из JA — PROVISIONAL по `AGENTS.md` §6.

## Контрольные проверки

- `check_project` → `RESULT: OK` (errors=0, warnings=3);
- `check_renpy_syntax.py --chapter 9` → OK;
- `check_typography.py --chapter 9 --lang ru` → OK (474 строки);
- `renpy_gui_smoke.py compile` → rc=0;
- `audio_converter check` → 4463/4463 ogg; 367/367 голосов JA ↔ EN;
- reachability 367/367 при каждом из 4 вариантов move, 0 дублей.

## Открытые вопросы (OPEN/DEFERRED)

- соответствие глава 9 ↔ `chapter_09` — PROVISIONAL до эталона;
- реальные алиасы/файлы для символических ассетов; `-сан`, цундэрэ;
- режим после `ch10` (заглушка в `chapters/10/script-ch10_1.rpy`).

Все вопросы — в `WORKFLOW/reports/log.md`; субагенты коммит не делали.
