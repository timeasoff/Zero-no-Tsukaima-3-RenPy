# Глава 4 — независимый аудит `renpy-examples` (S3 / T20261129-232834-e3bf)

Дата: 2026-11-29. Роль: **свежий foreground-аудитор, только чтение**. Скрипты, `tl/*`,
справочники и журнал не изменялись; коммит не делался; интернет не использовался.

## 1. Изоляция и объект

Читались: `SKILL.md` и **все** `references/*.md` и **все** `full_port/ZnT1/script-ch*.rpy`
скилла `renpy-examples`; `AGENTS.md` (включая system update с новым правилом PROVISIONAL-тега),
`renpy-remaster-api/SKILL.md`, `WORKFLOW/reports/project_profile.md`, четыре `.rpy` главы 4,
 JA-источник и `events_full` главы 4, хелперы (`helpers.rpy`, `sf_effect.rpy`,
`show_sprites.rpy`, `sympathy.rpy`), `RENPY_GAME/game/characters.rpy`,
`WORKFLOW/references/image_id_map.csv`, `voice_id_map.csv`, `chapters/5` (для `label ch5`),
`WORKFLOW/reports/ch4/etalon.md` (разрешённый документ).

**Не читались** (по условию изоляции): `etalon_verify.md`, `etalon_audit2.md`,
`etalon_fix*.md`, `log.md`, `task_board.json`, чужие result-маркеры.

Объект: `RENPY_GAME/game/chapters/4/script-ch4_{1,2,3,4}.rpy`.
Границы: 4_1 = JA 1–608, 4_2 = 609–1010, 4_3 = 1011–1608, 4_4 = 1609–2052.
Всего 472 голоса.

**Вердикт (первичный, 2026-11-29): FAIL** (2 ERROR: F1 «сырые JA-теги sprites», F2
«не портированы CG-слои ev32/ev32a») при полном соответствии по голосам, границам,
симпатиям, тундэре, выбору и vibrate. **Сырых JA-тегов в `show_sprites` главы 4: 0**
(детально — раздел 4). **Финальный вердикт после RECHECK (2026-11-30): PASS** —
F1 и F2 исправлены и закрыты; см. раздел «RECHECK (финальный)» в конце отчёта.

## 2. Проверки по типам событий (счётчики JA ↔ код)

