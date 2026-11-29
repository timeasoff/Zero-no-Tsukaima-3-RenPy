# Глава 4 — НЕЗАВИСИМАЯ проверка соответствия порта эталону `renpy-examples`

Дата: 2026-11-29. Подзадача S4 / T20261129-222944-425e.
Режим: только чтение + отчёт. Скрипты, `tl/*`, справочники, доска задач и git — не трогались.
Временные скрипты сверки — только в `.tmp/S4_verify.py`, `.tmp/S4_align.py`,
`.tmp/S4_order.py`, `.tmp/S4_sprite_content.py` (не коммитятся).

## 1. Что прочитано полностью

- `.agents/skills/renpy-examples/SKILL.md`;
- все 9 `references/*.md` (`fx_effects`, `audio_and_doors`, `overlay_screen`,
  `sprites_and_voice`, `menu_and_sympathy`, `sympathy_and_tundere`,
  `labels_and_jumps`, `sprite_choice`, `portrait_choice`);
- все 12 `full_port/ZnT1/script-ch*.rpy` (`ch0`, `ch1_1`…`ch1_10`) + оба README;
- `WORKFLOW/reports/PORT_ETALON_RETROFIT.md`, `WORKFLOW/reports/ch4/etalon.md`;
- объект: `RENPY_GAME/game/chapters/4/script-ch4_{1,2,3,4}.rpy` (530/425/760/663 строки);
- JA: `SOURCE/decoded_resourses/text/chapters/chapter_04_scenes0034-0045.txt` (2052 строки);
- `events_full` той же главы (6811 строк; проверены `like_*`, `ツンデレパラメータ`,
  `moveadd`, `seladd/select`, `goto(*sel_join)`), `voice_id_map.csv` (472 записи `ch4*`).

Границы: 4_1 = 1–608, 4_2 = 609–1010, 4_3 = 1011–1608, 4_4 = 1609–2052.

## 2. Контрольные числа

| Параметр | JA | Порт | Итог |
|---|---:|---:|---|
| `[voice N]` всего | 472 | 472 | совпадение |
| голоса по частям | 134 / 101 / 130 / 107 | 134 / 101 / 130 / 107 | совпадение |
| последовательность id голосов | — | — | **точное совпадение** (сверка по `voice_id_map.csv`, 472/472) |
| `[SPRITE …]` / `show_sprites(...)` | 615 | 613 | −2 (см. F3 и побочную находку о дубле) |
| hide (`[SPRITE … hide]` + `allchar hide`) / `show_sprites(None)` | 130 | 130 | совпадение |
| спрайты с явным `ポーズＡ/Ｂ` → ожидаемый токен | — | 0 расхождений | совпадение |
| `[BG stage image]` / `fade_fx("stage")` | 12 | 12 | совпадение |
| `[EVENT_CG event image]` / `type="cg"` | 3 | 3 (1 fade + 2 dissolve) | совпадение |
| `[LAYER … image=ev32/ev32a]` / fx | 2 | 0 | расхождение (F4) |
| `[VIBRATE vibrate(N)]` / `shake_fx` | 6 | 5 | −1 (F1) |
| `[SE se play]` / звуковые операторы | 18 | 12 `play sound` + 5 `hit_fx` + 1 `blow_fx` (+1 лишний `blow_fx` — следствие F1) | совпадение |
| `[BGM bgm play]` / `new_music` | 14 | 14 | совпадение |
| `[BGM bgm stop]` / `stop music` | 28 | 26 | −2 (F5) |
| `[TITLE]` / `overlay_screen` | 12 | 12, `K=35…46` | совпадение, K уникальны |
| `【選択肢】` (групп по 3) / `menu:` | 7 | 7 | совпадение |
| `【好感度】` без tundere / `update_sympathy` | 21 | 21 | совпадение, все дельты по `events_full` |
| `ツンデレパラメータ` / `tndl` | 14 | 14 | совпадение, все знаки по `events_full` |
| `【移動】` / `sprite_choice` | 4 | 4 цели + флаг | совпадение |
| переходы между частями | 3 + конец | `ch4_1→ch4_2→ch4_3→ch4_4→ch5` | совпадение |

