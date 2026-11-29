# Переделка главы 1 по эталону `renpy-examples` (подзадача S1)

Дата: 2026-11-29. Статус: выполнено; проверки зелёные.

## 1. Источники и метод

- Правила: `WORKFLOW/reports/PORT_ETALON_RETROFIT.md`, `.agents/skills/renpy-examples/SKILL.md`,
  `references/*.md` (9 файлов), `full_port/ZnT1/script-ch0.rpy`, `script-ch1_1.rpy`,
  `script-ch1_3.rpy`. Сигнатуры сверены с
  `RENPY_GAME/game/scripts/features/{sf_effect,show_sprites,sympathy,portrait_choices}.rpy`.
- JA-канон: `SOURCE/decoded_resourses/text/chapters/chapter_01_scenes0000-0011.txt`,
  строки 1–2544; границы частей 1–633 / 634–1133 / 1134–1689 / 1690–2078 / 2079–2544.
- Точные аргументы: `SOURCE/decoded_resourses/text/events_full/chapter_01_scenes0000-0011.txt`
  (14 событий `ツンデレパラメータ`, значения ±80).
- Привязка событий к операторам: по `[voice N]` через
  `WORKFLOW/references/voice_id_map.csv`. Проверено до правки: 136+147+136+100+130 = **649/649**
  голосов совпадают по id и порядку с 649 строками `voice` пяти частей (0 расхождений).
  Каждое событие JA вставляется **до** своей голосовой реплики; порядок: эффект → спрайты →
  `voice` → реплика. Хвостовые события — перед последним `jump` внутри последнего лейбла части.
- Существующие EN/RU-строки, voice-строки, `old/new`, `tl/`, `characters.rpy`,
  `definitions.rpy`, `voice_id_map.csv`, `log.md`, `task_board.json` **не трогались**.
  Новых translatable-строк не добавлено.

## 2. Добавленные вызовы по частям

| Часть | `show_sprites(...)` | `show_sprites(None)` | `*_fx(type="cg")` | `stop music fadeout 1.0` | `play sound` | `$ tndl(±80)` | `return` / `jump ch2` |
|---|---|---|---|---|---|---|---|
| `script-ch1_1.rpy` (1–633) | 119 | 0 | 3 | 4 | 1 | 0 | — |
| `script-ch1_2.rpy` (634–1133) | 131 | 0 | 0 | 3 | 0 | 4 | — |
| `script-ch1_3.rpy` (1134–1689) | 92 | 0 | 3 | 6 | 1 | 2 | 5 `return` |
| `script-ch1_4.rpy` (1690–2078) | 87 | 0 | 0 | 3 | 0 | 3 | — |
| `script-ch1_5.rpy` (2079–2544) | 119 | 1 | 0 | 3 | 1 | 5 | 3 `jump ch2` |
| **Итого** | **548** | **1** | **6** | **19** | **3** | **14** | **8** |

Итого добавлено **599 строк**; удалено только 3 (`jump project_entry` → `jump ch2`).

### 2.1 Спрайты

`$ show_sprites(...)` assembling name **только из токенов JA-строки**:
`[SPRITE ルイズ image=出,水着,呆れ,ポーズＢ,中]` →
`$ show_sprites("ルイズ 水着 呆れ ポーズＢ")`. Позиционные токены `出/左/右/中央/中`
не переносятся в имя: слоты задаёт сама функция `show_sprites` (1 → center, 2 → left/right,
3 → left/center/right). Подряд идущие показы (до 3) группируются в один вызов с кортежем —
как в эталоне. `[SPRITE … hide]` / `allchar image=hide` дают `show_sprites(None)`
только если дальше в том же блоке нет нового показа; иначе hide поглощается полной заменой
спрайтов (эквивалентно поведению `show_sprites`).

### 2.2 CG и музыка

- 6 `[EVENT_CG event image=…]`: `BGA30A` ×3 (часть 1_1) и `ev27` ×3 (часть 1_3).
  Первый CG после спрайтов — `$ fade_fx("<sym>", type="cg")`, последующие той же серии —
  `$ dissolve_fx("<sym>", type="cg")`.
- 45 `[BGM …]`: на `stop=` добавлен `stop music fadeout 1.0` (19 уникальных вставок после
  дедупликации соседних). На `play=` (** bgmb04, bgma09, bgma12, bgma02, bgm18, bgma03,
  bgmb04, bgmb10, bgm26, bgma01, bgmb03, bgm04, bgm06, bgm09 и др.) числового `K` в
  `events_full` нет: `new_music="tN"` **не выдумывался**, все такие события — PROVISIONAL.
- `[LAYER …]` 339 событий (blackbase / layblackbase / laytitlebase / laytitle):
  это затемнения и анимация титров, а не смена сцены; по §6 AGENTS.md точечные
  `opacity/time` не копируются. `[LAYER white]` в главе 1 **нет** → `flash_fx` не добавлялся.
- `[BG stage image=…]` в главе 1 **нет** (только `hide`) → `fade_fx` без `type="cg"` не добавлялся.
- `[VIBRATE]` в главе 1 нет → `shake_fx` не добавлялся. Удары/взрывы в `events_full` не
  идентифицированы → `hit_fx`/`blow_fx` не выдумывались.

### 2.3 Звук

3 события `[SE se play=…]`: `seb14` (1_1), `seb06` (1_3), `seb35` (1_5) →
`play sound "seb14"` / `"seb06"` / `"seb35"`. Кавычки использованы намеренно: алиас
`define audio.sebNN` в `definitions.rpy` отсутствует, ссылка голым идентификатором упала бы
на этапе выполнения. Имя — дословно из JA. PROVISIONAL, см. §4.

### 2.4 Тундэре

