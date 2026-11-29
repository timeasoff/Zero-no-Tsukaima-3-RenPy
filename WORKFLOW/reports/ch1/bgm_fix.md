# FIX: 15 событий `[BGM bgm play=…]` главы 1 (S7, задача T20261129-232834-e3bf)

> Порядок: DETECT → INVESTIGATE → COMPARE → CLASSIFY → DECIDE → EDIT → RECHECK → RECORD.
> Запреты задания соблюдены: EN/RU-строки, voice, `old/new`, `tl/`, `characters.rpy`,
> `definitions.rpy`, манифест голосов, `log.md`, `task_board.json` и отчёты аудита не трогались;
> удалений и коммитов нет, интернет не использовался. Изменены только
> `RENPY_GAME/game/chapters/1/script-ch1_{1..5}.rpy`, этот отчёт и result-маркер.

## 1. DETECT / INVESTIGATE

- `WORKFLOW/reports/ch1/etalon_audit3.md`, F-02: в JA 15 событий `[BGM bgm play=…]`,
  в `script-ch1_*.rpy` до правки `new_music` — 0, `play music` — 0 (FAIL).
- Канон: `SOURCE/decoded_resourses/text/chapters/chapter_01_scenes0000-0011.txt` — 15 строк
  (`46, 175, 318, 477, 817, 998, 1143, 1457, 1525, 1617, 1699, 1784, 1991, 2129, 2364`);
  точные аргументы подтверждены в `events_full/chapter_01_scenes0000-0011.txt`
  (`SET bgm(<symbol>="true", tagname="bgm")`).
- `renpy-examples/references/audio_and_doors.md` + `fx_effects.md`: запуск музыки —
  `new_music="<символ>"` внутри `*_fx` при смене сцены, иначе отдельная строка
  `play music <символ>` в точке события. Главы 3–5 уже используют символические имена
  напрямую (`new_music="bgmb09"`, `play music bgma20` и т.д.).
- Точки вставки определены по паре «`[BGM stop=0]` + `[BGM play=…]` → ближайшие
  `[SPRITE]`/реплика» и по соответствию JA `[voice N]` → `voice_name`
  (`WORKFLOW/references/voice_id_map.csv`). В каждом случае в сценарии найден
  предшествующий `stop music fadeout 1.0` и следующий за ним блок
  `show_sprites`/`voice`, т.е. позиция события источника сохранена точно.

## 2. CLASSIFY / DECIDE

- CLASSIFY: **ERROR** (целый класс операторов не перенесён; подтверждено аудитом S5).
- Disposition: **PROVISIONAL** — имя взято дословно из JA; числовой `t{K-1}` не вычислялся
  и не выдумывался, так как `events_full` не даёт числового K. Ассет/алиас `audio.<имя>`
  в справочнике не подтверждён; те же имена уже применяются в главах 3–5.
- Форма: если рядом в точке события стоит существующий `*_fx` — `new_music` внутри него;
  иначе — отдельная строка `play music <symbol>`. Порядок `fx → sprites → voice` не нарушен.

## 3. RECORD — 15 точек

| # | JA строка | Символ из JA | Файл:строка | Оператор |
|---:|---:|---|---|---|
| 1 | 46 | `bgmb04` | `script-ch1_1.rpy:22` | `play music bgmb04` |
| 2 | 175 | `bgma09` | `script-ch1_1.rpy:127` | `$ fade_fx("BGA30A", type="cg", new_music="bgma09")` |
| 3 | 318 | `bgmb04` | `script-ch1_1.rpy:189` | `play music bgmb04` |
| 4 | 477 | `bgma12` | `script-ch1_1.rpy:310` | `play music bgma12` |
| 5 | 817 | `bgma02` | `script-ch1_2.rpy:183` | `play music bgma02` |
| 6 | 998 | `bgm18` | `script-ch1_2.rpy:375` | `play music bgm18` |
| 7 | 1143 | `bgma03` | `script-ch1_3.rpy:12` | `play music bgma03` (до `play sound "seb06"`, как в JA: BGM 1143 → SE 1145) |
| 8 | 1457 | `bgmb04` | `script-ch1_3.rpy:327` | `play music bgmb04` |
| 9 | 1525 | `bgm26` | `script-ch1_3.rpy:349` | `play music bgm26` |
| 10 | 1617 | `bgma01` | `script-ch1_3.rpy:425` | `play music bgma01` |
| 11 | 1699 | `bgmb03` | `script-ch1_4.rpy:19` | `play music bgmb03` |
| 12 | 1784 | `bgm04` | `script-ch1_4.rpy:62` | `play music bgm04` |
| 13 | 1991 | `bgm06` | `script-ch1_4.rpy:280` | `play music bgm06` |
| 14 | 2129 | `bgmb10` | `script-ch1_5.rpy:66` | `play music bgmb10` |
| 15 | 2364 | `bgm09` | `script-ch1_5.rpy:307` | `play music bgm09` |

Итого: **15 запусков музыки = 1 `new_music` + 14 `play music`**.
Каждая строка помечена комментарием `# PROVISIONAL: JA BGM <symbol>, no numeric K`.

## 4. RECHECK

| Проверка | Результат |
|---|---|
| `python TOOLS/check_project.py` | `errors=0 warnings=3 info=5`, **RESULT: OK** (`WORKFLOW/reports/check_project.md`) |
| `python TOOLS/check_renpy_syntax.py --chapter 1` | **OK — проблем не найдено** (`WORKFLOW/reports/check_renpy_syntax.md`) |
| `xvfb-run -a renpy /workspace/RENPY_GAME compile` (SDL_AUDIODRIVER=dummy, RENPY_SIMPLE_EXCEPTIONS=1) | **rc=0** |
| Голоса главы 1 | **649 / 649**, 649 уникальных, 0 дублей (136/147/136/100/130) |
| `new_music` в главе 1 | 1 (было 0) |
| `play music` в главе 1 | 14 (было 0) |
| EN/RU-строки, voice, `old/new`, `tl/` | изменений нет (`git diff` по главе 1 содержит только добавленные строки BGM) |

## 5. PROVISIONAL / вопросы

- **PROVISIONAL:** символические имена BGM (`bgmb04`, `bgma09`, `bgma12`, `bgma02`,
  `bgm18`, `bgma03`, `bgm26`, `bgma01`, `bgmb03`, `bgm04`, `bgm06`, `bgmb10`, `bgm09`)
  перенесены дословно из JA; соответствие «символ → номер записи/файл BGM» исходником
  не доказано. При появлении справочника BGM имена подлежат замене на канонические.
- **Осталось (вне объёма S7):** шапки `script-ch1_*.rpy` по-прежнему гласят
  «BGM … not ported» (F-07 аудита S5) — не правились, чтобы не выходить за пределы задачи.
- **Совпадение с чужой работой:** в рабочем дереве в тех же файлах (`1_3`, `1_4`, `1_5`)
  параллельно присутствуют изменения других субагентов по обёрткам `sprite_choice`/
  `return`/`jump ch2`. Они не перезаписывались и в отчёт S7 не входят; правки S7 — только
  15 строк BGM.
