# check_project — отчёт автопроверок

Команда: `python TOOLS/check_project.py` (опция `--chapter N` ограничивает проверку одной главей).

Строго (ERROR) проверяются строки в `RENPY_GAME/game/chapters/`; остальной игре — предупреждения; `game/remark/` исключён (у него свои файлы на каждый язык).

## ERROR (0)

- нет

## WARNING (3)

- W5 83 string(s) outside RENPY_GAME/game/chapters/ missing in tl/japanese (UI/screens)
- W5 83 string(s) outside RENPY_GAME/game/chapters/ missing in tl/russian (UI/screens)
- W2 0 ogg not referenced by any script

## INFO (5)

- speakers defined: 17
- overlay K: max=111 used=111 next_free=112
- voices: refs=4463 ogg=4463 missing=0
- image map: ids=2596 named=0 open=2596 | placeholders=0 in 0 file(s)
- labels=260 rpy=68 strings(strict=5616) tl_old=japanese:5632,russian:5632

