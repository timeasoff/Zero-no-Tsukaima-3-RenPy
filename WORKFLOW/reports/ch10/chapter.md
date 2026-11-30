# Аудит главы 10 (chapter scope) — сводка

Дата: 2026-11-30. Охват: `script-ch10_1.rpy` … `script-ch10_3.rpy`
(408 голосовых, 3 отчёта `WORKFLOW/reports/ch10/{1..3}.md`).

## Результаты слоёв

| Слой | Итог |
|---|---|
| Независимый аудит A | 23 findings (21 смысловой + 2 INFRA), `WORKFLOW/reports/sma/ch10/chapter/a/20261130-121734-ca56.md` |
| Независимый аудит B | 10 findings (4 ERROR, 5 WARNING, 1 CANDIDATE), `.../b/20261130-121735-925a.md` |
| Прагматический аудит C | 3 findings (PRAGMATIC_SHIFT/WARNING), `.../c/20261130-121735-435a.md` |
| Analyzer, фаза 1 (blind) | 5 предварительных находок, `.../analysis/20261130-121735-f5b1.phase1.md` |
| Analyzer, фаза 2 | 36 кандидатов: 13 CONFIRMED_ERROR (10 FIXED), 18 OPTIONAL, 5 FALSE_POSITIVE;structural/E8 → `LEAD FIX REQUIRED`, `.../analysis/20261130-121735-10ad.md` |
| Фикс S10 (E8) | 15 русских `new` в `tl/japanese/{choices,overlays}.rpy` заменены на JA-оригиналы; `check_project` без E8, отчёт `ch10/e8_fix.md` |
| Фикс S11 (structural) | 4-я move-ветка: `if ch10_move_state == "done3": jump scene0125_end_ch10_3`; 408/408 голосов, 0 дублей, отчёт `ch10/move_guard_fix.md` |
| Полный аудит S9 | 3 RU-правки (орфография и 2 × согласование рода), остальные кандидаты PRESERVED; итоговые разделы в отчётах частей |

Рекомендация Analyzer про `done2` опровергнута S11 как FALSE_POSITIVE
(guard `==2` останавливает side trip 3, удаление потеряло бы ~17 голосов).

## Контрольные проверки

- `check_project` → `RESULT: OK` (errors=0, warnings=3);
- `check_renpy_syntax.py --chapter 10` → OK;
- `check_typography.py --chapter 10 --lang ru|en|ja` → OK;
- `renpy_gui_smoke.py compile` → rc=0;
- `audio_converter check` → 4871/4871 ogg; 408/408 голосов JA ↔ EN;
- reachability 408/408 при каждом из 4 вариантов move, 0 дублей;
- 0 латинских кодов и 0 служебных токенов в тегах `show_sprites`.

## Открытые вопросы (OPEN/DEFERRED)

- соответствие глава 10 ↔ `chapter_10` — PROVISIONAL до эталона;
- реальные алиасы/файлы для символических ассетов; `-сан`, цундэрэ;
- режим после `ch11` (заглушка в `chapters/11/script-ch11_1.rpy`).

Все вопросы — в `WORKFLOW/reports/log.md`; субагенты коммит не делали.
