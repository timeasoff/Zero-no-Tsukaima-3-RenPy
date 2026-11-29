# Независимый аудит S4: глава 4 на соответствие `renpy-examples`

- Задача: `T20261129-230139-69d7`, аудитор S4 (свежий, изолированный)
- Дата: 2026-11-29
- Режим: только чтение; скрипты/tl не изменялись, коммитов нет, сети нет
- Источник эталона: `.agents/skills/renpy-examples/SKILL.md`, все `references/*.md`,
  все `full_port/ZnT1/script-ch*.rpy` (ch0, ch1_1 … ch1_10)
- Объект: `RENPY_GAME/game/chapters/4/script-ch4_{1,2,3,4}.rpy`
- Канон: `SOURCE/decoded_resourses/text/chapters/chapter_04_scenes0034-0045.txt` (2052 стр.),
  `SOURCE/decoded_resourses/text/events_full/chapter_04_scenes0034-0045.txt` (6811 стр.)
- Границы: 4_1=1–608, 4_2=609–1010, 4_3=1011–1608, 4_4=1609–2052
- Профиль: `WORKFLOW/reports/project_profile.md` (`<PROJECT>`, глава 4 ↔ chapter_04, 472 голоса)

## Итог

**FAIL** — одно подтверждённое расхождение с каноном по ветке (`tndl` не на той ветке),
три кандидата некритического уровня. Всё остальное соответствует конвенции `renpy-examples`.

---

## 1. Голоса (voice count / order)

| Проверка | Результат |
|---|---|
| `[voice N]` в JA | 472 |
| `voice "ch4…"` в 4 `.rpy` | 472 |
| По частям JA | 134 / 101 / 130 / 107 |
| По частям RPY | 134 / 101 / 130 / 107 |
| Пар `voice_name ↔ voice_id` (`WORKFLOW/references/voice_id_map.csv`) | 472/472, неразмеченных 0 |
| Порядок id JA ↔ RPY | 0 расхождений |
| Дубли имени голоса | 0 |
| `voice` → следующая непустая строка = реплика | 472/472, нарушений 0 |

**PASS.**

## 2. `[SPRITE]` → `show_sprites`

- JA: 540 событий `[SPRITE … image=…]` + 75 `[SPRITE … hide]`.
- RPY: 613 вызовов `show_sprites(...)` (разбиение некоторых JA-событий на `None` + показ
  даёт больше вызовов, чем событий — допустимо по `references/sprites_and_voice.md`).
- Автосверка «есть ли `show_sprites` между предыдущим и текущим голосом» для всех
  472 голосов: **0 расхождений presence** (ни одного пропущенного/лишнего спрайтового
  блока перед репликой).

**PASS.**

## 3. `[BG]` / `[EVENT_CG]` / `[LAYER image]` → `*_fx`

| JA | RPY | Статус |
|---|---|---|
| 12× `[BG stage image=stage]` (пары вокруг vibration) | 12× `$ fade_fx("stage")` (без `type="cg"` — правильно: фон, не CG) | PASS |
| 12× `[BG stage hide]` | те же переходы | PASS |
| `[EVENT_CG event image=ev31]` (JA 1147) | `$ fade_fx("ev31", type="cg")` (ch4_3:184) — первый CG → fade | PASS |
| `[EVENT_CG event image=ev31b]` (JA 1542) | `$ dissolve_fx("ev31b", type="cg")` (ch4_3:673) | PASS |
| `[EVENT_CG event image=BGA30C]` (JA 1588) | `$ dissolve_fx("BGA30C", type="cg")` (ch4_3:720) | PASS |
| 34× `[LAYER … image=flblack]` | `$ fade_fx("flblack")` / `$ fade_fx("flblack", new_music=…)` | PASS |
| `[LAYER whitebase image=flwhite]` (JA 530) | `$ flash_fx("flwhite", duration=1)` (ch4_1:446) | PASS |
| `[LAYER lay01 image=ev32]`, `[LAYER lay02 image=ev32a]` (JA 527–528) | нет отдельного вызова | CANDIDATE C2 |

Имена — PROVISIONAL из JA, `tN` не выдуманы. `type="cg"` применён только к CG,
не к фонам — в точности как `references/fx_effects.md`.

## 4. `[VIBRATE]` → `shake_fx(strength=N)`