Порядок `fx → sprites → voice → реплика`: проверен сканером по всем 472 голосам —
**0 нарушений** (ни одного `*_fx`/`show_sprites` между `voice "..."` и репликой).

## 3. Таблица PASS / FAIL / CANDIDATE

| № | Проверка | Статус |
|---|---|---|
| 1 | `[voice N]`: счётчик, порядок, id по манифесту | PASS |
| 2 | `voice` перед репликой; порядок `fx→sprites→voice→реплика` | PASS |
| 3 | `[SPRITE]` → `show_sprites(...)` / `None` | CANDIDATE |
| 4 | `[BG stage]`, `[EVENT_CG image]` → `fade_fx`/`dissolve_fx`, `type="cg"` | PASS |
| 5 | `[LAYER blackbase/whitebase]` → `fade_fx`/`flash_fx` | PASS |
| 6 | `[LAYER lay01/02 image=ev32/ev32a]` → fx | CANDIDATE |
| 7 | `[VIBRATE vibrate(N)]` → `shake_fx(strength=N)` | **FAIL** |
| 8 | `[SE se play]` → `play sound` / `hit_fx` / `blow_fx` | PASS |
| 9 | `[BGM bgm play]` → `new_music`; нет выдуманных `tN` | PASS |
| 10 | `[BGM bgm stop]` → `stop music fadeout` | CANDIDATE |
| 11 | `[TITLE]` → `overlay_screen`, уникальный `K` | PASS |
| 12 | `【選択肢】` → `menu:` + результат | PASS (счётчик) |
| 13 | `【選択肢】` → исключительность результата на стыке частей | **FAIL** |
| 14 | `【好感度】` → `update_sympathy` (значения по `events_full`) | PASS |
| 15 | `ツンデレパラメータ` → `tndl` (знаки по `events_full`) | PASS |
| 16 | `【移動】` → `sprite_choice`, `return`-цели, флаг, без дублирования сцен | PASS |
| 17 | концы частей → `jump ch4_<M+1>`, конец → `jump ch5` | PASS |
| 18 | PROVISIONAL из JA; незарегистрированные сущности перечислены в `etalon.md` | PASS |

**ИТОГО: PASS = 13, FAIL = 2, CANDIDATE = 3** (всего 18 строк).

## 4. Находки (DETECT → INVESTIGATE → COMPARE → CLASSIFY → DECIDE → RECHECK → RECORD)

### F1. FAIL — пропущен `shake_fx` для `[VIBRATE vibrate(3)]` (JA 1592)

- **DETECT**: JA: `vibrate` ×6 (627/876/1338/1372/1412/1592); `shake_fx` ×5.
- **INVESTIGATE**: JA 1588–1593 — `EVENT_CG BGA30C`, `SE seb17`, `BG stage`,
  `VIBRATE vibrate(3)`, `BG stage`. Порт `ch4_3:717–721`: `fade_fx("flblack")`,
  `dissolve_fx("BGA30C", type="cg")`, `blow_fx()`, `fade_fx("stage")`,
  **второй `blow_fx()`**, `fade_fx("stage")`.
- **COMPARE**: правило `PORT_ETALON_RETROFIT.md` п.2 и `fx_effects.md`: `[VIBRATE]` →
  `shake_fx(strength=N)`; `blow_fx` — это `[SE]`-удар, а не тряска. В остальных 5
  случаях порт сделал `hit_fx() … fade_fx("stage") … shake_fx … fade_fx("stage")` корректно.
- **CLASSIFY**: ERROR.
- **DECIDE**: `???` — правка требуется владельцу части (данная подзадача — только чтение).
  Ожидаемая правка: заменить второй `$ blow_fx()` (ch4_3:720) на
  `$ shake_fx(strength=3)`, сохранив первый `blow_fx()` для `seb17`.
- **RECHECK**: после правки должно быть 6 `shake_fx` и 18 звуковых операторов (12+5+1).
- **RECORD**: `etalon.md` §2 сообщает «5 shake», то есть расхождение зафиксировано в
  отчёте как факт, но не как дефект; здесь классифицировано как FAIL.

### F2a. FAIL — выбор «a» в `ch4_1` получает ветку «c» в `ch4_2`

