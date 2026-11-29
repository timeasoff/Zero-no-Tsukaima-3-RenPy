# Независимый аудит главы 1 на соответствие `renpy-examples` (S5)

> Foreground, только чтение. Скрипты/tl не трогались, коммитов нет, интернет не использовался.
> Изоляция соблюдена: `etalon_verify.md`, `etalon_audit2.md`, `etalon_fix*.md`, `log.md`,
> `task_board.json` и чужие result-маркеры **не читались**.

## 0. Объект и прочитанные материалы

- Объект: `RENPY_GAME/game/chapters/1/script-ch1_{1,2,3,4,5}.rpy` (454/502/484/375/514 строк).
- Канон: `SOURCE/decoded_resourses/text/chapters/chapter_01_scenes0000-0011.txt` (2544 строки),
  точные аргументы — `.../events_full/chapter_01_scenes0000-0011.txt`.
- Эталон: `.agents/skills/renpy-examples/SKILL.md`, **все** `references/*.md` (9 файлов),
  **все** `full_port/ZnT1/script-ch*.rpy` (ch0 + ch1_1..ch1_10) и оба README.
- Правила/справочники: `AGENTS.md`, `WORKFLOW/reports/project_profile.md`,
  `characters.rpy` (`define`/`char_data`), `scripts/features/{show_sprites,sf_effect,sympathy}.rpy`,
  `WORKFLOW/references/image_id_map.csv`.

**Важно для интерпретации:** в ходе аудита в `AGENTS.md` появилось новое правило §6
«Тег спрайта при недоказанном соответствии». Оно прямо разрешает PROVISIONAL-тег из
JA-события (`tagname` + SET-флаги со значением `true`, без `出/消去/左/右/中` и без
повторного `tagname`), если `filename` в справочнике id пуст. `AGENTS.md` имеет приоритет
над скиллом, поэтому находка про «сырые японские теги» классифицируется по этому правилу,
а не только по эталону `renpy-examples`.

## 1. Контрольные числа

| Параметр | JA (канон) | `.rpy` (глава 1) | Итог |
|---|---:|---:|---|
| Голоса `[voice N]` / `voice "…"` | **649** | **649** (136/147/136/100/130) | совпало; 649 уникальных, 0 дублей |
| `[SPRITE … image=…]` (show, без `allchar`/`hide`) | **607** | **607** спрайтовых_ENTRY | совпало 607/607, порядок и формат — точное совпадение |
| `show_sprites(...)` вызовов | — | **549** (119/131/92/87/120) | из них 548 с сырыми JA-токенами, 1 `None` |
| `[EVENT_CG event image=…]` | **6** (BGA30A×3, ev27×3) | **6** fx `type="cg"` (2 fade + 4 dissolve) | совпало, id совпадают |
| `[BG stage image=]` (show) | **0** (только 11 `hide`) | — | N/A |
| `[LAYER white/lay0 image=]` | **0** | `flash_fx` 0 | N/A |
| `[VIBRATE]` | **0** | `shake_fx` 0 | N/A |
| `[BGM … play=]` | **15** | `new_music` / `play music` — **0** | **РАСХОЖДЕНИЕ** |
| `[BGM … stop]` | 30 | `stop music fadeout 1.0` — 19 | свёрнуто, допустимо |
| `[SE … play=]` (seb14/seb06/seb35) | **3** | `play sound` — **3**, позиции верны | совпало; алиасов/файлов нет |
| `[TITLE]` | **12** | `overlay_screen` — **12**, K=1..12 | совпало; K уникальны во всём проекте (58/58) |
| `【選択肢】` | **7 групп × 3 = 21** | `menu:` — **7** | совпало, все 7 веток на своих местах |
| `LIKE eval(exp="f.like_*±=N")` | **17** | `update_sympathy` — **17** | значения и порядок совпали 17/17; ключи tef→tiffania, cat→cattleya, riz→louise верны |
| `LIKE ツンデレパラメータ(param=…)` | **14** | `tndl` — **14** | знаки/веса совпали 14/14 |
| `【移動】` | **4** (scene 8/9/10/11) | `sprite_choice` — 1 вызов с 4 целями | совпало; все 4 цели — обёртки с `return` |
| `→ next scene N` | 21 | `jump` — 41 (в т.ч. 21 на стыках сцен) | дыр нет |
| Порядок fx→sprites→voice→реплика | — | 649/649 `voice` сразу перед репликой; 6/6 fx перед voice/sprite | PASS |

