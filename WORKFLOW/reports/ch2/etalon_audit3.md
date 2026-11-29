# Независимый аудит главы 2 на соответствие `renpy-examples` (S1)

Дата: 2026-11-29. Задача: `T20261129-232834-e3bf/S1`. Режим: **foreground, только чтение**.
Скрипты, `tl/`, справочники и журналы **не изменялись**; коммит не выполнялся.

## 1. Что читалось и границы

- Скилл `.agents/skills/renpy-examples/SKILL.md`, **все** `references/*.md`
  (9 файлов), **все** `full_port/ZnT1/script-ch*.rpy` (12 файлов, пролог + глава 1),
  README эталона; `AGENTS.md` (в т.ч. действующая правка §6 о PROVISIONAL-теге спрайта).
- `WORKFLOW/reports/project_profile.md`; `RENPY_GAME/game/characters.rpy`,
  `definitions.rpy`, `scripts/features/{helpers,show_sprites,sf_effect,sympathy,portrait_choices}.rpy`,
  `WORKFLOW/references/image_id_map.csv`, `WORKFLOW/references/voice_id_map.csv`.
- Объект: `RENPY_GAME/game/chapters/2/script-ch2_{1,2,3,4}.rpy` (2011 строка).
- Канон: `SOURCE/decoded_resourses/text/chapters/chapter_02_scenes0012-0021.txt`
  (2088 строк) и `.../events_full/chapter_02_scenes0012-0021.txt` (7515 строк).
- Границы: `2_1 = 1–748`, `2_2 = 749–1228`, `2_3 = 1229–1717`, `2_4 = 1718–2088`.
- Изоляция соблюдена: `etalon_verify.md`, `etalon_audit2.md`, `etalon_fix*.md`, `log.md`,
  `task_board.json` и чужие маркеры не читались. `etalon.md` прочитан только как
  справочная сводка предыдущей работы, **не как доказательство**; решения ниже
  приняты по JA/events_full/скриптам.

## 2. Итоговая таблица соответствия

