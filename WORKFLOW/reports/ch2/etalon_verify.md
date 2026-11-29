# Независимая проверка порта главы 2 на соответствие `renpy-examples` (S2 / T20261129-222944-425e)

Дата: 2026-11-29. Режим: **только чтение**; скрипты, `tl/`, справочники и доска задач не изменялись.

## Прочитано полностью

- `.agents/skills/renpy-examples/SKILL.md`;
- все 9 `references/*.md` (`fx_effects`, `audio_and_doors`, `overlay_screen`, `sprites_and_voice`,
  `menu_and_sympathy`, `sympathy_and_tundere`, `labels_and_jumps`, `sprite_choice`, `portrait_choice`);
- все 12 `full_port/ZnT1/script-ch*.rpy` + оба `full_port/README.md`;
- `WORKFLOW/reports/PORT_ETALON_RETROFIT.md`, `WORKFLOW/reports/ch2/etalon.md`;
- объект: `RENPY_GAME/game/chapters/2/script-ch2_{1,2,3,4}.rpy`;
- канон: `SOURCE/decoded_resourses/text/chapters/chapter_02_scenes0012-0021.txt` (2088 строк),
  `SOURCE/decoded_resourses/text/events_full/chapter_02_scenes0012-0021.txt` (7515 строк);
- для проверки конвенции additionally: `RENPY_GAME/game/scripts/features/portrait_choices.rpy`
  (реализация `sprite_choice` через `renpy.call(target)`), `chapters/1` (прецедент `overlay_screen("title", …)`).

Эталон использован как **образец порядка и состава операторов**, не как источник имён/чисел
( SKILL.md:15–21, 59–62 ). Все имена ассетов в порту взяты из JA — это PROVISIONAL, не ошибка.

## 1. Контрольные числа: JA → вызовы в порту

| Контрольное число JA | 2_1 | 2_2 | 2_3 | 2_4 | итого | Вызовы в `.rpy` | Вердикт числа |
|---|---:|---:|---:|---:|---:|---|---|
| `[voice N]` | 137 | 100 | 135 | 102 | **474** | `voice "…"` 137/100/135/102 = **474** | совпало |
| последовательность говорящих JA | — | — | — | — | 474 | полное совпадение по тегам `s/si/e/g/t/l/unk` во всех 4 частях | совпало |
| `【選択肢】` (строк SELADD) | 6 | 3 | 6 | 6 | 21 (7×3) | `menu:` 2/1/2/2 = **7**, по 3 пункта | совпало |
| `【好感度】` без `tundere` | 10 | 2 | 6 | 6 | **24** | `update_sympathy(...)` 10/2/6/6 = **24**, все значения/ключи сверены с `events_full` | совпало |
| `ツンデレパラメータ` в `events_full` | 0 | 2 | 4 | 8 | **14** (7×`-80`, 7×`80`) | `tndl(...)` 4/2/4/4 = **14**, знаки в том же порядке | совпало |
| `LIKE … f.like_*±N` в `events_full` | 10 | 2 | 6 | 6 | **24** | 24 `update_sympathy` (+10/+5/−10, `siesta/eleonore/tabitha/louise`) | совпало |
| `【移動】` | 4 | 0 | 0 | 0 | **4** | 1 `$ sprite_choice([...])`, 4 варианта, 4 target-лейбла с `return` | число совпало, маршрут — см. F2 |
| `[TITLE title(…)]` | 3 | 2 | 3 | 2 | **10** | 10 `call overlay_screen(...)`; `K=13…22`, все уникальны в проекте (1…58 без дублей) | совпало |
| `[EVENT_CG event image=…]` (не hide) | 0 | 6 | 0 | 0 | **6**: `ev28b, ev28c, ev28b, ev28c, ev28a, ev28` | 1 `fade_fx("ev28b", type="cg")` + 5 `dissolve_fx(…, type="cg")` в том же порядке и с теми же именами | совпало |
| `[BG stage image=stage]` | 0 | 0 | 2 (дубль J1599/J1601) | 0 | **2** | 1 `$ fade_fx("stage")` | совпало |
| `[VIBRATE vibrate(1)]` | 0 | 0 | 1 | 0 | **1** | 1 `$ shake_fx(strength=1)` | совпало |
| `[SE se play=…]` | 0 | 1 | 3 | 0 | **4**: `seb37, seb05, seb02, seb36` | 4 `play sound seb37/seb05/seb02/seb36` в том же порядке | совпало |
| `[BGM bgm stop=…]` | 8 | 8 | 6 | 4 | **26** (`0`×13, `500`×3, `2000`×10) | 12 `stop music fadeout` (6×`1.0`, 6×`2.0`), `new_music`=0 | не совпало — F4 |
| `[LAYER … image=flblack]` | 12 | 14 | 7 | 4 | **37** | 10 `$ fade_fx("flblack")` | не совпало — F3 |
| `[SPRITE …]` (все строки) | 262 | 124 | 159 | 110 | **655** | 398 `$ show_sprites(...)` (385 с тегами + 13 `None`) | не совпало — F1 |
| `→ next scene` | 9 | 4 | 4 | 4 | **21** | переходы между частями + ветви; `ch2_1→ch2_2→ch2_3→ch2_4→ch3` (лейбл `ch3` есть в `chapters/3/script-ch3_1.rpy:9`) | совпало |

