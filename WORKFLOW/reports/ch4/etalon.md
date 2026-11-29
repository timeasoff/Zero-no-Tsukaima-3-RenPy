# Глава 4 — ретрофит по эталону `renpy-examples`

Дата: 2026-11-29. Подзадача S4 / T20261129-215422-8db5.
Изменены **только** `RENPY_GAME/game/chapters/4/script-ch4_{1,2,3,4}.rpy`.
EN/RU-строки, `voice "…"`, `tl/*`, `characters.rpy`, `definitions.rpy`, манифест
голосов, `log.md`, `task_board.json` — не трогались (проверено построчной сверкой:
288/216/277/230 диалоговых и голосовых строк совпадают с исходниками побайтово).

## 1. Источники и границы

- JA: `SOURCE/decoded_resourses/text/chapters/chapter_04_scenes0034-0045.txt`,
  2052 строки, сцены 0034–0045.
- Точные аргументы: `SOURCE/decoded_resourses/text/events_full/chapter_04_scenes0034-0045.txt`
  (moveadd 3459–3462, like/tundere 1833–6695, select 1811/3275/4257/5445/5821/6222/6551).
- Части: 4_1 = 1–608, 4_2 = 609–1010, 4_3 = 1011–1608, 4_4 = 1609–2052.
- Соответствие `[voice N]` → имени голоса взято из `WORKFLOW/references/voice_id_map.csv`;
  134/101/130/107 голосов части сопоставлены 1:1 и остались на своих местах.

## 2. Что добавлено (порядок: fx → sprites → voice → реплика)

Операторы вставлялись генератором из JA-строк, а не «на глазок»;
скрипт-генератор и бэкапы original-файлов лежат в `.tmp/S4/` (не в git).

| Источник JA | Оператор | Всего по главе |
|---|---|---|
| `[LAYER blackbase image=flblack]` | `$ fade_fx("flblack")` | 58 `fade_fx` всего (включая BG/CG) |
| `[LAYER whitebase image=flwhite]` | `$ flash_fx("flwhite", duration=1)` | 1 |
| `[BG stage image=stage]` | `$ fade_fx("stage")` | входит в 58 |
| `[EVENT_CG event image=ev31 / ev31b / BGA30C]` | `$ fade_fx(…, type="cg")` (первый), `$ dissolve_fx(…, type="cg")` (дальнейшие) | 3 `type="cg"`: 1 fade + 2 dissolve |
| `[SPRITE …]` / `allchar image=hide` | `$ show_sprites(("<спк> <поза> <эмоция>", …))` / `$ show_sprites(None)` | 613 show_sprites, из них 130 `None` |
| `[VIBRATE vibrate(N)]` | `$ shake_fx(strength=N)` | 5 |
| `[SE se play=…]` + vibrate | `$ hit_fx()` / `$ blow_fx()` | 5 / 2 |
| `[SE se play=sebNN]` (обычный) | `play sound sebNN` | 12 |
| `[BGM bgm stop=N]` | `stop music fadeout N/1000` | 26 |
| `[BGM bgm play=bgmaNN]` | `$ fade_fx("flblack", new_music="bgmaNN")` | 14 |
| `【好感度】tundere ±80` | `$ tndl(±80)` | 14 (знаки сверены с `ツンデレパラメータ` в events_full: 1833/1972/3301/3345/4322/4368/5463/5540/5862/5891/6243/6284/6635/6695) |

По частям:

| Часть | fade | dissolve | show_sprites (None) | flash | shake | hit | blow | play sound | new_music | stop music | tndl |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4_1 | 16 | 0 | 166 (32) | 1 | 0 | 0 | 0 | 3 | 5 | 9 | 1 |
| 4_2 | 10 | 0 | 130 (26) | 0 | 2 | 2 | 0 | 0 | 2 | 4 | 2 |
| 4_3 | 21 | 2 | 200 (65) | 0 | 3 | 3 | 2 | 8 | 3 | 6 | 3 |
| 4_4 | 11 | 0 | 117 (7) | 0 | 0 | 0 | 0 | 1 | 4 | 7 | 8 |

