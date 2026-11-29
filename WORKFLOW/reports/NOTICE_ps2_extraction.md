# ЗАМЕТКА: добавлен скилл `ps2-extraction` (извлечение данных)

Дата: 2026-11-29. Это отдельная заметка, чтобы новый скилл было легко заметить.

**Скилл:** `.agents/skills/ps2-extraction/SKILL.md`
**Зарегистрирован:** `AGENTS.md` §7 (таблица скиллов), точки входа и таблица
«Что какой пункт закрывает».

## Зачем

До порта первой главы нужно восстановить JA-источник из бинарных записей
PS2-образа. Раньше в репозитории был только метод (`WORKFLOW/EXTRACTION_METHOD.md`),
но сами утилиты извлечения отсутствовали. Скилл фиксирует, как именно
извлекать данные и как проверять результат.

## Три команды из корня проекта

```text
python TOOLS/extraction/disasm_scene.py       # деинтерлинг + дизассемблинг байткода
python TOOLS/extraction/build_ps2_source.py   # chapters/, events_full/, all_dialogues.txt, stats
python TOOLS/extraction/verify_extraction.py  # WORKFLOW/reports/extraction/verify.md → ALL CHECKS PASSED
```

У каждой утилиты есть `--help`; фактические аргументы и контрольные числа —
в профиле `WORKFLOW/reports/project_profile.md` (обезличенный код `<PROJECT>`).

## Куда пишется результат

* `SOURCE/decoded_resourses/text/{scripts,chapters,events_full,_diagnostics}/`,
  `all_dialogues.txt`, `chapter_map.txt`, `chapter_stats.json` — канон,
  JA **не редактируется**;
* `WORKFLOW/reports/extraction/verify.md` — отчёт верификации;
* `WORKFLOW/reports/log.md` — PROVISIONAL/??? и решения.

## Статус

На момент записи этой заметки утилиты извлечения создаются отдельной
подзадачей (`S1`) субагентом. Готовность считается только по
`ALL CHECKS PASSED` в отчёте верификации и заполненному профилю проекта —
не по словам «готово».

Смежные документы: `WORKFLOW/EXTRACTION_METHOD.md` (метод, формат байткода),
`.agents/skills/ps2-source/SKILL.md` (как читать готовый JA-источник).
