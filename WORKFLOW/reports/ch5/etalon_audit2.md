# Независимый аудит S5: глава 5 на соответствие `renpy-examples`

- Задача: `T20261129-230139-69d7`, субагент S5 (свежий аудитор, foreground).
- Объект: `RENPY_GAME/game/chapters/5/script-ch5_{1,2,3,4}.rpy`.
- Канон: `SOURCE/decoded_resourses/text/chapters/chapter_05_scenes0046-0057.txt` (1915 строк),
  `SOURCE/decoded_resourses/text/events_full/chapter_05_scenes0046-0057.txt` (6800 событий).
- Границы: 5_1 = 1–385, 5_2 = 386–918, 5_3 = 919–1405, 5_4 = 1406–1915; 481 `[voice N]`.
- Режим: только чтение; скрипты/tl не изменялись, коммитов нет, интернет не использовался.
- Изоляция соблюдена: читались только SKILL.md, все `references/*.md`, все
  `full_port/ZnT1/script-ch*.rpy`, AGENTS.md, профиль, сами `.rpy`, JA/events_full
  и хелперы (`sf_effect.rpy`, `portrait_choices.rpy`, `sympathy.rpy`,
  `overlay_screen.rpy`, `helpers.rpy`, `characters.rpy`).

## Методика

Сверка шла по трём осям:

1. **Машинная** (счётчики и порядок): `[voice N]` ↔ `voice "..."` через
   `WORKFLOW/references/voice_id_map.csv`; `[SPRITE]`/`allchar hide` ↔ `show_sprites`;
   `[TITLE]` ↔ `overlay_screen` + уникальность `K`; `【選択肢】` ↔ `menu:`;
   `【好感度】`/`ツンデレパラメータ` ↔ `update_sympathy`/`tndl`; BGM/SE/VIBRATE.
2. **Структурная**: `label`/`jump`/`return`, целевые лейблы `sprite_choice`,
   порядок `fx → sprites → voice → реплика`, отсутствие «неисключительных» conditioned
   разветвлений и утечек веток.
3. **Смысловая по образцу**: соответствие типа вызова типу события JA, без
   подстановки выдуманных `tN` (все имена BGM/SE/CG/спрайтов взяты из JA).

## PASS — проверено без замечаний

| Проверка | Результат |
|---|---|
| Голоса, счёт | 100 / 140 / 122 / 119 = **481**; ровно совпадает с `[voice N]` по частям |
| Голоса, порядок | Для всех 481 позиций id из `voice_id_map.csv` совпадает с JA-последовательностью; `first_mismatch=None` во всех 4 частях. Нет ни одного неизвестного `voice_name` |
| `[SPRITE]` + `[SPRITE allchar hide]` → `show_sprites` | 43 / 64 / 74 (70+4 hide) / 86 (82+4 hide) — точное совпадение; `show_sprites(None)` на каждой замене `allchar hide` |
| `[BG]` / `[EVENT_CG]` / `[LAYER image]` → `*_fx` | `ERROR` → `fade_fx(..., type="cg")`, `ev32`/`ev32a` → `fade/dissolve_fx(..., type="cg")`, `flwhite` → `flash_fx`; фоны идут без `type="cg"`; `overlay_screen` не вызывается на каждый BG (12 титров на 22 смены фона) |
| `[VIBRATE vibrate(N)]` → `shake_fx` | 2 / 3 / 4 / 2 вызова, `strength` совпадает с аргументом JA (1→1, 2→2). Порядок fx до спрайтов соблюдён |
| `[SE se play=…]` → sound/hit/blow | 5 / 4 / 3 / 2 событий — все представлены (`play sound sebXX`, `hit_fx`, `blow_fx`) |
| `[BGM bgm play=…]` → `new_music` / `play music` | 15/15; все имена (`bgm04`, `bgm08`, `bgm24`, `bgma03/12/13/17/18/20`, `bgmb05/06/12/13`) дословно из JA; ни одного выдуманного `tN`; `stop music` на стыках/в конце глав |
| `[TITLE]` → `overlay_screen` | 12/12 карточек; `K = 47…58`, все уникальны во всём проекте (проверено `grep` по всем `.rpy`), дублей нет |
| `【選択肢】` → `menu:` | 3 / 6 / 3 / 9 вариантов = 1 / 2 / 1 / 3 меню по 3 пункта; `$ choice_result = None` перед каждым; результат обрабатывается отдельным лейблом |
| `【好感度】` → `update_sympathy` | 2 / 6 / 2 / 12 вызовов; знаки и magnitudes (`±10`, `+20`) сверены с `events_full` (346/440, 2314…2560, 4850/5003/5075, 5526…6725) |
| `ツンデレ_PARAMETER` → `tndl` | 2 / 6 / 1 / 9 вызовов строго на тех же ветках; `$ tndl(None)` в начале главы по образцу `ch0`/`ch1` |
| `【移動】` → `sprite_choice` | 1 вызов, 4 пункта, `char`/`text`/`target`; все 4 target-лейбла существуют и заканчиваются `return`; флагная диспетчеризация `ch5_move_chosen` с безопасным fallback |
| Границы и цепочка | `jump ch5_2`, `jump ch5_3`, `jump ch5_4`, `jump ch6`; `label ch6` есть в `chapters/6/script-ch6_1.rpy`; все `jump`-цели и `target`-лейблы существуют; дублей `label` нет |
| Порядок операторов | 0 нарушений `fx → sprites → voice → реплика`; 0 случаев `voice` не перед репликой |
| Неисключительные условия | `$ choice_result` сбрасывается перед каждым `menu:`; все ветвления заканчиваются `jump`/fallthrough в свой `join`; `ch5_move_chosen` инициализируется `None`; пересекающихся условий нет |