JA: `vibrate(1)` 627, `vibrate(2)` 876, `vibrate(1)` 1338, 1372, 1412, `vibrate(3)` 1592.
RPY: `shake_fx(strength=1)` ch4_2:40; `strength=2` ch4_2:280;
`strength=1` ch4_3:427, 470, 517; `strength=3` ch4_3:723.
Каждый `shake_fx` окружён `$ fade_fx("stage")` и предваряется `$ hit_fx()` / `$ blow_fx()` —
по образцу `fx_effects.md`. **PASS.**

## 5. `[SE]` → `play sound` / `hit_fx` / `blow_fx`

18 событий `[SE se play=…]`:

- `play sound`: seb12×2, seb13, seb36×3, seb18×2, seb14, seb27, seb28, seb37 — 12;
- `hit_fx()`: seb16, seb26, seb21×3 — 5;
- `blow_fx()`: seb17 — 1.

Итого 18/18, алиасы взяты из JA, звук стоит в точке события. **PASS.**

## 6. `[BGM]` → `new_music` / `stop music`

- 14× `[BGM bgm play=…]` → 14× `new_music="…"` в том же порядке:
  bgma19, bgma12, bgma19, bgma13, bgmb05, bgma17, bgmb08, bgma17, bgma14,
  bgmb05, bgm04, bgmb10, bgmb11, bgm07.
- 28× `[BGM bgm stop=…]` → 26× `stop music fadeout …`. Два не покрыты:
  JA 1601 (`stop=2000`, конец сцены 0041) и JA 2045 (`stop=2000`, конец главы) → CANDIDATE C1.

**PASS по play; CANDIDATE по stop.**

## 7. `[TITLE]` → `overlay_screen` (уникальность K)

12 `[TITLE title(...)]` → 12 `call overlay_screen("title", "Tale of the Three Sisters…")
from _call_overlay_screen_K`, K = 35…46. Все K уникальны во всём проекте
(проверены все `.rpy` в `RENPY_GAME/game`; duplicates = 0). `overlay_screen` не вызывается
«на каждый фон» — только на титры. **PASS.**

## 8. `【選択肢】` → `menu:` + результат; взаимноисключаемость на стыках

7 меню × 3 пункта = 21 строка `【選択肢】`:

| Меню | Место | Ветки |
|---|---|---|
| 1 | ch4_1:476–482 | a — в 4_1, b/c — в 4_2 |
| 2 | ch4_2:395–401 | a/b — в 4_2, c — в 4_3 |
| 3 | ch4_3:352–358 | a/b/c — в 4_3 |
| 4–7 | ch4_4:98, 252, 422, 559 | a/b/c — в 4_4 |

Стык 4_1 → 4_2: в 4_1 ветка `a` самодостаточна и `jump ch4_2`; `else` (b/c) тоже
`jump ch4_2`. В 4_2 `if choice_result == "a": pass / elif … == "b": … / else: …` —
ветка `a` не повторяется, b и c не пересекаются. Проверено по голосам: a=12, b=8, c=6
голосов — ровно как JA 574–607 / 609–613 / 615–663.

Стык 4_2 → 4_3: в 4_2 a/b отработаны, c — пустой проход; в 4_3
`if choice_result == "c": …` показывает ветку c (JA 1011–1027), общий текст с JA 1028
идёт вне условия. a/b не видят c и наоборот.

**PASS.** (Блок ch4_2:83–91 — no-op диспетчеризация `f.tmp_bk2a_03`; по events 2161–2169
ветви меняют только спрайты и визуально сходятся через `show_sprites(None)` + `"l 2"`.
Диалог не теряется — ACCEPTABLE ADAPTATION, C3.)

## 9. `【好感度】` → `update_sympathy`, ツンデレパラメータ → `tndl`

- 21 событие `f.like_*` в events_full (70, 86, 1106, 1829, 1968, 3297, 3341, 4318, 4364,
  5363, 5459, 5536, 5787, 5858, 5887, 6084, 6239, 6280, 6491, 6631, 6691) →
  21 `update_sympathy(N, char_key=…)`: значение, ключ и порядок совпадают полностью.
- 14 событий `LIKE ツンデレパラメータ` (1833, 1972, 3301, 3345, 4322, 4368, 5463, 5540,
  5862, 5891, 6243, 6284, 6635, 6695) → 14 `tndl(...)`; последовательность значений
  (-80,+80,+80,-80,-80,+80,+80,-80,-80,+80,-80,+80,+80,-80) совпадает с JA.

