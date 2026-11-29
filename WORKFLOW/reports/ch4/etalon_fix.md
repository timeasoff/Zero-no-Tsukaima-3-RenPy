# Глава 4 — исправление 2 FAIL из `etalon_verify.md` (подзадача S8)

Дата: 2026-11-29. Задача: `T20261129-222944-425e`, подзадача S8.
Режим: правка только трёх скриптов части `RENPY_GAME/game/chapters/4/script-ch4_{1,2,3}.rpy`.
EN/RU-строки, `voice`, `old/new`, `tl/`, `characters`, файлы `define`, манифест,
`log.md`, `task_board.json` — не трогались. Коммитов и удалений нет; интернет не использовался.

Основание: `WORKFLOW/reports/ch4/etalon_verify.md`, строки 60/66 (FAIL №7 и №13),
находки F1 / F2a / F2b. JA-источник:
`SOURCE/decoded_resourses/text/chapters/chapter_04_scenes0034-0045.txt`,
точные аргументы — `events_full` той же главы.

## 1. Что исправлено

### F1 — `shake_fx` для `[VIBRATE vibrate(3)]` (JA 1592)

- **DETECT/INVESTIGATE**: `ch4_3` имел 5 `shake_fx` против 6 `vibrate` в JA;
  в JA 1588–1593 подряд идут `EVENT_CG BGA30C`, `SE seb17`, `BG stage`,
  `VIBRATE vibrate(3)`, `BG stage`.
- **COMPARE**: `PORT_ETALON_RETROFIT.md` п.2 / `fx_effects.md`: `[VIBRATE]` →
  `shake_fx(strength=N)`; `blow_fx()` — удар по `[SE]`, а не тряска.
- **CLASSIFY**: ERROR. **DISPOSITION**: FIXED.
- **EDIT**: `script-ch4_3.rpy:723` (было 720) — второй `$ blow_fx()` заменён на
  `$ shake_fx(strength=3)  # JA vibrate(3)`. Первый `blow_fx()` (JA seb17) сохранён.
- **RECHECK**: 6 `shake_fx`, 1 `blow_fx`, 12 `play sound`, 5 `hit_fx`
  = 18 звуковых операторов, как в verify. Порядок `fx→sprites→voice→реплика` не нарушен.

### F2a — гейт результата первого выбора на стыке `ch4_1 → ch4_2`

- **DETECT/INVESTIGATE**: `ch4_1:483` → `jump ch4_2` с `choice_result == "a"`;
  в `ch4_2` была цепочка `if choice_result == "b": … else:` → «a» попадало в `*sel1_3`.
- **COMPARE**: `menu_and_sympathy.md`: ветки взаимоисключающи; `*sel1_1` (JA 574–607)
  уже отыграна в `ch4_1`, `*sel_join` начинается на JA 670+.
- **CLASSIFY**: ERROR. **DISPOSITION**: FIXED.
- **EDIT**: `script-ch4_2.rpy:16–22` — перед веткой «b» добавлен гейт:

  ```renpy
  if choice_result == "a":
      pass
  elif choice_result == "b":
      …                       # *sel1_2
  else:
      …                       # *sel1_3 (только «c»)
  ```

- **RECHECK**: при «a» играют только голоса ветки `*sel1_1` (14933…14939) в `ch4_1`
  и общая часть JA 670+; реплики `*sel1_3` (14940…14945) не повторяются.

### F2b — гейт `*sel1_3` второго выбора на стыке `ch4_2 → ch4_3`

- **DETECT/INVESTIGATE**: `ch4_2:398/408` обрабатывают «a»/«b», затем безусловный
  `jump ch4_3`; `choice_result` не сбрасывается до второго меню (`ch4_2:390`).
  По `events_full:3285` и `:3325` ветки «a»/«b» уходят в `goto(*sel_join)`,
  который объявлен в `events_full:3389` (JA 1028); `*sel1_3` — это JA 1011–1027,
  голоса 14980/7088/14981/7089/14982.
- **COMPARE**: `etalon_verify.md` F2b RECHECK требует, чтобы при «a»/«b» эти
  пять голосов не играли, а общая часть играла. Блок `ch4_3:16–54` в отчёте
  проверки указан приблизительно: JA 1028–1040 (голоса 7090/14983/7091/14984)
  уже принадлежит `*sel_join`, поэтому гейт поставлен только на JA 1011–1027.
- **CLASSIFY**: ERROR. **DISPOSITION**: FIXED.
- **EDIT**: `script-ch4_3.rpy:17–41` — ветка `*sel1_3` обёрнута в
  `if choice_result == "c":`. Join-реплики (`ch4.l_044` / `ch4.s_043` /
  `ch4.l_045` / `ch4.s_044`), `【移動】`, `jump ch4_3_s40` и все последующие
  сцены остаются безусловными и доступны всем трём вариантам выбора.
  Переходы `ch4_2 → ch4_3 → ch4_4 → ch5` сохранены.
- **RECHECK**: при «a»/«b» голоса 14980/7088/14981/7089/14982 не играют;
  при «c» играют, затем общая часть. Третье меню (`ch4_3:351`) по-прежнему
  сбрасывает `choice_result` и разводит собственные ветки a/b/c — конфликта нет.

## 2. Границы правки

Изменены два файла: `script-ch4_2.rpy` — 1 гейт; `script-ch4_3.rpy` — 1 гейт + 1 FX.
`script-ch4_1.rpy` прочитан, но правок не потребовал.
Все EN/RU-диалоги, мысли, метки `{#…}`, строки `voice`, пары `old/new`, `tl/*`,
`characters`, манифест голосов, `log.md` и доска задач остались побайтово прежними.

## 3. Проверки (после правки)

| Проверка | Результат |
|---|---|
| `python TOOLS/check_project.py` | `RESULT: OK` (errors=0, warnings=3, info=5 — как до правки) |
| `python TOOLS/check_renpy_syntax.py --chapter 4` | `OK — проблем не найдено` |
| `python TOOLS/renpy_gui_smoke.py compile` | `rc=0, parse_errors=0` |
| Голоса по частям | 134 / 101 / 130 / 107 = **472/472** |
| Последовательность id по `voice_id_map.csv` | **exact id sequence match: True** (`S4_verify.py`) |
| `shake_fx` / `blow_fx` / `play sound` / `hit_fx` в главе 4 | 6 / 1 / 12 / 5 |
| Уникальность `label`, `overlay K` | без изменений (193 / 58) |

## 4. Что осталось вне объёма S8

CANDIDATE-находки `etalon_verify.md` не трогались и требуют решения владельца:
F3 (выражение JA 606), F4 (`ev32`/`ev32a`), F5 (два `stop music`).
По ним статусы из отчёта проверки сохраняются: `???` / `PRESERVED — FUNCTIONAL`.

## 5. Итог

Оба FAIL (№7 и №13) закрыты; контрольные числа голоса/звука совпадают с JA.
Три CANDIDATE остаются открытыми, но не блокируют часть.
