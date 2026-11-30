# Аудит главы 11 (chapter scope) — сводка

Дата: 2026-11-30. Охват: `script-ch11_1.rpy` … `script-ch11_4.rpy`
(388 голосовых, 4 отчёта `WORKFLOW/reports/ch11/{1..4}.md`).

## Результаты слоёв

| Слой | Итог |
|---|---|
| Независимый аудит A | 12 findings (10 смысловых + 2 INFRA), `WORKFLOW/reports/sma/ch11/chapter/a/20261130-153718-8399.md` |
| Независимый аудит B | 9 findings (1 ERROR, 5 WARNING, 3 CANDIDATE); move-ветки PASS, `.../b/20261130-153718-da64.md` |
| Прагматический аудит C | 5 findings (3 WARNING, 2 CANDIDATE), `.../c/20261130-153718-044a.md` |
| Analyzer, фаза 1 (blind) | 6 предварительных находок, `.../analysis/20261130-153719-90f5.phase1.md` |
| Analyzer, фаза 2 | 25 кандидатов: 10 CONFIRMED_ERROR/FIXED, 4 DISPUTED, 7 OPTIONAL, 4 FALSE_POSITIVE; пречек 366 → FALSE_POSITIVE (двойной обход JA-наборов), `.../analysis/20261130-153719-265d.md` |
| Полный аудит S10 | 0 новых правок; 10 FIXED S9 сохранены, кандидаты PRESERVED, ложные срабатывания полового предфильтра FALSE_POSITIVE |

Символические BGM/теги из JA — PROVISIONAL по `AGENTS.md` §6; inline-теги
`{#ch11_*}` — допустимые E11-дизамбигуаторы. Рекомендаций по коду нет.

## Контрольные проверки

- `check_project` → `RESULT: OK` (errors=0, warnings=3);
- `check_renpy_syntax.py --chapter 11` → OK;
- `check_typography.py --chapter 11 --lang ru|en|ja` → OK;
- `renpy_gui_smoke.py compile` → rc=0;
- `audio_converter check` → 5259/5259 ogg; 388/388 голосов JA ↔ EN;
- reachability 388/388 при каждом из 4 вариантов move, 0 дублей;
- 524 пары `old/new` (116/138/146/124 по частям), 0 латинских кодов и
  0 служебных токенов в тегах `show_sprites`.

## Открытые вопросы (OPEN/DEFERRED)

- соответствие глава 11 ↔ `chapter_11` — PROVISIONAL до эталона;
- реальные алиасы/файлы для символических ассетов; `-сан`, цундэрэ;
- режим после `ch12` (заглушка в `chapters/12/script-ch12_1.rpy`).

Все вопросы — в `WORKFLOW/reports/log.md`; субагенты коммит не делали.
