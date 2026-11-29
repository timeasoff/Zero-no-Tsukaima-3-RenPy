# Исправление двух подтверждённых FAIL эталонной проверки главы 1 (субзадача S6)

Дата: 2026-11-29. Исполнитель: субагент S6 задачи `T20261129-222944-425e`.

Режим: правка только в `RENPY_GAME/game/chapters/1/script-ch1_3.rpy` и
`script-ch1_4.rpy`. Текст EN/RU-реплик,voice-строки, `old/new`, `tl/`, `characters`,
definitions, манифест голосов, `log.md`, `task_board.json` не изменены; коммитов нет,
интернет не использовался.

## 1. Источники и границы

- Задание: устранить F1/F2 по отчёту `WORKFLOW/reports/ch1/etalon_verify.md` (прочитан полностью, включая §4 и §5).
- JA-канон: `SOURCE/decoded_resourses/text/chapters/chapter_01_scenes0000-0011.txt` — строки 1335–1365 (F1), 1945–1972 (F2), прочитаны целиком для обеих веток.
- Точные аргументы: `SOURCE/decoded_resourses/text/events_full/chapter_01_scenes0000-0011.txt` — 4600–4715 (F1), 6760–6824 (F2).
- Мост `[voice N]` ↔ имя: `WORKFLOW/references/voice_id_map.csv` (`ch1.s_077=14269`, `ch1.l_083=6830`, `ch1.s_078=14270`).

## 2. F1 — реплики третьей ветки в общей точке слияния 1_3

Цикл сигнала: DETECT → INVESTIGATE → COMPARE → CLASSIFY → DECIDE → EDIT → RECHECK → RECORD.

- **DETECT** (`etalon_verify.md` F1): `script-ch1_3.rpy` — пустой `label ch1_3_inexperienced:` (207) падал в `label ch1_3_join:` (209); первые строки join содержали `voice "ch1.s_077"` и `voice "ch1.l_083"`, то есть проигрывались при всех трёх вариантах выбора (ветки 1 и 2 переходят в join явно: 191, 205).
- **INVESTIGATE / COMPARE** (JA + events_full):
  - `events_full` 4602 — `seladd(target="*sel1_3")`; 4679 — `DECL label(label="*sel1_3")`, начало третьей ветки.
  - 4680 `SET サイト(水着,ポーズＡ,呆れ)` → `$ show_sprites("サイト 水着 ポーズＡ 呆れ")` (JA 1357).
  - 4686 `talk(…, "14269")` (JA 1358–1359) → `voice "ch1.s_077"` + реплика.
  - 4694 `talk(…, "6830")` (JA 1360) → `voice "ch1.l_083"` + реплика.
  - 4699 `SET サイト(ポーズＢ,疑念)` и 4702–4703 мысль (JA 1361–1362) — тоже внутри `*sel1_3`.
  - `*sel_join` объявлен только в 4708 (`page="合流"`); 4709 `SET サイト(平常,水着,ポーズＡ)`, 4711–4715 `talk(…, "14270")` → `voice "ch1.s_078"` (JA 1364–1365).
  - Вывод: весь блок 4680–4707 принадлежит третьей ветке; общая часть начинается с 4708.
- **CLASSIFY**: `ERROR` (смысловое размещение реплик на ветке), не косметический дефект — зритель веток 1/2 слышал реплики, которых по JA там нет.
- **DECIDE**: `FIXED` — перенести ветко-специфичный блок в `ch1_3_inexperienced`, добавить явный `jump ch1_3_join`; в join оставить общие строки начиная с `ch1.s_078`.
- **EDIT** (`script-ch1_3.rpy:207–221`): в `ch1_3_inexperienced` перенесены `$ show_sprites("サイト 水着 ポーズＡ 呆れ")`, `voice "ch1.s_077"` с текстом, `voice "ch1.l_083"` с текстом и мысль `th "That's what you'd call a young lady, I suppose…"`, затем `jump ch1_3_join`. В `ch1_3_join` остались общий спрайтовый вызов `show_sprites(("サイト ポーズＢ 疑念", "サイト 平常 水着 ポーズＡ"))` (JA 4699+4709, по эталону свёрнут в один вызов — не разбивался) и `voice "ch1.s_078"` с последующим общим текстом.
- **RECHECK**: порядок `voice` в файле и все 649 голосов главы 1 побайтово совпадают с `HEAD` (136/147/136/100/130); спрайтовый вызов не разбит, число `show_sprites` не изменилось; текст реплик не тронут.
- **RECORD**: настоящий отчёт; ранее выставленная в `etalon_verify.md` пометка `???` снимается как `FIXED`.

