# Глава 5 — НЕЗАВИСИМАЯ проверка соответствия порта эталону `renpy-examples`

Дата: 2026-11-29. Подзадача S5 задачи T20261129-222944-425e.
Режим: **только чтение + отчёт**. Скрипты, `tl/`, отчёты других подзадач, доска задач не изменялись;
коммиты не делались, интернет не использовался.

## 0. Что прочитано (полностью)

- `.agents/skills/renpy-examples/SKILL.md`
- все 9 `references/*.md` (`fx_effects`, `audio_and_doors`, `overlay_screen`,
  `sprites_and_voice`, `menu_and_sympathy`, `sympathy_and_tundere`, `labels_and_jumps`,
  `sprite_choice`, `portrait_choice`), плюс оба `README.md`
- все 12 `full_port/ZnT1/script-ch*.rpy` (`ch0`, `ch1_1`…`ch1_10`)
- `WORKFLOW/reports/PORT_ETALON_RETROFIT.md`, `WORKFLOW/reports/ch5/etalon.md`
- объект: `RENPY_GAME/game/chapters/5/script-ch5_{1,2,3,4}.rpy`
- JA: `SOURCE/decoded_resourses/text/chapters/chapter_05_scenes0046-0057.txt` (1915 строк)
- события: `SOURCE/decoded_resourses/text/events_full/chapter_05_scenes0046-0057.txt` (6800 строк)
- для сверки сигнатур: `scripts/features/sympathy.rpy` (`update_sympathy`, `tndl`),
  `chapters/6/script-ch6_1.rpy`

## 1. Контрольные числа (JA → порт)

| Метрика | JA (по частям 1/2/3/4) | Порт (1/2/3/4) | Итог |
|---|---|---|---|
| `[voice N]` / `voice "..."` | 100/140/122/119 = **481** | 100/140/122/119 = **481** | совпало, 1:1 по порядку |
| `[TITLE]` / `overlay_screen` | 2/3/4/3 = **12** | 2/3/4/3 = **12** | K=47…58, дублей в проекте нет |
| `[SPRITE]` / `show_sprites(...)` | 43/64/74/86 = **267** (None×8) | 43/64/74/86 = **267** (None×8) | совпало |
| BG/EVENT_CG/LAYER-image → fx | 10/15/14/11 fade + CG | **49** fade, **1** dissolve, **1** flash | совпало с etalon.md |
| `[VIBRATE]` / `shake_fx` | 2/3/4/2 = **11** | 2/3/4/2 = **11** | совпало |
| `[SE se play=…]` / звук | 5/4/3/2 = **14** | play sound 9 + hit 3 + blow 2 = **14** | совпало |
| `[SE se stop=true]` / `stop sound` | 7/7/6/6 = **26** | 6/7/7/5 = **25** | расхождение −1, см. C3 |
| `[BGM … play=]` / музыка | 2/4/6/3 = **15** | `new_music` 14 + `play music` 1 = **15** | совпало |
| `[BGM … stop=2000\|500]` / `stop music` | 12+3 = **15** (stop=0 ×15 поглощены `new_music`) | 12 × `fadeout 2.0` + 3 × `fadeout 0.5` = **15** | совпало |
| `【好感度】` (все) / симпатия+tndl | 40 = 22 simpa + 18 tundere | `update_sympathy` 22 + `tndl` 18 (+ reset) | совпало |
| `【選択肢】` / `menu:` | 21 вариант = 7選択肢 | **7** menu + `$ choice_result` + ветки | совпало |
| `【移動】` / `sprite_choice` | 4 (610–613) | 1 вызов, 4 цели `ch5_2_map_00…03` | совпало |
| `【デート】` / `portrait_choice` | 0 | 0 | корректно |

Все символические имена ассетов в порте (`flblack`, `stage`, `ERROR`, `ev32`, `ev32a`,
`flwhite`, `bgm*`, `seb*`) присутствуют в JA-строке; ни одного выдуманного `tN` или имени
«на глазок» не найдено.

## 2. Таблица PASS / FAIL / CANDIDATE

