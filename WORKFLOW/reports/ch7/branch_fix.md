# Ch7 — исправление structural finding B/S9 (ветки сцены 0076 → `*sel_join`)

Дата: 2026-11-30. Задача: `T20261130-031642-1c41`, субагент S11.

## Источник и обоснование

Finding подтверждён S9 (Analyzer, фаза 2) как `CONFIRMED_ERROR` /
`REPORT_ONLY` с пометкой `LEAD FIX REQUIRED`:

- JA `chapter_07_scenes0070-0081.txt` строки 1007–1009, 1051/1087/1195–1196:
  `*sel1_1` / `*sel1_2` → `GOTO *sel_join` → `## SCENE 0077`;
  `*sel1_3` (танец) продолжается в своей ветке.
- `events_full/chapter_07_scenes0070-0081.txt`: `*sel1_1`/`*sel1_2` →
  `*sel_join` → `GOTO BK3B_07` → `## SCENE 0077`.

До исправления ветки 1/2 (`harsh`, `persuade`) в `script-ch7_2.rpy`
заканчивались `jump ch7_3`, который является началом танцевальной ветки
(JA 1088–1195) в `script-ch7_3.rpy`, то есть попадали не в слияние, а в
ветку 3.

## Изменения (только структурный код)

### `RENPY_GAME/game/chapters/7/script-ch7_3.rpy`

- После `$ fade_fx("flblack")` и комментария
  `# → next scene 77: merge (*sel_join) of the scene 0076 branches`
  вставлен уникальный лейбл верхнего уровня `label ch7_3_s77_join:`
  непосредственно перед `call overlay_screen(...) from _call_overlay_screen_78`
  (строки 111–112 после правки). Порядок остальных операторов не изменён.
- Лейбл вставлен по образцу существующего `label ch7_3_s78_join:` (строка 396):
  лейбл на нулевом отступе после последнего оператора предыдущего блока.

### `RENPY_GAME/game/chapters/7/script-ch7_2.rpy`

- `script-ch7_2.rpy:473` (ветка `choice76_result == "harsh"`):
  `jump ch7_3` → `jump ch7_3_s77_join`.
- `script-ch7_2.rpy:511` (ветка `== "persuade"`):
  `jump ch7_3` → `jump ch7_3_s77_join`.
- `script-ch7_2.rpy:514` — финальный fallback после `if/elif` **оставлен**
  `jump ch7_3`: по коду `choice76_result` может быть только
  `harsh` / `persuade` / `dance`; первые два перехвачены `if`/`elif`, значит
  fallback достигается только для `dance` и ведёт в танцевальную ветку —
  это соответствует JA.

## Что НЕ трогалось

EN/RU-строки, voice, `old/new` в `tl/`, BGM/SE, теги спрайтов, манифест
голосов, `characters.rpy`, `log.md`, `task_board.json`, отчёты глав,
удаления и git-коммит. Остальные модификации в `git status` — результат
работы предыдущих субагентов задачи (S9 и др.).

## Проверки

| Проверка | Результат |
|---|---|
| `python TOOLS/check_renpy_syntax.py --chapter 7` | `OK — проблем не найдено` |
| `python TOOLS/check_project.py` | `RESULT: OK` (errors=0, warnings=3, info=5; labels=226, overlayK=82, voices=3590/3590) |
| `python TOOLS/renpy_gui_smoke.py compile` | `rc=0`, `parse_errors=0`, elapsed=5.2s |
| Статический CFG-анализ reachability (`.tmp/check_ch7_voice_reachability.py`, HEAD vs working tree) | 119+128+124+106 = **477/477** голосов достижимы; dropped=0, added=0 |
| Структурные утверждения CFG | `ch7_3_s77_join` найден (index=96), следующий оператор — `call overlay_screen(...) K=78`; 2 перехода в `ch7_3_s77_join` (строки 473, 511), 1 переход в `ch7_3` (строка 514); `RESULT: OK` |

CFG-анализ строит граф по `label`/`jump`/`menu`/`if`/`return` для всех четырёх
файлов главы 7 и считает голосовые операторы, достижимые из любого `label`
и из первой инструкции части. Сравнение с версией `HEAD` показывает, что
ни один голос не выпал из графа и новых не появилось.

## PROVISIONAL / ??? / OPEN

- Нет новых. `filename` в справочнике image id, реальные SE-алиасы и
  PROVISIONAL-теги спрайтов остаются открытыми вопросами проекта, к данному
  исправлению отношения не имеют.
- `WORKFLOW/reports/check_project.md` и `check_renpy_syntax.md`
  перегенерированы обязательным прогоном проверок (timestamp / счётчик
  labels); результаты проверок приведены выше.