| Проверка | JA | Код главы 4 | Статус |
|---|---|---|---|
| `[voice N]` → `voice "…"` | 472 | 472 (уникальных; все в манифесте; 472 `.ogg` на месте) | PASS |
| `voice` непосредственно перед репликой | — | 472/472 (0 нарушений порядка) | PASS |
| Порядок fx → sprites → voice → реплика | — | 0 нарушений во всех 4 файлах | PASS |
| `[SPRITE hide]` → `show_sprites(None)` | 130 hide-событий (вкл. 55 `allchar`) | 130 `None` | PASS |
| `[SPRITE image=…]` → `show_sprites(...)` | 540 image-событий | 483 вызова / 761 тег (2 события слиты при последовательной смене) | PASS |
| `[BG stage image=stage]` → fx без `type` | 12 | 12 × `fade_fx("stage")` | PASS |
| `[EVENT_CG event image=…]` → fx `type="cg"` | 3 (`ev31`, `ev31b`, `BGA30C`) | 3 (`fade` + 2 `dissolve`, все `type="cg"`) | PASS |
| `[LAYER whitebase image=flwhite]` → flash | 1 | `flash_fx("flwhite", duration=1)` | PASS |
| `[LAYER image=ev32 / ev32a]` → fx `type="cg"` | 2 | **0** | **ERROR F2** |
| `[LAYER blackbase image=flblack]` → fx | 34 | 31 plain + 14 с `new_music` | PASS |
| `[BGM bgm play=…]` → `new_music` | 14 | 14 (символические JA-имена, `t{K-1}` не выдуман) | PASS |
| `[BGM bgm stop=N]` → `stop music` | 28 | 26 (4 сценовых stop-а перенесены в начало следующей сцены) | CANDIDATE F3 |
| `[SE se play=…]` → sound / hit / blow | 18 | 12 `play sound` + 5 `hit_fx` + 1 `blow_fx` | PASS / CANDIDATE F4 |
| `[VIBRATE vibrate(N)]` → `shake_fx(strength=N)` | 6 (1,2,1,1,1,3) | 6 (strength=1 ×4, =2 ×1, =3 ×1) | PASS |
| `[TITLE]` → `overlay_screen(...)`, K уникален | 12 | 12, K = 35…46, дублей в проекте нет | PASS |
| `【選択肢】` → `menu:` + результат | 21 seladd / 7 select | 7 menu (1+1+1+4), `$ choice_result`, ветки a/b/c | PASS |
| Взаимоисключаемость на стыках частей | — | `choice_result` переносится 4_1→4_2→4_3; `ch4_move_chosen` 4_3→4_4 | PASS |
| `【好感度】` (не tundere) → `update_sympathy` | 21 | 21, все значения и `char_key` сверены с `f.like_*` events_full | PASS |
| `ツンデレパラメータ` → `tndl` | 14 (±80) | 14, знаки и ветки совпадают с JA-строками | PASS |
| `【移動】` → `sprite_choice` + return-цели | 1 moveinit / 4 moveadd | 1 выбор, 4 цели, каждая `call …` + `return`; выбранная сцена не повторяется | PASS |
| `→ next scene` / границы | 22 | `ch4`→`ch4_2`→`ch4_3`→`ch4_4`→`ch5`; все 12 scene-лейблов на месте | PASS |
| `MOVIE`, `COFFEE`, `item`, `battle`, `wait*` | 0 | 0 | N/A (в главе нет) |

Дополнительно: `label ch5` существует (`chapters/5/script-ch5_1.rpy`); все
`from _call_overlay_screen_K` уникальны (макс. по проекту 58); `from _call_ch4_4_map_*`
и `_call_ch4_4_scene_*` уникальны; UTF-8/моjibake-проверка не выявила U+FFFD.

## 3. Находки (жизненный цикл сигнала: DETECT → INVESTIGATE → COMPARE → CLASSIFY → DECIDE → RECHECK → RECORD)

### F1. Сырые JA-теги `show_sprites` отсутствуют; все теги — латинские коды с номерами поз

- **DETECT**: `grep -P 'show_sprites.*[\p{Han}\p{Hiragana}\p{Katakana}]'` по
  `script-ch4_{1,2,3,4}.rpy` → **0 совпадений**. Все 483 не-`None` вызова используют
  `"s 2"`, `"l 1 angry"`, `"e 2 worried"`, `"c 1 happy"`, `"t 2 sad"`, `"g 1 shy"` и т.п.
- **INVESTIGATE**: в `image_id_map.csv` колонка `filename` пуста **у всех** строк;
  в `characters.rpy` `char_data[*]["sprite_choice"]` пусто **у всех** персонажей;
  справочника «тег → файл спрайта» нет. JA-события дают полные SET-флаги
  (`サイト image=タキシード,出,平常,中央,ポーズＢ`, `ルイズ image=出,ポーズＡ,怒り,貴族服,右`),
  но в port сохранены только speaking-код + номер позы + англоязычная эмоция;
  Флаги одежды (`タキシード`, `貴族服`) и часть выражений потеряны.
- **COMPARE**: утверждённые эталонные части того же проекта используют как раз
  сырые JA-теги: глава 1 — 548 строк с CJK в `show_sprites`, глава 2 — 389,
  глава 3 — 387 (`"ルイズ 水着 呆れ ポーズＢ"`, `"サイト ポーズＡ 悲しみ"`);
  глава 5 — гибрид (`"h ポーズＡ 悲しみ"`). `renpy-examples/references/sprites_and_voice.md`
  требует: «тег спрайта должен быть зарегистрирован в справочнике id».
  Обновлённый `AGENTS.md` §6 прямо разрешает PROVISIONAL-тег из JA-события
  (`"ルイズ 水着 呆れ ポーズＢ"`) и **запрещает выдумывать латинские коды и номера поз**.
