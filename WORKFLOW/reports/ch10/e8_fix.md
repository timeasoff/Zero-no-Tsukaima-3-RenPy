# E8 / неверный язык в `tl/japanese` главы 10 (часть 10_2) — исправление S10

Задача: `T20261130-101032-3335`, субагент S10.
Источник находки: S8 (Analyzer, фаза 2) — два `REPORT_ONLY / LEAD FIX REQUIRED` пункта:
`tl/japanese/choices.rpy:568–587` и `tl/japanese/overlays.rpy:330–339`.

## Постановка проблемы

В JA-бакете (`tl/japanese`) 10 пар `new` в `choices.rpy` (part 10_2) и 5 пар `new` в
`overlays.rpy` (part 10_2) содержали **русский** текст вместо канонического JA. Это
нарушение E8 (язык файла japanese). Соседние части 10_1 и 10_3 в тех же бакетах содержат
корректный JA — исправление приведено к тому же виду.

## Жизненный цикл сигнала

- **DETECT**: S8, items 2 и 3 раздела «ВОПРОСЫ» (`S8.result.md`); подтверждено чтением файлов.
- **INVESTIGATE**: сверка с JA-каноном
  `SOURCE/decoded_resourses/text/events_full/chapter_10_scenes0112-0125.txt`
  (MAPDEST 2613–2616, CHOICE 2716–2718, 3680–3682, TITLE 8/506/899/1328/...).
- **COMPARE**: все 10 choice-строк и 5 титров имеют точное JA-соответствие в источнике;
  форма титра 『魔法の力がなくなっても…』 совпадает с 10_1/10_3.
- **CLASSIFY**: `ERROR` (E8 — неверный язык JA-бакета).
- **DECIDE**: `FIXED` — заменить только `new` на дословный JA-оригинал; `old` и inline-теги
  не трогать; JA-источник не редактируется.
- **EDIT**: 10 + 5 замен `new`.
- **RECHECK**: `check_project.py` → `RESULT: OK` (errors=0), `check_renpy_syntax.py --chapter 10`
  → `OK`, строгий UTF-8-декод (U+FFFD=0), `git diff` — только 15 строк `new` в двух JA-файлах.
- **RECORD**: настоящий отчёт и `S10.result.md`.

## Таблица правок

### `RENPY_GAME/game/tl/japanese/choices.rpy` (568–587, 10 пар)

| `old` (не менялся) | было `new` (RU) | стало `new` (JA) | JA-опора |
|---|---|---|---|
| `Corridor{c01}` | Коридор | 廊下 | MAPDEST 2613 |
| `Ballroom{c02}` | Бальный зал | ダンスホール | MAPDEST 2614 |
| `Antechamber{c03}` | Гардеробная | 控え室 | MAPDEST 2615 |
| `Ballroom{c04}` | Бальный зал | ダンスホール | MAPDEST 2616 |
| `Walk around.{c05}` | Погулять. | 歩き回る | CHOICE 2716 |
| `Look for someone.{c06}` | Найти кого-нибудь. | 誰かを探す | CHOICE 2717 |
| `Give up.{c07}` | Сдаться. | あきらめる | CHOICE 2718 |
| `Stupid dog!!{c08}` | Глупый пёс!! | バカ犬！！ | CHOICE 3680 |
| `Kick his shameless side!{c09}` | Пнуть его за наглость! | 無節操なところを蹴ってやる！ | CHOICE 3681 |
| `Stupid familiar!{c10}` | Глупый фамильяр! | このバカ使い魔っ！ | CHOICE 3682 |

### `RENPY_GAME/game/tl/japanese/overlays.rpy` (330–339, 5 пар)

| `old` (не менялся) | было `new` (RU) | стало `new` (JA) |
|---|---|---|
| `Even Without Magic…{ch10_2_s01}` | Даже без магии…{ch10_2_s01} | 『魔法の力がなくなっても…』 |
| `Even Without Magic…{ch10_2_s02}` | Даже без магии…{ch10_2_s02} | 『魔法の力がなくなっても…』 |
| `Even Without Magic…{ch10_2_s03}` | Даже без магии…{ch10_2_s03} | 『魔法の力がなくなっても…』 |
| `Even Without Magic…{ch10_2_s04}` | Даже без магии…{ch10_2_s04} | 『魔法の力がなくなっても…』 |
| `Even Without Magic…{ch10_2_s05}` | Даже без магии…{ch10_2_s05} | 『魔法の力がなくなっても…』 |

JA-опора: `TITLE title(name="『魔法の力がなくなっても…』")` — строки 8, 506, 899, 1328,
3084, 3858, 4216, 4691, 5652, 6082, 6355, 6845 и др. Форма титра без inline-тега —
как в корректных блоках 10_1 (overlays.rpy:320–328) и 10_3 (overlays.rpy:342+).

## Границы правки

- `old` и inline-теги (`{cNN}`, `{ch10_2_sNN}`) **не тронуты**.
- EN/RU-скрипты, `tl/russian`, `.rpy`-сценарии, JA-источник, манифесты и аудиты — **не трогались**.
- Коммит не делался; интернет не использовался.

## Проверки

- `python TOOLS/check_project.py` → `errors=0 warnings=3 info=5`, `RESULT: OK`.
  E8 в отчёте отсутствуют (до правки присутствовали как ошибки языка JA-бакета).
- `python TOOLS/check_renpy_syntax.py --chapter 10` → `OK — проблем не найдено`.
- Строгий UTF-8-декод обоих правленых файлов: `U+FFFD = 0`.
- `git diff`: ровно 10 замен `new` в `choices.rpy` + 5 в `overlays.rpy`, все — в JA-бакете part 10_2.

## PROVISIONAL / ??? / ОСТАЛОСЬ

Нет. Все 15 правок имеют прямую JA-опору в источнике; неопределённостей нет.
Остальные находки S8 (STRUCTURAL `script-ch10_3.rpy:551`) и известные `warnings` check_project
не входят в область этой задачи и не менялись.

---

Итог по главе 10: оба E8-пункта, переданных S10, закрыты; герметичность JA-бакета
восстановлена (10_1 / 10_2 / 10_3 теперь согласованы).