- **DETECT**: `ch4_1:483` `if choice_result == "a"` → `ch4_1:526 jump ch4_2`
  с всё ещё равным `"a"`; в `ch4_2:16` стоит `if choice_result == "b":` / `ch4_2:52 else:`.
- **INVESTIGATE**: JA 570–572 (`【選択肢】` ×3) → `*sel1_1` (JA 574–607, голоса
  14933…14939), `*sel1_2` (JA 610–640), `*sel1_3` (JA 643–663). Первая ветка
  обработана в `ch4_1`, две другие — в `ch4_2`.
- **COMPARE**: `menu_and_sympathy.md`: ветки должны быть взаимоисключающими;
  `else` в `ch4_2` означает «не b», то есть и «a», и «c».
- **CLASSIFY**: ERROR.
- **DECIDE**: `???` — нужен гейт в `ch4_2` (например, `if choice_result == "a": pass`
  перед `if choice_result == "b":`, либо явный `elif choice_result == "c":` вместо `else`).
- **RECHECK**: при выборе «a» должны играть только голоса 14933…14939 + общая часть JA 670+;
  реплики 14940…14945 не должны повторяться.
- **RECORD**: см. таблицу, строка 13.

### F2b. FAIL — выбор «a»/«b» в `ch4_2` также получает ветку «c» в `ch4_3`

- **DETECT**: `ch4_2:398 if choice_result == "a"` / `ch4_2:408 elif choice_result == "b"`;
  после них `ch4_2:425 jump ch4_3` — без проверки. `ch4_3:11–54` начинается с
  `*sel1_3` (голоса 14980, 7088, 14981, 7089, 14982) и безусловно проигрывается.
- **INVESTIGATE**: `events_full:3250–3400`: `*sel1_1` (голоса 14976/7086/14977) →
  `goto(*sel_join)`; `*sel1_2` (14978/7087/14979) → `goto(*sel_join)`; `*sel1_3`
  (14980/7088/14981/7089/14982) переходит в `*sel_join` (7090/14983/7091/14984)
  естественным порядком. `choice_result` после меню `ch4_2:390` не сбрасывается.
- **COMPARE**: эталон требует результата выбора; здесь результат «a»/«b» не изолирует
  третью ветку — игрок видит противоречащие реплики «出来るわけないだろ» после
  «どうにかするしかないか»/«道具があるのか？».
- **CLASSIFY**: ERROR.
- **DECIDE**: `???` — обернуть `ch4_3:16–54` в `if choice_result == "c":` (или
  добавить `jump ch4_3_join` в ветки a/b `ch4_2`).
- **RECHECK**: при «a»/`«b»` голоса 14980/7088/14981/7089/14982 не должны играть;
  при «c» — должны, затем общая часть.
- **RECORD**: см. таблицу, строка 13. Важно: счётчик голосов и порядок id при этом
  остаются «зелёными» — дефект выявляется только проверкой веток.

### F3. CANDIDATE — пропущено выражение спрайта в JA 606

- **DETECT**: выравнивание по 472 голосам: сегмент перед голосом JA 610 содержит
  два `[SPRITE サイト …]` (606 `疑念`, 609 `照れ`), но порт содержит один
  `$ show_sprites("s 1 shy")` (`ch4_2:19`).
- **INVESTIGATE**: JA 601–607: `サイト …怒り` → `voice 14939`; `エレオノール …平常`
  → `voice 3431`; `[SPRITE サイト …疑念]` (606) → только мысль без голоса (607).
  Порт `ch4_1:518/521` ставит `("e 2","s 1 angry")` дважды, затем сразу уходит в
  `ch4_2`, где `s 1 shy`.
- **COMPARE**: etalon `sprites_and_voice.md`: смена выражения должна быть показана;
  но у пропущенного состояния нет своей реплики, визуальный эффект минимален.
- **CLASSIFY**: WARNING (не ERROR — диалог и голоса не потеряны).
- **DECIDE**: `???` — по усмотрению владельца: добавить
  `$ show_sprites(("e 2", "s 1 worried"))` перед `th` JA 607 или оставить как есть.
