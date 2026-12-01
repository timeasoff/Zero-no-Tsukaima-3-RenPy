# check_project — отчёт автопроверок

Команда: `python TOOLS/check_project.py` (опция `--chapter N` ограничивает проверку одной главей).

Строго (ERROR) проверяются строки в `RENPY_GAME/game/chapters/`; остальной игре — предупреждения; `game/remark/` исключён (у него свои файлы на каждый язык).

## ERROR (0)

- нет

## WARNING (3)

- W5 83 string(s) outside RENPY_GAME/game/chapters/ missing in tl/japanese (UI/screens)
- W5 83 string(s) outside RENPY_GAME/game/chapters/ missing in tl/russian (UI/screens)
- W2 2 ogg not referenced by any script

## INFO (5)

- speakers defined: 20
- overlay K: max=152 used=152 next_free=153
- voices: refs=5789 ogg=5791 missing=0
- image map: ids=2596 named=0 open=2596 | placeholders=0 in 0 file(s)
- labels=363 rpy=80 strings(strict=7466) tl_old=japanese:7485,russian:7485