Теги спрайтов построены из JA-имен говорящих и поз:
`サイト→s`, `ルイズ→l`, `エレオノール→e`, `カトレア→c`, `ギーシュ→g`, `タバサ→t`;
`ポーズＡ/Ｂ→1/2`; `怒り→angry`, `悲しみ→sad`, `笑い→happy`, `呆れ/照れ→shy`,
`疑念→worried`, `平常/通常→` без суффикса. Позиция `左/右/中央` задаёт слот.

## 3. Структура и переходы

- `【移動】` (JA 1049, events_full 3458–3462) остался `$ sprite_choice([...])`
  с четырьмя существующими целями `ch4_3_map_00…03`.
- Каждая цель choice заканчивается `return`; цепочка:
  `ch4_3_map_NN` → `call ch4_4_map_NN` → `call ch4_4_s4N` → `return` (уникальные
  `from _call_ch4_4_map_NN` / `_call_ch4_4_scene_NN`).
- Сцены 0042–0045 в `ch4_4` идут последовательно через `call` (каждая заканчивается
  `return`), после чего **конец главы → `jump ch5`** (лейбл `ch5` существует в
  `chapters/5/script-ch5_1.rpy`). Старый `jump project_entry` убран.
- `from _call_overlay_screen_K` не добавлялись: остались K=35…46, все уникальны.
- Новых translatable-строк нет → `tl/` не изменялся (E4/E5 зелёные).

## 4. PROVISIONAL / незарегистрированные сущности

Все имена ассетов взяты **из JA**, но соответствие «символ → файл» исходником
не доказано; в `image_id_map.csv` и `definitions.rpy` строк нет, поэтому:

- Фоны/CG/слои: `flblack`, `flwhite`, `stage`, `ev31`, `ev31b`, `BGA30C`, `ev32`,
  `ev32a` — PROVISIONAL; реальные файлы/алиасы не подставлялись «на глазок».
- BGM: `bgma19`, `bgma12`, `bgma13`, `bgmb05`, `bgma17`, `bgma14`, `bgm04`,
  `bgmb10`, `bgmb11`, `bgm07` — числового `K` в events_full нет, правило `t{K-1}`
  не применено; **ни один `tN` не выдуман**. В `new_music` передаётся символическое
  имя JA; трек появится после регистрации алиаса.
- SE: `seb12/13/16/18/17/21/26/27/28/36/37` — алиасы в `definitions.rpy` не
  регистрировались (запрет подзадачи), `play sound sebNN` — PROVISIONAL.
- Спрайты: теги `s/l/e/c/g/t` сформированы из JA-говорящих; спрайт-файлы в
  `images/characters/` отсутствуют — PROVISIONAL.
- Звук ударов обеспечен встроенными `hit_fx()`/`blow_fx()` (у них есть звук по
  умолчанию), отдельный SE-алиас для этих случаев не нужен.

## 5. Проверки

- `python TOOLS/check_project.py [--chapter 4] --no-report` → `errors=0`,
  `RESULT: OK` (3 warning: W2/W5, не ошибки).
- `python TOOLS/check_renpy_syntax.py --chapter 4 --no-report` → `OK — проблем не найдено`.
- `python TOOLS/renpy_gui_smoke.py compile` → `rc=0 parse_errors=0`.
- Сверка orig/current: все диалоговые строки, `voice "…"`, пункты `menu:` и
  `overlay_screen` побайтово совпадают (288/216/277/230 строк).
- UTF-8: все четыре файла читаются строгим декодированием, U+FFFD нет.

## 6. Осталось (вне объёма S4)

- Зарегистрировать алиасы BGM/SE и файлы изображений в `definitions.rpy` /
  `image_id_map.csv` (другая подзадача/человек) — тогда PROVISIONAL снимается.
- Проверить в GUI, что sequential `call ch4_4_s42…s45` после choice не делает
  повторный показ выбранной сцены; при желании заменить на флаг `_ch4_move_done`.
- Окончательно подтвердить язык/озвучку `jump ch5` в общей цепочке глав.