Дополнительно: `voice` всегда стоит непосредственно перед репликой (проверено всеми 474 строками —
ни одного `voice` перед эффектом/пустотой); `hit_fx`/`blow_fx`/`flash_fx` не изобретались (в JA
главы 2 нет `[LAYER white]`, ударных/взрывных `[SE]`); `MOVIE`/`COFFEE`/`item`/`battle*` в границах
не встречаются; `from _call_overlay_screen_K` и `label` уникальны во всём проекте.

## 2. Таблица PASS / FAIL / CANDIDATE

| № | Проверка эталона | Вердикт | Основание |
|---|---|---|---|
| 1 | Voice count / порядок (`voice` → реплика) | **PASS** | 474/474, последовательность говорящих идентична, `voice` непосредственно перед репликой |
| 2 | `[SPRITE]` → `show_sprites(...)` / `None` | **FAIL** | 655 событий JA → 398 вызовов; пропущены группы спрайтов в начале сцен 0013 и 0021 и в ветках `*param_*` (F1) |
| 3 | `[EVENT_CG]` → `fade_fx`/`dissolve_fx` с `type="cg"` | **PASS** | 6/6, имена и порядок дословно из JA, первый CG — покрывающий `fade_fx(..., type="cg")` |
| 4 | `[BG stage image=stage]` → `fade_fx("stage")` | **PASS** | 1 вызов на дублирующуюся пару строк J1599/J1601 |
| 5 | `[VIBRATE]` → `shake_fx` | **PASS** | 1/1, `ch2_3.rpy:377` |
| 6 | `[SE]` → `play sound` / `hit_fx` / `blow_fx` | **PASS** | 4/4 `play sound`; ударных/взрывных SE в JA нет, `hit_fx`/`blow_fx` не выдумывались |
| 7 | `[BGM]` → `new_music` / `stop music` | **CANDIDATE** | 26 событий → 12 `stop music`; `new_music`=0. Числового `K` в JA нет — невыдумывание `tN` допустимо (F4) |
| 8 | `[TITLE]` → `overlay_screen`, уникальный `K`, только титры | **PASS** | 10/10, все `overlay_screen("title", «название»)`, `K=13…22` уникальны |
| 9 | `【選択肢】` → `menu:` + результат; симпатия на ветке | **PASS** | 7 меню по 3 пункта; все 24 дельты и 14 `tndl` расположены в branch-лейблах, не на пунктах меню, и совпадают с `events_full` |
| 10 | `【好感度】` → `update_sympathy` | **PASS** | 24/24, значения и `char_key` сверены с `f.like_*` в `events_full` |
| 11 | `ツンデレパラメータ` → отдельная шкала `tndl` | **PASS** | 14/14, знаки и порядок совпадают с `events_full` (865…7397) |
| 12 | `【移動】` → `sprite_choice` с return-целями | **FAIL** | 4 варианта и 4 `return` есть, но 2-й пункт (`scene 19` → `ch2_3_s3`) не маршрутизируется (F2) |
| 13 | Концы частей → `jump ch2_<M+1>`; конец главы → `jump ch3` | **PASS** | `ch2_1:627`, `ch2_2:382`, `ch2_3:527`, `ch2_4:427`; targets существуют |
| 14 | Порядок fx → sprites → `voice` → реплика | **PASS** | во всех точках, где есть одновременно fx/спрайты/голос, порядок соблюдён; `SE` ставится на месте события источника |

