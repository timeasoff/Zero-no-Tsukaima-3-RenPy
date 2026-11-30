# S11 — исправление структурного finding B/S8: guard сцены 0125 (script-ch10_3.rpy)

Задача: `T20261130-101032-3335`, субагент S11. Дата: 2026-11-30.
Объём правки: **одна structural-вставка** в `RENPY_GAME/game/chapters/10/script-ch10_3.rpy`
(строка ~551, `scene0125_ch10_3`). `ch10_2.rpy` не менялся: его одна structural-строка
`$ ch10_move_state = None` (строка 68) уже корректна инициализирует флаг перед картой.

## 1. Источник и границы

- JA-канон `SOURCE/decoded_resourses/text/chapters/chapter_10_scenes0112-0125.txt:713–716`
  — четыре `【移動】`: 廊下 → scene 122, ダンスホール → scene 123, 控え室 → scene 124,
  ダンスホール → scene 125.
- `SOURCE/decoded_resourses/text/events_full/chapter_10_scenes0112-0125.txt:2613–2616`
  — четыре `moveadd(... storage="bk4b_m00.KS" … "bk4b_m03.KS")`, подтверждают ровно 4 цели.
- Каждая выбранная сцена обязана прозвучать **ровно один раз**: один раз как side trip
  (внутри `sprite_choice` из `ch10_2:69`) и больше не повторяться на основной линии
  `ch10_3`, либо наоборот — не прозвучать в side trip, но прозвучать на основной линии.

## 2. Жизненный цикл сигнала

### DETECT
S8 (Analyzer, фаза 2, `20261130-121735-10ad`, кандидат 35) и независимый аудитор B:
в `scene0125_ch10_3` стоит `if ch10_move_state == 2: return` — int-guard, тогда как на
основной линии флаг принимает только строки `"done0"…"done3"`. Рекомендация Analyzer:
`if ch10_move_state in ("done2", "done3"): jump scene0125_end_ch10_3` до overlay.

### INVESTIGATE — фактические значения флага
Проверены все присваивания в `ch10_2`/`ch10_3`:

| Место | Значение |
|---|---|
| `script-ch10_2.rpy:68` (перед `sprite_choice`) | `None` |
| `corridor_ch10_3` / `dance_hall_ch10_3` / `waiting_room_ch10_3` / `dance_hall_2_ch10_3` | int `0` / `1` / `2` / `3` (живое состояние side trip) |
| `ch10_move_00…03` после `call` сцены | `"done0"` / `"done1"` / `"done2"` / `"done3"` |

`sprite_choice()` вызывает цель через `renpy.call(target)`; цель заканчивается `return`,
после чего выполнение продолжается со следующего оператора в `ch10_2` и затем `jump ch10_3`.
Следовательно **на основной линии флаг всегда строка** `"doneN"`, а int `0…3` существует
только внутри side trip. Guard'ы устроены парами:

- `"done0"` в scene0122, `"done1"` в scene0123, `"done2"` в scene0124 — пропуск уже
  сыгранной сцены на основной линии;
- `== 0` в scene0123, `== 1` в scene0124, `== 2` в scene0125, `== 3` в scene0125_end —
  **стоп side trip** после целевой сцены (поток просто «проваливается» в следующий лейбл,
  потому что в scene0122…0125 нет собственного `return`).

### COMPARE — трассировка четырёх вариантов до правки

| move | side trip | основная линия | результат |
|---|---|---|---|
| 0 `corridor` | 0122; стоп `==0` в 0123 | 0122 пропущена (`done0`), 0123/0124/0125 | 408/408, дублей 0 |
| 1 `dance_hall` | 0123; стоп `==1` в 0124 | 0122, 0123 пропущена (`done1`), 0124/0125 | 408/408, дублей 0 |
| 2 `waiting_room` | 0124; стоп `==2` в 0125 → **0125 в side trip не звучит** | 0122/0123, 0124 пропущена (`done2`), 0125 | 408/408, дублей 0 |
| 3 `dance_hall_2` | 0125; стоп `==3` в scene0125_end | 0122/0123/0124, 0125 **звучит второй раз** (`==2` для `"done3"` ложен) | 408/408, но **26 повторных voice** |

### CLASSIFY / DECIDE