| Проверка | JA / эталон | Факт в порте | Вердикт |
|---|---:|---:|---|
| Голоса `[voice N]` → `voice "…"` перед репликой | 474 (137/100/135/102) | 474 (137/100/135/102); **последовательность voice id точно совпадает с JA** по манифесту | PASS |
| Манифест/golos: пара имя↔id, `.ogg` | 474 | 474/474, пустых id 0, `.ogg` 0 пропусков, дублей id 0 | PASS |
| `[SPRITE …]` → `show_sprites` | 655 маркеров, 655 событий SET | 405 вызовов (389 с JA-тегами, 16 `None`); теги — только JA-теги/флаги | PASS* (см. F2) |
| `[EVENT_CG image=…]` → `*_fx(type="cg")` | 6 (ev28b,c,b,c,a,ev28) | 6: 1 `fade_fx` (первый после спрайтов) + 5 `dissolve_fx`, все `type="cg"` | PASS |
| `[BG stage image=stage]` → `*_fx` без `type="cg"` | 1 (1599/1601) | `$ fade_fx("stage")` | PASS |
| `[LAYER … image=flblack]` → затемнение | numerous | `fade_fx("flblack")` на стыке сцен; `hide`/opacity/time не скопированы буквально (§6) | PASS |
| `[VIBRATE vibrate(1)]` → `shake_fx` | 1 | `$ shake_fx(strength=1)` | PASS |
| `[SE se play=…]` → `play sound` | 4 (seb37, seb05, seb02, seb36) | 4 (`play sound seb37/seb05/seb02/seb36`) в точках событий | PASS* (см. F6) |
| `[SE se stop]` / `[BGM bgm stop]` → `stop music` | 26 BGM-stop | 12 `stop music fadeout 1.0/2.0` (свёрнуты на стыках сцен) | PASS* (свёртка допустима) |
| `[BGM bgm play=…]` → `new_music` / `play music` | **13** ( bgmb26 ×3, bgma12, bgma02 ×2, bgma01, bgmb24, bgmb02, bgm07, bgm05, bgmb11, bgm04 ) | **0** | **WARNING** (F1) |
| `[TITLE …]` → `overlay_screen`, K уникален | 10 (3/2/3/2) | 10 вызовов, K=13…22; глобально 58 `from _call_overlay_screen*`, 58 уникальных, дублей нет | PASS |
| `【選択肢】` → `menu:` + отдельный результат | 21 строка = 7 меню по 3 пункта | 7 `menu:` + `$ choice_result` + явные `jump` по веткам, fallback-ветка есть | PASS |
| `【好感度】` → `update_sympathy` | 24 дельты | 24 (10/2/6/6), значения/ключа по `events_full` | PASS |
| `LIKE ツンデレパラメータ` → `tndl` | 14 | 14 (4/2/4/4), знаки по events_full | PASS |
| `【条件分岐】tmp_bk1b_03` | 3 условия | `if ==1/==2/==3` + fallback `jump ch2_1_param_end` | PASS |
| `【移動】` → `sprite_choice` + 4 цели | 4 пункта (BK1B_M00…M03) | 1 вызов с 4 dict; все 4 target-лейбла существуют и заканчиваются `return`; маршрутизация: M00→`ch2_2` (default), M01→`ch2_3_s3`, M02→`ch2_4`, M03→`ch2_4_s2` | PASS (M00 `???`, F4) |
| Порядок `fx → sprites → voice → реплика` | эталон | нарушений не найдено (сканирование всех 474 `voice`) | PASS |
| Границы частей / конец главы | `jump ch2_2/ch2_3/ch2_4`, `jump ch3` | переходы на месте; `label ch3` существует в `script-ch3_1.rpy` | PASS |
| Утечки веток / неисключительные `else` | — | `else:` в коде нет; все ветки заканчиваются `jump`/fallthrough в общий `*_join`, ни одна не «провисает» | PASS |
| Незарегистрированные говорящие | — | `s/l/si/e/g/t/unk/th` все определены в `characters.rpy` | PASS |

\* PASS с оговоркой, зафиксированной в finding ниже.

## 3. Отдельный пункт: сырые JA-теги в `show_sprites`

**Число: 389 вызовов `show_sprites` с сырыми JA-тегами** (из 405 вызовов; ещё 16 — `None`).
Уникальных тегов **107**, суммарных вхождений тегов в строки **753**. Примеры:
`サイト 平常 水着 ポーズＢ`, `ルイズ`, `水着`, `ポーズＢ`, `シエスタ 水着 ポーズＢ 疑念`,
`エレオノール 水着 呆れ ポーズＢ`, `タバサ 水着 平常 ポーズＡ`, `ギーシュ 水着 照れ ポーズＢ`.

### F2. Сырые JA-теги вместо кодов из справочников

- **DETECT**: 389 вызовов с JA-токенами; в `image_id_map.csv` **0** строк с заполненным
  `filename`, в `char_data` все поля `sprite_choice`/`portrait_choice` пусты; в `characters.rpy`
  нет кодов для спрайтов. По формулировке задания это «незарегистрированные теги».
- **INVESTIGATE**: каждый токен разобран: первый компонент — один из 6 JA-`tagname`
  (`サイト 227, ルイズ 88, シエスタ 65, エレオノール 55, タバサ 45, ギーシュ 27`;
  `allchar` — только hide), остальные компоненты — флаги, реально встречающиеся в
  `[SPRITE …]`/`SET` главы (`平常, 水着, ポーズＡ, ポーズＢ, 疑念, 悲しみ, 呆れ, 怒り, 笑い, 照れ`).
  Служебные флаги показа/позиции (`出`, `左`, `右`, `中央`, `hide`, `消去`) убраны.
  **0 выдуманных латинских кодов, 0 выдуманных номеров поз, 0 посторонних флагов.**