**Итого: PASS 10, FAIL 2, CANDIDATE 2.**

## 3. Находки (DETECT → INVESTIGATE → COMPARE → CLASSIFY → DECIDE → DISPOSITION)

### F1. Пропущенные группы `[SPRITE]` в начале сцен и в ветках параметра — FAIL

- **DETECT**: JA `[SPRITE …]` = 655 строк; порт `show_sprites` = 398; сверка состояния спрайтов перед каждым из 474 голосов выявила расхождения.
- **INVESTIGATE/COMPARE**:
  - `SOURCE/.../chapters/…:396-397` — перед первыми двумя репликами сцены 0013 (`voice 18986`, `voice 14418`) JA ставит `シエスタ`+`サイト`; в `RENPY_GAME/game/chapters/2/script-ch2_1.rpy:313,315` (`voice "ch2_si_020"`, `voice "ch2.s_027"`) `show_sprites` отсутствует (предыдущая часть закончилась `show_sprites(None)` в строке 307).
  - `…chapters/…:1937` — перед `voice 14592` сцены 0021 JA ставит `サイト`; в `script-ch2_4.rpy:264` (`voice "ch2.s_201"`) спрайта нет (сброс в строке 426).
  - `…chapters/…:538-540` и `events_full:1700-1739` — ветки `*param_up/*param_none/*param_down` начинаются с `allchar hide` + `SET ルイズ/サイト`; в `script-ch2_1.rpy:441-461` ветки содержат только `update_sympathy`/`tndl`, а первая реплика `*param_end` (`script-ch2_1.rpy:463`) идёт до `show_sprites` в строке 464.
- **CLASSIFY**: `ERROR` (локальный пропуск визуального оператора при наличии события в JA; текста/голосов не потеряно).
- **DISPOSITION**: `???` — нужен либо домеченный `show_sprites` в трёх точках, либо явное решение, что(title-карточка/чёрная вставка) закрывает спрайты. В `etalon.md` заявлено 385 `show_sprites`, но пропуск не отмечен.

### F2. Маршрут `【移動】` второго пункта (`scene 19`) не доведён до целевого лейбла — FAIL

- **DETECT**: `SOURCE/.../chapters/…:745-748` даёт четыре перехода: `scene ?`, `scene 19`, `scene 20`, `scene 21`; `events_full:2510-2513` — `BK1B_M00…M03`.
- **INVESTIGATE/COMPARE**: в `script-ch2_1.rpy:616-625` есть `sprite_choice` с 4 целями, все 4 цели (`:629-659`) заканчиваются `return` и проставляют `sprite_choice_result` (конвенция `renpy.call` из `portrait_choices.rpy:203-222` соблюдена). После вызова обработаны только `map_02 → jump ch2_4` (`:622-623`) и `map_03 → jump ch2_4_s2` (`:624-625`). Для `map_01` (`scene 19`) ветки нет — управление падает в `jump ch2_2` (`:627`). При этом лейбл сцены 19 **`ch2_3_s3` существует** (`script-ch2_3.rpy:360`) и прямо объявлен в заголовке `script-ch2_3.rpy:4` как «moveItem destination BK1B_M01». Комментарий в `script-ch2_1.rpy:639-640` («реальные лейблы не доказаны») устарел и противоречит этому файлу.
- **CLASSIFY**: `ERROR` (дыра в маршруте при доказательном target; текст не теряется — линейный путь 2_2→2_3 всё равно проходит через сцену 19, но выбор ведёт не туда).
- **DISPOSITION**: `???` —要么 добавить `if sprite_choice_result == "ch2_1_map_01": jump ch2_3_s3`, либо явно зафиксировать решение human, почему выбор идёт через 2_2. `map_00` (`scene ?`) остаётся PROVISIONAL — это допустимо.