- **CLASSIFY**: **ERROR** (отклонение от утверждённой конвенции ch1–3 и от явного запрета AGENTS.md; тег не зарегистрирован ни в `image_id_map.csv`, ни в `char_data`).
- **DECIDE / disposition**: **`???`** — требуется решение человека/портирующего агента о массовой замене 483 вызовов на PROVISIONAL JA-теги из соответствующих JA-событий (по правилу AGENTS.md). Рекомендация: перевести главу 4 в форму глав 1–3; до решения считать текущие теги `PROVISIONAL` без доказательства соответствия.
- **RECHECK**: повторный подсчёт разными методами (`grep -cP` на CJK, поиск `\uXXXX`, проверка не-ASCII в аргументах) — 0 сырых тегов подтверждено.
- **RECORD**: настоящий отчёт.
- Примечание о конфликте промпта: в задании указано «по эталону это НЕ зарегистрированные теги — коды из characters.rpy/…». Фактический эталон репозитория (главы 1–3) и обновлённый `AGENTS.md` говорят противоположное; по приоритету `AGENTS.md` (§1) принята его формулировка. Это расхождение зафиксировано здесь, а не «решено молча».

### F2. Не портированы CG-слои `ev32` / `ev32a` (`type="cg"`)

- **DETECT**: JA 527–528: `[LAYER lay01 image=ev32, level=5]`, `[LAYER lay02 image=ev32a, level=4]`;
  в `script-ch4_1.rpy`around 441–446 есть только `fade_fx("flblack")`, `flash_fx("flwhite")`,
  `new_music="bgmb05"`; вызовов `ev32`/`ev32a` нет (проверено grep по всем `.rpy`: они есть
  только в `chapters/5/script-ch5_2.rpy` с `type="cg"`).
- **INVESTIGATE**: переход закрыт белой вспышкой и последующими спрайтами, поэтому
  визуально почти не видны; но событие источника существует и в
  `WORKFLOW/reports/ch4/etalon.md` эти имена перечислены как PROVISIONAL-ассеты.
- **COMPARE**: `renpy-examples/references/fx_effects.md` и требование задачи:
  `[LAYER image]` → fx `type="cg"`; чек-лист SKILL.md: «каждый `[BG]`/`[EVENT_CG]` → `*_fx`».
- **CLASSIFY**: **ERROR** (пропущенный вызов при наличии события в JA; не «другая реализация»).
- **DECIDE / disposition**: **`???`** — нужен PROVISIONAL-вызов
  `$ fade_fx("ev32", type="cg")` / `$ dissolve_fx("ev32a", type="cg")` (или id(K), если
  соответствие будет доказано) в точке JA 527–528; правка — портирующему агенту.
- **RECHECK**: `grep -rn 'ev32' RENPY_GAME/game --include='*.rpy'` → только ch5. Подтверждено.

### F3. Четыре сценовых `[BGM bgm stop=2000]` не имеют явного `stop music`, хотя комментарии утверждают «ported»

- **DETECT**: JA 1713, 1820, 1940, 2045 (`stop=2000`). В `ch4_4` на концах сцен 0042–0045
  (строки 196, 343, 510, 662) стоит комментарий «se, bgm stop, blackbase, ev hide — ported
  (PROVISIONAL)», но за ним сразу `return`; `stop music` нет. Всего `stop music` = 26
  против 28 событий stop в JA.
- **INVESTIGATE**: 다음 сцена начинается с `stop music fadeout 2.0` + `fade_fx("flblack", new_music=…)`;
  `scene_fx()` внутри `new_music` тоже останавливает трек. Функционально пауза/затухание
  сохранены, но на границе `return`→`label`, а не в точке источника.
- **COMPARE**: `renpy-remaster-api` / `audio_and_doors.md`:stop → `stop music fadeout`;
  etalon.md заявляет 26 stop — число совпадает с кодом, но не с JA (28).
