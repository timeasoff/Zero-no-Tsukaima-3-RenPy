# Ретрофит главы 3 по эталону `renpy-examples`

Дата: 2026-11-29. Подзадача S3 / T20261129-215422-8db5.
Файлы: `RENPY_GAME/game/chapters/3/script-ch3_{1,2,3,4,5}.rpy`.

## 1. Источники и границы

- JA-канон: `SOURCE/decoded_resourses/text/chapters/chapter_03_scenes0022-0033.txt`,
  физические строки 1–408 / 409–791 / 792–1328 / 1329–1748 / 1749–2108
  (части 3_1 … 3_5). JA не редактировался.
- Точные аргументы: `SOURCE/decoded_resourses/text/events_full/chapter_03_scenes0022-0033.txt`
  (ツンデレパラメータ: 1503, 1612, 2114, 2200, 3722, 3891, 5592, 5729, 6627, 6684,
  7076, 7213, 7549, 7613 — 14 значений ±80).
- Конвенция: `PORT_ETALON_RETROFIT.md`, `.agents/skills/renpy-examples/{SKILL.md,references/*.md}`,
  `full_port/ZnT1/script-ch0.rpy`, `script-ch1_1.rpy`, `script-ch1_3.rpy`;
  сигнатуры — `scripts/features/{sf_effect,show_sprites,sympathy,portrait_choices}.rpy`.
- **EN/RU-строки, `voice "…"`, `old/new`, `tl/`, `characters.rpy`, `definitions.rpy`,
  манифест, `log.md`, `task_board.json` не тронуты.** Добавлены только исполняемые
  операторы и комментарии; удалено 6 собственных направляющих строк (4 transient-ветки
  `ch3_2_map_0x` + 2 комментария/переход в конце 3_5) — все заменены эквивалентными.

## 2. Что добавлено (покрытие сверено с JA по счётчикам)

| JA-событие | Оператор | В JA | В порте |
|---|---|---|---|
| `[SPRITE … image=…]` / `hide` / `allchar hide` | `$ show_sprites(("<сим> …",))` / `$ show_sprites(None)` | 517 | **517** (из них 130 `None`) |
| `[EVENT_CG event image=…]` | `fade_fx(…, type="cg")` (первый в серии) / `dissolve_fx(…, type="cg")` | 22 | **22** (`type="cg"`) |
| `[LAYER … image=…]` (кроме BOOKTITLE) + `[BG stage image=…]` | `$ fade_fx("<сим>")` | 43 + 6 | **49** |
| `[BGM bgm play=<сим>]` | `new_music="<сим>"` внутри `*_fx` | 16 | **16** (standalone `play music` — 0) |
| `[BGM bgm stop=N]` (N>0; stop=0 перед play) | `stop music fadeout N/1000` | 16 | **16** |
| `[SE se play=<сим>]` | `play sound <сим>` | 9 | **9** |
| `[SE se stop=true]` | `stop sound` | 21 | **21** |
| `[VIBRATE vibrate(2)]` | `$ shake_fx(strength=2)` | 3 | **3** |
| `【好感度】tundere ±80` | `$ tndl(±80)` | 14 | **14** |
| `【移動】` ×4 (JA 675–678 → scene 30–33) | `$ sprite_choice([...])` + target-лейблы с `return` | 1 вызов | **1**, 4 цели |

Итого fx: `fade_fx` 58 + `dissolve_fx` 13 = **71** (22 CG + 49 bg/layer).
Порядок строк внутри реплики выдержан: **эффект → спрайты → `voice` → реплика**.
Пример (`script-ch3_1.rpy:17-19`):
`$ fade_fx("flblack", new_music="bgmb09")` → `$ show_sprites(("サイト 出 水着 ポーズＡ 呆れ 中央",))` → `voice "ch3_s_002"` → реплика.

## 3. Изменения в графах переходов

- `script-ch3_2.rpy`: все четыре цели `ch3_2_map_00..03` больше не `jump ch3_3`, а ведут в
  реальные лейблы сцен 30–33: `ch3_4_m00`, `ch3_4_m01`, `beach_ch3_5`, `cave_ch3_5`;
  каждый заканчивается `return` (по образцу `labels_and_jumps.md` / `sprite_choice.md`:
  `sprite_choice` делает `renpy.call(target)`). Тексты пунктов `sprite_choice` и их
  `{#…}`-ключи не менялись.
- `script-ch3_5.rpy`: конец главы `jump project_entry` → **`jump ch4`** + недостижимый
  `return` «для ясности парсера» (etalon). `label ch4` существует в `chapters/4/script-ch4_1.rpy`.
- Новых `call overlay_screen(...) from _call_overlay_screen_K` не добавлялось:
  K=23…34 исходно уникальны, `E2` — без ошибок.
- `【選択肢】`/`【好感度】anl,syl,tef,riz` уже были портированы (`menu`, `update_sympathy`);
  дублирования не добавлено.

## 4. PROVISIONAL / ??? / OPEN