### F3. `[LAYER blackbase image=flblack]` 37 → 10 `fade_fx("flblack")` — CANDIDATE

- **DETECT**: JA: 12/14/7/4 = 37 событий; порт: 3/2/3/2 = 10 вызовов.
- **INVESTIGATE/COMPARE**: порт ставит `flblack` на стыке сцен/частей (`ch2_1:10,303,377`, `ch2_2:10,231`, `ch2_3:11,186,363`, `ch2_4:10,253`); остальные 27 событий — затухания внутри CG-серий и перед title-карточками (например J768, J790, J822, J861, J1053, J1221, J1404, J1557, J1918). В `etalon.md:11` это решение зафиксировано («на стыке сцен»), в `AGENTS.md §6` точечные параметры `[LAYER]` не копируются буквально; прямого доказательства, что каждый из 27 вызовов обязан существовать, нет. Несовершенство: часть стыков (J386, J1053, J1918) не получила ни fade, ни stop music.
- **CLASSIFY**: `CANDIDATE` / `WARNING`.
- **DISPOSITION**: `PRESERVED — FUNCTIONAL` (документированный выборочный переход) + открытый вопрос о полноте; без изменения файлов.

### F4. `[BGM]` 26 → 12 `stop music`, `new_music`=0 — CANDIDATE

- **DETECT**: в JA 26 событий `stop=` (13×`0`, 3×`500`, 10×`2000`) и 10 `play=<символ>`; в порту 12 `stop music` (6×`1.0`, 6×`2.0`) и ни одного `new_music`.
- **INVESTIGATE/COMPARE**: все `play=` в JA — символические id (`bgmb26`, `bgma12`, `bgma01`, `bgmb24`, `bgmb02`, `bgm07`, `bgm05`, `bgmb11`, `bgm04`) без числового `K`, поэтому `t{K-1}` вывести нельзя. Задание прямо допускает «отсутствие выдуманных tN»; `etalon.md:45` фиксирует PROVISIONAL. Часть `stop=2000` не отражена (например J737, J1220, J1556, J1917); часть `stop=0/500` заменена одним стопом на стыке.
- **CLASSIFY**: `CANDIDATE` / `WARNING`.
- **DISPOSITION**: `PRESERVED — PROVISIONAL` (числового `K` нет, `tN` не выдумывались), вопрос человеку — в `etalon.md:45` уже открыт.

### F5. Лишние спрайты в `ch2_2` на фоне CG — CANDIDATE (в счётcheck №2 не входит как отдельный FAIL)

- `script-ch2_2.rpy:14,21,24` показывают `サイト` до первого CG, хотя JA `…:763-806` перед `[EVENT_CG ev28b]` спрайтов не ставит (первый `[SPRITE サイト …]` — J768, внутри CG-серии). Первый `fade_fx("ev28b", type="cg")` (`:30`) покрывает спрайты, дальнейшего визуального конфликта нет.
- **CLASSIFY**: `WARNING`; **DISPOSITION**: `ACCEPTABLE ADAPTATION` (непрерывность персонажа), при желании — убрать первые два `show_sprites` до `:30`.

### Подтверждённые PASS-находки (без дефектов)