| № | Проверка | Статус | Доказательство |
|---|---|---|---|
| 1 | voice count/порядок | **PASS** | 481 = 481, по частям 100/140/122/119; 2 мнимых расхождения (голос 15112 — мысль сайто → `th`/`ch5_s_023`; 4487 — `？？？` до раскрытия → `il`) опровергнуты чтением JA 193–204 и 1681 |
| 2 | `[SPRITE]` → `show_sprites` / `None` | **PASS** | 267 вызовов, `None` ×8 (5_3 ×4, 5_4 ×4), теги из JA |
| 3 | `[BG]`/`[EVENT_CG]`/`[LAYER image]` → `fade_fx`/`dissolve_fx` + `type="cg"` | **PASS** | 49 fade; CG: `ERROR`×2 + `ev32` — `fade_fx(..., type="cg")`, `ev32a` — `dissolve_fx(..., type="cg")`; первый CG покрывающий (после спрайтов); `flwhite` → `flash_fx("flwhite", duration=1)` |
| 4 | `[VIBRATE]` → `shake_fx` | **PASS** | 11 вызовов, `strength` 1/2 по JA |
| 5 | `[SE]` → `play sound` / `hit_fx` / `blow_fx` | **PASS** | 9 + 3 (`seb20`) + 2 (`seb26`); 3 `hit_fx` и 2 `blow_fx` распределены 0/1/0/2 и 0/1/1/0; алиасы `sebNN` PROVISIONAL, как разрешено |
| 6 | `[BGM]` → `new_music` / `stop music` | **PASS** | 15 plays (14 `new_music` + `play music bgma20`), 15 stops с точными `fadeout 2.0`/`0.5`; `stop=0` поглощены сменой трека |
| 7 | `[TITLE]` → `overlay_screen`, уникальный K | **PASS** | 12 титров ↔ 12 вызовов; `from _call_overlay_screen_47…58`, дублей по всему проекту нет (58 вызовов, `Counter` без дублей) |
| 8 | `【選択肢】` → `menu:` + результат | **PASS** | 7 меню (1/2/1/3), перед каждым короткая реплика, `$ choice_result` и отдельные ветки `jump`, симпатия меняется на ветке |
| 9 | `【好感度】` → `update_sympathy` | **PASS** | 22 вызова; значения/ключи сверены с events_full: `riz→louise`, `anl→henrietta`, `tef→tiffania`, `syl→sylphid` (433–465 `sympathy.rpy` unknown-key безопасен) |
| 10 | `ツンデレパラメータ` → `tndl` | **FAIL** | 18 вызовов по числу, но **один в неверной ветке** — см. F1 |
| 11 | `【移動】` (54–57) → `sprite_choice` с return-целями | **PASS** | 4 цели `ch5_2_map_00…03` заканчиваются `return`; флаг `ch5_move_chosen` + переход после вызова — прямо разрешено заданием; все 4 целевых лейбла существуют; 0→`ch5_3_map_00`, 2→`ch5_4_map_02`, 3→`ch5_4_map_03`, 1→`ch5_3` (PROVISIONAL) |
| 12 | Концы частей → `jump ch5_<M+1>`, конец → `jump ch6` | **PASS** | 5_1→`ch5_2`, 5_2→`ch5_3`, 5_4→`ch6`; 5_3→`ch5_4_54_join` (вперёд в 5_4, см. C2); стаб `label ch6: return` есть в `chapters/6/script-ch6_1.rpy` — допустимо по заданию |
| 13 | Порядок fx → sprites → voice → реплика | **PASS** | 481 строка `voice` идёт непосредственно перед репликой (0 нарушений); 0 блоков «спрайт → fx» перед одним voice; CG стоит до спрайтов |
| 14 | Незарегистрированные сущности / PROVISIONAL | **PASS** | `ERROR` (JA-плейслолдер), `flwhite`, `flblack`, `stage`, `ev32/ev32a`, `bgm*`, `seb*`, теги спрайтов — все помечены PROVISIONAL в etalon.md §4; новых `define`/алиасов не создавалось |

**Итого: PASS = 13, FAIL = 1, CANDIDATE = 3.**

## 3. Находки (classification → investigation → disposition)

### F1 — `tndl(80)` поставлен в не ту ветку сцены 0054 (часть 5_3)