**Однако один вызов стоит не на той ветке — ERROR E1 (см. раздел 12).**

## 10. `【移動】` (сцены 42–45) → `sprite_choice` с `return`

- JA 1050–1053 / events 3458–3462: BK2A_M00→42, M01→43, M02→44, M03→45.
- RPY ch4_3:68–74: `$ ch4_move_chosen = None` + `$ sprite_choice([...])` с
  `target` = `ch4_3_map_00..03`; сразу после — `jump ch4_3_s40`.
- `ch4_3_map_00..03` (ch4_3:735–762): ставят флаг 0..3, `call ch4_4_map_0N`, `return`.
- `ch4_4_map_00..03` (ch4_4:25–43): `call ch4_4_s4N`, `return`.
- Все четыре целевых лейбла scen (`ch4_4_s42..s45`) заканчиваются `return`.
- `sprite_choice` делает `renpy.call(target)` (`portrait_choices.rpy:222`) — `return`
  обязателен и присутствует.
- Дубля сцен нет: в главной линии ch4_4:14–21 каждый вызов обёрнут в
  `if ch4_move_chosen != N`, выбранная сцена пропускается.

**PASS.** Флагная диспетчеризация — допустима по условию задачи.

## 11. Границы и порядок операторов

- `jump ch4_2` (4_1:526, 530), `jump ch4_3` (4_2:429), `jump ch4_4` (4_3:732),
  `jump ch5` (4_4:22) — все цели существуют (`label ch4_2…`, `label ch5` в ch5_1:12).
- Все 23 лейбла главы 4 уникальны; все `jump`/`call` внутри главы имеют цели.
- Проверка «fx → sprites → voice → реплика»: 0 нарушений по всем 472 голосам
  (между `voice` и репликой нет ни одного оператора).
- `from _call_overlay_screen_K` уникальны; `from _call_ch4_4_*` уникальны.
- Компиляция: `WORKFLOW/reports/check_renpy_syntax.md` → OK (22:50); `.rpyc` присутствуют.

**PASS.**

---

## 12. Находки с жизненным циклом сигнала

### E1 — `tndl(-80)` стоит в ветке `c` вместо ветки `b` (ERROR)

- **DETECT**: `script-ch4_3.rpy:378–392`.
- **INVESTIGATE**: в `elif choice_result == "b":` (JA 1306–1309 / events 4306–4325)
  после `$ update_sympathy(10, char_key="tabitha")` стоит комментарий
  «JA 1309: 【好感度】tundere -80», но вызова нет. Следующий `$ tndl(-80)` (line 390)
  находится внутри `else:` (ветка `c`), до `$ update_sympathy(-10)` и `$ tndl(80)`.
- **COMPARE**: events_full 4318–4322 (`f.like_tav+=10` + `ツンデレパラメータ param="-80"`)
  принадлежит `*sel1_2` (ветка b); 4364–4368 (`like_tav-=10` + `param="80"`) — `*sel1_3`
  (ветка c). Подтверждено JA 1308–1309 и 1324–1325.
- **CLASSIFY**: **ERROR** (поведение ветки меняется: b не получает -80, c получает
  лишний -80 и суммарно 0 вместо +80).
- **DECIDE / disposition**: **FIXED (требуется)** — перенести `$ tndl(-80)` из `else:`
  в конец блока `elif choice_result == "b":` сразу после `update_sympathy(10, …)`.
  Правка не применялась: аудитор работает только на чтение.
- **RECHECK**: после правки проверить, что `tndl` в ветке b = -80, в ветке c = +80
  и общее число вызовов осталось 14.
- **RECORD**: настоящий отчёт + result-маркер S4.

### C1 — два `stop music` на стыках сцен (CANDIDATE)

- **DETECT**: JA 28× `[BGM bgm stop=…]` против 26× `stop music`.
- **INVESTIGATE / COMPARE**: непокрыты JA 1601 (`stop=2000`, конец сцены 0041 перед
  `jump ch4_4`) и JA 2045 (`stop=2000`, конец главы перед `jump ch5`). В остальных
  стыках `stop=2000` перенесён в начало следующей сцены (ch4_4:208/355/522), `stop=0` —
  в `stop music fadeout 0.0` перед `new_music`.
- **CLASSIFY**: **CANDIDATE / WARNING** (потеря только звукового fade-out, диалог и
  ветки не затронуты; `references/audio_and_doors.md` рекомендует `stop music fadeout`
  перед переходом).