14 событий `【好感度】tundere ±80` из JA / `LIKE ツンデレパラメータ(param="±80")` из
`events_full` → `$ tndl(80)` / `$ tndl(-80)` (4+2+3+5 по частям). Все 14 вставлены
непосредственно рядом с уже существующими комментариями `# 【好感度】 source line N: tundere…`
и соответствующими `$ update_sympathy(...)`; отдельная шкала не смешана с симпатией.

### 2.5 Выбор и переходы

- `【移動】` (JA 1444–1447) уже имел `$ sprite_choice([...])` в `script-ch1_3.rpy:223`.
  К каждому из четырёх target-лейблов (`ch1_3_map_beach`, `ch1_3_map_camp`,
  `ch1_3_map_jungle`, `ch1_3_map_camp2`) добавлен завершающий `return` (после `jump`),
  а также `return` после `jump ch1_3_s6` — по образцу `labels_and_jumps.md`.
  **PRESERVED — FUNCTIONAL:** сами `jump` в целевых сцены сохранены; замена их на `return`
  пропустила бы выбранную сцену (существующая адаптация задокументирована в `ch1/4.md`).
- Конец главы: 3 × `jump project_entry` → `jump ch2` в `script-ch1_5.rpy`
  (лейбл `ch2` существует в `RENPY_GAME/game/chapters/2/script-ch2_1.rpy:7`).
- `overlay_screen`: добавлено **0** новых вызовов; в главе ровно 12 карточек по числу
  `[TITLE title(…)]`, `K=1..12` уникальны (E2 = 0). Антипаттерн «overlay на каждый фон»
  не допущен.

## 3. Жизненный цикл сигналов

| Сигнал | DETECT → INVESTIGATE → CLASSIFY | DISPOSITION |
|---|---|---|
| Отсутствие `*_fx`/`show_sprites` при наличии событий в JA | сверка с `renpy-examples` и JA: 649 голосов, 777 SPRITE, 6 CG | `ERROR` → `FIXED` (599 строк операторов) |
| 14 × `tundere` помечены в исходном скрипте как «no separate mechanic (DEFERRED)» | `sympathy.rpy:610` определяет `tndl(add)`; значения сверены с `events_full` | `ERROR` → `FIXED` (14 × `$ tndl`) |
| `[SE sebNN]` без алиаса в `definitions.rpy` | `definitions.rpy:34–38` — только комментарии-примеры | `WARNING` → `PRESERVED — PROVISIONAL` (`play sound "<sym>"`, в отчёт) |
| `[BGM play=…]` без числового `K` | 45 событий, `events_full` даёт только символические флаги | `WARNING` → `PRESERVED — PROVISIONAL`; `tN` не выдуман |
| 339 `[LAYER]` (только чёрный/титры) | в главе нет `white` и точечных координат, требующих перевода | `FALSE POSITIVE` для подозрения «пропущен flash_fx» → `PRESERVED — FUNCTIONAL` |
| sprite_choice target с `jump` вместо `return` | целевые лейблы ведут в scene 8/9/10/11; `return` прервал бы маршрут | `CANDIDATE` → `ACCEPTABLE ADAPTATION` + добавлен завершающий `return` после `jump` |
| `jump project_entry` в конце главы 1 | `AGENTS`/эталон: конец главы → `jump ch<N+1>`; `label ch2` есть | `ERROR` → `FIXED` |

## 4. PROVISIONAL / ???

| Сущность | Статус |
|---|---|
| Имена спрайтов (`ルイズ 水着 …`, `サイト …` и др.) | **PROVISIONAL**: собраны дословно из JA, но соответствие имени файлу / sprite-tag в `image_id_map.csv` не доказано (`filename` пуст), ассетов в `RENPY_GAME/game/images/characters/` нет. Замена «на глазок» запрещена |
| CG `BGA30A`, `ev27` | **PROVISIONAL**: символические имена из JA; соответствие файлу не доказано |
| SE `seb14`, `seb06`, `seb35` | **PROVISIONAL**: алиасов в `definitions.rpy` нет, реальные файлы SE не подключены |
| BGM `bgmb04`, `bgma09`, `bgma12`, `bgma02`, `bgm18`, `bgma03`, `bgma01`, `bgmb03`, `bgm04`, `bgm06`, `bgm09`, `bgmb10`, `bgm26` и др. | **PROVISIONAL**: числового `K` нет, `tN` не выдумывался |
| Поглощение `[SPRITE … hide]` последующим показом | **ACCEPTABLE ADAPTATION**: `show_sprites` делает полную замену; поведение эквивалентно |
| `return` после `jump` в целевых лейблах sprite_choice | **ACCEPTABLE ADAPTATION**: добавлен для парсера/канона эталона, маршрут не изменён |
| ??? Реальные ассеты и числовой BGM-маппинг | решение человека; без подтверждения ничего не подставлялось |

## 5. Проверки

| Команда | Результат |
|---|---|
| `python TOOLS/check_project.py` | `errors=0 warnings=3 info=5`, **RESULT: OK**; E1/E2/E4/E5/E7/E10 чистые; overlayK=58 (дублей нет) |
| `python TOOLS/check_renpy_syntax.py --chapter 1` | **OK — проблем не найдено** |
| `python TOOLS/renpy_gui_smoke.py compile` | **rc=0**, `parse_errors=0` |
| `git diff -- RENPY_GAME/game/chapters/1/` | 599 добавленных строк, 3 удалённых (`jump project_entry`); существующие реплики/voice/old-new не изменены |

## 6. Итог

Все пропущенные операторы эталона в главе 1 добавлены; формальная конструкция части
соответствует конвенции `renpy-examples` без изменения смысла, голосов и переводов.
Оставшееся — подтверждение PROVISIONAL-ассетов и реальных номеров BGM (работа человека).
