# Аудит S2: глава 2 на соответствие `renpy-examples`

- Задача: `T20261129-230139-69d7`, подзадача S2 (свежий независимый аудитор, Foreground)
- Дата: 2026-11-29
- Объект: `RENPY_GAME/game/chapters/2/script-ch2_{1,2,3,4}.rpy`
- Источник: `SOURCE/decoded_resourses/text/chapters/chapter_02_scenes0012-0021.txt` (2088 строк, 474 `[voice N]`)
- События: `SOURCE/decoded_resourses/text/events_full/chapter_02_scenes0012-0021.txt` (7515 строк)
- Границы: 2_1 = 1–748, 2_2 = 749–1228, 2_3 = 1229–1717, 2_4 = 1718–2088

## Изоляция

Запрещённые past-отчёты (`etalon_verify.md`, `etalon_fix.md`, `etalon.md`, `log.md`,
`task_board.json`) **не читались**. Выводы получены только из: `SKILL.md` `renpy-examples`,
всех 9 `references/*.md`, всех 11 `full_port/ZnT1/script-ch*.rpy` + `README.md`, `AGENTS.md`,
`reports/project_profile.md`, самих четырёх `.rpy` главы 2, JA-источника, `events_full`,
`voice_id_map.csv`, `image_id_map.csv`, сигнатур хелперов (`sympathy.rpy`,
`portrait_choices.rpy`, `overlay_screen.rpy`) и эталонной главы 1 (для сверки проектной
конвенции BGM/SE). Скрипты/tl не изменялись, коммитов нет, интернет не использовался.

## Итог: PASS

Все пункты чек-листа `renpy-examples` по главе 2 закрыты. `ERROR` = 0, `FAIL` = 0.
Зафиксированные PROVISIONAL-имена допустимы формулировкой задачи и совпадают с
проектной конвенцией, установленной эталонной главой 1.

---

## 1. Голоса: счёт и порядок — PASS

| Часть | JA `[voice N]` | `voice "..."` в .rpy | Порядок (JА → manifest → скрипт) |
|---|---|---|---|
| 2_1 | 137 | 137 | совпадает |
| 2_2 | 100 | 100 | совпадает |
| 2_3 | 135 | 135 | совпадает |
| 2_4 | 102 | 102 | совпадает |
| **Итого** | **474** | **474** | **совпадает полностью** |

Проверка: каждый JA voice id через `WORKFLOW/references/voice_id_map.csv` преобразован
в имя и посравнен с последовательностью строк `voice` в скрипте. Расхождений нет.
Classification: `PASS`; disposition: `PRESERVED — JA`.

## 2. `[SPRITE]` → `show_sprites` — PASS

- Всего `show_sprites(...)`: 139 / 64 / 118 / 84 = 405 вызовов; JA содержит 187 событий
  `image=出…` + 342 смены позы (остальные 126 — `hide`/`allchar hide`). Группы спрайтов
  перед репликами портированы по образцу `sprites_and_voice.md`:
  `$ show_sprites(("サイト 平常 水着 ポーズＢ", "シエスタ 平常 水着 ポーズＡ"))`.
- Ветки `【条件分岐】` (JA 524–542) перенесены точно: `ch2_1_param_up` /
  `ch2_1_param_none` / `ch2_1_param_down` содержат `show_sprites(None)` +
  сгруппированный `show_sprites(ルイズ/サイト)` перед соответствующей веткой; `param_down`
  намеренно протекает в `ch2_1_param_end` (как `*sel1_3` → `*sel_join` в JA).
- Имена спрайтов — `PROVISIONAL` из атрибутов JA (`平常/水着/ポーズＢ/呆れ/…`),
  без выдуманных id. Classification: `PASS`; disposition: `PRESERVED — JA / PROVISIONAL`.

## 3. `[BG]` / `[EVENT_CG]` / `[LAYER image]` → fx — PASS

| JA | Оператор в скрипте | Комментарий |
|---|---|---|
| `[BG stage image=stage]` (1600, 1601) | `script-ch2_3.rpy:376 $ fade_fx("stage")` | بدون `type="cg"` — фон |
| 6 × `[EVENT_CG event image=ev28…]` (807, 829, 837, 843, 901, 969) | `fade_fx("ev28b", type="cg")` (первый, после спрайтов), затем 5 × `dissolve_fx(..., type="cg")` | точное соблюдение правила «первый CG — fade» из `fx_effects.md` |
| `[LAYER blackbase image=flblack, …]` (10 титр-последовательностей) | `$ fade_fx("flblack")` (10 точек: 2_1:10,303,379; 2_2:10,231; 2_3:11,186,363; 2_4:10,253) | `flblack` — имя из JA, PROVISIONAL |
| `[VIBRATE vibrate(1)]` (1600) | `script-ch2_3.rpy:377 $ shake_fx(strength=1)` | 1 ↔ 1 |
| `[SE se play=…]` (seb37/seb05/seb02/seb36) | `play sound seb37` (2_2:233), `seb05` (2_3:100), `seb02` (2_3:375), `seb36` (2_3:518) | все 4 события `play=` закрыты; `stop=true` отдельного вызова не требуют |

