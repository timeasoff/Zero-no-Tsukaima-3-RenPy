# Глава 8 — исправление структурного finding B/S9: пустые цели `【移動】` (S11)

- Задача: `T20261130-052831-a560`, субагент S11, дата 2026-11-30, foreground.
- Режим: правка **только** `RENPY_GAME/game/chapters/8/script-ch8_{3,4}.rpy`.
  EN/RU-строки, `voice`, `old/new`, `tl/`, `characters.rpy`, манифест голосов,
  BGM/SE/теги спрайтов, `log.md`, `task_board.json`, отчёты аудита — не тронуты.
  Удалений, коммитов, правок JA, интернета не было.

## 1. DETECT → INVESTIGATE → COMPARE

**DETECT:** finding S9 (`WORKFLOW/reports/tasks/T20261130-052831-a560/S9.result.md`,
вопрос 1): в `script-ch8_3.rpy` четыре цели `$ sprite_choice(...)` (`hallway_ch8_3`,
`council_room_ch8_3`, `classroom_ch8_3`, `rooftop_ch8_3`) были пустыми
(`# … → scene N` + `return`); выбор локации ни на что не влиял, а сцены 94–97 шли
линейно в `script-ch8_4.rpy`.

**INVESTIGATE:**
- JA `chapter_08_scenes0082-0097.txt:1235–1238` (конец сцены 0089):
  `【移動】廊下 → scene 94`, `生徒会室 → 95`, `教室 → 96`, `屋上 → 97`.
- `events_full/chapter_08_scenes0082-0097.txt:4384` —
  `MAPDEST moveinit(count="2", back="BGB10A", storage="bk3c_08", …)`;
  `4385–4388` — `moveadd` с `storage="bk3c_m00.KS" … "bk3c_m03.KS"`;
  `4389` — `move()`. Адресаты заканчиваются `MAPDEST move()`
  (`6733`, `7096`, `7529`, `7962`) → возврат на страницу отправления.
- `renpy.call(target)` (`scripts/features/portrait_choices.rpy:222`) вызывает цель
  и возвращает управление к строке после `$ sprite_choice(...)`.
- Образцы: `script-ch3_2.rpy:336–399` + `WORKFLOW/reports/ch3/etalon_fix2.md`,
  `script-ch5_2.rpy:177–182,530–580` + `WORKFLOW/reports/ch5/etalon_fix2.md`.
- Границы сцен в `script-ch8_4.rpy` и первые голоса: 94 — overlay `_95`
  (`ch8.4_l_026`), 95 — `sel1_join_ch8_4_1` (`ch8.4_e_001`),
  96 — `sel1_join_ch8_4_2` (`ch8.4_c_001`), 97 — `sel1_join_ch8_4_3`
  (`ch8.4_l_055`).

**COMPARE:** в эталонах ch3/ch5 цель вызывает сцену-адресат через обёртку,
 сцена заканчивается условным `return`, после чего основная линия продолжается.
 Разница: там выбранная сцена **проигрывается повторно** на основной линии
 (это явно отмечено в `etalon_fix2.md` главы 5). По заданию S11 повторного
 проигрывания быть не должно.

**CLASSIFY / DECIDE:** `ERROR` (пустые цели, выбор не влияет на маршрут) → `FIXED`.

## 2. EDIT

### `script-ch8_3.rpy`
- Перед `$ sprite_choice(...)` добавлено `$ ch8_move_state = None`.
- Каждая из четырёх целей теперь:
  `$ ch8_move_state = N` → `call ch8_move_NN from _call_ch8_3_move_NN` → `return`.
- Добавлены 4 обёртки с уникальными `from`-метками:
  `ch8_move_00` → `call scene94_ch8_4 from _call_ch8_3_move_00_scene`;
  `ch8_move_01` → `call sel1_join_ch8_4_1 from _call_ch8_3_move_01_scene`;
  `ch8_move_02` → `call sel1_join_ch8_4_2 from _call_ch8_3_move_02_scene`;
  `ch8_move_03` → `call sel1_join_ch8_4_3 from _call_ch8_3_move_03_scene`.
  После `call` обёртка ставит `ch8_move_state = "doneN"` и делает `return`.

### `script-ch8_4.rpy`
- Новый лейбл `scene94_ch8_4:` перед overlay `_95` (начало сцены 0094,
  первая реплика `ch8.4_l_026`). Это и цель побочного выезда, и продолжение
  основной линии.
- В начале `scene94_ch8_4`: `if ch8_move_state == "done0": jump sel1_join_ch8_4_1`.
- В начале `sel1_join_ch8_4_1/2/3` (начала сцен 0095/0096/0097 и точки схождения
  меню предыдущей сцены) добавлены по два условия:
  `if ch8_move_state == N-1: return` (конец предыдущей сцены при side trip —
  совпадает с `MAPDEST move()` → возврат в 8_3) и
  `if ch8_move_state == "doneN": jump sel1_join_ch8_4_{N+1}`
  (основная линия пропускает уже сыгранную сцену).
