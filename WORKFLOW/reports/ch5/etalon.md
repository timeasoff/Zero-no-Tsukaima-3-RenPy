# Глава 5 — ретрофит по эталону `renpy-examples`

Дата: 2026-11-29. Подзадача S5 / T20261129-215422-8db5.
Изменены **только** `RENPY_GAME/game/chapters/5/script-ch5_{1,2,3,4}.rpy`.
EN/RU-строки, `voice "…"`, пункты `menu:`, `old/new` в `tl/`, `characters.rpy`,
`definitions.rpy`, манифест голосов, `log.md` и `task_board.json` не трогались.

## 1. Источники и границы

- JA: `SOURCE/decoded_resourses/text/chapters/chapter_05_scenes0046-0057.txt`,
  1915 строк, сцены 0046–0057.
- Точные аргументы: `SOURCE/decoded_resourses/text/events_full/chapter_05_scenes0046-0057.txt`
  (like/tundere 350/444/2318/2421/2465/2560/3085/3117/5007/5079/…/6725,
  moveinit/moveadd 2201–2206, select/selectItem по Choices).
- Части: 5_1 = 1–385 (100 голосов), 5_2 = 386–918 (140), 5_3 = 919–1405 (122),
  5_4 = 1406–1915 (119). Все 481 `[voice N]` JA сопоставлены 1:1 с 481 строкой
  `voice "…"` по порядку; счётчики по частям совпали (100/140/122/119).
- Операторы вставлялись генератором из JA-строк (`.tmp/retrofit_ch5_v2.py`,
  не в git), а не «на глазок». Порядок внутри реплики: **fx → sprites → voice → реплика**.

## 2. Что добавлено

| Источник JA | Оператор | Всего по главе |
|---|---|---|
| `[LAYER … image=flblack]`, `[BG stage image=stage]` | `$ fade_fx("<JA-символ>")` | 49 `fade_fx` |
| `[EVENT_CG event image=ERROR]`, `[LAYER lay01/02 image=ev32/ev32a]` | `$ fade_fx(…, type="cg")` (первый), `$ dissolve_fx(…, type="cg")` (дальнейшие) | 4 CG-вызова: 3 fade + 1 dissolve |
| `[LAYER whitebase]` | `$ flash_fx("flwhite", duration=1)` | 1 |
| `[VIBRATE vibrate(N)]` | `$ shake_fx(strength=N)` | 11 |
| `[SE se play=seb20 / seb26]` (удар/взрыв по контексту) | `$ hit_fx()` / `$ blow_fx()` | 3 / 2 |
| `[SE se play=…]` (остальные) | `play sound sebNN` | 9 |
| `[SE se stop=true]` | `stop sound` | 25 |
| `[BGM bgm stop=N]` | `stop music fadeout N/1000` (N=0 → `stop music`) | 15 |
| `[BGM bgm play=<sym>]` | `$ fade_fx(…, new_music="<sym>")` либо `play music <sym>` | 14 + 1; **ни один `tN` не выдуман** |
| `[SPRITE …]` / `allchar image=hide` | `$ show_sprites(("<спк> <атрибуты JA>",))` / `$ show_sprites(None)` | 267, из них `None` ×8 |
| `【好感度】tundere ±80` | `$ tndl(±80)` | 18 (11 × −80, 7 × +80); плюс `$ tndl(None)` в начале главы |

Знаки `tndl` сверены с `LIKE ツンデレパラメータ(param=…)` в `events_full`:
JA 106/129 (5_1), 651/673/682/706/854/863 (5_2), 1392 (5_3),
1410/1568/1584/1597/1733/1743/1766/1872/1895 (5_4).

По частям (вставлено строк кода: 70 / 108 / 110 / 122, всего 410):

| Часть | fade | dissolve | show_sprites (None) | flash | shake | hit | blow | play sound | stop sound | stop music | new_music | tndl |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5_1 | 10 | 0 | 43 (0) | 0 | 2 | 0 | 0 | 5 | 6 | 1 | 2 | 2 + reset |
| 5_2 | 14 | 1 | 64 (0) | 1 | 3 | 1 | 1 | 2 | 7 | 4 | 4 | 6 |
| 5_3 | 14 | 0 | 74 (4) | 0 | 4 | 0 | 1 | 2 | 7 | 6 | 5 | 1 |
| 5_4 | 11 | 0 | 86 (4) | 0 | 2 | 2 | 0 | 0 | 5 | 4 | 3 | 9 |

