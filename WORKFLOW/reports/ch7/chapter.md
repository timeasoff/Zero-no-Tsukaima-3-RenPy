# Аудит главы 7 (chapter scope) — сводка

Дата: 2026-11-30. Охват: `script-ch7_1.rpy` … `script-ch7_4.rpy`
(477 голосовых, 4 отчёта `WORKFLOW/reports/ch7/{1..4}.md`).

## Результаты слоёв

| Слой | Итог |
|---|---|
| Независимый аудит A | 19 findings (10 WARNING, 9 CANDIDATE), `WORKFLOW/reports/sma/ch7/chapter/a/20261130-043225-ac4b.md` |
| Независимый аудит B | 5 findings, в т.ч. 1 ERROR по маршрутизации веток 1/2 сцены 0076, `.../b/20261130-043225-4ae8.md` |
| Прагматический аудит C | 3 CANDIDATE (уверенность/сомнение), `.../c/20261130-043226-7057.md` |
| Analyzer, фаза 1 (blind) | 10 предварительных находок, `.../analysis/20261130-043226-b9c0.phase1.md` |
| Analyzer, фаза 2 | 35 кандидатов: 9 CONFIRMED_ERROR (8 FIXED в EN/RU), 7 DISPUTED, 4 FALSE_POSITIVE, 15 OPTIONAL; структурный finding вынесен `LEAD FIX REQUIRED`, `.../analysis/20261130-043226-7853.md` |
| Структурный фикс S11 | ветки 1/2 сцены 0076 перенаправлены в новый `label ch7_3_s77_join`, ветка 3 остаётся в `ch7_3`; 477/477 голосов достижимы, отчёт `ch7/branch_fix.md` |
| Полный аудит S10 | 0 новых правок; 8 FIXED S9 и S11 перепроверены; 4 новых кандидата REPORT_ONLY; разделы 12 во всех отчётах частей |

Пречек (197+154) признан системным false positive: сканер сравнивал PS2
voice-id с перенумерованными именами дорожек; все 351 JA-строка на месте.

## Контрольные проверки

- `check_project` → `RESULT: OK` (errors=0, warnings=3);
- `check_renpy_syntax.py --chapter 7` → OK;
- `check_typography.py --chapter 7 --lang ru|en` → OK;
- `renpy_gui_smoke.py compile` → rc=0;
- `audio_converter check` → 3590/3590 ogg; 477/477 голосов JA ↔ EN;
- 591 тегированная строка: missing JA/RU = 0; 0 латинских кодов и 0 служебных
  токенов в тегах `show_sprites`; 15/15 BGM-событий портированы символическими
  именами без выдуманных `tK`.

## Открытые вопросы (OPEN/DEFERRED)

- соответствие глава 7 ↔ `chapter_07` — PROVISIONAL до эталона;
- реальные алиасы/файлы для символических ассетов; `-сан`, цундэрэ;
- режим после `ch8` (заглушка в `chapters/8/script-ch8_1.rpy`).

Все вопросы — в `WORKFLOW/reports/log.md`; субагенты коммит не делали.