- В начале `sel1_join_ch8_4_4`: `if ch8_move_state == 3: return`
  (конец сцены 0097 при side trip); дальше без изменений `jump ch9`.
- Все ветки `menu`, `choice_result`, `update_sympathy`, `tndl`, `voice`,
  `show_sprites`, `*_fx`, overlay K=93..98, EN/RU-строки — без правок.

### Состояние `ch8_move_state`
`None` — инициализация до карты; `0..3` — выбранная сцена играет как side trip;
`"done0"…"done3"` — сцена уже сыграна, основная линия её пропускает.
Сброс в `"doneN"` происходит в обёртке сразу после `return` из сцены, то есть
ровно в конце выбранной сцены. Переменная не конфликтует с эталонными
`ch3_move_chosen` / `ch5_move_chosen`.

## 3. RECHECK — трассировка потоков

Статический анализ CFG с учётом состояния флага
(`.tmp/opencode/reach_s11_ch8.py`, все 4 файла главы 8, entry `ch8`):

| Выбор карты | Путь side trip | Возврат | Продолжение основной линии |
|---|---|---|---|
| 0 廊下 | `hallway_ch8_3` → `ch8_move_00` → `scene94_ch8_4` → menu → `sel1_join_ch8_4_1` | `return` из `sel1_join_ch8_4_1` | `scene94_ch8_4` пропускается → 95→96→97 → `ch9` |
| 1 生徒会室 | `council_room_ch8_3` → `ch8_move_01` → `sel1_join_ch8_4_1` → menu → `sel1_join_ch8_4_2` | `return` из `sel1_join_ch8_4_2` | 94 играет → 95 пропускается → 96→97 → `ch9` |
| 2 教室 | `classroom_ch8_3` → `ch8_move_02` → `sel1_join_ch8_4_2` → menu → `sel1_join_ch8_4_3` | `return` из `sel1_join_ch8_4_3` | 94→95 играют → 96 пропускается → 97 → `ch9` |
| 3 屋上 | `rooftop_ch8_3` → `ch8_move_03` → `sel1_join_ch8_4_3` → menu → `sel1_join_ch8_4_4` | `return` из `sel1_join_ch8_4_4` | 94→95→96 играют → 97 пропускается → `ch9` |

При любом выборе каждая из сцен 94–97 звучит ровно один раз; все семь `menu`
главы 8 и все ветвления `if/elif/else` достижимы; Lights out веток нет.

## 4. Проверки

| Проверка | Результат |
|---|---|
| `python3 TOOLS/check_project.py --no-report` | `RESULT: OK`, errors=0 warnings=3 info=5; labels 241→246, overlayK=98, strings=5234, voices=4096 |
| `python3 TOOLS/check_renpy_syntax.py --chapter 8 --no-report` | **OK — проблем не найдено** |
| `RENPY_SIMPLE_EXCEPTIONS=1 SDL_AUDIODRIVER=dummy xvfb-run -a renpy /workspace/RENPY_GAME compile` | **rc=0** |
| CFG-достижимость (`.tmp/opencode/reach_s11_ch8.py`) | **506/506** уникальных голосов достижимо при каждом из 4 выборов; missing=0 |
| Дубли проигрывания (тот же скрипт, учёт состояния) | **0** для каждого из 4 выборов и для обхода всех целей |
| Голоса по частям 8_3/8_4 | 134 / 140 = 274, без изменений; всего по главе 506 |
| `.tmp/opencode/verify_ch8_reachability.py` | `RESULT: OK`: 506 source = 506 script, ids_match, duplicates=0, missing_map=0, missing_ogg=0 |
| `git diff` по двум файлам | только комментарии и управляющие операторы (`if`/`jump`/`call`/`return`/`$ ch8_move_state`); ни одной EN/RU-строки, `voice`, `old/new`, тега, BGM не изменено |

## 5. RECORD / PROVISIONAL / вопросы

- **ACCEPTABLE ADAPTATION:** в отличие от эталонов ch3/ch5, где выбранная сцена
  повторяется на основной линии, здесь по заданию введён пропуск уже сыгранной
  сцены. Это не меняет JA-канон (сцены-адресаты — те же страницы Basic Line) и
  не теряет ни одного голоса.
- `PROVISIONAL`: символические имена `bk3c_m00.KS … m03.KS` соответствуют
  локациям 94–97 по порядку JA `moveadd`; фон/CG-ассеты адресатов в справочнике
  id не заполнены — как и в эталонных частях, конкретные `filename` не подставлялись.
- `???`: нет. Вопрос S9 «LEAD FIX REQUIRED» закрыт этой правкой.
- Runtime/functional QA (прохождение четырёх веток в движке) не запускался:
  в задании требовались статические проверки, reachability и compile.
- Коммит не создан по прямому запрету задания.