Все символические имена взяты **буквально из JA**, ничего не выдумано; соответствие
имени файлу не доказано, поэтому каждое — `PROVISIONAL`:

- **Фоны/CG/слои:** `flblack`, `stage`, `ev29`, `ev29a`, `ev30a`, `ev30b`, `ev30c`,
  `BGA30A`, `ev30d` (`LAYER layev image=…`).
- **Спрайты:** теги и атрибуты из JA — `サイト`, `ルイズ`, `アンリエッタ`, `シルフィード`,
  `ティファニア` + `出/水着/平常/ポーズＡ/ポーズＢ/呆れ/悲しみ/怒り/疑念/照れ/笑い/左/右/中央`.
  В `image_id_map.csv` `filename` пуст; реальные image-объявления в игре отсутствуют.
- **BGM (символические id, числового K нет, `tN` не выведено):** `bgm04`, `bgm08`,
  `bgm20`, `bgm22`, `bgm23`, `bgm24`, `bgm25`, `bgmb04`, `bgmb09`, `bgmb12`, `bgmb13`.
- **SE (алиасы не объявлены в `definitions.rpy`, файл не доказан):** `seb19`, `seb28`,
  `seb36`. По правилу «не подгонять на глазок» `play sound <сим>` оставлен как есть;
  алиасы добавлять в `definitions.rpy` в этой порции запрещено.
- **Tundere:** знак ±80 взят из `ツンデレパラメータ` events_full, шкала `tndl` уже
  реализована в `sympathy.rpy`; порог/ветки extra-сцен в этой главе не менялись.
- **??? / OPEN:** точное соответствие `Layer/Scene` → реальный `.webp/.ogg` требует
  человека; target-лейблы `ch3_2_map_0x` при вызове через `renpy.call` не
  возвращаются в сцену 25, т.к. переход внутри них — `jump` (наследие порта);
  полная семантика `return` после `【移動】` — OPEN для runtime-QA.

## 5. Не портировано (осознанно, по конвенции)

| Вызов | Причина |
|---|---|
| `[LAYER … opacity=…, time=…]`, `[LAYER … hide]` (231) | точечные `setOpacity/show/hide` слоя не копируются буквально; переход уже представлен одним `fade_fx` на `image=` |
| `[BG stage hide]` (12), `[EVENT_CG event hide]` (41) | чистого символического имени нет; последующая смена сцены представлена `fade_fx`; заглушки не выдумывались |
| `[LAYER laytitle* image=BOOKTITLE_*]` | карточка титра уже есть (`call overlay_screen`), анпаттерн «overlay на каждый фон» |
| `flash_fx` / `hit_fx` / `blow_fx` | в главе нет `[LAYER white …]`; SE `seb19/seb28/seb36` не доказаны как удар/взрыв — подставлять «на глазок» запрещено; тряска выведена из `[VIBRATE]` → `shake_fx` |
| `MSGOFF/MSGON`, `beginskip/endskip`, `wait/savepoint/er` | служебные/нереализуемые (AGENTS.md §6) |
| `movie`, `coffee`, `item`, `battle*` | в границах главы 3 отсутствуют |

## 6. Жизненный цикл сигналов (DETECT → … → DISPOSITION)

| Сигнал | Classification | Investigation → Decision | Disposition |
|---|---|---|---|
| Отсутствие `*_fx`/`show_sprites` при наличии `[BG]/[EVENT_CG]/[SPRITE]` в JA | `ERROR` (пропуск порта) | сверка счётчиков JA ↔ порт: 517/22/49/16/… совпали | `FIXED` — добавлены |
| Отсутствие `$ tndl(±80)` при `ツンデレパラメータ` | `ERROR` | 14 entries events_full ↔ 14 `$ tndl` | `FIXED` |
| `ch3_2_map_0x` заканчивались `jump`, а не `return` | `ERROR` | `sprite_choice` = `renpy.call(target)` (portrait_choices.rpy:222) | `FIXED` — `jump` на реальную сцену + `return` |
| Конец 3_5 → `jump project_entry` | `ERROR` | etalon: конец главы → `jump ch4`, метка найдена | `FIXED` |
| Символические имена ассетов без filename | `CANDIDATE` | `image_id_map.csv`: filename пуст; JA даёт только символ | `PRESERVED — JA` + `PROVISIONAL` |
| SE без алиаса в `definitions.rpy` | `CANDIDATE` | правил доказательства нет; переопределённый алиас был бы выдумкой | `PRESERVED — JA` + `PROVISIONAL` |

## 7. Проверки

- `python TOOLS/check_project.py --no-report` → `errors=0 warnings=3 info=5`, **RESULT: OK**.
- `python TOOLS/check_renpy_syntax.py --chapter 3` → **OK — проблем не найдено**.
- `python TOOLS/renpy_gui_smoke.py compile` → **rc=0, parse_errors=0**.
- Диф против HEAD: удалённые строки не содержат реплик/голосов/`old/new`; все
  добавленные строки — только `$ fx`, `play/stop`, `#`, `label`, `jump`, `return`.
