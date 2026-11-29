# Переделка главы 2 по эталону `renpy-examples` (S2 / T20261129-215422-8db5)

Дата: 2026-11-29. Объём: `script-ch2_1.rpy` … `script-ch2_4.rpy`.
Канон: `SOURCE/decoded_resourses/text/chapters/chapter_02_scenes0012-0021.txt` (строки 1–2088),
точные аргументы — `SOURCE/decoded_resourses/text/events_full/chapter_02_scenes0012-0021.txt`.

## 1. Что добавлено

| Оператор | Число | Источник в JA | Комментарий |
|---|---:|---|---|
| `$ fade_fx("flblack")` | 10 | `[LAYER blackbase image=flblack …]` на стыке сцен | картинка из JA, не «на глазок» |
| `$ fade_fx("ev28b", type="cg")` | 1 | `[EVENT_CG event image=ev28b]` (первый CG, строки 807/…) | первый CG после спрайтов — покрывающий fade |
| `$ dissolve_fx("ev28c"/"ev28b"/"ev28a", type="cg")` | 5 | остальные `[EVENT_CG event image=…]` (829, 837, 843, 901, 969) | та же CG-серия |
| `$ fade_fx("stage")` | 1 | `[BG stage image=stage]` (1599/1601) | единственная смена фона в главе |
| `$ show_sprites(...)` | 385 | `[SPRITE …]` (группы между репликами) | имена/атрибуты дословно из JA (`サイト`, `水着`, `ポーズＡ`, `疑念`, …) |
| `$ show_sprites(None)` | 13 | `allchar hide` / чёрная вставка / конец сцены и части | hide всех и scene-exit |
| `play sound seb37 / seb05 / seb02 / seb36` | 4 | `[SE se play=…]` (1069, 1325, 1597, 1702) | алиасы не объявлялись (запрет правки `definitions.rpy`) |
| `$ shake_fx(strength=1)` | 1 | `[VIBRATE vibrate(1)]` (1600) | вместе со сменой фона `stage` |
| `stop music fadeout 1.0 / 2.0` | 12 | `[BGM bgm stop=0/500/2000]` + `play=<символ>` | `tN` **не выдумывался** (см. §3) |
| `$ tndl(-80)` / `$ tndl(80)` | 7 / 7 | `LIKE ツンデレパラメータ(param="-80"/"80")` (14 событий) | отдельная шкала, не `update_sympathy` |

Порядок внутри реплики: `fx` → `show_sprites` → `voice` → реплика/мысль. Строки `voice`,
EN/RU-текст, `old/new` в `tl/`, `characters.rpy`, `definitions.rpy`, манифест, `log.md` и
`task_board.json` **не трогались**.

## 2. Структура и развилки

- `$ sprite_choice([…])` в `ch2_1` сохранён; все четыре target-лейбла теперь
  **заканчиваются `return`**. Маршрут к `BK1B_M02/M03` (сцены 20/21 в `ch2_4`) сохранён
  через `$ sprite_choice_result` и ветки сразу после вызова; `BK1B_M00/M01` остаются
  `PROVISIONAL` (в JA первый пункт — `scene ?`, второй — `scene 19`, но реальные
  лейблы не доказаны).
- scene-exit `show_sprites(None)` добавлен перед переходами между сценами и частями.
- `ch2_4` заканчивается `jump ch3` (лейбл `ch3` существует в `script-ch3_1.rpy`),
  а не `jump project_entry`.
- Новых `label` и новых `from _call_overlay_screen_K` не добавлено: K=13…22 уникальны,
  `check_project` → E1/E2 чисто.
- Повторные проходы по `menu:`/`update_sympathy` не изменялись: значения симпатии
  остаются каноническими по `events_full`.

## 3. Не портировано / PROVISIONAL

| Сущность | Решение |
|---|---|
| BGM `bgmb26`, `bgma12`, `bgma02`, `bgma01`, `bgmb24`, `bgmb02`, `bgm07`, `bgm05`, `bgmb11`, `bgm04` | числового `K` в `events_full` нет; `t{K-1}` не выводился, выставлен только `stop music fadeout` — PROVISIONAL, вопрос человеку |
| SE `seb37`, `seb05`, `seb02`, `seb36` | символические id из JA; алиас в `definitions.rpy` не добавлялся (запрет S2) — PROVISIONAL |
| Имена спрайтов (`サイト 水着 ポーズＢ`, `エレオノール 平常 …`, `ルイズ …`) и `flblack`/`stage`/`ev28*` | взяты дословно из JA; соответствие реальным файлам в `image_id_map.csv` не доказано — PROVISIONAL |
| `flash_fx`, `hit_fx`, `blow_fx`, `new_music` | в JA главы 2 нет `[LAYER white]`, ударных/взрывных `[SE]` и числового BGM `K`; вызовы **не изобретались**. `flash_fx` не подменял `fade_fx("flblack")`; ударной является только тряска `[VIBRATE]` → `shake_fx` |
| `[LAYER …] opacity/time`, `[TRANS]`, `[SE se stop]`, `[EVENT_CG event hide]`, `[BG stage hide]` | точечные параметры анимации не копируются (AGENTS.md §6); `hide`CG/фона реализован чёрной вставкой `fade_fx("flblack")` и `show_sprites(None)` |
| MOVIE/COFFEE/item/battle*/waitAction/… | в границах главы не встречаются либо не портируются по AGENTS.md §6 |
| Пустые `？？？` реплики | EN/RU-текст не менялся; вопрос `disp=？？？` vs `name=ルイズ` остаётся открытым из ч2/1.md |

## 4. Проверки

- `python TOOLS/check_project.py` → `RESULT: OK` (errors=0, warnings=3, info=5).
- `python TOOLS/check_renpy_syntax.py --chapter 2` → `OK — проблем не найдено`.
- `python TOOLS/renpy_gui_smoke.py compile` → `[compile] rc=0 … parse_errors=0`.
- Количество строк `voice` в частях: 137 / 100 / 135 / 102 — совпадает с JA-источником
  и не изменилось.

## 5. Итог

Порт главы 2 приведён к конвенции `renpy-examples`: эффекты, спрайты, звук, музыкальные
остановы, шкала тундэре и корректные возвраты из `sprite_choice`. Неразрешённые имена
ассетов и BGM честно помечены PROVISIONAL; EN/RU/голоса/`tl` не изменялись.