## 2. Сводная таблица PASS / FAIL / CANDIDATE

| # | Проверка | Статус | Комментарий |
|---|---|---|---|
| 1 | voice count / порядок / уникальность | **PASS** | 649=649, 0 дублей, порядок по speaking role сохранён |
| 2 | `[SPRITE]` → `show_sprites` | **PASS** | 607/607 entries, точное совпадение с SET-флагами source order |
| 3 | `[BG]/[EVENT_CG]/[LAYER image]` → fx `type="cg"` | **PASS** (с оговоркой F-05) | 6/6 CG, `type="cg"`, первый — `fade_fx` |
| 4 | `[VIBRATE]` → `shake_fx` | **PASS (N/A)** | событий нет |
| 5 | `[SE]` → sound/hit/blow | **PASS** (с оговоркой F-03) | 3/3 `play sound` в точках источника |
| 6 | `[BGM]` → new_music / stop | **FAIL** | 15 play → 0 запусков музыки; stop-часть есть |
| 7 | `[TITLE]` → `overlay_screen`, уникальные K | **PASS** | 12/12, K=1..12, дублей в проекте нет |
| 8 | `【選択肢】` → menu + ветка | **PASS** | 7/7,симпатия/тндл на правильных ветках |
| 9 | `【好感度】` → `update_sympathy` | **PASS** | 17/17, веса и ключи сверены с events_full |
| 10 | ツンデレ_PARAMETER → `tndl` | **PASS** | 14/14 |
| 11 | `【移動】` → `sprite_choice` + `return` | **PASS** | 4 цели, все обёртки возвращаются |
| 12 | Достижимость сцен 6/7/bookdone после выбора | **PASS** | `ch1_3_s6` → `ch1_4` → `jump ch2` (events_full 6108) |
| 13 | Концы частей → `jump ch1_<M+1>`, конец → `jump ch2` | **CANDIDATE** | F-04: у 1_1 и 1_4 нестандартные переходы |
| 14 | Порядок fx→sprites→voice→реплика | **PASS** | нарушений нет |
| 15 | **Сырые JA-теги в `show_sprites`** | **CANDIDATE → ACCEPTABLE ADAPTATION (PROVISIONAL)** | F-01: 548 вызовов / 607 entries |

**Общий вердикт: FAIL** — единственный класс событий, полностью не перенесённый по эталону,
это запуск BGM (15 → 0). Остальные проверки PASS или CANDIDATE.

## 3. Находки (DETECT → INVESTIGATE → COMPARE → CLASSIFY → DECIDE → RECORD)

### F-01. Сырые японские токены в тегах `show_sprites` (отдельный пункт задания)

- **DETECT:** 548 из 549 вызовов `show_sprites` содержат японские символы;
  607 из 607 спрайтовых entries — сырые JA-токены. Примеры:
  - `script-ch1_1.rpy:22` — `$ show_sprites("ルイズ 水着 呆れ ポーズＢ")`
  - `script-ch1_1.rpy:25` — `$ show_sprites(("ルイズ", "サイト 水着 ポーズＡ 呆れ"))`
  - `script-ch1_3.rpy:26` — `$ show_sprites(("サイト ポーズＢ 悲しみ", "サイト 平常 ポーズＡ", "サイト 平常 水着 ポーズＡ"))`
  - `script-ch1_5.rpy:507` — `$ show_sprites("サイト")`