- **COMPARE**: `renpy-examples/references/sprites_and_voice.md` требует «тег зарегистрирован
  в справочнике id»; но действующая правка `AGENTS.md` §6 прямо разрешает при пустом
  `filename` и недоказанном соответствии **PROVISIONAL-тег из самого JA-события** и
  запрещает выдумывать латинские коды/номера поз. `AGENTS.md` имеет приоритет над скиллом.
- **CLASSIFY**: `CANDIDATE` (не `ERROR`: тег источникоподтверждён и разрешён §6).
- **DECIDE / DISPOSITION**: `ACCEPTABLE ADAPTATION` + `PROVISIONAL`; допущение действует
  до заполнения `filename` и подстановки канонических имён утилитой. В то же время
  53 из 107 уникальных тегов — **накопительное описание состояния** (напр. `サイト 水着 疑念`
  при `SET サイト(疑念="true")` в `events_full:207`), а не дословная последовательность
  флагов одного `SET` (ср. пример §6 `SET ルイズ(出,水着,呆れ,ポーズＢ,左)` → `ルイズ 水着 呆れ ポーズＢ`).
  Точная трактовка «флаги одного SET vs накопленное состояние» → `???` / USER DECISION;
  доказательства, что это ошибка, нет.
- **RECHECK**: в скрипты правок не вносилось; счётчики 389/107/753 стабильны.
- **RECORD**: настоящий отчёт + маркер S1.

## 4. Остальные finding-и (полный цикл)

### F1. Отсутствуют 13 стартов BGM

- **DETECT**: в JA 13 `[BGM bgm play=…]` (4/4/3/2 по частям); в `ch2_*` нет ни одного
  `play music`, ни одного `new_music=`.
- **INVESTIGATE**: числового `K` у символических `bgmb26/bgma12/…` в `events_full` нет;
  профиль помечает `t{K-1}` как PROVISIONAL и запрещает подбирать имя «на глазок».
  В то же время **в главе 3 проект уже использует те же символические имена напрямую**
  (`$ fade_fx("flblack", new_music="bgmb09")`, `new_music="bgmb04"`, `bgm25` и т.д.),
  а `sf_effect.rpy` передаёт имя в `renpy.music.play(getattr(store.audio, name, name))`.
- **COMPARE**: `renpy-examples/references/audio_and_doors.md`: `[BGM play=+K]` → `new_music`
  внутри `*_fx` или отдельный `play music`. В главе 2 не сделано ни того, ни другого.
- **CLASSIFY**: `WARNING` (реализация существенно отличается от эталона; FAIL не ставится,
  т.к. соответствие «символ → файл» документально недоказано и зафиксировано PROVISIONAL).
- **DISPOSITION**: `PRESERVED — PROVISIONAL` с `???` (USER DECISION: либо принять
  конвенцию главы 3 и добавить `new_music="<symbol>"` в 13 точках, либо официально
  зафиксировать «BGM в проекте 2 не звучит»). Правок нет (режим аудита).
- **RECHECK / RECORD**: 13/0; в отчёт и маркер.

### F3. `overlay_screen`: PASS

10 карточек соответствуют 10 `[TITLE]`, K=13…22 однократны; глобально 58/58 уникальных
`from _call_overlay_screen*`. По образцу карточка не подменяет смену фона:
фоны идут через `fade_fx("flblack")` / `fade_fx("stage")`.
Classification: `PASS`, disposition: `PRESERVED — FUNCTIONAL`.

### F4. Маршрутизация `【移動】`: PASS с `???` по первому пункту

4 dict-элемента с `char`/`text`/`target`; все target-лейблы заканчиваются `return`
(обязательно для `renpy.call` в `portrait_choices.rpy`). М01/М02/М03 идут в реальные
сцены 19/20/21. М00 в JA — `scene ?` (`BK1B_M00.ks`), резолвера нет; выбран fallback
`ch2_2`, что честно обозначено `PROVISIONAL` в комментарии скрипта.
Classification: `PASS` (для M01–M03) + `CANDIDATE` (M00); disposition:
`PRESERVED — PROVISIONAL` / `???`.

