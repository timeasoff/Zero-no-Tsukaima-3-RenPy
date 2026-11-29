# Глава 5 — исправление FAIL и WARNING аудита v3 (etalon_audit3.md)

- Задача: `T20261129-232834-e3bf/S9`, дата 2026-11-30, foreground.
- Режим: правка **только** `RENPY_GAME/game/chapters/5/script-ch5_{1,2,3,4}.rpy`.
  EN/RU-строки, voice, `old/new`, `tl/`, `characters.rpy`, `definitions.rpy`,
  манифест, `log.md`, `task_board.json`, отчёты аудита — не трогались.
  Удалений, коммитов, интернета не было.

## F1 (❌ ERROR) — утечка ветки после `$ sprite_choice(...)`

- **DETECT:** `etalon_audit3.md` §3 F1: в `script-ch5_2.rpy` после `sprite_choice`
  стоял диспетчер из четырёх `if ch5_move_chosen == N: jump …`; запасной
  `jump ch5_2_s49` был недостижим, сцены 0049/0050 (85 голосов) выпадали.
- **INVESTIGATE:** прочитаны JA `chapter_05_scenes0046-0057.txt:610–613` (четыре
  `【移動】`), `events_full` той же главы: `2201` —
  `moveinit(count="2", back="BGC20A", storage="BK2B_03")`, `2202–2205` —
  `moveadd`, `2206` — `move()`, `2208` — `DECL label(page="BK2B_03")` =
  начало сцены 0049; адресаты заканчиваются `MAPDEST move()`
  (`5419`, `5965`, `6546`, `6800`) → возврат на `BK2B_03`.
  Эталон: `renpy-examples/references/sprite_choice.md` и порты ch1/ch3 —
  `renpy.call(target)`, целевой лейбль заканчивается `return`, основной поток
  продолжается со следующей строки.
- **COMPARE:** старый диспетчер подменял основной поток; по source после side trip
  управление возвращается в сцену 0049.
- **CLASSIFY / DECIDE:** `ERROR` → `FIXED`.

### EDIT

1. `script-ch5_2.rpy`: диспетчер `if ch5_move_chosen == 0..3: jump …` удалён;
   после `$ sprite_choice([...])` идёт `jump ch5_2_s49` (основная линия
   0049 → 0050 → `ch5_3` → `ch5_4` → `jump ch6`).
2. `script-ch5_2.rpy`: целевые лейблы `ch5_2_map_00..03` теперь вызывают
   `call ch5_move_NN from _call_ch5_move_NN` + `return`. Добавлены обёртки
   `ch5_move_00..03`, каждая вызывает сцену-адресат через
   `call … from _call_ch5_move_NN_scene` + `return`:
   - `00` (生徒会室) → `ch5_3_map_00` (сцена 0054);
   - `01` (商店街) → `ch5_3` (сцена 0051) — **PROVISIONAL**, JA говорит
     `scene ?`, события `BK2B_M01` нет;
   - `02` (学校前) → `ch5_4_map_02` (сцена 0056);
   - `03` (駅前) → `ch5_4_map_03` (сцена 0057).
3. В концах сцен-адресатов добавлен ранний возврат по образцу ch3
   (`if ch5_move_chosen is not None: $ ch5_move_chosen = None; return`):
   `script-ch5_3.rpy` — конец сцены 0051 перед `jump ch5_3_s52`;
   `script-ch5_4.rpy` — концы сцен 0054 (`ch5_4_54_join` перед `jump ch5_4_s55`),
   0056 (перед `jump ch5_4_map_03`) и 0057 (перед `jump ch6`).
   Это реализует `MAPDEST move()` → BK2B_03 и не даёт side trip уйти в конец
   главы. На основной линии `ch5_move_chosen` равен `None`, поэтому все
   переходы работают как раньше.

- **RECHECK:** см. «Проверки»: все 481 голосов достижимы, сцены 0049/0050
  теперь на основной линии при любом выборе.

## F2 (⚠️ WARNING) — служебные флаги в PROVISIONAL-тегах спрайтов

- **DETECT / INVESTIGATE:** `etalon_audit3.md` §2: из 259 тегов 40 несут
  `出/左/右/中央`; по `AGENTS.md` §6 и `PORT_ETALON_RETROFIT.md` эти токены
  служебные/позиционные и в PROVISIONAL-теге недопустимы.
- **CLASSIFY / DECIDE:** `WARNING` → `FIXED` (удалить только служебные токены,
  сохранить структуру вызовов и порядок описательных флагов JA).
- **EDIT:** 40 строк изменены скриптом `.tmp/opencode/s9_strip_tags.py`:
  из строковых тегов `show_sprites` удалены токены `出`, `消去`, `左`, `右`,
  `中央`; остались `tagname` (латинский код из `characters.rpy`) и описательные
  флаги в порядке JA. Примеры:
  `l 出 平常 ポーズＡ 中央 貴族服` → `l 平常 ポーズＡ 貴族服`;
  `h 学生服 出 平常 ポーズＡ 右` → `h 学生服 平常 ポーズＡ`;
  `l 出 左` → `l` (только tagname).
  Распределение: 3 / 6 / 14 / 17 строк в частях 5_1 / 5_2 / 5_3 / 5_4.
- **RECHECK:** 0 служебных токенов; 259 тегированных вызовов + 8 `None`
  (без изменений), все 259 остаются `PROVISIONAL` по правилу `AGENTS.md` §6.

## Проверки

| Проверка | Результат |
|---|---|
| CFG-достижимость, 4 файла главы 5 (`.tmp/opencode/reach_s9.py`) | 481 voice-строк, **481 уникальных reachable**, 0 unreachable |
| Trace по каждому из 4 выборов (`.tmp/opencode/s9_trace.py`) | все 4 выбора reaching `ch5_2_s49`; union = **481/481**, пропусков нет |
| Дубли voice-строк в скриптах | 0 (`481` строк = `481` уникальный id) |
| Голоса по частям | 100 / 140 / 122 / 119 = 481 (без изменений) |
| Служебные токены `出/消去/左/右/中央` в `show_sprites` | **0** (было 40) |
| `python TOOLS/check_project.py --no-report` | `errors=0 warnings=3 info=5`, **RESULT: OK** |
| `python TOOLS/check_renpy_syntax.py --chapter 5 --no-report` | **OK — проблем не найдено** |
| `RENPY_SIMPLE_EXCEPTIONS=1 SDL_AUDIODRIVER=dummy xvfb-run -a renpy /workspace/RENPY_GAME compile` | **rc=0** |

## Осталось / вопросы

- **PROVISIONAL:** `BK2B_M01` (商店街) → сцена 0051 взята как fall-back: JA прямо
  указывает `scene ?`, отдельного `DECL label(page="BK2B_M01")` в events_full нет.
  Требуется решение человека, если будет найдена реальная сцена адресата.
- Side trip по образцу ch1/ch3 **проигрывает выбранную сцену повторно** на
  основной линии (49/32/40/16 голосов для выборов 0..3). Это свойство эталона
  ch3 и источника: сцены-адресаты — те же страницы, что идут Basic Line;
  флага пропуска в events_full нет. Уникальных голосов при этом 481/481,
  дублей voice-строк в скриптах нет.
- Заголовки `script-ch5_{1..4}.rpy` по-прежнему говорят «not ported» (F5 аудита)
  — вне объёма этой правки, не менялись.
- Алиасы `seb20`/`seb26` (F3) и символические имена BGM/CG (F4) — без изменений,
  PROVISIONAL.
- Вопросов, блокирующих закрытие задачи, нет.