- **INVESTIGATE:**
  - `WORKFLOW/references/image_id_map.csv`: 2596 строк, `filename` пуст **у всех 2596**
    (в т.ч. нет строк для `BGA30A`/`ev27`); соответствие «тег → файл спрайта» не доказано.
  - `characters.rpy`: `char_data[*]["sprite_choice"]` — пустые строки у всех персонажей;
    `CHARA_TAGS` в `show_sprites.rpy` содержит латинские коды (`l`, `s`, `k`, …), но JA-теги
    в них не значатся.
  - Сверка со всеми 607 JA `SET <name>(出=…, 水着=…, …)` в порядке источника:
    **607/607 совпадений** — тег = `tagname` + SET-флаги со значением `true` в порядке JA,
    служебные `出/消去/左/右/中/中央` и повтор `tagname` исключены. Отклонений формата нет.
- **COMPARE:** `renpy-examples` (`sprites_and_voice.md`, `SKILL.md`) использует зарегистрированные
  коды (`"s 1 angry"`, `"l 1"`). Но новое правило `AGENTS.md` §6 прямо разрешает при пустом
  `filename` и недоказанном соответствии PROVISIONAL-тег из самого JA-события и запрещает
  выдумывать латинские коды/номера поз.
- **CLASSIFY:** CANDIDATE (не ERROR — сканнер «японские символы в аргументе» сам по себе не вердикт).
- **DECIDE / Disposition:** **ACCEPTABLE ADAPTATION (PROVISIONAL)** по `AGENTS.md` §6.
  Не «допустимо потому, что токены есть в JA»: допустимо потому, что (а) `filename` пуст
  во всём справочнике id, (б) соответствие не доказано, (в) формат тега точно следует правилу,
  (г) латинские коды не выдуманы. При заполнении `filename` подлежит замене утилитой подстановки.
- **RECORD:** коды из `characters.rpy`/`image_id_map.csv` здесь **не используются** — это
  осознанный PROVISIONAL-выбор, а не пропуск регистрации. Число для ответа: **548 вызовов**.

### F-02. BGM: 15 событий запуска → 0 операторов

- **DETECT:** в JA 15 `[BGM bgm play=…]` (строки 46, 175, 318, 477, 817, 998, 1143, 1457,
  1525, 1617, 1699, 1784, 1991, 2129, 2364: `bgmb04`, `bgma09`, `bgma12`, `bgma02`, `bgm18`,
  `bgma03`, `bgmb04`, `bgm26`, `bgma01`, `bgmb03`, `bgm04`, `bgm06`, `bgmb10`, `bgm09`).
  В `script-ch1_*.rpy`: `new_music` — 0, `play music` — 0._stop-часть есть: 19 `stop music fadeout 1.0`.
- **INVESTIGATE:** хелпер `scripts/features/sf_effect.rpy:286/417` поддерживает `new_music`;
  в главах 3–5 тот же приём применяется с символическими именами (`new_music="bgmb09"`,
  `new_music="bgma12"` и т.д., с пометкой `PROVISIONAL`). Профиль §4 помечает BGM как
  PROVISIONAL (`t{K-1}` требует числового K, которого в events_full нет).
- **COMPARE:** `fx_effects.md` и `audio_and_doors.md`: каждый `[BGM play=+K]` → `new_music`
  внутри `*_fx` либо отдельный `play music`; `stop music fadeout` перед переходом.
- **CLASSIFY:** ERROR (пропуск целого класса операторов по эталону).
- **Disposition:** **CANDIDATE → USER DECISION / PROVISIONAL** (маппинг BGM→ассет не доказан
  профилем; но глава 1 непоследовательна относительно глав 3–5, которые пишут символические
  имена напрямую). Рекомендуется те же 15 точек портировать как `new_music="<symbol>"` с
  пометкой PROVISIONAL, либо явно зафиксировать отказ от BGM в журнале.
- **RECORD:** `script-ch1_1.rpy:4`, `script-ch1_2.rpy:4`, `script-ch1_3.rpy:4`,
  `script-ch1_4.rpy:5`, `script-ch1_5.rpy:5` — шапки файлов уже claim «BGM … not ported».

### F-03. SE: вызовы есть, зарегистрированных алиасов/файлов нет

- **DETECT:** `script-ch1_1.rpy:18` `play sound "seb14"`, `script-ch1_3.rpy:12`
  `play sound "seb06"`, `script-ch1_5.rpy:91` `play sound "seb35"`.