### F5. Порядок операторов и ветки: PASS

Сканирование всех 474 `voice` показало: между `voice` и репликой нет `*_fx`,
`show_sprites` или `overlay_screen`. Все 7 меню имеют `$ choice_result = None`,
отдельные ветки и fallback; `else:` отсутствует, поэтому «неисключительных else» нет.
Classification: `PASS`, disposition: `PRESERVED — FUNCTIONAL`.

### F6. SE-алиасы: CANDIDATE / PROVISIONAL

4 `play sound sebXX` совпадают с 4 `[SE se play=…]`; но в `definitions.rpy`
алиасов `audio.seb*` нет. Та же практика принята в главе 3 (`play sound seb19` и др.),
медиа-архив лежит вне git, поэтому проверить наличие файлов нельзя.
Classification: `CANDIDATE`; disposition: `PRESERVED — PROVISIONAL` (как в главе 3).

### F7. Пустые `char_data[…]["sprite_choice"]` у пунктов `sprite_choice`

Ключи `siesta/saito/louise/tabitha` зарегистрированы, но поля пусты → наведение
на пункт выбора не показывает спрайт, в отличие от картинки в эталоне. По AGENTS §6
пустое поле = «нет доказанного ассета», а не догадка.
Classification: `CANDIDATE`; disposition: `PRESERVED — PROVISIONAL`.

## 5. Итог и чек-лист

- [x] Каждая реплика с `[voice N]` имеет ровно одну строку `voice` перед репликой (474/474, ID в порядке JA).
- [x] `[SPRITE]` → `show_sprites` (389 JA-тегов, 16 `None`), теги из JA, без выдуманных кодов.
- [x] `[EVENT_CG]` → `type="cg"`, первый после спрайтов — `fade_fx`; `[BG stage]` — без `type`.
- [x] `[VIBRATE]` → `shake_fx(strength=1)`.
- [x] `[SE play]` → 4 `play sound`; `[BGM stop]` → `stop music` (свёртка).
- [x] `[TITLE]` → 10 `overlay_screen` с уникальными K=13…22.
- [x] 7 `【選択肢】`-меню, 24 `update_sympathy`, 14 `tndl`, 3 `【条件分岐】`.
- [x] `【移動】` → `sprite_choice`, все 4 цели и возвраты, маршрутизация M00–M03.
- [x] `fx → sprites → voice → реплика`; границы `ch2_2/ch2_3/ch2_4`, конец `jump ch3`.
- [x] Утечек веток и неисключительных `else` нет; K и лейблы уникальны.
- [ ] `[BGM play]` → `new_music`/`play music`: **0 из 13** (F1, PROVISIONAL/???).

**Вердикт: `CANDIDATE`.** FATAL-ошибок и потерь текста/голосов нет; порт следует
конвенции `renpy-examples` по всем обязательным операторам, кроме стартов BGM.
Открытые вопросы: F1 (BGM), F2 (трактовка PROVISIONAL-тегов), F4/M00, F6/F7 (ассеты).
Сырых JA-тегов: **389 вызовов / 107 уникальных / 753 вхождения**.

---

## 6. RECHECK (2026-11-30) — закрытие F1 после правок BGM

Повторно прочитаны актуальные `script-ch2_{1,2,3,4}.rpy`, JA-источник и `events_full`
главы 2; правки в скрипты, `tl/` и справочники аудитором **не вносились**.

### F1 — полный цикл после правки

- **DETECT (до)**: JA — 13 `[BGM bgm play=…]`, в порте 0 `new_music`/`play music`.
- **INVESTIGATE (после)**: в порте 13 стартов — **11 `new_music` + 2 `play music`**,
  все с символическими именами из JA и комментариями «PROVISIONAL: JA <номер> … no numeric K».
  Числовые `t{K-1}` **не выдумывались**; использована уже принятая в главе 3 конвенция
  (`new_music="bgmb09"` и т.п.; `sf_effect.rpy` → `renpy.music.play(getattr(store.audio, name, name))`).