- **Detection:** `script-ch5_3.rpy:411–424`: в `label ch5_3_54_help` (ветка 1 «俺も手伝おう»)
  есть `$ update_sympathy(10, char_key="louise")`, но нет `$ tndl(80)`; зато `$ tndl(80)`
  стоит в `label ch5_3_54_cheer` (ветка 2 «ルイズ達を応援しよう») на строке 424.
- **Investigation:** JA 1389–1393: ветка 1 = `[voice 15237]`, `【好感度】riz +`,
  `【好感度】tundere 80`, `→ next scene 54`. JA 1394–1405: ветка 2 = 4 реплики,
  **ни одного `【好感度】`**. `events_full` 4992 `label *sel1_1` → 5003 `f.like_riz+=10`,
  5007 `ツンデレパラメータ(param="80")`, 5010 `goto *sel_join`; 5011 `label *sel1_2` …
  5062 — LIKE-событий нет. Комментарий в порте (строки 415–416) сам говорит,
  что tundere 80 относится к ветке 1, но вызов стоит в ветке 2.
- **Classification:** `ERROR` (смысл JA нарушен: шкала tundere меняется в ветке, где
  источник её не меняет, и не меняется в ветке, где источник её меняет).
- **Disposition:** `FIX_REQUIRED` (в объём S5 входила только проверка — правка не делалась).
  Требуется: убрать `$ tndl(80)` из `ch5_3_54_cheer` (строкa 424) и поставить
  `$ tndl(80)` в `ch5_3_54_help` после `$ update_sympathy(10, char_key="louise")`
  (строкa 417), до `jump ch5_3_54_join`. Остальные 17 tndl-вызовов по знакам и веткам
  сверены с `events_full` и верны.

### C1 — `stop sound`: 26 событий JA против 25 вызовов порта

- **Detection:** JA `[SE se stop=true]` ×26 (7/7/6/6); порт `stop sound` ×25 (6/7/7/5).
- **Investigation:** граничные stop-события перенесены в начало следующей части
  (например JA 376–377 → `script-ch5_2.rpy:15–16`), поэтому распределение сдвинуто;
  последнее событие JA 1907 (конец главы) не породило `stop sound` — в финале
  5_4 есть только `fade_fx("flblack")` + `stop music fadeout 2.0`.
- **Classification:** `CANDIDATE` (WARNING: возможный хвост звука при переходе в ch6;
  на счётчики etalon.md не влияет).
- **Disposition:** `PRESERVED — FUNCTIONAL` / `???` — оставить как есть или добавить
  `stop sound` перед `jump ch6`; решение человека, в S5 не правилось.

### C2 — конец 5_3: `jump ch5_4_54_join` вместо буквального `jump ch5_4`

- **Detection:** последний исполняемый оператор `script-ch5_3.rpy` — `jump ch5_4_54_join`
  (строка 451); требование эталона — `jump ch5_<M+1>`.
- **Investigation:** лейбл `ch5_4_54_join` живёт в `script-ch5_4.rpy:39`; переход
  фактически входит в часть 5_4. Ветка 3 (`ch5_3_54_pass`) тоже делает `jump ch5_4`.
  etalon.md §3 фиксирует это как сознательный S4-fix (`PRESERVED — FUNCTIONAL`).
- **Classification:** `CANDIDATE` (WARNING: небуквальный путь перехода).
- **Disposition:** `PRESERVED — FUNCTIONAL` — рабочий порт сохраняем, менять цепочку
  5_3→5_4 только по решению человека; в S5 не правилось.

### C3 — устаревшие комментарии в шапках частей

- **Detection:** `script-ch5_1.rpy:10` «script-ch5_2.rpy is a STUB to be replaced by part 5_2»
  (5_2 уже полностью портирована); `script-ch5_4.rpy:8` «End of chapter -> jump project_entry»
  (фактически `jump ch6`); etalon.md:69 говорит, что стаб `label ch6: return` добавлен
  «в конце script-ch5_4.rpy», а он лежит в `chapters/6/script-ch6_1.rpy`.
- **Investigation:** исполняемый код соответствует эталону; расходятся только комментарии
  и описание расположения стаба (стаб в допустимом по заданию месте, E7 не ломается).