- **INVESTIGATE:** `grep 'define audio.seb'` — 0 совпадений; `game/audio/sfx/` содержит только
  `README.md`. В etalon (`audio_and_doors.md:68-71`) имя должно быть алиасом в `definitions.rpy`.
- **COMPARE:** позиции 3 вызовов относительно JA (`[SE … play=]` строки 37/1145/2158) верны;
  не хватает только регистрации звука.
- **CLASSIFY:** WARNING (runtime-аспект, не смысловой пропуск).
- **Disposition:** **PRESERVED — PROVISIONAL** (профиль §4 помечает SE как «отображение не доказано»);
  TODO-запись в журнал при появлении справочника SE.
- **RECORD:** глава 4 (`script-ch4_3.rpy:304`) делает то же с пометкой `PROVISIONAL: JA SE seb14`.

### F-04. Нестандартные переходы на стыках частей

- **DETECT:**
  - `script-ch1_1.rpy:453` — последняя строка части: `jump ch1_2_join` (а не `jump ch1_2`).
    Управление попадает во внутренний лейбл части 2; функционально ветка верная (три ветки
    выбора сливаются в `ch1_2_join`), но текстовая граница `jump ch1_2` отсутствует.
  - `script-ch1_4.rpy:375` — последняя строка: `jump ch1_5` **без отступа**, после того как
    `label ch1_4_s9_dontmind` завершился отступленным `jump ch1_5_s9_join` (строка 372).
    Основная линия `label ch1_4` уже уходит в `jump ch2` на строке 55, поэтому строка 375 —
    недостижима/мёртвый код.
  - `script-ch1_5.rpy:9-11` — `label ch1_5:` сразу `jump ch1_5_s9_join` (дальше `return`),
    т.е. вход в часть 5 как в самостоятельный лейбл завершается `return` без bookdone.
- **INVESTIGATE:** основная линия `ch1_1 → ch1_1_s1 → ch1_1_s2 → ch1_2_join → … → ch1_3_s6
  → ch1_4 → jump ch2` замкнута; все сцены 8–11 достижимы через `sprite_choice` и возвращаются
  в карту. Потерь текста/дыр нет.
- **COMPARE:** `labels_and_jumps.md`: конец части — `jump ch<N>_<M+1>`, конец главы —
  `jump ch2`; лейблы-цели `*_choice` обязаны заканчиваться `return`.
- **CLASSIFY:** WARNING / CANDIDATE.
- **Disposition:** **PRESERVED — FUNCTIONAL** (сценарно работоспособно); предложить правку
  только по решению человека: привести `ch1_1` к `jump ch1_2`, убрать/закомментировать
  мёртвый `jump ch1_5` либо перенести его в достижимую точку.
- **RECORD:** фактический-end главы — `script-ch1_4.rpy:55` `jump ch2`, что соответствует
  bookdone (events_full 6108).

### F-05. CG/fx используют сырые имена файлов PS2 вместо `id(K)`

- **DETECT:** `script-ch1_1.rpy:126,158,186` — `fade_fx/dissolve_fx("BGA30A", type="cg")`;
  `script-ch1_3.rpy:33,80,236` — `("ev27", type="cg")`.
- **INVESTIGATE:** `image_id_map.csv` не содержит строк с `BGA30A`/`ev27`; все 2596 `filename`
  пусты. AGENTS.md §6 предписывает заглушку `id(K)` до заполнения справочника. Имена, однако,
  взяты из самого канона (`SET ev(file="BGA30A")` / `file="ev27"`, events_full 566/708/900/
  4010/4222/4784), т.е. не «на глазок». Та же практика в главах 3–5 (`fade_fx("ev30c", …)`).
- **CLASSIFY:** CANDIDATE (отклонение от буквального `id(K)`).
- **Disposition:** **PRESERVED — FUNCTIONAL / PROVISIONAL** до решения по справочнику id.
- **RECORD:** 6 вызовов, перечислены выше.

### F-06. Именование voice-id в частях 2–5