- **COMPARE**: последовательность символов в скрипте **точно совпадает** с JA:
  `bgmb26, bgma12, bgmb26, bgma02, bgma02, bgma01, bgmb26, bgmb24, bgmb02, bgm07, bgm05, bgmb11, bgm04`
  (13/13, по порядку событий JA 31, 53, 393, 484, 758, 809, 1011, 1064, 1238, 1435, 1573, 1727, 1934).
  Два старта, где нет `*_fx` в точке события, вынесены отдельной строкой `play music`
  (`script-ch2_1.rpy:19`, `script-ch2_2.rpy:186`) — по образцу `audio_and_doors.md`.
  Порядок `fx → sprites → voice → реплика` не нарушен: новых `voice`/реплик между fx и спрайтами нет.
- **CLASSIFY**: `WARNING` → **`PASS`** (пропущенный оператор устранён).
- **DECIDE / DISPOSITION**: `PRESERVED — PROVISIONAL`; вопрос «символ → файл BGM» остаётся
  открытым на уровне ассетов, но как **FAIL порта** F1 закрыт. RECHECK: 13/13.
- **RECHECK**: 11 `new_music` + 2 `play music` = 13; JA-последовательность идентична;
  голоса, маршруты и прочие инварианты перепроверены ниже.
- **RECORD**: настоящий раздел + `S1.result.md` (`STATUS: DONE`).

### Инварианты после правки

| Проверка (RECHECK) | Результат |
|---|---|
| Голоса `[voice N]` | 474/474 (137/100/135/102); последовательность numeric voice id **точно** совпадает с JA; все пары в манифесте, все `.ogg` на месте |
| BGM play | **13/13**, 11 `new_music` + 2 `play music`, символические имена/provisional, без выдуманного `tN` |
| `【移動】` → `sprite_choice` | **4/4**: все четыре target-лейбла существуют и заканчиваются `return`; M01→`ch2_3_s3`, M02→`ch2_4`, M03→`ch2_4_s2`, M00→fallback `ch2_2` (`???` в JA — `scene ?`) |
| `show_sprites` | 405 вызовов; 389 с JA-тегами, 107 уникальных, 753 вхождения; 16 `None`; новых/латинских тегов нет (ACCEPTABLE ADAPTATION + PROVISIONAL по AGENTS.md §6) |
| `[TITLE]` / K | 10/10; глобально 58/58 уникальных `from _call_overlay_screen*` |
| CG / BG / VIBRATE / SE | 6/6 `type="cg"`, BG без `type`, `shake_fx` 1/1, `play sound` 4/4 |
| Меню / симпатия / tndl / ветки | 7 меню, **24/24** `update_sympathy`, 14/14 `tndl`, 3 `【条件分岐】`; утечек веток и `else:` нет |
| Порядок операторов | нарушений не найдено (сканирование всех 474 `voice`) |

Косметическое наблюдение (не блокирующее): в 7 точках перед новым `new_music` стоит
уже выполненный `$ fade_fx("flblack")` + `stop music`; повторный `fade_fx` с тем же
изображением функционально безопасен. Classification `CANDIDATE`, disposition
`PRESERVED — FUNCTIONAL` (в аудиторском режиме правок не вносилось).

### Итог RECHECK

**STATUS: DONE. Вердикт: PASS.** Первичный `CANDIDATE` был вызван только F1; после
добавления 13/13 стартов BGM он закрыт. Оставшиеся F2 (трактовка PROVISIONAL-тега),
F4/M00, F6/F7 (ассеты) — не FAIL, а зафиксированные PROVISIONAL/`???` вопросы.
Правки аудитором не вносились, коммит не выполнялся.
