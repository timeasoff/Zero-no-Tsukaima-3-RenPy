# S2 — проверка утилит в режиме без записи (`<PROJECT>`)

Дата: 2026-11-29. Ни один `--apply` не применялся; файлы справочников и
 сценария не перезаписывались утилитами.

| Утилита | Команда | Результат |
|---|---|---|
| Инвентаризация (scratch S2) | `python .tmp/s2_inventory.py` | 24573 записи, `inventory_entries.csv` создан; 2594/2594 TM2↔PNG `dims_match=YES` |
| Staging картинок (scratch S2) | `python .tmp/s2_images.py` | 1955 `bg`, 6 `cg`, 635 `unclassified`; существующие uppercase-файлы не тронуты |
| Seed справочника (scratch S2) | `python .tmp/s2_csv.py` | 2596 строк, `filename` пустой во всех |
| Декодер звука проекта | `python TOOLS/project_specific/decode_sfx_stv.py --src SOURCE/original_resources/DECOMPILED/sound_id.bin --out .tmp/s2_audio --ids 2,3,4,33,34,35,36,37,38 --dry-run` | `STV: 9 ... DRY-RUN`, список имён `sfx_NNNN.wav`, записи нет |
| Генератор справочника id | `python TOOLS/build_image_id_map.py --include-chara --dry-run` | `scanned ids: total=0`, `rows to write: 2596`, `filename filled: 0`, `kept (not in source): 2596`, `NOT written` (rc=0) |
| Подстановка имён вместо `id(K)` | `python TOOLS/replace_bg_placeholders.py` (по умолчанию dry-run; `--dry-run` не поддерживается) | вызов без `--apply`, изменений нет |
| Инвентаризация голосов (audio_converter) | не запускалась | голосовые WAV намеренно не трогались по заданию S2 |
| Статические проверки | `python TOOLS/check_project.py --no-report` | `labels=8 overlayK=0 strings=106 voices=0`, `errors=0 warnings=3 info=5`, `RESULT: OK` |
| Проверка WAV | `ffprobe ... bgm_0002.wav`, `ffprobe ... sfx_0033.wav` | `pcm_s16le`, 44100 Hz/2 ch и 22050 Hz/1 ch |

## Наблюдения (DETECT → CLASSIFY → DISPOSITION)

1. `build_image_id_map.py` нашёл **0** числовых image id: в доступных главах
   идентификаторы символические (`image=stage`, `image=BGA30A`, `image=EV04A`,
   спрайты — со списком параметров через запятую), а шаблон ищет `image=+\d+`.
   CLASSIFICATION `WARNING`; DISPOSITION `???` / `OPEN` — генератор не
   исправлялся, соответствие «символ → номер записи архива» не выдумывалось.
   Сходящиеся 2596 строк seed-справочника при этом сохранены (проверено
   dry-run) — после адаптации генератор допишет настоящие event id.
2. `replace_bg_placeholders.py` не имеет флага `--dry-run`: отсутствие
   `--apply` и есть безопасный режим. CLASSIFICATION `PASS`,
   DISPOSITION `PRESERVED — FUNCTIONAL`.
3. `decode_sfx_stv.py` не собирается в контейнере (`stdio.h`/`crti.o`).
   CLASSIFICATION `ERROR` (инфраструктура), DISPOSITION
   `PRESERVED — FUNCTIONAL`: утилита не изменялась; декодирование выполнено
   переносом её же алгоритма (см. `assets/audio_decode.md`).
4. `check_project` — `RESULT: OK` с новым CSV (E9/E10/W6 чистые), то есть
   seed-справочник не ломает текущие проверки. CLASSIFICATION `PASS`.
