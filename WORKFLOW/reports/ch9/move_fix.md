# Глава 9 — исправление структурного finding B/S9: пустые цели `【移動】` (S11)

- Задача: `T20261130-075049-7d13`, субагент S11, дата 2026-11-30, foreground.
- Режим: правка **только** `RENPY_GAME/game/chapters/9/script-ch9_{1,4}.rpy`.
  EN/RU-строки, `voice`, `old/new`, `tl/`, `characters.rpy`, манифест голосов,
  BGM/SE/теги спрайтов, `log.md`, `task_board.json`, отчёты аудита — не тронуты.
  Удалений, коммитов, правок JA, интернета не было.

## 1. DETECT → INVESTIGATE → COMPARE

**DETECT:** finding B/S9 (`WORKFLOW/reports/tasks/T20261130-075049-7d13/S9.result.md`,
«Structural finding B — LEAD FIX REQUIRED»): в `script-ch9_1.rpy` четыре цели
`sprite_choice` (`dance_hall_ch9_1`, `lounge_a_ch9_1`, `lounge_b_ch9_1`,
`corridor_ch9_1`) были пустыми (`$ fade_fx("flblack")` + `return`); выбор
локации ни на что не влиял, а сцены 108–111 шли линейно в `script-ch9_4.rpy`.

**INVESTIGATE:**
- JA `chapter_09_scenes0098-0111.txt:521–524` (конец сцены 0102):
  `【移動】ダンスホール → scene 108`, `休憩室 → 109`, `休憩室 → 110`, `廊下 → 111`.
- `events_full/chapter_09_scenes0098-0111.txt:1730–1734`:
  `MAPDEST moveinit(count="2", back="BGA20C", storage="bk4a_05", …)`;
  `1731–1734` — `moveadd` с `storage="bk4a_m00.KS" … "bk4a_m03.KS"`,
  `pose=TCG07_1A1 / TCG03_1G1 / TCG33_1G1 / TCG04_1G1`;
  `1734` — `MAPDEST move()`. Адресаты заканчиваются `MAPDEST move()`
  → возврат на страницу отправления (часть 9_1).
- `renpy.call(target)` (`scripts/features/portrait_choices.rpy:222`) вызывает цель
  и возвращает управление к строке после `$ sprite_choice(...)`.
- Образец: `script-ch8_{3,4}.rpy` + `WORKFLOW/reports/ch8/move_fix.md` (та же
  структура: четыре цели `【移動】`, обёртки, флаг, пропуск на основной линии).
- Границы сцен в `script-ch9_4.rpy` и первые голоса: 108 — `label ch9_4:` +
  overlay `_108` (первый голос `ch9.4_h_001`), 109 — `# ---- SCENE 0109 ----` +
  overlay `_109` (`ch9.4_si_001`), 110 — `# ---- SCENE 0110 ----` + overlay `_110`
  (`ch9.4_s_024`), 111 — `# ---- SCENE 0111 ----` + overlay `_111`
  (`ch9.4_g_001`). Метки `sel_join_0108/0109/0110/0111_ch9_4` — точки схождения
  **внутри** соответствующей сцены после её `menu`, не границы сцены: между `sel_join_0108`
  и началом 0109 ещё есть реплики, поэтому `return` ставится на границе сцены,
  а не на `sel_join`.

**COMPARE:** в эталонах ch3/ch5 цель вызывает сцену-адресат через обёртку,
сцена заканчивается условным `return`, после чего основная линия продолжается;
там выбранная сцена **проигрывается повторно**. По заданию S11 (как и в ch8)
повторного проигрывания быть не должно: основная линия пропускает уже сыгранную
сцену.

**CLASSIFY / DECIDE:** `ERROR` (пустые цели, выбор не влияет на маршрут) → `FIXED`.

## 2. EDIT

### `script-ch9_1.rpy`
- Перед `$ sprite_choice(...)` добавлено `$ ch9_move_state = None`.
- Каждая из четырёх целей теперь: `$ ch9_move_state = N` →
  `call ch9_move_0N from _call_ch9_1_move_0N` → `return`.
- Добавлены 4 обёртки с уникальными `from`-метками:
  `ch9_move_00` → `call scene108_ch9_4 from _call_ch9_1_move_00_scene`;
  `ch9_move_01` → `call scene109_ch9_4 from _call_ch9_1_move_01_scene`;
  `ch9_move_02` → `call scene110_ch9_4 from _call_ch9_1_move_02_scene`;
  `ch9_move_03` → `call scene111_ch9_4 from _call_ch9_1_move_03_scene`.
  После `call` обёртка ставит `ch9_move_state = "doneN"` и делает `return`.

### `script-ch9_4.rpy`
- Новый лейбл `scene108_ch9_4:` сразу после `label ch9_4:` (перед overlay `_108`,
  первая реплика `ch9.4_h_001`). Это и цель побочного выезда, и продолжение
  основной линии. В начале: `if ch9_move_state == "done0": jump scene109_ch9_4`.
- Новые лейблы `scene109_ch9_4:`, `scene110_ch9_4:`, `scene111_ch9_4:` — перед
  overlay соответствующих сцен (`_109`, `_110`, `_111`). В начале каждого — по два условия:
  `if ch9_move_state == N-1: return` (конец предыдущей сцены при side trip —
  совпадает с `MAPDEST move()` → возврат в 9_1) и
  `if ch9_move_state == "doneN": jump <начало следующей сцены>`
  (основная линия пропускает уже сыгранную сцену).
