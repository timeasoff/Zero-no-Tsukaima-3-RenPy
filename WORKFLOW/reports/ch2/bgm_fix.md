# Исправление F1: старты BGM главы 2 (задача T20261129-232834-e3bf / S8)

Дата: 2026-11-29. Режим: foreground, только 4 сценария главы 2 + этот отчёт и маркер.
Коммит не выполнялся, интернет не использовался, файлы не удалялись.

## 1. Что читалось

- `WORKFLOW/reports/ch2/etalon_audit3.md` — finding F1 (13 `[BGM bgm play=…]`, 0 реализовано).
- `.agents/skills/renpy-examples/references/audio_and_doors.md`, `fx_effects.md` — конвенция
  `new_music` внутри `*_fx` / отдельный `play music`, когда fx рядом нет.
- `SOURCE/decoded_resourses/text/chapters/chapter_02_scenes0012-0021.txt` — все 13 событий
  с символическими именами; `.../events_full/…` — 13 `SET bgm(<symbol>="true", tagname="bgm")`
  (числового `K` ни у одного нет).
- Текущие `RENPY_GAME/game/chapters/2/script-ch2_{1..4}.rpy`; для сверки конвенции —
  `chapters/3`, `chapters/4`, `chapters/5` (там те же символы уже применяются через
  `new_music`), `scripts/features/sf_effect.rpy` (`renpy.music.play(getattr(store.audio, name, name))`).

## 2. Жизненный цикл сигнала F1

- **DETECT**: в JA 13 событий `BGM play` (4/4/3/2 по частям), в порте — 0 стартов музыки.
- **INVESTIGATE**: в `events_full` только символические имена; `K`/absent, профиль запрещает
  подбирать `t{K-1}` «на глазок». В главах 3–5 принято передавать символ напрямую как
  `new_music="<symbol>"` с пометкой PROVISIONAL; хелпер-resolves имя через `getattr`.
- **COMPARE**: `audio_and_doors.md` / `fx_effects.md` требуют старт в точке JA-события.
- **CLASSIFY**: `WARNING` (F1 аудита S1).
- **DECIDE / DISPOSITION**: `FIXED` — пользовательская директива S8 принять конвенцию глав 3–5.
  Имена оставлены **дословно из JA**; числовые `tK` не вычислялись; все 13 помечены `PROVISIONAL`.
- **RECHECK**: 13/13 стартов на месте, 11 `new_music` + 2 `play music`; проверки ниже.
- **RECORD**: настоящий отчёт + маркер S8.

## 3. Карта 13 событий

| # | JA-строка | Символ (дословно) | Часть | Строка скрипта | Форма |
|---:|---:|---|---|---:|---|
| 1 | 31 | `bgmb26` | 2_1 | 12 | `new_music` в `fade_fx("flblack")` |
| 2 | 53 | `bgma12` | 2_1 | 19 | отдельная строка `play music bgma12` |
| 3 | 393 | `bgmb26` | 2_1 | 316 | `new_music` в `fade_fx("flblack")` |
| 4 | 484 | `bgma02` | 2_1 | 385 | `new_music` в `fade_fx("flblack")` |
| 5 | 758 | `bgma02` | 2_2 | 12 | `new_music` в `fade_fx("flblack")` |
| 6 | 809 | `bgma01` | 2_2 | 31 | `new_music` в уже существующем `fade_fx("ev28b", type="cg")` |
| 7 | 1011 | `bgmb26` | 2_2 | 186 | отдельная строка `play music bgmb26` |
| 8 | 1064 | `bgmb24` | 2_2 | 235 | `new_music` в `fade_fx("flblack")` (до `play sound seb37`, как в JA) |
| 9 | 1238 | `bgmb02` | 2_3 | 13 | `new_music` в `fade_fx("flblack")` |
| 10 | 1435 | `bgm07` | 2_3 | 196 | `new_music` в `fade_fx("flblack")` |
| 11 | 1573 | `bgm05` | 2_3 | 367 | `new_music` в `fade_fx("flblack")` |
| 12 | 1727 | `bgmb11` | 2_4 | 12 | `new_music` в `fade_fx("flblack")` |
| 13 | 1934 | `bgm04` | 2_4 | 265 | `new_music` в `fade_fx("flblack")` |

Итого: **11 `new_music` + 2 `play music` = 13 стартов**. Распределение 4/4/3/2 по частям
совпадает с JA.

Пояснения к двум `play music` (JA 53 и JA 1011): в порте эти точки не имеют `*_fx` рядом —
промежуточные `LAYER`/`BGM stop` источника свёрнуты в более ранний `stop music`; добавлять
новый визуальный fx здесь было бы изменением порядка fx. Поэтому старт музыки идёт отдельной
строкой в точке ближайшего сохранившегося якоря (до мысли JA 55–56 и до реплики с
голосом 19016 соответственно), с комментарием с номером JA-строки.

## 4. Что не менялось

EN/RU-тексты, voice-строки и их порядок, `old/new` и `tl/`, `characters.rpy`,
`definitions.rpy`, манифест голосов, `log.md`, `task_board.json`, отчёты аудита, стопы
музыки, звуки SE, спрайты, `menu`/`update_sympathy`/оверлеи — без изменений.
 Единственная модификация существующей строки — добавление аргумента `new_music` к fx
 JA 809; остальные 12 строк добавлены.

## 5. Проверки

- `python TOOLS/check_project.py` → `errors=0 warnings=3 info=5`, `RESULT: OK`.
- `python TOOLS/check_renpy_syntax.py --chapter 2` → `OK — проблем не найдено`.
- `python TOOLS/renpy_gui_smoke.py compile` → `rc=0 elapsed=4.7s parse_errors=0`.
- Голоса: JA `[voice N]` = 474; в скриптах 137 + 100 + 135 + 102 = **474/474**,
  последовательность не тронута.
- diff по главе 2: 13 добавленных строк запуска музыки + 1 строка fx с новым аргументом;
  удалений нет.

## 6. PROVISIONAL / ???

Все 13 имён — `PROVISIONAL` (символ из JA, соответствие «символ → аудиофайл» не доказано,
числовой `K` неизвестен). Это не BLOCKING: конвенция глав 3–5 уже использует те же символы.
`???` нет: решение принято прямой директивой S8. Если позже появится справочник
`символ → t{K-1}`, имена заменяются им одной порцией по всем главам.
