# Аудит главы 4 (chapter scope) — сводка

Дата: 2026-11-29. Охват: `script-ch4_1.rpy` … `script-ch4_4.rpy`
(472 голосовых, 4 отчёта `WORKFLOW/reports/ch4/{1..4}.md`).

## Результаты слоёв

| Слой | Итог |
|---|---|
| Независимый аудит A | 9 findings (3 WARNING, 6 CANDIDATE), `WORKFLOW/reports/sma/ch4/chapter/a/20261129-180338-a71c.md` |
| Независимый аудит B | 3 findings (1 ERROR, 1 WARNING, 1 CANDIDATE), `.../b/20261129-180338-d7d7.md` |
| Прагматический аудит C | 4 findings (2 WARNING, 2 CANDIDATE), `.../c/20261129-180338-1923.md` |
| Analyzer, фаза 1 (blind) | 17 предварительных находок, `.../analysis/20261129-180338-d116.phase1.md` |
| Analyzer, фаза 2 | 33 кандидата (сгруппированы из A/B/C/Фазы 1 и 688 технических находок pre-check): 13 `CONFIRMED_ERROR`→`FIXED` (11 RU + 2 EN с синхронизацией `old`), 4 `DISPUTED` + 11 `OPTIONAL`→`REPORT_ONLY`, 5 `FALSE_POSITIVE`→`PRESERVED`, `.../analysis/20261129-180339-f23c.md` |
| Полный аудит S10 | 3 смысловые/грамматические правки + 8 типографских (`….`→`…`) в `4_3` с синхронизацией `old` в обоих `tl/`; всё остальное — `PRESERVED`/`REPORT_ONLY`; разделы S10 во всех отчётах частей |

Пречек дал системный false positive (сравнение PS2 voice-id с проектными
именами голосов), по образцу главы 3. Все кандидаты получили classification
и disposition по `AGENTS.md` §5.

## Контрольные проверки

- `python TOOLS/check_project.py` → `RESULT: OK` (errors=0, warnings=3);
- `python TOOLS/check_renpy_syntax.py --chapter 4` → OK;
- `python TOOLS/check_typography.py --chapter 4 --lang ru|en|ja` → OK;
- `python TOOLS/renpy_gui_smoke.py compile` → rc=0;
- `audio_converter check` → 2206/2206 ogg; 472/472 голосов JA ↔ EN.

## Открытые вопросы (OPEN/DEFERRED)

- соответствие глава 4 ↔ `chapter_04` — PROVISIONAL до эталона;
- реальные ассеты BGM/SE/CG/спрайтов (символические id не доказаны);
- `-сан`, `ツンデレパラメータ ±80`, следующий режим после главы 4;
- каноническая форма `怪盗` — DISPUTED (словарь не даёт формы).

Все вопросы — в `WORKFLOW/reports/log.md`; субагенты коммит не делали.
