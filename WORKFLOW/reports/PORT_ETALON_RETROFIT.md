# Переделка портов глав 1–5 по эталону `renpy-examples`

Дата: 2026-11-29. Причина: в текущих частях есть `voice`, `menu`, `overlay_screen`
только для тайтлов, но **почти нет** `*_fx`, `show_sprites`, `sprite_choice`-целей с
`return`, `tndl`, `play sound/music`, правильных переходов между главами. По
`renpy-examples` это пропуск порта, а не «другая реализация».

## Правила (переносим порядок и состав операторов, НЕ имена другой игры)

1. JA-канон читать в `SOURCE/decoded_resourses/text/chapters/chapter_NN_scenesXXXX-YYYY.txt`;
   точные аргументы — в `SOURCE/decoded_resourses/text/events_full/`.
2. Для каждой физической строки JA-источника в соответствующей части:
   - `[BG stage image=<sym>]` / смена локации → `$ fade_fx("<sym>")` или
     `$ dissolve_fx("<sym>")`. Первый CG после спрайтов → `$ fade_fx("<sym>", type="cg")`.
     Имя `<sym>` брать **из JA-строки** (например `BK1A_00`, `flblack`, `stage`), не выдумывать.
   - `[EVENT_CG event image=<sym>]` → `$ fade_fx("<sym>", type="cg")` (первый,
     покрывающий) / `$ dissolve_fx("<sym>", type="cg")`.
   - `[SPRITE layN image=<sym1>,<sym2>…]` → `$ show_sprites(("<sym1> <sym2>",))`
     (до 3 sprites; `show_sprites(None)` при hide всех / `allchar hide`).
     **Правило тега (решение пользователя 2026-11-29):** если соответствие тега
     конкретному файлу спрайта не доказано (`image_id_map.csv` с пустым
     `filename`), в `show_sprites` пишется **последовательность исходных
     символических токенов из `SET`-события**: `tagname` + поля со значением
     `true` в порядке источника, кроме служебных `出`, `消去` и позиций
     `左/右/中`. Пример: `SET ルイズ(出="true", 水着="true", 呆れ="true",
     ポーズＢ="true", tagname="ルイズ", 中="true")` →
     `show_sprites("ルイズ 水着 呆れ ポーズＢ")`. Такой тег описывает, что
     именно изображено на спрайте, и считается `ACCEPTABLE ADAPTATION` /
     `PROVISIONAL`, пока нет доказательства соответствия. Выдумывать
     латинские коды и номера поз запрещено; после заполнения справочника
     имена подставляются утилитой.
   - `[LAYER white …]` → `$ flash_fx("white", duration=…)`; `[VIBRATE vibrate(N)]` → `$ shake_fx(strength=N)`.
   - `[SE …]` удар/взрыв → `$ hit_fx()` / `$ blow_fx()`; остальные — `play sound < sym>`
     (алиас объявлять в `definitions.rpy` **не здесь**, PROVISIONAL в отчёте).
   - `[BGM …]` → `$ new_music="t{K-1}"` внутри `*_fx`; если числового `K` нет —
     `stop music fadeout 1.0` по `stop=`, а подстановку `tN` **не выдумывать**:
     PROVISIONAL + отчёт.
   - `[TITLE title(…)]` → уже есть `call overlay_screen(...)`; проверить уникальность
     `K` и не делать overlay на каждый фон (антипаттерн эталона).
   - `【好感度】X ±N` → уже есть `update_sympathy`; **добавить** отдельную шкалу
     `$ tndl(±M)` там, где в `events_full` есть `ツンデレパラメータ(param=…)`.
   - `【選択肢】` → `menu:` + результат (уже есть); симпатию/тундэре менять на ветке.
   - `【移動】`/`【デート】` → `$ sprite_choice([...])` / `$ portrait_choice([...])`;
     каждый target-лейбл обязан заканчиваться `return` (сейчас часто `jump` — исправить).
   - Конец части → `jump ch<N>_<M+1>`; конец главы → `jump ch<N+1>`
     (сейчас везде `jump project_entry` — исправить, для главы 5 → `jump ch6`).
3. Порядок строк внутри реплики: эффект → спрайты → `voice "…"` → реплика.
   Существующие EN/RU-строки, `old/new` и голосовые строки **не трогать**.
4. Символические имена ассетов из JA — канон; соответствие имени файлу не доказано →
   PROVISIONAL в отчёте главы. Никаких имён «на глазок» и никаких выдуманных `tN`.
5. После правок: `python TOOLS/check_project.py` → `RESULT: OK`,
   `check_renpy_syntax.py --chapter <N>`, `renpy_gui_smoke.py compile` rc=0.
   Новых translatable-строк не добавлять — значит `tl/` трогать не нужно.

## Источники эталона

`.agents/skills/renpy-examples/references/*.md` (9 файлов) и
`.agents/skills/renpy-examples/full_port/ZnT1/script-ch*.rpy` (12 файлов) — читать
как образец конвенции; имена/номера оттуда НЕ копировать.