## 3. F2 — `tndl(-80)` третьей ветки в общей точке слияния 1_4

- **DETECT** (`etalon_verify.md` F2): `$ tndl(-80)` стоял на строке 248 после `label ch1_4_s8_join:` (245), то есть выполнялся и для веток `thanks` и `nothing`.
- **INVESTIGATE / COMPARE**:
  - JA 1952–1956 (третий вариант `こんなの、誰でも知ってるっての`): `[SPRITE サイト image=呆れ]`, voice `14322`, `[SPRITE ルイズ image=水着,ポーズＡ,疑念]`, `【好感度】riz -?`, `【好感度】tundere -80`.
  - `events_full` 6762 — `DECL label(label="*sel1_3")`; 6773–6777 — `LIKE riz-=10` + `ツンデレパラメータ(param="-80")` **внутри** этой ветки; `*sel_join` — только в 6818.
  - Следствие до правки: `-80` получали все три варианта, а для `thanks` он частично перекрывал `+80` (218).
- **CLASSIFY**: `ERROR` (неверная ветка применения шкалы тундэре).
- **DECIDE**: `FIXED` — перенести `$ tndl(-80)` в `ch1_4_s8_anyone` рядом с `$ update_sympathy(-10, char_key="louise")`, до входа в join.
- **EDIT** (`script-ch1_4.rpy:243–250`): `$ tndl(-80)` перенесён в `ch1_4_s8_anyone` (244), добавлен `jump ch1_4_s8_join` (245); в `ch1_4_s8_join` удалён. За комментариями строки 1955/1956 сохранена их исходная формулировка (F7 — известный functional WARNING, в эту порцию не входит).
- **RECHECK**: `thanks` содержит только `tndl(80)` (JA 1936), `nothing` не содержит `tndl`, `anyone` содержит `tndl(-80)` до `jump`, в join `tndl` отсутствует. Знак и число `-80` не изменены.
- **RECORD**: настоящий отчёт.

## 4. Проверки

| Проверка | Результат |
|---|---|
| `python TOOLS/check_project.py` | rc=0, `errors=0 warnings=3 info=5`, **RESULT: OK** (отчёт `WORKFLOW/reports/check_project.md` переписан утилитой) |
| `python TOOLS/check_renpy_syntax.py --chapter 1` | rc=0, «OK — проблем не найдено» (отчёт `WORKFLOW/reports/check_renpy_syntax.md` переписан утилитой) |
| `python TOOLS/renpy_gui_smoke.py compile` | rc=0, `parse_errors=0`, elapsed 4.6s |
| Голоса главы 1 | 136+147+136+100+130 = **649**; последовательность `voice "…"` во всех 5 файлах полностью идентична `HEAD` (differences=0) |
| UTF-8 | строгая декодировка обоих файлов прошла, `U+FFFD = 0` |
| `git diff` | только два вышеописанных блока: `ch1_3` +4/−2, `ch1_4` +2/−1 |

## 5. Осталось / вопросы

- Обе правки закрыты; повторный прогон `etalon_verify` должен перевести чек-листную строку №10 из FAIL в PASS (F1+F2).
- Без изменения: F3/F4 (ACCEPTABLE ADAPTATION), F5/F6/F7/F8 (PROVISIONAL / PRESERVED) — в задачу S6 не входили.
- Вопросов к пользователю по этим двум правкам нет: JA и `events_full` однозначно подтверждают обе ветки.
- Отчёт `etalon_verify.md` как независимый документ проверяющего не правился (только чтение); снятие `???` фиксируется здесь и в result-маркере.