- CG-серия `ev28*` (`script-ch2_2.rpy:30,48,59,69,101,150`) дословно повторяет JA `J807,829,837,843,901,969`; первый CG — `fade_fx(..., type="cg")`, остальные — `dissolve_fx(..., type="cg")` (эталон `fx_effects.md:9,22-24`).
- `[VIBRATE]` → `ch2_3.rpy:377 shake_fx(strength=1)` рядом с `fade_fx("stage")` (`:376`) и `play sound seb02` (`:375`) — порядок `SE → fx → shake → sprites → voice` (`audio_and_doors.md:46-66`).
- Симпатия и тундэре: все 24 дельты и 14 значений `tndl(±80)` совпадают с `events_full` построчно и стоят **на ветках**, а не на пунктах меню (`menu_and_sympathy.md:33-36`, `sympathy_and_tundere.md:38-45`); ветка `tmp_bk1b_03` (`ch2_1.rpy:431-459`) повторяет `events_full:1699-1740` (`1→up, 2→none, 3→down, else→end`).
- `overlay_screen` 10 штук — только карточки `[TITLE]`, уникальные `K=13…22` (`overlay_screen.md:21-26`); нет антипаттерна «оверлей на каждый фон».
- `sprite_choice` (`:616`) и его 4 цели (`:629-659`) — `return` в конце каждой цели, как требует `sprite_choice.md:28`; переход после вызова реализован через флаг (`portrait_choices.rpy:203-222`) — допускается заданием.
- Цепочка `jump` и существующий лейбл `ch3` (`labels_and_jumps.md:37-45`).

## 4. Вопросы / OPEN

1. F2: нужен ли `jump ch2_3_s3` для 2-го пункта `【移動】` (`scene 19`), или выбор осознанно идёт через `ch2_2`? Лейбл-цель уже существует — комментарий в `ch2_1.rpy:639` устарел.
2. F1:ставить ли `show_sprites` в начале сцен 0013/0021 и в `*param_*`-ветках (3 группы минимум), либо считать title-карточку/чёрную вставку закрывающей спрайты.
3. F3/F4: стоит ли расширить число `fade_fx("flblack")` и `stop music` до полного числа событий JA (37 / 26) — при отсутствии доказательства видимости каждого перехода это остаётся решением человека.
4. SE `seb37/seb05/seb02/seb36`: алиасы в `definitions.rpy` не добавлялись (запрет S2) — PROVISIONAL, уже отмечено в `etalon.md:46`.

**Итог независимой проверки (первый проход, до исправлений S7):** структура, голоса, меню, симпатия, тундэре, CG, SE, VIBRATE, титры и цепочка переходов соответствуют эталону; **10 PASS / 2 FAIL / 2 CANDIDATE**. Два FAIL — локальные (пропуск групп спрайтов и незавершённый маршрут `scene 19`), без потери текста или голосов. Правок в скрипты и `tl/` не вносил — только отчёт.

---

## 5. RECHECK после исправлений S7 (2026-11-29, тот же аудитор S2)

Перечитаны актуальные `script-ch2_1.rpy` (671 строка) и `script-ch2_4.rpy` (429 строк),
`script-ch2_3.rpy` (529 строк, не менялся), `WORKFLOW/reports/ch2/etalon_fix.md`, тот же
JA-источник и `events_full`. Повторено:
- сверка голосов (счётчик + последовательность говорящих + `voice` непосредственно перед репликой);
- сверка состояния спрайтов перед каждым голосом (JA `[SPRITE]` → port `show_sprites`);
- проверка маршрута `map_01 → ch2_3_s3` и целевого лейбла;
- подсчёт `show_sprites`/`None`, `tndl`, `update_sympathy`, `stop music`, `*_fx`.

### 5.1. F1 — FAIL закрыт, DISPOSITION `FIXED`

- `script-ch2_1.rpy:313-314`: перед голосами 18986 / 14418 (`voice "ch2_si_020"`, `voice "ch2_s_027"`)
  добавлен `$ show_sprites(("シエスタ 平常 水着 ポーズＢ", "サイト 水着 ポーズＢ 悲しみ"))`
  по JA `chapters:396-397`. Ранее эти две реплики шли «голыми» после `show_sprites(None)`.
