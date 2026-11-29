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

- speakers defined: 16
- overlay K: max=46 used=46 next_free=47
- voices: refs=2206 ogg=2206 missing=0
- image map: ids=2596 named=0 open=2596 | placeholders=0 in 0 file(s)
- labels=146 rpy=47 strings(strict=2687) tl_old=japanese:2702,russian:2702