- Новый лейбл `scene111_end_ch9_4:` после финального `$ fade_fx("flblack")`
  и перед `jump ch10`. В начале: `if ch9_move_state == 3: return` (конец сцены
  0111 при side trip); дальше без изменений `jump ch10`.
- Все ветки `menu`, `choice_result`, `update_sympathy`, `tndl`, `voice`,
  `show_sprites`, `*_fx`, overlay K=108..111, EN/RU-строки — без правок.
- Обновлён только комментарий в шапке файла (было «empty pass-through»).

### Состояние `ch9_move_state`
`None` — инициализация до карты; `0..3` — выбранная сцена играет как side trip;
`"done0"…"done3"` — сцена уже сыграна, основная линия её пропускает.
Сброс в `"doneN"` происходит в обёртке сразу после `return` из сцены, то есть
ровно в конце выбранной сцены. Переменная не конфликтует с эталонными
`ch3_move_chosen` / `ch5_move_chosen` / `ch8_move_state`.

## 3. RECHECK — трассировка потоков

Статический анализ CFG с учётом состояния флага
(`.tmp/opencode/reach_s11_ch9.py`, все 4 файла главы 9, entry `ch9`):

| Выбор карты | Путь side trip | Возврат | Продолжение основной линии |
|---|---|---|---|
| 0 ダンスホール | `dance_hall_ch9_1` → `ch9_move_00` → `scene108_ch9_4` → menu → `scene109_ch9_4` | `return` из `scene109_ch9_4` | 108 пропускается → 109→110→111 → `ch10` |
| 1 休憩室 | `lounge_a_ch9_1` → `ch9_move_01` → `scene109_ch9_4` → menu → `scene110_ch9_4` | `return` из `scene110_ch9_4` | 108 играет → 109 пропускается → 110→111 → `ch10` |
| 2 休憩室 | `lounge_b_ch9_1` → `ch9_move_02` → `scene110_ch9_4` → menu → `scene111_ch9_4` | `return` из `scene111_ch9_4` | 108→109 играют → 110 пропускается → 111 → `ch10` |
| 3 廊下 | `corridor_ch9_1` → `ch9_move_03` → `scene111_ch9_4` → menu → `scene111_end_ch9_4` | `return` из `scene111_end_ch9_4` | 108→109→110 играют → 111 пропускается → `ch10` |

При любом выборе каждая из сцен 108–111 звучит ровно один раз; все `menu`
главы 9 и все ветвления `if/elif/else` достижимы; Lights out веток нет.

Контроль детектора дублей: тот же CFG-скрипт с выключенной обработкой
условий `ch9_move_state == ...` (`.tmp/opencode/reach_s11_ch9_control.py`)
даёт 9250–190528 дублей → проверка действительно чувствительна к пропуску.

## 4. Проверки

| Проверка | Результат |
|---|---|
| `python3 TOOLS/check_project.py --no-report` | `RESULT: OK`, errors=0 warnings=3 info=5; labels=269, overlayK=111, strings=5743, voices=4463 |
| `python3 TOOLS/check_renpy_syntax.py --chapter 9 --no-report` | **OK — проблем не найдено** |
| `RENPY_SIMPLE_EXCEPTIONS=1 SDL_AUDIODRIVER=dummy xvfb-run -a renpy /workspace/RENPY_GAME compile` | **rc=0** |
| CFG-достижимость (`.tmp/opencode/reach_s11_ch9.py`) | **367/367** уникальных голосов достижимо при каждом из 4 выборов и при обходе всех целей; missing=0; **duplicates=0** |
| Голоса по частям 9_1/9_4 | 94 / 90, без изменений; всего по главе 367 (367 уникальных id) |
| Метки | 9_1: 6→10 (+4 обёртки), 9_4: 5→10 (+5 границ сцен); дублей `_call_overlay_screen_K` в 9_1/9_4 нет |
| `git diff` по двум файлам | только комментарии и управляющие операторы (`if`/`jump`/`call`/`return`/`$ ch9_move_state`) и 4 удалённых `$ fade_fx("flblack")` из пустых заглушек; ни одной EN/RU-строки, `voice`, `old/new`, тега, BGM не изменено |

## 5. RECORD / PROVISIONAL / вопросы

- **ACCEPTABLE ADAPTATION:** в отличие от эталонов ch3/ch5, где выбранная сцена
  повторяется на основной линии, здесь по заданию введён пропуск уже сыгранной
  сцены. Это не меняет JA-канон (сцены-адресаты — те же страницы Basic Line)
  и не теряет ни одного голоса.
- `PROVISIONAL`: символические имена `bk4a_m00.KS … m03.KS` соответствуют
  локациям 108–111 по порядку JA `moveadd`; фон/CG-ассеты адресатов в
  справочнике id не заполнены — конкретные `filename` не подставлялись.
- `???`: нет. Вопрос S9 «LEAD FIX REQUIRED» закрыт этой правкой.
- Runtime/functional QA (прохождение четырёх веток в движке) не запускался:
  в задании требовались статические проверки, reachability и compile.
- Коммит не создан по прямому запрету задания.