- `script-ch2_4.rpy:263-265`: перед `voice "ch2.s_201"` (голос 14592) добавлен
  `$ show_sprites("サイト 平常 水着 ポーズＢ")` по JA `chapters:1937-1939`.
- `script-ch2_1.rpy:443-470`: в `*param_up` / `*param_none` / `*param_down` добавлены пары
  `$ show_sprites(None)` + `$ show_sprites(...)` с наборами JA `chapters:528-540` /
  `events_full:1705-1740`; дублирующая строка в начале `*param_end` удалена, поэтому наборы
  веток больше не затираются. Порядок `allchar hide → sprites → LIKE → ツンデレ → param_end` совпадает с JA.
- Повторная сверка: **sprite-set mismatches before voice: 0 / 0 / 0 / 0** по всем четырём частям
  (было 2 / 0 / 0 / 1). `show_sprites` в главе: 398 → **405** (`None`: 13 → 16), как заявлено S7.
- CLASSIFICATION исходного сигнала: `ERROR`; DISPOSITION после RECHECK: **`FIXED`**.

### 5.2. F2 — FAIL закрыт, DISPOSITION `FIXED`

- `script-ch2_1.rpy:632-633`: сразу после `$ sprite_choice([...])` добавлена ветка
  `if sprite_choice_result == "ch2_1_map_01": jump ch2_3_s3`, созданная в целевом лейбле
  `ch2_1_map_01` (`:650-655`: `$ sprite_choice_result = "ch2_1_map_01"`, `show_sprites(None)`, `return`).
- `ch2_3_s3` существует (`script-ch2_3.rpy:360`), начинается со своей title-карточки и `fade_fx("flblack")`
  (`:362-363`), то есть корректно принимает вход после `_choice_cut_to_black()` из `sprite_choice`.
- Ветки `map_02 → ch2_4` и `map_03 → ch2_4_s2` сохранились; `map_00` остаётся PROVISIONAL
  (`scene ?`), что допустимо. Все 4 target-лейбла по-прежнему заканчиваются `return`.
- CLASSIFICATION исходного сигнала: `ERROR`; DISPOSITION после RECHECK: **`FIXED`**.

### 5.3. Контрольные числа после правок

| Проверка | Было | Стало | Вердикт RECHECK |
|---|---:|---:|---|
| `voice "…"` по частям | 137/100/135/102 | 137/100/135/102 = **474** | **PASS** |
| последовательность говорящих | совпадала | совпадает во всех 4 частях; 0 `voice` не перед репликой | **PASS** |
| sprite-set перед голосом (JA↔port) | 2/0/0/1 расхождения | **0/0/0/0** | **PASS** |
| `$ show_sprites` / `None` | 398 / 13 | 405 / 16 | **PASS** (F1) |
| маршрут `【移動】` `scene 19` | отсутствовал | `map_01 → ch2_3_s3`, цели с `return` | **PASS** (F2) |
| `update_sympathy` / `tndl` | 24 / 14 | 24 / 14 (строки S7 не трогал) | **PASS** |
| `*_fx`, `play sound`, `overlay_screen` | 12 fx / 4 sound / 10 overlay | без изменений | **PASS** |
| синтаксис Ren'Py (`check_renpy_syntax.md`, 22:50) | OK | `OK — проблем не найдено` | **PASS** |

Оставшиеся расхождения симуляции спрайтов (32 в `ch2_2`, 2 в `ch2_3` в точках J810…J860/J1411-J1412)
— это **лишние** спрайты на фоне CG/чёрной вставки уже задокументированного класса F5
(`ACCEPTABLE ADAPTATION`), а не пропуски; в обновлённом отчёте F5 остаётся CANDIDATE и в FAIL не входит.

### 5.4. Итог RECHECK

**12 PASS / 0 FAIL / 2 CANDIDATE** (F1 и F2 перешли из FAIL в PASS; F3 и F4 остаются
CANDIDATE по прежним причинам — выборочные `flblack`/`stop music` без числового `K` в JA).
Закрытие обоих FAIL **подтверждаю**. Скрипты, `tl/` и доска задач этим аудитором не изменялись.
