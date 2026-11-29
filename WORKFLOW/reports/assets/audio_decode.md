# S2: SOUND_ID.BIN STV -> WAV (bounded sample)

Дата: 2026-11-29

Источник: `SOURCE/original_resources/DECOMPILED/sound_id.bin`
Параметры: PSX ADPCM 16-byte frame, low nibble first, scale=20-shift, interleave 0x1000 (filename of the project decoder). ID 2..32 -> 44100 Hz stereo (BGM), ID 33+ -> 22050 Hz mono (SE) -- границы и частоты из `TOOLS/project_specific/decode_sfx_stv.py` и `TOOLS/project_specific/README.md`, не "на глазок".

Метод: штатный `decode_sfx_stv.py` не собирается в контейнере (`gcc`: missing stdio.h/crti.o). Алгоритм и константы один в один перенесены в `.tmp/s2_adpcm.c` и собраны как `.so` с `-nostdlib -nostdinc`; границы интерлиvinга и частоты сохранены.

| id | STV | WAV | STV bytes | Hz | ch | samples | RMS |
|---:|---|---|---:|---:|---:|---:|---:|
| 2 | SOUND_ID.BIN_00000002.STV | `SOURCE/decoded_resourses/music_wav/bgm_0002.wav` | 6209536 | 44100 | 2 | 5433344 | 3066 |
| 3 | SOUND_ID.BIN_00000003.STV | `SOURCE/decoded_resourses/music_wav/bgm_0003.wav` | 5332992 | 44100 | 2 | 4666368 | 8540 |
| 4 | SOUND_ID.BIN_00000004.STV | `SOURCE/decoded_resourses/music_wav/bgm_0004.wav` | 6266880 | 44100 | 2 | 5483520 | 2124 |
| 33 | SOUND_ID.BIN_00000021.STV | `SOURCE/decoded_resourses/sounds_wav/sfx_0033.wav` | 4423680 | 22050 | 1 | 7741440 | 9762 |
| 34 | SOUND_ID.BIN_00000022.STV | `SOURCE/decoded_resourses/sounds_wav/sfx_0034.wav` | 5136384 | 22050 | 1 | 8988672 | 6249 |
| 35 | SOUND_ID.BIN_00000023.STV | `SOURCE/decoded_resourses/sounds_wav/sfx_0035.wav` | 3514368 | 22050 | 1 | 6150144 | 4779 |
| 36 | SOUND_ID.BIN_00000024.STV | `SOURCE/decoded_resourses/sounds_wav/sfx_0036.wav` | 4423680 | 22050 | 1 | 7741440 | 4817 |
| 37 | SOUND_ID.BIN_00000025.STV | `SOURCE/decoded_resourses/sounds_wav/sfx_0037.wav` | 4644864 | 22050 | 1 | 8128512 | 10042 |
| 38 | SOUND_ID.BIN_00000026.STV | `SOURCE/decoded_resourses/sounds_wav/sfx_0038.wav` | 4202496 | 22050 | 1 | 7354368 | 7417 |