- **CLASSIFY**: **WARNING / CANDIDATE** (не пропуск музыки по смыслу, а неточность позиции
  оператора + неточный комментарий «ported»).
- **DECIDE / disposition**: **`ACCEPTABLE ADAPTATION`** (переход перенесён в начало следующей
  сцены) с обязательной правкой комментариев; для последней сцены (0045) stop обеспечивается
  `jump ch5`. Оставлено на усмотрение портирующего агента.

### F4. Шесть SE с явными именами заменены-generic hit/blow

- **DETECT**: JA SE play: `seb16` (625), `seb26` (874), `seb21` (1336/1370/1410), `seb17` (1590)
  → в коде `$ hit_fx()` ×5 и `$ blow_fx()` ×1. Остальные 12 SE → `play sound sebNN`.
- **INVESTIGATE**: `hit_fx()` играет встроенный `sound="punch"`, `blow_fx()` — `sound="blow"`;
  алиасы `seb16/seb21/seb17/seb26` в `definitions.rpy` не зарегистрированы (там только `audio.t2`).
- **COMPARE**: `audio_and_doors.md`: удар → `hit_fx`, взрыв → `blow_fx`; имя из источника
  «на глазок» не выдумывают. Задача прямо допускает «[SE]→sound/hit/blow».
- **CLASSIFY**: **CANDIDATE** (маппинг допустим по эталону, но конкретный SE из JA теряется;
  проблема алиасов BGM/SE — общепроектная, не специфика главы 4).
- **DECIDE / disposition**: **`ACCEPTABLE ADAPTATION`** до появления справочника SE;
  рекомендуется `hit_fx(sound="sebNN")` / явный `play sound` после регистрации алиасов.

### F5. Пустой условный блок для `*sel_result01/02/03`

- **DETECT**: `script-ch4_2.rpy:86–91` — `if choice_result == "a": pass / elif "b": pass / else: pass`.
- **INVESTIGATE**: JA 664–666 (events 2157–2169) меняет только спрайты, реплик нет;
  FX не портирован из-за отсутствия доказанного id.
- **CLASSIFY**: **WARNING** (mёртвая ветка, не влияет на поток).
- **DECIDE / disposition**: **`PRESERVED — FUNCTIONAL`** + одна строка в отчёте по правилу
  «нереализуемые вызовы»; удалять/переписывать без нужды не рекомендуется.

## 4. Отдельный пункт: «сырые японские теги» в `show_sprites`

**Число: 0.** Метод подсчёта: `grep -cP 'show_sprites.*[\x{3040}-\x{30FF}\x{4E00}-\x{9FFF}]'`
по каждому файлу → `4_1: 0, 4_2: 0, 4_3: 0, 4_4: 0`; проверка на любые не-ASCII в
аргументах `show_sprites` → 0. CJK в файлах есть, но **только в комментариях**
(annotation `# JA 1011: サイト …`, `# JA ツンデレパラメータ`), не в исполняемых тегах.

Контраст по проекту (число строк `show_sprites` с CJK): ch1 = 548, ch2 = 389,
ch3 = 387, ch5 = 259, **ch4 = 0**. Все 483 не-`None` вызова главы 4 построены по схеме
из `WORKFLOW/reports/ch4/etalon.md` (`サイト→s`, `ルイズ→l`, `ポーズＡ/Ｂ→1/2`,
`怒り→angry`, …), т.е. это латинские коды + номера поз + английские эмоции.
Поскольку `filename` в `image_id_map.csv` пуст и `char_data[*]["sprite_choice"]` пуст,
соответствие «тег → файл» не доказано; по обновлённому `AGENTS.md` §6 такие коды и номера
поз выдумывать запрещено, а допустима PROVISIONAL-forma из самого JA-события.
Оформлено как **F1: classification `ERROR`, disposition `???`** (см. раздел 3).

## 5. Незарегистрированные сущности (PROVISIONAL)