- **RECHECK**: при добавлении счётчик `show_sprites` станет 614 (остаётся 1 дубль — см. побочные находки).
- **RECORD**: строка 3 таблицы.

### F4. CANDIDATE — слои `ev32` / `ev32a` не порождают fx

- **DETECT**: JA 527–528 `[LAYER lay01 image=ev32]`, `[LAYER lay02 image=ev32a]`;
  в `ch4_1` нет ни `fade_fx("ev32")`, ни `flash_fx("ev32a", …)`.
- **INVESTIGATE**: `etalon.md` §4 перечисляет `ev32`, `ev32a` как PROVISIONAL,
  но в §2/таблице по операторам их нет (3 `type="cg"` — это `ev31`, `ev31b`, `BGA30C`).
  JA 542–543 скрывает оба слоя вместе с белой вспышкой; `flwhite` → `flash_fx` в
  `ch4_1:446` портирован.
- **COMPARE**: `AGENTS.md` §6 / `fx_effects.md`: `[LAYER … image=…]` → `flash_fx`/
  переход по образцу эталона; имя из JA, PROVISIONAL допустим.
- **CLASSIFY**: CANDIDATE (нет доказательства, что слой даёт видимый кадр; нет и
  оператора, который это опроверг бы).
- **DECIDE**: `???` — решение владельца: либо добавить fx с PROVISIONAL-именами,
  либо явно зафиксировать «слой-маска белой вспышки, не портируется» в `etalon.md`.
- **RECHECK**: после решения убрать расхождение между §2 и §4 `etalon.md`.
- **RECORD**: строка 6 таблицы.

### F5. CANDIDATE — два `stop music` в конце сцен 41 и 45

- **DETECT**: JA 1601 (`stop=2000`) и JA 2045 (`stop=2000`) не имеют аналога в порту
  (26 `stop music` против 28 `BGM stop`).
- **INVESTIGATE**: `ch4_3` заканчивается `jump ch4_4` (line 729) без fade/stop;
  `ch4_4:663` — `return` из сцены 45, затем главная линия `ch4_4:22 jump ch5`.
  Каждая сцена 42–45 начинается с `stop music fadeout …` + `fade_fx("flblack")`,
  то есть затемнение всё равно происходит.
- **COMPARE**: `audio_and_doors.md` / `portrait_choice.md`: перед переходом ожидается
  `stop music fadeout` + `fade_fx("black")`; здесь переход прикрыт началом следующей сцены.
- **CLASSIFY**: WARNING.
- **DECIDE**: `PRESERVED — FUNCTIONAL` — музыку и картинку меняет старт следующей сцены;
  оставить, если GUI-прогон не покажет «висячую» музыку на стыке.
- **RECHECK**: визуальный/GUI-прогон стыка `ch4_3→ch4_4` и `ch4_4→ch5`.
- **RECORD**: строка 10 таблицы.

### Побочные находки (PASS, без правки)

- Дубль `[SPRITE ルイズ …]` в JA 668 и JA 670 (один и тот же `l 2`) свёрнут в один
  `$ show_sprites("l 2")` (`ch4_2:91`): CLASSIFY PASS, DISPOSITION
  `ACCEPTABLE ADAPTATION` — визуально идентично, учтено в строке 3.
- PROVISIONAL-имена (`flblack`, `stage`, `ev31`, `bgmaNN`, `sebNN`, теги `s/l/e/c/g/t`)
  взяты из JA, `tN` не выдуманы, `jump project_entry` убран: CLASSIFY PASS,
  DISPOSITION `PRESERVED — JA`.
- `ch4_move_chosen` выставляется в каждом из четырёх target-лейблов и проверяется в
  `ch4_4:14–21`, так что выбранная сцена не проигрывается второй раз; все target-лейблы
  и сцены заканчиваются `return`. CLASSIFY PASS, DISPOSITION `PRESERVED — FUNCTIONAL`.
  Оговорка: глобального `default ch4_move_chosen` нет — при 직접ном входе в `ch4_4` минуя
  `ch4_3` переменная будет не определена; при штатном прохождении это невозможно.

## 5. Итог