- **Classification:** `CANDIDATE` (INFO/WARNING, документация).
- **Disposition:** `ACCEPTABLE ADAPTATION` — на игру не влияет; предложить обновить
  комментарии отдельной порцией; в S5 не правилось.

## 4. Итог

Порт главы 5 соответствует конвенции `renpy-examples` по всем проверенным осям,
кроме **одной смысловой ошибки F1**: `$ tndl(80)` в части 5_3 стоит в ветке «応援»
(поддержка), тогда как JA/events_full относят её к ветке «手伝おう» (помощь).
Контрольные числа etalon.md
(481 голос, 267 спрайтов, 49 fade, 11 shake, 3 hit, 2 blow, 9 play sound, 15 stop music,
14 new_music + 1 play music, 18 tndl + reset, K=47…58) подтверждены независимо.
PROVISIONAL-имена согласны с разрешением задания; выдуманных `tN` нет.

Отчёт подготовлен без записи в файлы проекта, без коммита и без изменения доски задач.
**Статус раздела 4 — исторический (до исправления); фактическое состояние после RECHECK — раздел 5.**

## 5. RECHECK (после исправления S9)

Дата: 2026-11-29. Перечитаны: F1 (раздел 3), актуальный `script-ch5_3.rpy:410–438`,
JA 1385–1405, `events_full` 4990–5011. Повторно пересчитаны все голоса и все `tndl`.

### 5.1. Подтверждение закрытия F1

- **Было (F1):** `$ tndl(80)` в `ch5_3_54_cheer` (ветка 2), отсутствовал в `ch5_3_54_help` (ветка 1).
- **Стало:** `script-ch5_3.rpy:417–418` в `label ch5_3_54_help` — `$ update_sympathy(10, char_key="louise")`,
  за ним сразу `$ tndl(80)`, перед `jump ch5_3_54_join` (events_full 5010 `goto *sel_join`).
  В `label ch5_3_54_cheer` (строки 423–438) вызова `tndl` больше нет.
- **Сверка с каноном:** JA 1389–1390 (ветка 1 «俺も手伝おう») → 1391 `【好感度】riz +`,
  1392 `【好感度】tundere 80`, 1393 `→ next scene 54`; `events_full` 4992 `label *sel1_1`,
  5003 `f.like_riz+=10`, 5007 `ツンデレパラメータ(param="80")`, 5010 `goto *sel_join`.
  JA 1394–1405 (ветка 2 «ルイズ達を応援しよう») и `events_full` 5011–5062 LIKE-событий не содержат.
- **Classification:** `ERROR` (F1) → **CLOSED / FIXED**.
- **Disposition:** `FIXED` - подтверждено: знак `+80` и ветка соответствуют JA и events_full;
  ложное срабатывание в ветке 2 устранено.

### 5.2. Незатронутое (контроль повторно)

| Метрика | До RECHECK | После RECHECK | Статус |
|---|---|---|---|
| Голоса `voice "…"` по частям | 100/140/122/119 = 481 | 100/140/122/119 = 481 | PASS, не тронуты |
| `tndl` по частям (включая reset) | 3/6/1/9 = 19 | 3/6/1/9 = 19 | PASS, число не изменилось (перенос, не добавление) |
| Остальные 17 `tndl` (лейбл, знак) | см. раздел 3 / §2 отчёта | 5_1 −80/+80; 5_2 −80/−80/+80/−80/+80/−80; 5_4 −80/−80/+80/−80/−80/−80/+80/−80/+80 | PASS, побайтово те же позиции и знаки |
| C1 / C2 / C3 | 3 CANDIDATE | без изменений | остаются открытыми, решение человека |

### 5.3. Итог RECHECK

**PASS = 14, FAIL = 0, CANDIDATE = 3.** Проверка №10 (`ツンデレパラメータ → tndl`) переведена
из FAIL в PASS. Порт главы 5 соответствует конвенции `renpy-examples` по всем 14 проверенным
осям; три CANDIDATE (C1, C2, C3) носят информационный/функционально-совместимый характер и
требуют решения человека, но не блокируют приёмку. Скрипты, `tl/`, доска и журнал этим
аудитором не изменялись; коммитов не делалось.