- **Спрайты**: все теги `s/l/e/c/g/t` + позы — файлы в `images/characters/` не
  зарегистрированы, `char_data[*]["sprite_choice"]` пусто (F1).
- **Фоны/CG/слои**: `flblack`, `flwhite`, `stage`, `ev31`, `ev31b`, `BGA30C` —
  `filename` в `image_id_map.csv` пуст; `ev32/ev32a` не портированы (F2).
- **BGM**: `bgma19`, `bgma12`, `bgma13`, `bgmb05`, `bgma17`, `bgma14`, `bgm04`,
  `bgmb10`, `bgmb11`, `bgmb07` — числового `K` в events_full нет, `t{K-1}` не применён.
- **SE**: `seb12/13/14/17/18/21/26/27/28/36/37` — алиасы в `definitions.rpy` отсутствуют.
- **Говорящие**: все участники (`s`, `l`, `e`, `c`, `g`, `t`, `unk`) зарегистрированы
  в `characters.rpy`; незарегистрированных speaking role в главе 4 нет.

## 6. Чек-лист `renpy-examples` (итог по образцу)

- [x] `[voice N]` → ровно одна строка `voice` перед репликой (472/472).
- [x] `[BG]`/`[EVENT_CG]` → `*_fx`; CG с `type="cg"` (3/3); первый CG после спрайтов — fade.
- [ ] `[SPRITE]` → `show_sprites`; **тег не зарегистрирован / латинский код вместо JA-тега (F1)**.
- [ ] `[LAYER image=ev32/ev32a]` → fx `type="cg"` — **пропущено (F2)**.
- [x] `【選択肢】` → короткая реплика + `menu:` + отдельный результат (7/7); `【移動】` → `sprite_choice`.
- [x] `【好感度】` → `update_sympathy` (21/21); tundere → `tndl` (14/14).
- [x] `[TITLE]` → `overlay_screen` с уникальным K (12/12).
- [x] Целевые лейблы `*_choice` заканчиваются `return`; границы и `jump ch5` на месте.
- [x] Порядок fx → sprites → voice → реплика соблюдён во всех 4 частях.

## 7. Итог

**FAIL.** Функциональная механика главы 4 (голоса, прерывания, симпатия, развилки,
移動, vibrate, границы) портирована полно и в правильном порядке; замечания F3–F5 носят
характер CANDIDATE/WARNING. Блокирующими являются F1 (0 сырых JA-тегов, 483 вызова с
незарегистрированными латинскими кодами/номерами поз — противоречие с etalon ch1–3 и
новым правилом `AGENTS.md`) и F2 (2 CG-слоя без `type="cg"`). Оба требуют решения
человека/портирующего агента; аудитор скрипты не трогал.

### Примечание о параллельной правке

Во время аудита другой агент внёс правку в `script-ch4_3.rpy` (перенос `$ tndl(-80)` из
ветки `else` в `elif choice_result == "b"`, строка 387). Аудитор эту правку не делал.
Выводы проверены **по текущему состоянию файла** после правки: 14/14 `tndl` стоят в
своих ветках по JA (1309 → b, 1325 → c и т.д.). Счётчик сырых JA-тегов проверен повторно
после правки — по-прежнему 0.

---

# RECHECK (финальный, 2026-11-30)

Аудитор v3 (S3) перечитал актуальные `script-ch4_{1,2,3,4}.rpy` после правок другой
подзадачи. Скрипты/tl/хелперы аудитором **не изменялись**, интернет не использовался.
Запрещённые отчёты и чужие маркеры по-прежнему не читались.

## Закрытие F1 — ПОДТВЕРЖДЕНО

- Все 483 former-латинских вызова заменены на PROVISIONAL JA-теги:
  `show_sprites` всего **613**, из них `None` — **130**, с сырым JA-тегом — **483**.
- **Латинских кодов: 0** (проверка всех строковых аргументов регуляркой
  `[a-zA-Z]+(\s+\d+)?(\s+[a-zA-Z]+)*` → 0 совпадений).