- **DETECT:** часть 1 использует `ch1_<spk>_<NNN>` (`ch1_s_001` …), части 2–5 —
  `ch1.<spk>_<NNN>` (`ch1.s_001` … `ch1.l_201`), т.е. без номера части `ch1.2_…`.
- **INVESTIGATE:** 649 id уникальны, нумерация непрерывна по говорящему (кроме безопасного
  пропуска `ch1.c_011..045` — в 1_4 реплик Катриэли нет). `voice`-файлы в `audio/voices/`
  существуют для этих id.
- **COMPARE:** AGENTS.md §3: части 2+ → `ch<N>.<M>_<spk>_<NNN>`; etalon использует
  `ch1.3_si_002`.
- **CLASSIFY:** WARNING (конвенция имён).
- **Disposition:** **PRESERVED — FUNCTIONAL** (переименование ломает манифест/ogg и не требуется
  для смысла; записать как техдолг).
- **RECORD:** префиксы: `ch1.s_`(197), `ch1.l_`(201), `ch1.k_`(45), `ch1.m_`(30), `ch1.c_`(28),
  `ch1.tf_`(12), плюс `ch1_*_` из части 1.

### F-07. Устаревшие шапки файлов

- **DETECT:** `script-ch1_1.rpy:4-5`, `1_2.rpy:4-5`, `1_3.rpy:4-5`, `1_4.rpy:5-6`,
  `1_5.rpy:5-6` гласят «BGM/SE/CG/sprites/layers … are not ported», хотя CG, спрайты и SE
  перенесены (6 CG, 607 entries, 3 SE).
- **CLASSIFY:** CANDIDATE (документация).
- **Disposition:** **FALSE POSITIVE как признак пропуска** / **PRESERVED — FUNCTIONAL** как
  комментарий; не является основанием править код. Рекомендуется уточнить формулировку.
- **RECORD:** см. F-02/F-03/F-05.

## 4. Итог

- PASS: 12 из 15 строк таблицы (голоса, спрайты, CG, VIBRATE N/A, SE-позиции, тайтлы/K,
  меню, симпатия, тндл, .move, reachability, порядок операторов; LAYER N/A учтён в строке 3).
- CANDIDATE: 2 строки таблицы (`F-01` сырые JA-теги → ACCEPTABLE ADAPTATION PROVISIONAL;
  `F-04` стыки частей) плюс `F-05` id-заглушки и `F-06`/`F-07` как техдолг в находках.
- FAIL: 1 (`F-02` — 15 BGM play → 0 запусков музыки).

**Число вызовов с сырыми JA-тегами: 548 из 549** (607 из 607 спрайтовых entries;
единственный вызов без JA-токена — `show_sprites(None)` в `script-ch1_5.rpy:92`).

Аудитор: S5 (независимый, read-only). Отчёт и маркер — единственные записанные файлы.

---

## RECHECK (2026-11-30, аудитор v3, задача T20261129-232834-e3bf/S5)

Повторная сверка актуальных `script-ch1_{1..5}.rpy` с JA/events_full после правок.
Скрипты не изменялись, интернет не использовался. Изоляция сохранена.

### R-1. FAIL F-02 (BGM) — ЗАКРЫТ

15/15 событий `[BGM bgm play=…]` теперь портированы: **1 `new_music` + 14 `play music`**,
в том же порядке и с теми же символическими именами, что в JA:

| # | JA строка | Имя | Оператор в `.rpy` |
|---:|---:|---|---|
| 1 | 46 | bgmb04 | `script-ch1_1.rpy:22` `play music bgmb04` |
| 2 | 175 | bgma09 | `script-ch1_1.rpy:127` `$ fade_fx("BGA30A", type="cg", new_music="bgma09")` |
| 3 | 318 | bgmb04 | `script-ch1_1.rpy:189` `play music bgmb04` |
| 4 | 477 | bgma12 | `script-ch1_1.rpy:310` `play music bgma12` |
| 5 | 817 | bgma02 | `script-ch1_2.rpy:183` `play music bgma02` |
| 6 | 998 | bgm18 | `script-ch1_2.rpy:375` `play music bgm18` |
| 7 | 1143 | bgma03 | `script-ch1_3.rpy:12` `play music bgma03` |
| 8 | 1457 | bgmb04 | `script-ch1_3.rpy:327` `play music bgmb04` |
| 9 | 1525 | bgm26 | `script-ch1_3.rpy:349` `play music bgm26` |
| 10 | 1617 | bgma01 | `script-ch1_3.rpy:425` `play music bgma01` |
| 11 | 1699 | bgmb03 | `script-ch1_4.rpy:19` `play music bgmb03` |
| 12 | 1784 | bgm04 | `script-ch1_4.rpy:62` `play music bgm04` |
| 13 | 1991 | bgm06 | `script-ch1_4.rpy:280` `play music bgm06` |
| 14 | 2129 | bgmb10 | `script-ch1_5.rpy:66` `play music bgmb10` |
| 15 | 2364 | bgm09 | `script-ch1_5.rpy:307` `play music bgm09` |

Сверка автоматическая: последовательность имён в `.rpy` == последовательности из JA
(**15/15, `True`**). Распределение по частям 4/2/4/3/2 совпадает с границами 1–633 / 634–1133 /
1134–1689 / 1690–2078 / 2079–2544. Каждый запуск идёт сразу после `stop music fadeout 1.0`
(19 stop всего), что соответствует конвенции `audio_and_doors.md`. Все 15 помечены
`PROVISIONAL: JA BGM …, no numeric K` — это ожидаемый статус по профилю §4.
Категория `F-02`: **ERROR → FIXED, disposition FIXED**. Единственный FAIL снят.

### R-2. Голоса — 649/649

`voice "…"`: 136 / 147 / 136 / 100 / 130 = **649**, все 649 уникальны, дублей 0.
Совпадает с 649 `[voice N]` JA-источника. Изменений по сравнению с первым аудитом нет.

### R-3. Теги `show_sprites` — соответствие AGENTS.md §6 подтверждено

- 549 вызовов, из них **548 с сырыми JA-токенами**, 1 `show_sprites(None)` (`script-ch1_5.rpy:92`).
- 607 спрайтовых entries == 607 JA `[SPRITE <name> image=…]` (show, без `allchar`/`hide`).
- Автосверка формата и порядка: **607/607 точных совпадений** (`tagname` + SET-флаги в порядке
  источника, без `出/消去/左/右/中/中央` и без повторного `tagname`).
- Служебных токенов в entries: **0**. Повторных токенов (дубль `tagname`): **0**.
- `image_id_map.csv`: `filename` по-прежнему пуст во всех 2596 строках → основание для
  PROVISIONAL сохранено. `F-01` остаётся **ACCEPTABLE ADAPTATION (PROVISIONAL)**, не ошибка.

### R-4. Прочие инварианты (регрессий нет)

`overlay_screen` 12 (K=1..12, дублей в проекте нет), `menu:` 7, `update_sympathy` 17,
`tndl` 14, CG `type="cg"` 6, `play sound` 3, `jump ch2` 1 — все значения совпадают с
первым аудитом. `F-03` (нет алиасов `seb*`) и `F-04` (стыки частей) остаются CANDIDATE
без изменений: в рамках этого речека правились только BGM-запуски.

### R-5. Итог RECHECK

| Пункт | До | После |
|---|---|---|
| `[BGM]` → new_music / stop (F-02) | FAIL 15→0 | **PASS 15/15**, FIXED |
| Голоса | PASS 649/649 | **PASS 649/649** |
| Сырые JA-теги (F-01) | CANDIDATE → ACCEPTABLE ADAPTATION | **без изменений, 548 вызовов / 607 entries, 0 служебных токенов** |
| Прочее | 12 PASS + 2 CANDIDATE | регрессий нет |

**Общий вердикт после RECHECK: DONE** (все проверки задания закрыты; F-02 FIXED, F-01
остаётся sanctioned PROVISIONAL). Оставшиеся F-03/F-04/F-05/F-06/F-07 — не-blocking техдолг
и открытые вопросы, зафиксированные в основном отчёте.