Порт главы 4 **в основном соответствует** эталону: голоса, FX/CG, музыка, звуки,
титры, симпатия, тундэре, `sprite_choice` и цепочка переходов перенесены по конвенции;
замены `tN` и правки JA нет.

Два дефекта требуют внимания владельца части:
1. пропущенный `shake_fx(strength=3)` для JA 1592 (вместо него второй `blow_fx`);
2. отсутствие гейтов результата выбора на стыках `ch4_1→ch4_2` и `ch4_2→ch4_3`
   (ветка «a» и «a»/«b» соответственно проигрывают чужую ветку «c»).

Три кандидата (`ev32/ev32a`, выражение JA 606, два `stop music`) требуют решения,
но не блокируют продолжение работы.

Итоговые числа (первый проход): **PASS 13 / FAIL 2 / CANDIDATE 3**.

## 6. RECHECK после исправлений S8

Повторно прочитаны актуальные `script-ch4_2.rpy` / `script-ch4_3.rpy`, находки F1/F2a/F2b
этого отчёта, JA 570–572, 989–1010, 1011–1049 и `events_full` 3250–3460
(`goto(*sel_join)` 3285/3325, `DECL label(*sel_join)` 3389), а также все 472 пары
`[voice N]` ↔ `voice "…"` по `voice_id_map.csv`. Скрипты повторно не правились.

| Находка | Статус RECHECK | Доказательство |
|---|---|---|
| F1 — `vibrate(3)` JA 1592 | **CLOSED** | `ch4_3:723 $ shake_fx(strength=3)`; `shake_fx` 6/6 (627/876/1338/1372/1412/1592), `blow_fx` 1 (только JA 1590 `seb17`); звуковых операторов 18 = JA 18. |
| F2a — выбор «a» в `ch4_1` → ветка «c» в `ch4_2` | **CLOSED** | `ch4_2:18 if choice_result=="a": pass` → `elif "b"` → `else "c"`; общая часть JA 670+ (`ch4_2:94` и далее) вне ветвления, поэтому «a» переходит сразу к ней. |
| F2b — выбор «a»/«b» в `ch4_2` → ветка «c» в `ch4_3` | **CLOSED** | `ch4_3:17 if choice_result=="c":` оборачивает **только** JA 1011–1027 (голоса 14980/7088/14981/7089/14982, строки 20/28/32/36/40). Общие голоса `*sel_join` — 7090/14983/7091/14984 (`ch4_3:44/48/50/56`, JA 1029/1032/1034/1040) — находятся **вне** гейта и доступны и для «a», и для «b». Уточнённый S8 диапазон корректен: первоначально предложенный мною охват `ch4_3:16–54` был бы шире и проглотил бы общие голоса. |

Дополнительные проверки RECHECK:

- **472/472 голоса сохранены**: повторный прогон сверки — `JA voices: 472 port voices: 472`,
  `exact id sequence match: True`, ни одного голоса без пары в манифесте;
  распределение по частям 134/101/130/107. Гейты веток — исполняемые условия,
  а не удаление строк: все 472 строки `voice "…"` остались в файлах.
- Порядок `fx→sprites→voice→реплика`: 0 нарушений (сравнимо с первым проходом).
- Счётчики не изменились: `show_sprites` 613, `type="cg"` 3, `new_music` 14,
  `overlay_screen` 12 (`K=35…46`), `menu:` 7, `update_sympathy` 21, `tndl` 14,
  `sprite_choice` 4 цели, переходы `ch4_2→ch4_3→ch4_4→ch5`.
- `python TOOLS/check_renpy_syntax.py --chapter 4 --no-report` → `OK — проблем не найдено`.

**Общие голоса `*sel_join` для «a»/«b» не потеряны** — подтверждено по `events_full:3389`
(метка `*sel_join` стоит сразу после 14982) и по расположению операторов в `ch4_3`
(строки 43–57 вне `if choice_result=="c"`).

**Обновлённые итоги после RECHECK: PASS = 15 / FAIL = 0 / CANDIDATE = 3.**
Остаются открытыми три кандидата F3 (JA 606), F4 (`ev32/ev32a`), F5 (два `stop music`) —
они требуют решения владельца, но не являются FAIL и не блокируют продолжение работы.