- **Служебных токенов: 0** (`出`, `消去`, `左`, `右`, `中央`, `中` — token-level
  разбор всех 483 тегов → 0 вхождений).
- Теги построены по `AGENTS.md` §6 — tagname + SET-флаги в порядке источника:
  - JA 35 `タキシード,出,平常,中央,ポーズＢ` → `"サイト タキシード 平常 ポーズＢ"`;
  - JA 61 `出,ポーズＡ,怒り,貴族服,右` → `"ルイズ ポーズＡ 怒り 貴族服"`;
  - в costume-сценах сохранён флаг `魔法少女` (129 вхождений), ранее потерянный.
- 20 уникальных токенов, все описательные (`サイト`, `ルイズ`, `ポーズＡ/Ｂ`,
  `平常`, `怒り`, `呆れ`, `笑い`, `悲しみ`, `疑念`, `照れ`, `タキシード`, `貴族服`,
  `魔法少女`, `スーツ`, `エレオノール`, `カトレア`, `タバサ`, `ギーシュ`, `通常`).
- Итог: **F1 ERROR → FIXED**, disposition пересмотрена с `???` на `FIXED`.

## Закрытие F2 — ПОДТВЕРЖДЕНО

- `script-ch4_1.rpy:445` → `$ fade_fx("ev32", type="cg")  # PROVISIONAL: JA ev32`
- `script-ch4_1.rpy:446` → `$ dissolve_fx("ev32a", type="cg")  # PROVISIONAL: JA ev32a`
- Вызовы стоят точно в точке JA 527–528 (после `new_music="bgmb05"`, перед
  `flash_fx("flwhite")` и спрайтами), в порядке fx → sprites → voice.
- Всего `type="cg"` в главе 4: **5** = 3 `[EVENT_CG event image]` (`ev31`, `ev31b`,
  `BGA30C`) + 2 `[LAYER image]` (`ev32`, `ev32a`) — полное покрытие источника.
- Итог: **F2 ERROR → FIXED**, disposition пересмотрена с `???` на `FIXED`.

## Ре-проверка остальных пунктов

| Проверка | Результат RECHECK |
|---|---|
| Голоса | **472/472** (134/101/130/107); 472 уникальных, все в `voice_id_map.csv`, 472 `.ogg`; 0 нарушений «voice перед репликой» |
| Порядок fx→sprites→voice→реплика | 0 нарушений |
| `[TITLE]` → `overlay_screen` | 12/12, K=35…46, дублей в проекте нет |
| `【好感度】` → `update_sympathy` | 21/21, значения и `char_key` по `f.like_*` |
| ツンデレパラメータ → `tndl` | 14/14, знаки и ветки по JA (в т.ч. 1309 → `elif b`) |
| `【選択肢】` → `menu:` | 7/7, `$ choice_result`, стыки 4_1→4_2→4_3 взаимоисключаемы |
| `【移動】` → `sprite_choice` | 1 выбор / 4 цели, каждая `call …` + `return`; `ch4_move_chosen` не даёт дубля сцен 0042–0045 |
| `[VIBRATE]` → `shake_fx(strength=N)` | 6/6: strength 1×4, 2×1, 3×1 — совпадает с `vibrate(level)` |
| `[BG stage]` / `[BGM play]` / `[BGM stop]` | 12 / 14 / 26 — без изменений, PASS/CANDIDATE как раньше |
| `[SE]` | 12 `play sound` + 5 `hit_fx` + 1 `blow_fx` = 18 — без изменений |
| Границы | `ch4→ch4_2→ch4_3→ch4_4→ch5`, `label ch5` существует |
| F3 / F4 / F5 | остались CANDIDATE / CANDIDATE / WARNING — не FAIL, правки не требовали |

**Итог RECHECK: PASS.** Оба блокирующих нахождения (F1, F2) закрыты и переклассифицированы
в `FIXED`; голосов 472/472; все остальные проверки остаются PASS. Итоговый вердикт аудита
v3 меняется с **FAIL** на **PASS**.

