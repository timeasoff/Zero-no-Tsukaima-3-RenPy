# Исправление E1 аудита S4 (глава 4)

- Задача: `T20261129-230139-69d7`, субагент S8
- Дата: 2026-11-29
- Источник находки: `WORKFLOW/reports/ch4/etalon_audit2.md`, раздел 12 E1
- Изменённый файл: `RENPY_GAME/game/chapters/4/script-ch4_3.rpy`

## Обоснование (JA / events_full)

JA `chapter_04_scenes0034-0045.txt`, строка 1309:

```text
サイト：タバサ！
そのカギを賭けて俺と勝負だ！
  【好感度】tav +
  【好感度】tundere -80
→ next scene 40
```

`events_full`, ветка `*sel1_2` (events 4318–4322):

```text
LIKE eval(exp="f.like_tav+=10")
LIKE 好感度(action="up", name="tav")
LIKE ツンデレパラメータ(param="-80")
```

Соседняя ветка `*sel1_3` (JA 1324–1325 / events 4364–4368) содержит
`f.like_tav-=10` и `ツンデレパラメータ(param="80")`.

Вывод: `tndl(-80)` принадлежит ветке `b` третьего выбора и должен стоять сразу после
`$ update_sympathy(10, char_key="tabitha")`. В ветке `c` допустим только `tndl(80)`.

## Правка

Перемещена ровно одна строка `$ tndl(-80)  # JA ツンデレパラメータ`:

- добавлена в `elif choice_result == "b":` после `$ update_sympathy(10, char_key="tabitha")`;
- удалена из `else:` (ветка `c`), где стояла перед `$ show_sprites(("e 2", "s 2"))`.

`git diff` содержит только эти две строки (одно перемещение). Комментарии, EN/RU-строки,
`voice`, `old/new`, `tl/`, остальные `tndl`/`update_sympathy`, BGM/SE/FX не изменены.

## RECHECK

- `tndl` в ветке `b` = `-80`, в ветке `c` = `+80`;
- всего вызовов `tndl` в главе 4: 14, последовательность значений
  `-80,+80,+80,-80,-80,+80,+80,-80,-80,+80,-80,+80,+80,-80` — как в JA/events;
- `update_sympathy`: 21, без изменений;
- транскрипции/манифест голосов: без изменений.

## Проверки

| Проверка | Результат |
|---|---|
| `check_project.py` | `RESULT: OK` (errors=0, warnings=3, info=5) |
| `check_renpy_syntax.py --chapter 4` | OK — проблем не найдено |
| `renpy_gui_smoke.py compile` | rc=0, parse_errors=0 |
| Голоса главы 4 | JA 472 / RPY 472 / уникальных 472 / без пары в манифесте 0 |

## Остальное

C1 (`stop music` 26/28), C2 (`ev32`/`ev32a`), C3 (no-op `f.tmp_bk2a_03`) — кандидаты
из аудита S4, статус `ACCEPTABLE ADAPTATION` / `PRESERVED — FUNCTIONAL`, в задачу S8
не входили и не трогались.

Новые `PROVISIONAL`/`???`: нет. Удалений и коммитов нет, сети нет.