- **Disposition**: **ACCEPTABLE ADAPTATION (пока)** — конвергенция к следующим сценам,
  но при строгой etalon-проверке допустимо добавить `stop music fadeout 2.0` перед
  `jump ch4_4` и перед `jump ch5`.
- **RECHECK**: счётчик stop music должен стать 28.

### C2 — `ev32` / `ev32a` не ported (CANDIDATE)

- **DETECT**: JA 527–528 `[LAYER lay01 image=ev32]`, `[LAYER lay02 image=ev32a]`;
  в RPY нет corresponding `*_fx`.
- **INVESTIGATE / COMPARE**: это краткая вспышка (вместе с `flwhite`, JA 530),
  портированная как `$ fade_fx("flblack")` + `$ flash_fx("flwhite", duration=1)`
  (ch4_1:442–446). events_full подтверждает смену слоёв без диалога.
- **CLASSIFY**: **CANDIDATE / WARNING** — визуальный слой пропущен; imagemap id
  не доказан (PROVISIONAL), выдумывать имя нельзя.
- **Disposition**: **ACCEPTABLE ADAPTATION** (white-flash покрывает переход),
  при наличии PROVISIONAL-имён можно добавить `$ flash_fx("ev32", type="cg")`.
- **RECHECK**: opacity-слои между JA 527 и 537 не создают реплик — потерь текста нет.

### C3 — no-op ветвление `f.tmp_bk2a_03` (CANDIDATE, не дефект)

- **DETECT**: `script-ch4_2.rpy:83–91` — `if/elif/else: pass`.
- **INVESTIGATE / COMPARE**: events 2157–2169 (`*sel_result01/02/03`) меняют только
  SET спрайтов; реплик нет. Блок ch4_2:94–95 показывает `("l 2")` после `None`,
  визуально схлопывая все три варианта.
- **CLASSIFY**: **PASS / ACCEPTABLE ADAPTATION** (мёртвый код, но поведение не ломает).
- **Disposition**: **PRESERVED — FUNCTIONAL**; удалять не требуется.

---

## 13. PROVISIONAL / ??? 

- `PROVISIONAL`: все имена BGM (`bgm*`, `bgm04…11`), SE (`seb*`), фонов (`flblack`,
  `flwhite`, `stage`) и CG (`ev31`, `ev31b`, `BGA30C`) — напрямую используем символические имена JA;
  соответствие «символ → номер записи архива» не доказано, `tN` не выдуманы.
- `PROVISIONAL`: соответствие `【移動】` → scene 42–45 и `ch4_move_chosen` как
  флагная диспетчеризация (принято условием задачи).
- `???`: нет. Все найденные расхождения классифицированы (E1/C1/C2/C3).

## 14. Чек-лист `renpy-examples` (сводка)

- [x] `[voice N]` → ровно одна `voice "…"` перед репликой (472/472)
- [x] `[BG]`/`[EVENT_CG]` → `*_fx`; первый CG — `fade_fx`; `type="cg"` только для CG
- [x] `[SPRITE]` → `show_sprites`, без «голых» сцен
- [x] `[VIBRATE]` → `shake_fx(strength=N)` (6/6)
- [x] `[SE]` → `play sound` / `hit_fx` / `blow_fx` (18/18)
- [x] `[BGM play]` → `new_music` (14/14); `[BGM stop]` → `stop music` (26/28, C1)
- [x] `[TITLE]` → `overlay_screen`, K 35–46 уникальны (12/12)
- [x] `【選択肢】` → `menu:` + результат; взаимноисключаемость на стыках 4_1→4_2, 4_2→4_3
- [x] `【好感度】` → `update_sympathy` (21/21, значения и ключи по events_full)
- [ ] `ツンデレパラメータ` → `tndl` на нужной ветке: 14/14 по значению, **1 не на той ветке (E1)**
- [x] `【移動】` → `sprite_choice` с `return`-целями, без дубля сцен
- [x] границы → `jump ch4_2/ch4_3/ch4_4`, конец → `jump ch5`
- [x] порядок fx → sprites → voice → реплика (472/472)
- [x] все лейблы уникальны, все переходы имеют цели

**Вердикт: FAIL (E1).** Исправить одну строку в `script-ch4_3.rpy` — и часть полностью
соответствует эталону; C1/C2 — проектные допущения PROVISIONAL, блокирующих причин нет.