- **ERROR (реально подтверждено)**: только 4-я ветка — повтор сцены 0125 на основной линии.
- **FALSE_POSITIVE (часть рекомендации S8/Analyzer)**: утверждение «задеты обе, 3-я и 4-я».
  В 3-й ветке при `state="done2"` сцена 0124 пропускается, но 0125 в side trip **не играла**
  (её остановил тот самый `==2`), поэтому 0125 на основной линии — первое проигрывание.
  CFG-прогон до правки: `move=2 … dups=0`.
- **FALSE_POSITIVE (рекомендуемая замена)**: `if state in ("done2","done3"): jump …` вместо
  существующей строки удалил бы стоп side trip 3 (`==2`), из-за чего 0125 не прозвучала бы
  **ни в side trip, ни на основной линии** (потеря 17 голосовых). Guard `scene0125_end ==3`
  также нельзя удалять: он останавливает side trip 4.
- Решение: **сохранить** `== 2: return` и **добавить** отдельный `"done3"`-guard перед overlay.

### EDIT / RECHECK / RECORD

Вставлено после существующего `if ch10_move_state == 2: return` (до `call overlay_screen`):

```renpy
    # "done3" means dance_hall_2 already played 0125 as a side trip.
    if ch10_move_state == "done3":
        jump scene0125_end_ch10_3
```

`jump`, а не `return`: основная линия входит по `jump ch10_3` и не имеет call-кадра.
`scene0125_end_ch10_3` при `"done3"` видит `== 3` ложным и уходит в `jump ch11`.

## 3. Проверки (после правки)

| Проверка | Результат |
|---|---|
| CFG reachability, move=0 (`corridor`) | **408/408**, missing=0, extra=0, **dups=0**, paths=3 |
| CFG reachability, move=1 (`dance_hall`) | **408/408**, missing=0, extra=0, **dups=0**, paths=3 |
| CFG reachability, move=2 (`waiting_room`) | **408/408**, missing=0, extra=0, **dups=0**, paths=3 |
| CFG reachability, move=3 (`dance_hall_2`) | **408/408**, missing=0, extra=0, **dups=0**, paths=3 (было 26) |
| `python TOOLS/check_project.py` | `RESULT: OK`, errors=0, warnings=3 (известные) |
| `python TOOLS/check_renpy_syntax.py --chapter 10` | `OK — проблем не найдено` |
| `RENPY_SIMPLE_EXCEPTIONS=1 SDL_AUDIODRIVER=dummy xvfb-run -a renpy RENPY_GAME compile </dev/null` | **rc=0** |
| Строгий UTF-8 `script-ch10_3.rpy` | U+FFFD = 0 |

CFG-скрипт: `.tmp/opencode/reach_s11_ch10.py` (в `.tmp`, не коммитится). В отличие от
`.tmp/opencode/reach_ch10.py`, он при каждом прогоне фиксирует **один** выбранный
`sprite_choice`-target — у старого скрипта `pick` был только меткой, а ветвились все четыре
цели сразу, из-за чего 408/408 и 0 дублей получались даже при реальном дефекте 4-й ветки.

## 4. Файлы

- `RENPY_GAME/game/chapters/10/script-ch10_3.rpy` — +5 строк (3 комментария + 2 оператора),
  JA/EN/RU-строки, `voice`, `old/new`, `tl/`, BGM, теги спрайтов, K не тронуты.
- `WORKFLOW/reports/ch10/move_guard_fix.md` — этот отчёт.
- `WORKFLOW/reports/tasks/T20261130-101032-3335/S11.result.md` — result-маркер.

Коммит не создан (прямой запрет задания). Удаления, интернет, правки источника не использовались.

## 5. PROVISIONAL / ??? / OPEN

Новых PROVISIONAL и ??? нет. Имена targets (`corridor_ch10_3` и др.) остаются
PROVISIONAL, унаследованными из `ch10_2` (уже зафиксировано в `WORKFLOW/reports/ch10/3.md`);
эта правка их не меняет. Расхождение с рекомендацией Analyzer по 3-й ветке зафиксировано
выше как FALSE_POSITIVE — при необходимости канон-проверку можно повторить по
`events_full:2613–2616`, но detachment 0125 в side trip 3 следует из самой структуры
`call scene0124 → провал в scene0125 → ==2 return`.