`hit_fx`/`blow_fx` в JA главы 2 не встречаются — их отсутствие не пропуск.
Classification: `PASS`; disposition: `PRESERVED — JA / PROVISIONAL`.

## 4. `[BGM]` → `new_music`/`stop music` — PASS (проектная конвенция)

- `stop music fadeout …` — 12 вызовов, соответствующих JA `bgm stop=…`.
- `new_music` / `play music` — 0. DETECT: в JA есть 19 событий `play=bgmXX`.
  INVESTIGATE: профиль (`§4, §5`) объявляет соответствие символического BGM числовому
  `t{K-1}` недоказанным; `events_full` не содержит числового `K`. Скрипт явно фиксирует
  «no proven id-to-asset mapping -> PROVISIONAL, not guessed». COMPARE: эталонная глава 1
  (утверждённая) тоже имеет `new_music`=0, `play music`=0, `stop music`=19. Решение задачи
  прямо допускает PROVISIONAL-имена без выдуманных `tN`.
- CLASSIFY: `PASS` (не ERROR); DISPOSITION: `PRESERVED — FUNCTIONAL` — проектная политика,
  одинаковая с эталоном. Вопрос подстановки `bgmb26`/`bgma12` как PROVISIONAL —
  на уровень проекта, не к главе 2. (SE-алиасы `sebNN` аналогично не определены в
  `definitions.rpy`, но используются так же в главах 3/4 — та же конвенция.)

## 5. `[TITLE]` → `overlay_screen`, уникальность K — PASS

10 `[TITLE]` (строки JA 7, 385, 476, 750, 1062, 1230, 1427, 1565, 1719, 1926) →
10 `call overlay_screen("title", …) from _call_overlay_screen_{13..22}`.
Глобальная проверка всех `.rpy` проекта: дубликатов `_call_overlay_screen_K` **нет**.
Антипаттерн «overlay_screen на каждый фон» не наблюдается: смены фона идут через
`fade_fx`. Classification: `PASS`; disposition: `PRESERVED — FUNCTIONAL`.

## 6. `【選択肢】` → `menu:` + результат — PASS

21 строка `【選択肢】` = 7groups × 3 варианта → ровно 7 `menu:` (2_1:2, 2_2:1, 2_3:2, 2_4:2).
Каждому меню предшествует короткая реплика/мысль (по образцу `menu_and_sympathy.md`),
результат запоминается в `$ choice_result = None` + отдельные значения, затем
последовательные `if …: jump <ветка>` и детерминированный `jump` по умолчанию.
Classification: `PASS`; disposition: `PRESERVED — FUNCTIONAL`.

## 7. `【好感度】` и ツンデレパラメータ — PASS

Автоматическая сверка последовательностей `events_full` ↔ скрипты:

- 38 LIKE-событий = 24 `f.like_*±N` + 14 `ツンデレパラメータ(param="±80")`.
- Скрипты: 24 `update_sympathy(N, char_key=…)` + 14 `tndl(±80)`.
- **Последовательность, знаки, значения и char_key совпадают полностью**
  (`sequence_match: True`): `riz→louise`, `sie→siesta`, `tav→tabitha`, `ere→eleonore`.
- `tndl` стоит только на нужных ветках (keep/swim, param_up/down, no/yes, book/limit,
  maybe/serious, continue/question, juice/soil), нейтральные ветки симпатию не меняют
  (например, `ch2_1_money`, `ch2_1_param_none`, `ch2_3_effort`, `ch2_3_no`).
- 4 события `eval f.tmp_bk1b_03 = 0/1/2/3` перенесены в `$ tmp_bk1b_03 = …` на ветках
  early/wait/hesitate и в начале `ch2_1_s3`.

Замечание (не finding по главе 2): `update_sympathy` использует стандартные
`min_val=-100, max_val=100`, тогда как JA-флаг clamp указывает 0/255. Эталонная глава 1
делает то же — проектная конвенция, не расхождение главы 2.

Classification: `PASS`; disposition: `PRESERVED — FUNCTIONAL / PRESERVED — JA`.

