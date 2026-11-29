# Исправление F1: достижимость главной линии сцен 25–29 (S7)

- Задача: `T20261129-230139-69d7`, подзадача `S7`.
- Дата: 2026-11-29. Режим: Foreground.
- Объект: `RENPY_GAME/game/chapters/3/script-ch3_{2,4,5}.rpy`.
- Основание: `WORKFLOW/reports/ch3/etalon_audit2.md` §2 (F1), решение пользователя — вариант **(a)**
  «после каждой ветки вернуться в `ch3_2_s25`».
- Изменены только управляющие переходы и комментарии. EN/RU-строки, `voice`, `old/new` в `tl/`,
  `characters`, `define`/`default`, манифест голосов, `log.md`, `task_board.json` — не тронуты.
  Коммитов нет.

## 1. DETECT → INVESTIGATE → COMPARE

В `script-ch3_2.rpy` после `$ sprite_choice([...])` стояла флагная диспетчеризация:

```
$ ch3_move_chosen = None
$ sprite_choice([...4 target...])
if ch3_move_chosen == 0: jump ch3_4_m00
if ch3_move_chosen == 1: jump ch3_4_m01
if ch3_move_chosen == 2: jump beach_ch3_5
if ch3_move_chosen == 3: jump cave_ch3_5
jump ch3_2_s25          # недостижимо
```

`renpy.call(target)` в `portrait_choices.rpy:222` вызывает одну из четырёх целей; каждая
цель `ch3_2_map_00..03` только присваивала флаг и делала `return`. Следовательно всегда
срабатывал один из четырёх `if`, и строка `jump ch3_2_s25` никогда не выполнялась.
Единственные входы в `ch3_2_s25` (3_2:353), `ch3_3` (3_2:489) и `ch3_4` (3_3:547) —
последовательные переходы основной линии; альтернативных входов нет. При любом выборе
карты игра уходила в 30→31→32→33→`ch4`, минуя ~181 реплику сцен 25–29.

JA-опора: `events_full:2571` — `moveinit(count="2", back="BGC05A", storage="BK1C_03")`,
где `BK1C_03` — сцена 25 (`next(BK1C_04.ks)`, events 3013). Карта — побочный выезд с
возвратом в сцену 25, а не замена основной линии.

**CLASSIFY:** `ERROR` (структурная недостижимость после получения USER DECISION (a);
в аудите S3 до решения status был `CANDIDATE`).
**DECIDE / DISPOSITION:** `FIXED` — реализован вариант (a).

## 2. EDIT — что изменено

### `script-ch3_2.rpy`

- После `$ sprite_choice([...])` флагная диспетчеризация заменена на
  `jump ch3_2_s25` (Continuation основной линии).
- Цели `ch3_2_map_00..03` сохранили присваивание `ch3_move_chosen = 0..3`, но теперь
  вызывают обёртку через `call <wrapper> from _call_<уникальный>` и завершаются `return`.
- Добавлены 4 обёртки (уникальные `from`-метки):
  - `ch3_move_00` → `call ch3_4_m00 from _call_ch3_move_00_scene` (сцена 30);
  - `ch3_move_01` → `call ch3_4_m01 from _call_ch3_move_01_scene` (сцена 31 вместе с
    хвостом в 3_5);
  - `ch3_move_02` → `call beach_ch3_5 from _call_ch3_move_02_scene` (сцена 32);
  - `ch3_move_03` → `call cave_ch3_5 from _call_ch3_move_03_scene` (сцена 33).

### `script-ch3_4.rpy`

- В конце `ch3_4_m00_join` (точка схождения всех трёх веток меню сцены 30), перед
  переходом в сцену 31: `if ch3_move_chosen is not None: $ ch3_move_chosen = None; return`.

### `script-ch3_5.rpy`

- Аналогичные условные `return` в точках схождения меню:
  - `trap_join_ch3_5` (конец сцены 31, перед `jump beach_ch3_5`);
  - `beach_join_ch3_5` (конец сцены 32, перед `jump cave_ch3_5`);
  - `cave_join_ch3_5` (конец сцены 33, после закрывающих FX, перед `jump ch4`).

Флаг `ch3_move_chosen` переиспользован: `None` = основная линия, `0..3` = активный
побочный выезд. Новый `default` не вводился; переменная инициализируется в `ch3_2`
до карты, поэтому доступна во всех достижимых точках. Значение сбрасывается в `None`
при первом же условном `return`, то есть ровно в конце выбранной сцены.

## 3. RECHECK — трассировка потоков

| Выбор | Путь при побочном выезде | Возврат | Продолжение |
|---|---|---|---|
| 0 (M00) | `ch3_2_map_00` → `ch3_move_00` → `ch3_4_m00` (+ menu → `ch3_4_m00_join`) | `return` из `ch3_4_m00_join` | `ch3_2_s25` → `ch3_3` → `ch3_4` → 30→31→32→33 → `ch4` |
| 1 (M01) | `ch3_2_map_01` → `ch3_move_01` → `ch3_4_m01` → `ch3_5` (+ menu → `trap_join_ch3_5`) | `return` из `trap_join_ch3_5` | то же |
| 2 (M02) | `ch3_2_map_02` → `ch3_move_02` → `beach_ch3_5` (+ menu → `beach_join_ch3_5`) | `return` из `beach_join_ch3_5` | то же |
| 3 (M03) | `ch3_2_map_03` → `ch3_move_03` → `cave_ch3_5` (+ menu → `cave_join_ch3_5`) | `return` из `cave_join_ch3_5` | то же |

Цепочка `return`: сцена → обёртка → цель `sprite_choice` → continuation после
`$ sprite_choice(...)` → `jump ch3_2_s25`. `jump` не изменил стек вызовов, поэтому
`return` из точки схождения возвращает управление в обёртку. На основной линии
`ch3_move_chosen is None`, все четыре условных `return` пропускаются и сцены 30–33
идут последовательно до `jump ch4` — как и в эталонной цепочке.

Все 7 меню (21 пункт), 7 ветвлений `if/elif/else`, все `update_sympathy`/`tndl` и
уникальные `K=23…34` overlay-экранов сохранены в неизменном виде.

## 4. Проверки

| Проверка | Результат |
|---|---|
| `python TOOLS/check_project.py` | `RESULT: OK`, `errors=0 warnings=3 info=5`, labels=197 (было 193 — добавлены 4 обёртки), overlayK=58, strings=3376, voices=2687 |
| `python TOOLS/check_renpy_syntax.py --chapter 3` | `OK — проблем не найдено` |
| `python TOOLS/renpy_gui_smoke.py compile` | `rc=0 elapsed=4.8s parse_errors=0` |
| Голоса главы 3 | 611/611 (138 / 114 / 127 / 137 / 95) — без изменений |
| `git diff` по главе 3 | только комментарии и управляющие операторы; ни одной EN/RU-строки, `voice`, `old/new` не изменено |

## 5. RECORD / остальное

- Наблюдение S3 §3.1 (устаревший комментарий `PART 3_4 IS A STUB`) не исправлялось —
  вне объёма S7, `PRESERVED — FUNCTIONAL`.
- Runtime/functional QA (прохождение всех четырёх веток в движке) не запускался: в задании
  требовались только статические проверки и компиляция.
- Вопросов к оркестратору нет; решение пользователя (a) реализовано полностью.