Теги спрайтов собраны из краткого кода говорящего, уже зарегистрированного в
`characters.rpy` (`ルイズ→l`, `サイト→s`, `アンリエッタ→h`, `シルフィード/イルククゥ→il`,
`ティファニア→tf`), и атрибутов JA (`出/平常/ポーズＡ/ポーズＢ/笑い/怒り/呆れ/疑念/
悲しみ/照れ/中央/左/右/学生服/貴族服/魔法少女`).Соответствие тега реальному файлу
спрайта не доказано → PROVISIONAL (см. §4).

## 3. Структура и переходы

- `【移動】` (JA 610–613, `moveinit/moveadd` 2201–2206) остался
  `$ sprite_choice([...])` с четырьмя целями `ch5_2_map_00…03`; каждая цель
  теперь заканчивается `return` по контракту `renpy.call`.
  **Отклонение от эталона:** целевые лейблы ведут в реальные *дальнейшие* сцены
  источника (`ch5_3_map_00` / `ch5_3` / `ch5_4_map_02` / `ch5_4_map_03`) через
  `jump`, поэтому добавленный `return` недостижим. Превращение этих сцен в
  самодостаточные `call`-ветки потребовало бы переписать всю цепочку
  5_3→5_4 и изменить порядок сцен; это не делалось, чтобы не сломать рабочий
  порт. Классификация: `PRESERVED — FUNCTIONAL`, вопрос открыт (§6).
- Конец главы 5_4: `fade_fx("flblack")`, `stop music fadeout 2.0`,
  `jump ch6` вместо `jump project_entry`. Добавлен **вперёд-стаб**
  `label ch6: return` в конце `script-ch5_4.rpy` (иначе E7 «нет лейбла»);
  при порте главы 6 стаб надлежит удалить, чтобы настоящий `label ch6:` не
  конфликтовал (E1).
- `from _call_overlay_screen_K` не добавлялись: остались K=47…58, все уникальны;
  `next_free=59`. Новых `from _call_*` нет.
- Новых translatable-строк нет → `tl/` не менялся (E4/E5 зелёные).

## 4. PROVISIONAL / незарегистрированные сущности

Все имена ассетов взяты **из JA**, ни одно имя не придумано «на глазок»;
соответствие «символ → файл/алиас» исходником не доказано:

- Фоны/CG/слои: `flblack`, `flwhite`, `stage`, `ERROR` (JA-плейсхолдер),
  `ev32`, `ev32a` — PROVISIONAL; в `image_id_map.csv` и `definitions.rpy`
  строк нет, файлы не подставлялись.
- BGM: `bgmb06`, `bgma13`, `bgma03`, `bgmb05`, `bgma12`, `bgma18`, `bgm24`,
  `bgma17`, `bgma20`, `bgm08`, `bgm04`, `bgmb12`, `bgmb13` — числового `K`
  в `events_full` нет, правило `t{K-1}` не применялось; `tN` не выдумывались.
  `new_music` получает символическое имя JA; трек зазвучит после регистрации
  алиаса.
- SE: `seb10`, `seb12`, `seb14`, `seb17`, `seb20`, `seb26` — алиасы в
  `definitions.rpy` не регистрировались (запрет подзадачи); `play sound sebNN`
  и контекстный выбор `hit_fx()` / `blow_fx()` — PROVISIONAL.
- Спрайты: теги с кодами `l/s/h/il/tf` и JA-атрибутами; файлов в
  `images/characters/` нет — PROVISIONAL.
- Говорящие `il` (イルククゥ/シルフィード) и `tf` (ティファニア) уже
  зарегистрированы в `characters.rpy`, новых `define` не потребовалось.

## 5. Проверки

- `python TOOLS/check_project.py` → `errors=0 warnings=3 info=5`, `RESULT: OK`.
- `python TOOLS/check_renpy_syntax.py --chapter 5` → `OK — проблем не найдено`.
- `python TOOLS/renpy_gui_smoke.py compile` → `rc=0 elapsed≈4.7s parse_errors=0`.
- Orig/current: все диалоговые/голосовые/menu-строки (224/304/264/259)
  совпадают с `HEAD` побайтово; удалены только комментарии и `jump project_entry`.
- UTF-8 strict, `U+FFFD` нет; `tl/`, `log.md`, `task_board.json` не изменялись.

## 6. Осталось (вне объёма S5)

- Зарегистрировать алиасы BGM/SE и файлы изображений в `definitions.rpy` /
  `image_id_map.csv` (другая подзадача/человек) — тогда PROVISIONAL снимается.
- Решить судьбу `return` в целях `sprite_choice` главы 5: либо оставить
  текущую вперёд-сцену (как сейчас), либо перевести сцены 54–57 на `call`
  по образцу главы 4; вопрос отложен, чтобы не менять порядок сцен.
- При порте главы 6 удалить вперёд-стаб `label ch6:` из `script-ch5_4.rpy`.
- GUI-прогон веток `【移動】` (runtime) не входил в объём статической проверки.