## 8. `【移動】` → `sprite_choice` — PASS

JA строки 745–748 задают 4 пункта:
`海岸 → scene ?`, `海岸 → scene 19`, `海沿いの街 → scene 20`, `海岸 → scene 21`.

`script-ch2_1.rpy:625-639`: `$ sprite_choice([...])` с 4 записями (`char`, `text`,
`target`) и флагная диспетчеризация через `$ sprite_choice_result` — прямо допущена
формулировкой задачи и идентична паттерну эталонной главы 1 (`ch1_move_chosen`).

| Пункт | target-лейбл | `return` | Маршрут |
|---|---|---|---|
| 00 (scene ?) | `ch2_1_map_00` (L641–647) | есть | fallthrough → `jump ch2_2` (сцена 15 — следующий `[TITLE]` в JA 750) |
| 01 (scene 19) | `ch2_1_map_01` (L649–655) | есть | `→ jump ch2_3_s3` |
| 02 (scene 20) | `ch2_1_map_02` (L657–663) | есть | `→ jump ch2_4` |
| 03 (scene 21) | `ch2_1_map_03` (L665–671) | есть | `→ jump ch2_4_s2` |

Все 4 пункта маршрутизированы; `scene ?` помечен PROVISIONAL и ведёт в реально
существующую сцену 15. Хелпер `sprite_choice()` делает `renpy.call(target)`, поэтому
`return` в каждом целевом лейбле обязателен и присутствует.
Classification: `PASS`; disposition: `PRESERVED — FUNCTIONAL (PROVISIONAL для заданного JA `scene ?`)`.

## 9. Границы, лейблы, утечки веток, неисключительные else — PASS

- `ch2` → (сцена 12/13/14 внутри части) → `jump ch2_2` (L639); `ch2_2` → `jump ch2_3` (L382);
  `ch2_3` → `jump ch2_4` (L527); `ch2_4` → `jump ch3` (L429, лейбл `ch3` существует в
  `script-ch3_1.rpy:9`). Все boundary-переходы на месте.
- 46 уникальных лейблов в главе 2, дубликатов нет; все `jump`-цели разрешаются
  (`ch3` — внешний, ожидаемый; ложное срабатывание `to` шло из комментариев).
- 7 меню: каждый `if …: jump …`, финальный fallback `jump` есть; `else`/`elif` в главе
  нет вообще, значит «неисключительных else» нет. Все три варианта веток сходятся в
  свои `*_join` / `*_join2` (включая намеренные fallthrough `swim`, `hesitate`,
  `drink`, `limit`, `serious`, `unsure`, `soil` → следующий `*_join`). Утечек веток нет.
- Порядок операторов: `voice` всегда стоит непосредственно перед своей репликой;
  проверка «voice перед fx/sprite» дала 0 случаев; fx/sprite идут до voice в тех же
  тактах, где они есть в JA (например, `script-ch2_2.rpy` 229–235: overlay → fade →
  stop music → play sound → show_sprites → voice → реплика). Соответствует
  `sprites_and_voice.md`.
Classification: `PASS`; disposition: `PRESERVED — FUNCTIONAL`.

---

## Сводка классификаций

| Проверка | Classification | Disposition |
|---|---|---|
| Голоса (137/100/135/102, порядок) | PASS | PRESERVED — JA |
| SPRITE → show_sprites, группы, 【条件分岐】 | PASS | PRESERVED — JA / PROVISIONAL |
| BG/CG/LAYER → fade/dissolve type="cg", VIBRATE → shake_fx | PASS | PRESERVED — JA / PROVISIONAL |
| SE → play sound (4/4) | PASS | PRESERVED — JA / PROVISIONAL |
| BGM → stop music (проект без tN) | PASS | PRESERVED — FUNCTIONAL |
| TITLE → overlay_screen, K уникальны | PASS | PRESERVED — FUNCTIONAL |
| 【選択肢】 → menu + результат (7/7) | PASS | PRESERVED — FUNCTIONAL |
| 【好感度】/ツンデレ → update_sympathy/tndl (38/38) | PASS | PRESERVED — JA |
| 【移動】 → sprite_choice, 4/4 маршрута, return | PASS | PRESERVED — FUNCTIONAL |
| Границы → jump ch2_N / ch3; порядок операторов; утечки/else | PASS | PRESERVED — FUNCTIONAL |

**Вердикт S2: PASS.** Блокирующих finding нет; доработок по `renpy-examples` не требуется.
 PROVISIONAL-имена (`flblack`, `ev28*`, `stage`, японские имена спрайтов, `sebNN`)
 допустимы заданием и согласованы с эталонной главой 1.