## Находки (DETECT → INVESTIGATE → COMPARE → CLASSIFY → DECIDE)

### F1. М01 «商店街» диспетчеризуется в сцену 0051, а не в локацию

- **DETECT**: `script-ch5_2.rpy:189-190` (`if ch5_move_chosen == 1: jump ch5_3`),
  `:547-549` (`label ch5_2_map_01` → `ch5_move_chosen = 1`).
- **INVESTIGATE**: JA 611 — `【移動】商店街 → scene ?`; `events_full:2203` —
  `storage="BK2B_M01.KS"`; `SOURCE/.../_diagnostics/unresolved_refs.txt:3-4` —
  `page storage=BK2B_M01 (scene 48) not in label pages`. Цель в каноне действительно
  не доказана. `label ch5_3` — это сцена 0051 (пожар), тогда как fallback основой
  линии является `ch5_2_s49` (сцена 0049), а семантически «торговая улица» ближе
  к сцене 0055 (`ch5_4_s55`, Tiffania с покупками).
- **COMPARE**: остальные три цели（`BK2B_M00` → `ch5_3_map_00` = сцена 54,
  `BK2B_M02` → `ch5_4_map_02` = сцена 56, `BK2B_M03` → `ch5_4_map_03` = сцена 57）
  попали в реальные локации; только M01 уводит в уже пройденную сцену 51,
  пропуская 49–50. Это асимметрия и смысловая утечка ветки.
- **CLASSIFY**: `CANDIDATE` / `WARNING` (не `ERROR`: в источнике стоит `scene ?`,
  доказательства реального target нет).
- **DISPOSITION**: `PROVISIONAL — ???` (USER DECISION). Рекомендуется явно
  зафиксировать выбор: либо `ch5_2_s49` (продолжение основной линии), либо
  `ch5_4_s55` (торговая улица), либо оставить как есть с пометкой OPEN.
- Действие: правок не вносилось (режим аудита).

### F2. Часть SE Events семплируется через `hit_fx`/`blow_fx` вместо `play sound sebXX`

- **DETECT**: `script-ch5_2.rpy:125,375`; `script-ch5_3.rpy:70`;
  `script-ch5_4.rpy:118,511` (6 точек: `seb20` ×4, `seb26` ×2).
- **INVESTIGATE**: в `sf_effect.rpy:441-449` `hit_fx()` подставляет `sound="punch"`,
  `blow_fx()` — `sound="blow"`; JA-имена `seb20`/`seb26` в этих точках не
  проигрываются. Дополнительно `hit/blow` дают собственную тряску рядом с
  `shake_fx` из `[VIBRATE]`.
- **COMPARE**: `references/audio_and_doors.md` разрешает `hit_fx` для удара,
  `references/fx_effects.md` перечисляет `blow_fx`/`hit_fx` как отдельные эффекты;
  задача явно допускает «【SE】→sound/hit/blow». Число SE-событий сохранено (5/4/3/2),
  порядок событий не нарушен.
- **CLASSIFY**: `CANDIDATE` / `WARNING` (минорное расхождение с точным SE-именем).
- **DISPOSITION**: `ACCEPTABLE ADAPTATION` / `PRESERVED — FUNCTIONAL`;
  оставить, в отчёте части зафиксировать, что `seb20`/`seb26` заменены на
  проектные `punch`/`blow` без доказательства соответствия.

### F3. Незарегистрированные ключи симпатии `tiffania` и `sylphid`

- **DETECT**: `script-ch5_4.rpy` использует `char_key="tiffania"` (131, 177, 217)
  и `char_key="sylphid"` (305, 351, 398).
- **INVESTIGATE**: `sympathy.rpy:60-89` регистрирует только `louise`, `haruna`,
  `henrietta`, `siesta`, `tabitha`, `kirche`; `characters.rpy` содержит `tiffania`
  и `ilukukuu`, но не `sylphid`. `update_sympathy()` для неизвестного key создаёт
  `char_key + "_sympathy"` динамически (`sympathy.rpy:447-464`), поэтому механика
  работает, но сущность не зарегистрирована.
- **COMPARE**: `references/sympathy_and_tundere.md` требует ключи из профиля;
  значения и ветки по JA расходований не имеют.
- **CLASSIFY**: `CANDIDATE` / `WARNING` (организационный, не смысловой дефект).
- **DISPOSITION**: `PROVISIONAL` — перечислить в отчёте части как незарегистрированные
  сущности; канонизацию ключей (`ilukukuu`?) решать человеком.

## Итог

**ВЕРДИКТ: `CANDIDATE`.**

По всем обязательным пунктам `renpy-examples` (voice, SPRITE, BG/CG, VIBRATE,
SE, BGM, TITLE, меню, симпатия, tundere, sprite_choice, цепочка jump, порядок
вызовов) глава 5 проходит без ошибок: 481 голос в точном порядке, все счётчики
совпадают, K уникальны, ветки не теряются. Единственный существенный вопрос —
F1 (PROVISIONAL-цель 「商店街」 в `ch5_2_map_01`, уводящая в сцену 0051 вместо
логичной локации). F2/F3 — минорные PROVISIONAL/адаптации, не требующие правки
в рамках данного аудита.
