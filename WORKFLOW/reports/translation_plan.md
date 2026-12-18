# Статус перевода

Статус ведётся под кодом `<PROJECT>` (см. `WORKFLOW/reports/project_profile.md`);
конкретные главы и части — из профиля проекта.

## Источник (этап извлечения)

- [x] JA-источник восстановлен из PS2-байткода: `SOURCE/decoded_resourses/text/`
      (600 `scripts/`, 100 `chapters/` + служебная группа, `events_full/`,
      `all_dialogues.txt`, `chapter_map.txt`, `chapter_stats.json`)
- [x] верификация извлечения: `WORKFLOW/reports/extraction/verify.md` → `ALL CHECKS PASSED`
- [x] профиль проекта заполнен фактическими параметрами (обезличенно)
- [x] **переделка глав 1–5 по эталону `renpy-examples`**: добавлены `*_fx`,
      `show_sprites`, `tndl`, `play sound/music`, `return` в целях `sprite_choice`,
      переходы `jump ch<N+1>`; проверки зелёные (отчёты `ch{1..5}/etalon.md`)
- [x] независимая перепроверка глав 1–5 по эталону: 7 FAIL найдено и FIXED,
      RECHECK FAIL=0 (`WORKFLOW/reports/ch{1..5}/etalon_verify.md`, `etalon_fix.md`)
- [x] аудит v3 (свежие изолированные сессии): BGM ch1/ch2, теги ch3/ch4/ch5,
      CG ev32/ev32a, главная линия ch3/ch5 — все FAIL FIXED; финальный RECHECK
      PASS, FAIL=0 (`WORKFLOW/reports/ch{1..5}/etalon_audit3.md`)

## Главы

### Глава 1 (`PROVISIONAL` ↔ источник `chapter_01`, сцены 0..11) — ✅

- [x] `1_1` ✅ EN/JA/RU · 136 голосов + 136 ogg · old/new в tl · отчёт · аудиты
- [x] `1_2` ✅ EN/JA/RU · 147 голосов (283 всего) · old/new в tl · отчёт · аудиты
- [x] `1_3` ✅ EN/JA/RU · 136 голосов (419 всего) · old/new в tl · отчёт · аудиты
- [x] `1_4` ✅ EN/JA/RU · 100 голосов (519 всего) · old/new в tl · отчёт · аудиты
- [x] `1_5` ✅ EN/JA/RU · 130 голосов (649 всего) · old/new в tl · отчёт · аудиты

**Итог главы 1:** 649/649 голосов с `.ogg`, 5 отчётов, check_project / syntax /
typography / compile зелёные; аудиторы A/B/C + Analyzer: 10 CONFIRMED_ERROR
исправлено, 3 DISPUTED + 20 OPTIONAL REPORT_ONLY, 238 FALSE_POSITIVE; полный
аудит S13 — 0 правок. Масштаб симпатии закрыт (`10`/`5` по `events_full`).
OPEN/DEFERRED: ассеты BGM/SE/CG/спрайтов, `-сан`, цундэрэ-параметр, переход
после главы — в журнале и `WORKFLOW/reports/ch1/5.md` §10.

### Глава 2 (`PROVISIONAL` ↔ источник `chapter_02`, сцены 12..21) — ✅

- [x] `2_1` ✅ EN/JA/RU · 137 голосов + 137 ogg (786 всего) · old/new в tl (219 пар) ·
      отчёт `ch2/1.md` · check/syntax/typography/compile зелёные; PROVISIONAL: новые
      speaking roles, `-сан`, `？？？`, BGM/SE/CG/спрайты, цели `【移動】`
- [x] `2_2` ✅ EN/JA/RU · 100 голосов + 100 ogg (886 всего) · old/new в tl (150 пар) ·
      отчёт `ch2/2.md` · check/syntax/typography/compile зелёные; PROVISIONAL: имя `ch2.<spk>`,
      `-сан`, `？？？`/`louise`, BGM/SE/CG/спрайты, цели `【移動】` из 2_1; заглушка `2_3` для E7
- [x] `2_3` ✅ EN/JA/RU · 135 голосов + 135 ogg (1021 всего) · old/new в tl (166 пар) ·
      отчёт `ch2/3.md` · check/syntax/typography/compile зелёные; PROVISIONAL: `-сан`
      (`Tabitha-san`), ключи `tabitha`/`siesta`, BGM/SE/CG/спрайты, title-bg; сцена 0019
      (`海岸 → scene 19`, `BK1B_M01`) имеет лейбл `ch2_3_s3`, но переадресация метки из 2_1
      — решение человека; заглушка `2_4` для E7
- [x] `2_4` ✅ EN/JA/RU · 102 голоса + 102 ogg (1123 всего) · old/new в tl (145 пар) ·
      отчёт `ch2/4.md` · check/syntax/typography/compile зелёные; M02/M03 из `2_1`
      закрыты лейблами `ch2_4`/`ch2_4_s2`; PROVISIONAL: переход после главы
      (`project_entry`), `eleonore`/`louise`, BGM/SE/CG/спрайты/title-bg

**Итог главы 2:** 474/474 голосов с `.ogg`, 4 отчёта, 680 пар `old/new` на язык,
check_project / syntax / typography ru|en|ja / compile зелёные; цепочка
`ch2 → ch2_2 → ch2_3 → ch2_4 → project_entry`. OPEN/DEFERRED: соглашение о следующем
режиме, `-сан` game 2, переадресация `ch2_1_map_01`, реальные ассеты,
ツンデレパラメータ — в журнале и `WORKFLOW/reports/ch2/4.md` §10.
Аудиты A/B/C + Analyzer: 7 `CONFIRMED_ERROR`→FIXED, 10 OPTIONAL REPORT_ONLY,
полный аудит — 2 RU-правки; сводка — `WORKFLOW/reports/ch2/chapter.md`.

### Глава 3 (`PROVISIONAL` ↔ источник `chapter_03`, сцены 22..33)

- [x] `3_1` ✅ EN/JA/RU · 138 голосов + 138 ogg (1261 всего) · 151 пара `old/new` на язык ·
      отчёт `ch3/1.md` · check/syntax/typography ru|en|ja/compile зелёные; PROVISIONAL: новые
      speaking roles `h`/`il`/`mk`, заголовок части, `使い魔さん`/`女王陛下`, ассеты, `*sel_join`
      → `ch3_2`, `ツンデレパラメータ 80` (не реализована); заглушка `3_2` для E7 под замену
- [x] `3_2` ✅ EN/JA/RU · 114 голосов + 114 ogg (1375 всего) · 126 пар `old/new` на язык ·
      отчёт `ch3/2.md` · check/syntax/typography ru|en|ja/compile зелёные; PROVISIONAL: `*sel_join`
      через `choice_result` (OPEN 3_1 закрыт функционально), `【移動】` M00–M03 → локальные
      лейблы `ch3_2_map_00..03` + `jump ch3_3`, ассеты, заголовок, `sylphid`, цундэрэ;
      `RESOLVED`: канон `Irukukuu`/`Ирукуку` по `dictionary.md`; заглушка `3_3` для E7 под замену
- [x] `3_3` ✅ EN/JA/RU · 127 голосов + 127 ogg (1502 всего) · 150 пар `old/new` на язык ·
      отчёт `ch3/3.md` · check/syntax/typography ru|en|ja/compile зелёные; PROVISIONAL: новые
      speaking role `dr` (disp Ирукуку в образе дракона), заголовок, ассеты, `sylphid`, `-сан`,
      `Derf`/`Дерф`, звукоподражания; `RESOLVED`: канон `Irukukuu`/`Ирукуку` (3_1/3_2 не
      переписаны); так же OPEN: `ツンデレパラメータ`, цели `ch3_2_map_00..03` → 3_4/3_5;
      заглушка `3_4` для E7 под замену
- [x] `3_4` ✅ EN/JA/RU · 137 голосов + 137 ogg (1639 всего) · 154 пары `old/new` на язык ·
      отчёт `ch3/4.md` · check/syntax/typography ru|en|ja/compile зелёные; PROVISIONAL: новые
      уникальные overlay K=30/31/32, заголовок, ассеты, `-сан`, звукоподражания; канон
      `Irukukuu`/`Ирукуку`; OPEN: `ツンデレパラメータ ±80`, ветки選択肢 1746–1748 → 3_5 через
      `choice_result`, цели `ch3_2_map_02/03` → 3_5; заглушка `3_5` для E7 под замену
- [x] `3_5` ✅ EN/JA/RU · 95 голосов + 95 ogg (611 всего) · 118 пар `old/new` на язык ·
      отчёт `ch3/5.md` · check/syntax/typography ru|en|ja/compile зелёные; PROVISIONAL: новые
      уникальные overlay K=33/34, заголовок, ассеты, `-сан`, звукоподражания, конец главы
      `jump project_entry`; OPEN: `ツンデレパラメータ ±80`, переадресация `ch3_2_map_02/03`
      (сквозной проход, как и M00/M01); канон `Irukukuu`/`Ирукуку`; заглушка заменена

**Итог главы 3:** 611/611 голосов с `.ogg`, 5 отчётов, 699 пар `old/new` на язык,
цепочка `ch3 → ch3_2 → ch3_3 → ch3_4 → ch3_5 → project_entry` (последний переход —
PROVISIONAL); check_project / syntax / typography ru|en|ja / compile зелёные. OPEN/DEFERRED:
ассеты, следующий режим, `-сан`, цундэрэ-параметр, прямая переадресация меток 3_2,
соответствие главы 3 ↔ `chapter_03` — в журнале и `WORKFLOW/reports/ch3/5.md` §10.
Аудиты A/B/C + Analyzer: 31 `CONFIRMED_ERROR`→FIXED, 5 REPORT_ONLY, 4 группы
пречека FALSE_POSITIVE; полный аудит — 1 RU-правка; сводка — `ch3/chapter.md`.

### Глава 4 (`PROVISIONAL` ↔ источник `chapter_04`, сцены 34..45)

- [x] `4_1` ✅ EN/JA/RU · 134 голоса + 134 ogg (1868 всего) · 158 пар `old/new` на язык ·
      отчёт `ch4/1.md` · check_project / syntax / typography ru|en|ja / compile зелёные;
      PROVISIONAL: заголовок, ассеты (BG/CG/спрайты/BGM/SE/LAYER), `*sel_join`/ветки 2 и 3
      → `ch4_2`, цундэрэ -80 (не реализована), чайные термины; заглушка `4_2` для E7 под замену
- [x] `4_2` ✅ EN/JA/RU · 101 голос + 101 ogg (1969 всего) · 117 пар `old/new` на язык ·
      отчёт `ch4/2.md` · check_project / syntax / typography ru|en|ja / compile зелёные;
      PROVISIONAL: заголовок (overlay K=39/40), ассеты, `if`-ветки 664–666 только на
      спрайты, `jump ch4_3` (ветка `*sel1_3` 1011+ и `【移動】` сцен 42–45 → 4_3/4_4),
      локальные термины; OPEN: цундэрэ +80; заглушка `4_3` явно помечена под замену S3
- [x] `4_3` ✅ EN/JA/RU · 130 голосов + 130 ogg (2099 всего) · 153 пары `old/new`
      на язык · отчёт `ch4/3.md` · check_project / syntax / typography ru|en|ja /
      compile зелёные; PROVISIONAL: заголовок (overlay K=41/42), ассеты, `*sel1_3`
      закрыт, `【移動】`-цели сцен 42–45 → локальные лейблы + `jump ch4_4`,
      локальные термины; OPEN: цундэрэ ±80; заглушка `4_4` явно помечена под S4
- [x] `4_4` ✅ EN/JA/RU · 107 голосов + 107 ogg (2206 всего) · 127 пар `old/new`
      на язык · отчёт `ch4/4.md` · check_project / syntax / typography ru|en|ja /
      compile зелёные; PROVISIONAL: заголовок (overlay K=43..46), ассеты, четыре
      `【選択肢】` с `*sel_join`, `【移動】`-цели M00..M03 из 4_3 закрыты реальными
      лейблами, конец главы → `jump project_entry`; OPEN: цундэрэ ±80; заглушка
      заменена целиком (минимальная правка 4 строк в 4_3)

**Итог главы 4:** 472/472 голоса с `.ogg`, 4 отчёта, 555 пар `old/new` на язык,
цепочка `ch4 → ch4_2 → ch4_3 → ch4_4 → project_entry` (последний переход —
PROVISIONAL); overlay K=35..46; check_project / syntax / typography ru|en|ja /
compile зелёные. OPEN/DEFERRED: ассеты, соглашение о следующем режиме,
ツンデレパラメータ ±80, PROVISIONAL-соответствие `chapter_04` и `【移動】`-целей
— в журнале и отчётах `ch4/{1,2,3,4}.md`. Аудиты A/B/C + Analyzer: 13
`CONFIRMED_ERROR`→FIXED, полный аудит — 11 правок; сводка — `ch4/chapter.md`.

### Глава 5 (`PROVISIONAL` ↔ источник `chapter_05`, сцены 46..57)

- [x] `5_1` ✅ EN/RU/JA + голоса (100/100, манифест 2306) + old/new в tl + отчёт `ch5/1.md` (строки 1–385); PROVISIONAL: ассеты, заголовок, STUB `5_2`; OPEN: цундэрэ
- [x] `5_2` ✅ EN/JA/RU + голоса (140/140, манифест 2446) + old/new в tl + отчёт `ch5/2.md`
      (строки 386–918, сцены 48–50); PROVISIONAL: ассеты, заголовки, цель `【移動】`
      сцен 54–57 → `ch5_2_map_00..03`, имена `ch5.<spk>_<NNN>`, overlay K=49..51; OPEN: цундэрэ
- [x] `5_3` ✅ EN/JA/RU + голоса (122/122, манифест 2568) + old/new в tl (141 пара на язык) +
      отчёт `ch5/3.md` (строки 919–1405, сцены 51–54); PROVISIONAL: ассеты, заголовки K=52..55,
      `ch5.<spk>_<NNN>`, третья ветка и `*sel_join` → 5_4, `【移動】` 商店街 (scene ?) → 5_4;
      OPEN: цундэрэ +80 (ветка 1)
- [x] `5_4` ✅ EN/JA/RU + голоса (119/119, манифест 2687) + old/new в tl (137 пар на язык) +
      отчёт `ch5/4.md` (строки 1406–1915, хвост сцены 54 и сцены 55–57); STUB заменён целиком,
      overlay K=56..58; PROVISIONAL: заголовки, ассеты, `ch5.<spk>_<NNN>`, конец главы
      `jump project_entry`, `ch5_2_map_01` (商店街 → `scene ?`) без выдуманного адресата;
      закрыты `ch5_2_map_02/03` → `ch5_4_map_02/03` и `ch5_3_54_join` → `ch5_4_54_join`;
      OPEN: цундэрэ ±80

**Итог главы 5:** 481/481 голосов с `.ogg`, 4 отчёта, 563 пары `old/new` на язык,
цепочка `ch5 → ch5_2 → ch5_3 → ch5_4 → project_entry` (последний переход — PROVISIONAL);
overlay K=47..58; check_project / syntax / typography ru|en|ja / compile зелёные.
OPEN/DEFERRED: ассеты, следующий режим, `-сан`, цундэрэ-параметр, цель 商店街 (`scene ?`)
— в журнале и `WORKFLOW/reports/ch5/4.md` §10. Git-коммит/удаления по запрету задания
не выполнялись.

### Глава 6 (`PROVISIONAL` ↔ источник `chapter_06`, сцены 58..69)

- [x] `6_1` ✅ EN/JA/RU · 96/96 голосов + ogg (манифест 2783) · 151 пара `old/new` на язык ·
      отчёт `ch6/1.md` · check/syntax/typography ru|en|ja/compile зелёные; PROVISIONAL:
      symbolic BGM/SE/CG и теги спрайтов из `SET`, код `pa` (校内放送), цели `【移動】`
      `BK3A_M00..M03` (две `scene ?`), титры K=59..63; заглушка `6_2` под замену
- [x] `6_2` ✅ EN/JA/RU · 127/127 голосов + ogg (манифест 2910) · 139 пар `old/new`
      на язык · отчёт `ch6/2.md` · check/syntax/typography ru|en|ja/compile зелёные;
      PROVISIONAL: символические BGM `bgma15`/`bgmb06`, теги спрайтов из `[SPRITE]`/`SET`
      (158 вызовов), уменьшительные `テファ`/`モンмоン`, идиома, титры K=64/65,
      заглушка `6_3`; 3 ветки `【選択肢】` с `update_sympathy(±10, louise)`/`tndl(±80)`;
      реплика 808 без `[voice N]` портирована без строки `voice`
- [x] `6_3` ✅ EN/JA/RU · 102/102 голосов + ogg (манифест 3012) · 118 пар `old/new`
      на язык · отчёт `ch6/3.md` · check/syntax/typography ru|en|ja/compile зелёные;
      PROVISIONAL: теги спрайтов из `[SPRITE]`/`SET`, символические BGM
      `bgma15`/`bgm09`/`bgmb12`, титры K=66..68, заглушка `ch6_4`; 2 `menu` с
      `tndl(±60)`, `tndl(80)` и `tef +`/`tndl(-80)`; реплика 1258 без `[voice N]`
      портирована без строки `voice`; ветка 3 сцены 0067 — в 6_4
- [x] `6_4` ✅ EN/JA/RU · 101/101 голосов + ogg (манифест 3113) · 127 пар `old/new`
      на язык · отчёт `ch6/4.md` · check/syntax/typography ru|en|ja/compile зелёные;
      PROVISIONAL: теги спрайтов из `[SPRITE]`/`SET`, символические BGM `bgmb13`/`bgm07`
      и SE `seb33`, титры K=69/70; ветка 3 сцены 0067 (`*sel1_3`) закрыта через
      `if choice_result == "me"`, `*sel_join` сцен 0068/0069 — слиянием веток;
      5 реплик `‥‥‥‥。` без `[voice N]` портированы без строки `voice`;
      2 `menu:` с симпатией/`tndl`, конец главы → `jump ch7` (заглушка уже есть)

**Итог главы 6:** 426/426 голосов с `.ogg`, 4 отчёта (`ch6/{1,2,3,4}.md`),
535 пар `old/new` на язык (151+139+118+127), цепочка
`ch6 → ch6_2 → ch6_3 → ch6_4 → ch7`; overlay K=59..70;
check_project / syntax / typography ru|en|ja / compile зелёные; reachability
всех 426 голосов — OK. OPEN/DEFERRED: заполнить `filename` в `image_id_map.csv`,
реальные SE-алиасы, потомки `【移動】` `BK3A_M00..M03` из 6_1, режим после главы 6
(выбран `ch7`, заглушка создана до порта), аудиты A/B/C+Analyzer по главе 6 —
по решению оркестратора. Git-коммит/удаления по запрету задания не выполнялись.

**Полный аудит S10 (2026-11-30):** §12 отчётов `ch6/{1,2,3,4}.md`; 535 строк
пройдены всеми слоями; 1 подтверждённая ошибка исправлена (RGC-3, `ch6_4_n051`),
17 кандидатов REPORT_ONLY; 11 FIXED S9 и 510 FALSE_POSITIVE pre-check не
переоткрывались; check_project / syntax / typography ru / compile зелёные.
Статус частей 6_1–6_4 остаётся ✅.

### Глава 7 (`PROVISIONAL` ↔ источник `chapter_07`, сцены 70..81)

- [x] `7_1` ✅ EN/JA/RU · 119/119 голосов + ogg (манифест 3232) · 157 пар `old/new`
      на язык · отчёт `ch7/1.md` · check/syntax/typography ru|en|ja/compile зелёные;
      PROVISIONAL: символические BGM/SE и теги спрайтов из `SET`, титры K=71..74,
      `-сан`/`生徒会長`/оговорка `マザラン`, заглушка `7_2` под замену; ветки
      «土下座？/色仕掛け？」 → 7_2 через `choice_result`. Граница 585 захватывает
      начало сцены 0073 (конец ветки choice) — зафиксировано в журнале
- [x] `7_2` ✅ EN/JA/RU · 128/128 голосов + ogg (манифест 3360) · 157 пар `old/new`
      на язык · отчёт `ch7/2.md` · check/syntax/typography ru|en|ja/compile зелёные;
      PROVISIONAL: символические BGM (`bgma19`/`bgma13`/`bgma17`/`bgm28`) и теги
      спрайтов из `SET`, титры K=75..77, имена `ch7.2_<spk>_<NNN>`, `ちびルイズ`,
      `生徒会長`, `-сан`, каламбур `さ・い・て・い`, заглушка `7_3`; ветки 7_1
      «土下座？/色仕掛け？」 продолжены через `choice_result`, `【移動】`×4 → 4
      return-лейбла, `【選択肢】`×3 → `menu` + ветки 1–2 здесь, ветка 3 → 7_3
- [x] `7_3` ✅ EN/JA/RU · 124/124 голосов + ogg (манифест 3484) · 154 пары `old/new`
      на язык · отчёт `ch7/3.md` · check/syntax/typography ru|en|ja/compile зелёные;
      PROVISIONAL: символические BGM/SE/CG и теги спрайтов из `SET`, титры K=78..80,
      имена `ch7.3_<spk>_<NNN>`, `生徒会長`, `-сан`, `サーイートー`, `ボウサイ`,
      заглушка `7_4`; ветка 3 сцены 0076 (`choice76_result == "dance"`) продолжена,
      `【選択肢】`×6 → 2 `menu`, ветки 2/3 сцены 0079 → 7_4 через `choice79_result`
- [x] `7_4` ✅ EN/JA/RU · 106/106 голосов + ogg (манифест 3590) · 160 пар `old/new`
      на язык · отчёт `ch7/4.md` · check/syntax/typography ru|en|ja/compile зелёные;
      PROVISIONAL: символические BGM `bgm07`/`bgmb11`, SE `seb37`/`seb36`/`seb20`,
      теги спрайтов из `SET`, титры K=81/82, имена `ch7.4_<spk>_<NNN>`, `ボウサイ`,
      `-сан`, inline `{#tag}`; ветки 2/3 сцены 0079 закрыты через `choice79_result`,
      `【選択肢】`×6 → 2 `menu` + merge-лейблы; конец главы → `jump ch8`.
      Заглушка `7_4` заменена целиком, заглушек в главе 7 не осталось

**Итог главы 7:** 477/477 голосов с `.ogg`, 4 отчёта (`ch7/{1,2,3,4}.md`),
628 пар `old/new` на язык (157+157+154+160), цепочка
`ch7 → ch7_2 → ch7_3 → ch7_4 → ch8`; overlay K=71..82;
check_project / syntax / typography ru|en|ja / placeholders / assets / compile
зелёные; reachability всех 477 голосов — OK; `audio_converter check`
3590/3590. OPEN/DEFERRED: заполнить `filename` в `image_id_map.csv`, реальные
SE-алиасы, аудиты A/B/C + Analyzer по главе 7 — по решению оркестратора.
Git-коммит/удаления по запрету задания не выполнялись.

### Глава 8 (`PROVISIONAL` ↔ источник `chapter_08`, сцены 82..97)

- [x] `8_1` ✅ EN/JA/RU · 100/100 голосов + ogg (манифест 3690) · 140 пар `old/new`
      на язык · отчёт `ch8/1.md` · check/syntax/typography ru|en|ja/placeholders/assets/compile
      зелёные; PROVISIONAL: теги спрайтов из `SET`, символические BGM `bgma03/bgma20/bgma12/bgmb06`,
      SE `seb25`, CG `ev37/ev37a/ev37A/BGA30A`, титры K=83..86, заголовок
      «Classmates»/«Одноклассники», заглушка `8_2`; `【選択肢】`×3 → menu + 3 ветки
      с `update_sympathy(±10, louise)`/`tndl(±80)`, слияние `sel1_join_ch8_1`
- [x] `8_2` ✅ EN/JA/RU · 132/132 голосов + ogg (манифест 3822) · 150 пар
      `old/new` на язык · отчёт `ch8/2.md` · check/syntax/typography ru|en|ja/placeholders/assets/compile
      зелёные; PROVISIONAL: PROVISIONAL-теги спрайтов (180 вызовов, 6 tagname),
      символические BGM `bgma11/bgma12/bgma20` и SE `seb35/seb15/seb07`, BG `stage`,
      титры K=87/88, имена `ch8.2_<spk>_<NNN>`, заглушка `8_3`; `【好感度】`×2 →
      `update_sympathy(5, eleonore/cattleya)`; заглушка заменена целиком
- [x] `8_3` ✅ EN/JA/RU · 134/134 голосов + ogg (манифест 3956) · 199 пар
      `old/new` на язык · отчёт `ch8/3.md` · check/syntax/typography ru|en|ja/placeholders/assets/compile
      зелёные; PROVISIONAL: PROVISIONAL-теги спрайтов (145 вызовов, 4 tagname),
      символические BGM `bgma19/bgma17/bgma11/bgmb14/bgma03` и SE `seb07`,
      титры K=89..92, имена `ch8.3_<spk>_<NNN>`, заглушка `8_4`; `【選択肢】`×2 →
      2 menu + 6 веток + `sel1_join_ch8_3_{1,2}`, `【移動】`×4 → sprite_choice
      с return-обёртками, `【好感度】`×4 → `update_sympathy(±10, louise)` + `tndl(±80)`;
      заглушка заменена целиком
- [x] `8_4` ✅ EN/JA/RU · 140/140 голосов + ogg (манифест 4096) · 205 пар
      `old/new` на язык · отчёт `ch8/4.md` · check/syntax/typography ru|en|ja/placeholders/assets/compile
      зелёные; PROVISIONAL: PROVISIONAL-теги спрайтов (139 вызовов, 6 tagname),
      символические BGM `bgma18/bgma20/bgm23/bgm09/bgmb11/bgmb10/bgm06`, SE `seb17/seb24/seb05`,
      CG `ev37/ev37a/ev38/ev38a`, BG `stage`, титры K=93..98, имена
      `ch8.4_<spk>_<NNN>`; 4 menu + 12 веток + `sel1_join_ch8_4_{1..4}`,
      `【好感度】`×14 → `update_sympathy(±5/±10, eleonore/cattleya)` + `tndl(±60/±80)`;
      заглушка заменена целиком, конец главы → `jump ch9`
- [x] **Глава 8 целиком** ✅ все 4 части (100+132+134+140 = 506/506 голосов,
      694 пары `old/new` на язык), цепочка `ch8 → ch8_2 → ch8_3 → ch8_4 → ch9`,
      overlay K=83..98; reachability 506/506, `audio_converter check` 4096/4096;
      PROVISIONAL/DEFERRED — как в отчётах частей

### Глава 9 (`PROVISIONAL` ↔ источник `chapter_09`, сцены 98..111)

- [x] `9_1` ✅ EN/JA/RU · 94/94 голосов + ogg (манифест 4190) · 140 пар `old/new`
      на язык · отчёт `ch9/1.md` · check/syntax/typography ru|en|ja/placeholders/assets/compile
      зелёные; PROVISIONAL: теги спрайтов из `SET` (104 вызова, 0 латинских/служебных),
      символические BGM `bgmb07/bgm27/bgm04/bgm17` и SE `seb37/seb36`, BG `stage`,
      титры K=99..103, заголовок «The Girl I Met at the Ball»/«Девушка, встреченная
      на балу», `【選択肢】`×3 → menu + 3 ветки с `update_sympathy(±10, louise)`/`tndl(±80)`,
      `【好感度】` anl+10/cat+5, `【移動】`×4 → sprite_choice с return-лейблами;
      заглушка `9_2` явно помечена
- [x] `9_2` ✅ EN/JA/RU · 95/95 голосов + ogg (манифест 4285) · 140 пар `old/new`
      на язык · отчёт `ch9/2.md` · check/syntax/typography ru|en|ja/placeholders/assets/
      compile зелёные; PROVISIONAL: теги спрайтов из `SET` (94 показа, 0 латинских/
      служебных), символические BGM `bgm15/bgma09/bgmb26`, BG `flblack`, титры
      K=104..106, `【選択肢】`×3 → menu + ветка 1 с `update_sympathy(10, louise)`/
      `tndl(80)`, `GOTO *sel_join` → `sel_join_ch9_2` → `jump ch9_3`;
      заглушка `9_3` явно помечена
- [x] `9_3` ✅ EN/JA/RU · 88/88 голосов + ogg (манифест 4373) · 109 пар `old/new`
      на язык · отчёт `ch9/3.md` · check/syntax/typography ru|en|ja/placeholders/assets/
      compile зелёные; PROVISIONAL: CG `ev39a/ev39c/ev39b/ev39`, BGM `bgmb07`,
      BG `flblack`, теги спрайтов, титр K=107, ветки 2/3 `*sel1_2`/`*sel1_3` через
      `choice_result` и `*sel_join` на базовом отступе, `【好感度】riz -?` →
      `update_sympathy(-10, louise)` + `tndl(-80)` (точные значения из events_full);
      заглушка `ch9_4` явно помечена
- [x] `9_4` ✅ EN/JA/RU · 90/90 голосов + ogg (манифест 4463) · 120 пар `old/new`
      на язык · отчёт `ch9/4.md` · check/syntax/typography ru|en|ja/placeholders/assets/
      compile зелёные; PROVISIONAL: теги спрайтов из `SET` (88 показа, 0 латинских/
      служебных), символические BGM `bgm08/bgm05/bgmb10/bgm09` и SE `seb15`, BG
      `flblack`, титры K=108..111, `【選択肢】`×12 → 4 menu + 12 веток +
      `sel_join_0108…0111_ch9_4`, `【好感度】` → 9 `update_sympathy` + 8 `tndl`
      (значения из events_full); заглушка `ch9_4` удалена, конец главы → `jump ch10`;
      omission_precheck 90 FULL — `FALSE POSITIVE` (дубли `ch`/`talk` в источнике)
- [x] **Глава 9 целиком** ✅ все 4 части (94+95+88+90 = 367/367 голосов,
      509 пар `old/new` на язык), цепочка `ch9 → ch9_2 → ch9_3 → ch9_4 → ch10`,
      overlay K=99..111; reachability 367/367, `audio_converter check` 4463/4463;
      PROVISIONAL/DEFERRED — как в отчётах частей

### Глава 10 (`PROVISIONAL` ↔ источник `chapter_10`, сцены 112..125)

- [x] `10_1` ✅ EN/JA/RU · 157/157 голосов + ogg (манифест 4620) · 197 пар
      `old/new` на язык (157 dialogs + 33 thoughts + 3 choices + 4 overlays) ·
      отчёт `ch10/1.md` · check/syntax/typography ru|en|ja/compile зелёные;
      PROVISIONAL: теги спрайтов из `SET` (126 показ + 13 `None`, 0 латинских/
      служебных), BGM `bgm17/bgm18/bgm20/bgm21/bgmb22`, CG `ev42`, титры
      K=112..115, ветки `【選択肢】` сцены 0113 через `choice_result` + `tndl(±80)`,
      speaking role `unk` для `？？？`, заглушка `ch10_2` явно помечена;
      omission_precheck 157 FULL — `FALSE POSITIVE` (пречек взял побочный
      event-level источник вместо канонического)
- [x] `10_2` ✅ EN/JA/RU · 118/118 голосов + ogg (манифест 4738) · 196 пар
      `old/new` на язык (119 dialogs + 62 thoughts + 10 choices + 5 overlays) ·
      отчёт `ch10/2.md` · check/syntax/typography ru|en|ja/placeholders/assets/
      compile зелёные; PROVISIONAL: теги спрайтов из `SET` (121 показ + 26 `None`,
      0 латинских/служебных), BGM `bgm18/bgma17/bgma10/bgmb07/bgm28`, CG
      `EV42/ev40/ev40a/ev40b/ev42`, SE `seb24`, титры K=116…120,
      `【移動】`×4 → sprite_choice с 4 PROVISIONAL return-целями в 10_3,
      `【選択肢】`×2 → menu + 6 веток с `update_sympathy`/`tndl` по `events_full`,
      новые NPC `ga`/`gb`/`nb` зарегистрированы, заглушка `ch10_3` явно помечена;
      omission_precheck 118 FULL — `FALSE POSITIVE` (пречек взял побочный
      event-level источник вместо канонического)
- [x] `10_3` ✅ EN/JA/RU · 133/133 голосов + ogg (манифест 4871) · 218 пар
      `old/new` на язык (133 dialogs + 68 thoughts + 12 choices + 5 overlays) ·
      отчёт `ch10/3.md` · check/syntax/typography ru|en|ja/placeholders/assets/
      compile зелёные; PROVISIONAL: теги спрайтов (126 показ + 28 `None`,
      0 латинских/служебных), BGM `bgmb24/bgm09/bgm05/bgmb12/bgmb13`, SE
      `seb36/seb28/seb51`, титры K=121…125; `【移動】`×4 из 10_2 закрыты
      реальными сценами 0122–0125 через `call`+`return` и флаг (нет повторного
      проигрывания), `【選択肢】`×4 → 4 menu + 12 веток, 11 `update_sympathy`
      + 8 `tndl`, `unk` для `？？？`; STUB заменён целиком, конец главы → `ch11`
- [x] **Глава 10 целиком** ✅ все 3 части (157+118+133 = 408/408 голосов,
      611 пар `old/new` на язык), цепочка `ch10 → ch10_2 → ch10_3 → ch11`,
      overlay K=112…125; reachability 408/408 при каждом из 4 выборов `【移動】`,
      `audio_converter check` 4871/4871; PROVISIONAL/DEFERRED — как в отчётах частей

### Глава 11 (`PROVISIONAL` ↔ источник `chapter_11`, сцены 126..137)

- [x] `11_1` ✅ EN/JA/RU · 94 голоса + 94 ogg · 116 old/new в tl · 4 симпатии + 2 tndl · menu×3 · отчёт (манифест 4871→4965, K=126/127)
- [x] `11_2` ✅ EN/JA/RU · 93 голоса + 93 ogg · 138 old/new в tl · 2 симпатии + 2 tndl · menu×3 + sprite_choice×4 (цели закрыты в 11_4) · отчёт (манифест 4965→5058, K=128/130)
- [x] `11_3` ✅ EN/JA/RU · 109 голосов + 109 ogg (манифест 5058→5167) · 146 old/new в tl · 2 симпатии + 2 tndl · menu×3 + sel_join · отчёт `ch11/3.md` (K=131..133, CG ev41a/b/41)
- [x] `11_4` ✅ EN/JA/RU · 92 голоса + 92 ogg (манифест 5167→5259) · 124 old/new в tl · 9 симпатий + 9 tndl · menu×4 + sel_join×4 + `jump ch12` · отчёт `ch11/4.md` (K=134..137, `【移動】`×4 закрыты call+flag)

- [x] **Глава 11 целиком** ✅ 4 части, 388/388 голосов, 524 old/new на язык, цепочка `ch11 → ch11_2 → ch11_3 → ch11_4 → ch12`, K=126..137, reachability 388/388 при каждом из 4 вариантов `【移動】`, `audio_converter check` 5259/5259; PROVISIONAL/??? — как в отчётах частей

### Глава 12 (`PROVISIONAL` ↔ источник `chapter_12`, сцены 138..151)

- [x] `12_1` ✅ EN/JA/RU · 98 голосов + 98 ogg · 137 old/new в tl (dialogs 98 + thoughts 27 + choices 7 + overlays 5) · 2 симпатии + 2 tndl · menu×1 + sprite_choice×1 + sel_join · K=138..142 · `jump ch12_2`→STUB · отчёт `ch12/1.md` (строки 1–578, 98 голосов)
- [x] `12_2` ✅ EN/JA/RU · 93 голоса + 93 ogg · 118 old/new в tl + menu 3 + overlays 3 · update_sympathy+tndl (c2/c3) · menu+sel_join · K=143..145 · `jump ch12_3`→STUB · отчёт `ch12/2.md` (строки 579–921, 93 голоса)
- [x] `12_3` ✅ EN/JA/RU · 125 голосов + 125 ogg · 172 old/new в tl (dialogs 128 + thoughts 35 + choices 6 + overlays 3) · 2 симпатии + 4 tndl · menu×2 + sel_join×2 + sprite_choice-return · K=146..148 · `jump ch12_4`→STUB · отчёт `ch12/3.md` (строки 922–1505, 125 голосов; 1506 = метка SCENE 0149)
- [x] `12_4` ✅ EN/JA/RU · 117/117 голосов + ogg (манифест 5575→5692) · 156 old/new на язык (dialogs 117 + thoughts 27 + choices 9 + overlays 3) · menu×3 + sel_join×3 + 6 update_sympathy + 6 tndl · K=149..151 · `【移動】`-цели 0149–0151 закрыты guard+return · `jump ch13` (заглушка уже есть) · отчёт `ch12/4.md` (строки 1506–1963, 117 голосов)

**Итог главы 12:** ✅ 433/433 голосов с `.ogg` (98+93+125+117), 4 отчёта (`ch12/{1,2,3,4}.md`), 589 пар `old/new` на язык (137+124+172+156), цепочка `ch12 → ch12_2 → ch12_3 → ch12_4 → ch13`; overlay K=138..151; reachability 433/433, `audio_converter check` 5692/5692; заглушек в главе 12 не осталось. Аудиты: A (7 находок, 1 FALSE_POSITIVE, прочее PRESERVED), C (18 находок: 2 ERROR, 10 WARNING, 6 CANDIDATE), Analyzer фаза1/фаза2 — 1 CONFIRMED_ERROR (script-ch12_4:215) исправлен, прочее PRESERVED. Процедура аудита завершена; PROVISIONAL/??? — в журнале и отчётах частей. Остаётся OPEN: ассеты, канон-таблица симпатий/схема развилок, `-сан`/`-кун`, цундэрэ.

### Остальные

- [ ] глава N: EN / JA / RU / голоса / TL-пары / аудиты / отчёт

> Нумерация проектных глав ↔ `title()` источника для главы 1 принята
> `PROVISIONAL` (см. `WORKFLOW/reports/extraction/canonical_source_decision.md`);
> эталонных частей нет. Порт идёт по каноническому JA-источнику
> `chapter_NN_scenesXXXX-YYYY.txt`.

## Глава 13 — 『怪盗と警官』 `chapter_13_scenes0152-0163` (PROVISIONAL гл.13↔chapter_13)

- [x] `script-ch13_1.rpy` `ch13_1` ⚠️ EN/JA/RU · **97/97** голосов (scenes 0152-0156, `→ next scene 157`; total 362 canonical +`entryvoice`???) · 126 old/new на язык · `menu`3 + `sprite_choice`【移動】→`scene016X`(P3/P4) · +4 `update_sympathy` (anl/cat/syl/tav +10) · `overlay K=152` · `jump ch13_2` (**STUB→P2**) · манифест +97 · `.ogg`97 · `ch13_2`-stub `PROVISIONAL` · отчёт `ch13/1.md`
> - [x] `script-ch13_2.rpy` `ch13_2` ✅ EN/JA/RU · **127/127** голосов (scenes 0157-0158, `→ next scene 159`; jump `ch13_3`) · N old/new по яз. · `menu`3→`*sel_join` + 2 `update_sympathy(-10/+10,louise)` + 2 `tndl(-80/80)` (scene-0157; scene-0158 нет) · `ev46a/ev46`,`seb28/seb17`,`VIBRATE→shake_fx`,`stage`,`whitework`→flash `PROVISIONAL` · `tundere→tndl`,`riz→louise` `PROVISIONAL` · +127 `ch13.2_*` в манифест +127 `.ogg` · `ch13_3`-stub `PROVISIONAL`→P3 · отчёт `ch13/2.md`

- [x] `script-ch13_4.rpy` `ch13_4` ✅ EN/JA/RU · **23/23** голосов (scene 0163; `ch13.4_s_*`/`ch13.4_il_*`; манифест +23; `.ogg`23) · 38 old/new на яз. (23 dialogs + 9 thoughts + 3 choices; overlay K=154, tl уже есть) · `menu`3->`*sel_join` + 3 `update_sympathy(±10,sylphid)` + 1 `update_sympathy(+10,sylphid)` + 2 `tndl(±80)` (scene-0163 syl/tundere; syl->sylphid PROVISIONAL) · END OF CHAPTER 13 -> `return` PROVISIONAL (task `jump ch14`; `label ch14` not ported; canonical no explicit next; E7) · отчёт `ch13/4.md`

## Глава 14 `chapter_14` (scenes 0164-0176, 469 voices)
- [x] `script-ch14_1.rpy` `ch14` ⚠️ EN/JA/RU · **107/107** голосов (scenes 0164+0165+0166+0167; `→ next scene 168`; `jump ch14_2`) · 107 old/new на яз. (dialogs+thoughts+choices+overlays) · `menu`3→`*sel_join` (scene-0166) + `sprite_choice`【移動】→scene0173-0176(P4) (scene-0167) · `update_sympathy` +10 riz→louise +tndl80 / -10 riz→louise +tndl-80 (sel1_2/sel1_3) + `update_sympathy` sie+10→siesta,cat+5→cattleya,ere+5→eleonore · `overlay K=155` · `jump ch14_2` (**STUB→P2** `label ch14_2`) · манифест +107 `ch14_*` · `.ogg`107 · `.STV→wav→ogg` · symbolic BG `喫茶店 昼`/`日本空 昼`/`stage`, BGM `bgma19/bgma15/bgmb08`, `t{K-1}` not applied, sprite PROVISIONAL, `seb17`, `tundere`→`tndl`, EN `Toward the Church`, ch14_2-stub, scenes-0173-0176→P4 `PROVISIONAL` · `check_project`→OK `errors=0 warnings=45` · `audio_converter check`→OK · `transcriptions_ja_ru.csv` absent `???` · Ren'Py SDK compile not run · отчёт `ch14/1.md` · журнал `log.md`
- [x] `script-ch14_3.rpy` `ch14_3` ✅ EN/JA/RU · **116/116** голосов (scenes 0171+0172; `→ next scene 172`; `jump ch14_4`) · 129 old/new на яз. (dialogs+thoughts+choices+overlays) · `menu`3→`*sel_join` (scene-0172) + `update_sympathy` +10 riz→louise +tndl80 / -10 riz→louise +tndl-80 (sel1_2/sel1_3) · `overlay K=157` · `jump ch14_4` (**STUB→P4** `label ch14_4`) · манифест +116 `ch14.3_*` · `.ogg`116 · `.STV→wav→ogg` · symbolic BG `生徒会室 昼`/`教会 昼`/`stage`, CG `ev45/ev45a/ev45b/ev45c/BGA30A`, BGM `bgm11/bgmb22`, `t{K-1}` not applied, sprite PROVISIONAL, `seb20`, `tundere`→`tndl`, EN `Toward the Church`, scene-0171/0172 `bookdone`-skip, scenes-0173-0176→P4 `scene17*_ch14_4` PROVISIONAL · `check_project`→OK `errors=0 warnings=45` · `audio_converter check`→OK · `transcriptions_ja_ru.csv` absent `???` · Ren'Py SDK compile not run · отчёт `ch14/3.md` · журнал `log.md`


---

## Глава 15 — `chapter_15_scenes0177-0189` (PROVISIONAL; scenes 0177..0189, 400 голосов)

- [x] `script-ch15_1.rpy` `ch15` ✅ EN/JA/RU · **121/121** голосов (scenes 0177+0178+0179; `【選択肢】`3→`menu`; scene0179 `【移動】森→scene 186/187/188/189`→`sprite_choice`→scene0186_ch15_3/scene0187_ch15_3/scene0188_ch15_3/scene0189_ch15_4; **NOT `→ next scene 180`**; `jump ch15_2`; `update_sympathy` tef+10→tiffania,tav+10→tabitha,syl+10→sylphid,riz±10→louise; `tundere→tndl±80`; `overlay K=159`; `Find the Dragon!` PROVISIONAL; `jump ch15_2` **STUB→P2** `label ch15_2`; манифест +121 `ch15_*`; `.ogg`121; `.STV→wav→ogg`; symbolic BG `酒場 昼`/`ジャングル 昼`/`flblack`, BGM `bgmb09`/`bgm26`, `t{K-1}` not applied, sprite PROVISIONAL, `moveinit/move` skip, `K=159`; `check_project`→OK `errors=0 warnings=45`; `audio_converter check`→OK; `transcriptions_ja_ru.csv` absent `???`; `Ren'Py SDK compile` not run; отчёт `ch15/1.md`; журнал `log.md`.
- [x] `script-ch15_2.rpy` `ch15_2` ✅ EN/JA/RU · **128/128** голосов (scenes 0180+0181+0182; S2; replaces stub; `jump ch15_3`; scene-0181 `【選択肢】`3→`menu`+`riz±10`→louise+`tundere±80`→tndl; scene-0182 `【選択肢】`3→`menu`+`tundere±60`→tndl; scene-0182 `→ next scene 184` source vs synthetic `jump ch15_3` PROVISIONAL; `overlay K=160` `Find the Dragon!` once; scene-0181 ev50/ev50a CG; `キャンプ場 夜`; `日本空 夜`; scene-0182 `ジャングル 夜`+`seb20`+`shake_fx`; манифест +128 `ch15.2_*`; `.ogg`128; `.STV→wav→ogg`; symbolic BG/BGM/sprite PROVISIONAL, `t{K-1}` not applied; `check_project`→OK `errors=0 warnings=45`; `audio_converter check`→OK; `transcriptions_ja_ru.csv` absent `???`; `Ren'Py SDK compile` not run; `script-ch15_3.rpy` PROVISIONAL stub `label ch15_3`→S3; отчёт `ch15/2.md`; журнал `log.md`.
- [x] `script-ch15_3.rpy` `ch15_3` ✅ EN/JA/RU · **135/135** голосов (scenes 0183-0188; S3; `scene0186_ch15_3`/`scene0187_ch15_3`/`scene0188_ch15_3`; `jump ch15_4`; отчёт `ch15/3.md`).
- [x] `script-ch15_4.rpy` `ch15_4` ✅ EN/JA/RU · **16/16** голосов (scene 0189; S4; `scene0189_ch15_4`; replaces stub; `【選択肢】`3→`menu`+`*sel_join`; `tav+10→tabitha` scene-start, sel1_1 `tav-10+tndl+80`, sel1_2 `tav+10+tndl-80`, sel1_3 no change (events_full); `overlay K=162` `Find the Dragon!` once; `[TITLE]`; symbolic `ジャングル 昼`+`bgm07`, `t{K-1}` not applied, sprite PROVISIONAL; `[BGM stop=2000]→stop music fadeout 2.0`, `[SE se stop=true]→stop sound`, scene-end `MAPDEST move`+black+SET+crossfade not ported; `タバサ …………。`/`‥‥‥‥。→t`, `（…）→th`, `null……→th` PROVISIONAL no voice; манифест +16 `ch15.4_*`; `.ogg`16; `.STV→wav→ogg`; `check_project`→OK `errors=0 warnings=45`; `audio_converter check`→OK `scan 400==400`; `Ren'Py SDK compile` not run; отчёт `ch15/4.md`; журнал `log.md`. **END CHAPTER 15 → `return` PROVISIONAL + log; `label ch16` not ported; `jump ch16` not; `next(scene-0190)` not; scene-0190 not; chapter_16 `chapter_16_scenes0190-0203`.**
---

## Глава 16 — `chapter_16_scenes0190-0203` (PROVISIONAL; scenes 0190..0203, 432 голосов; chapter_16; 14 scenes; dialogue_lines 898)

- [x] `script-ch16_1.rpy` `ch16` ✅ EN/JA/RU · **120/120** голосов + 153 строки (scenes 0190+0191+0192; 120 voices; remarks без voice; `label ch16`; `→ next scene 191/192` linear; `→ next scene 193`→`jump ch16_2`; **NOT chapter-15 `next(scene-0190)`, NOT `jump ch16` from ch15, ch15 NOT edited**; no `【選択肢】`/`【移動】`/menu; `【好感度】ere +5→update_sympathy(5,eleonore)`, `【好感度】anl +10→update_sympathy(10,henrietta)`, clamp `f.like_X=255` not separate PROVISIONAL; **overlay K=163** `The World of Eternity` PROVISIONAL JA `『えいえんのせかい』` RU `Мир вечности`, title-card internals not ported, `scene_name="title"`, `{#ch16_1_title}`; `[TITLE]` per scene emitted once; speakers k/l/s/e/h+th no new; `symbolic BG `ジャングル 昼`/`キャンプ場 昼`, BGM `bgmb09`/`bgm17`/`bgm28`/`bgm27`, `t{K-1}` not applied, sprite PROVISIONAL, SE `seb27`, `[LAYER...]`/`[TRANS]`/hideall/`[SPRITE hide]` not ported, `[MOVIE`/`COFFEE`/item/battle none; `[BGM stop=N]→stop music fadeout`, `[SE stop]→stop sound`; manifest +120 `ch16_*`; `.ogg`120; `.STV→wav→ogg`; **PROVISIONAL-stub `script-ch16_2.rpy` `label ch16_2: return`** (S2); `ch16_1_*` unique; `dialogs_ch16_1`/`thoughts_ch16_1`/`overlays_ch16_1`; `check_project`→OK `errors=0 warnings=45`; `check_renpy_syntax`→OK; `audio_converter convert --apply` converted=120 `check`→OK; `transcriptions_ja_ru.csv` absent `???`; Ren'Py SDK compile not run; `check_tl_pair_integrity`/`check_old_sync`/`check_language_bucket`/`check_untranslated_filtered`/`check_thought_*`/`check_typography`/`check_duplicate_translations`→OK; `omission_precheck` evidence; **no JA edit; no dictionary/addresses/PROMTS/characters/sympathy/common/task_board edit; no git commit; no delete**; отчёт `ch16/1.md`; журнал `log.md`.
- [x] `script-ch16_2.rpy` `ch16_2` scenes 0193+0194+0195+0196, 94/94 (S2; replaces PROVISIONAL stub; chapter 16 total 432).
- [x] `script-ch16_3.rpy` `ch16_3` scenes 0197+0198+0199, **105/105** голосов (S3; заменяет PROVISIONAL-стаб; `jump ch16_4` + новый PROVISIONAL-стаб `script-ch16_4.rpy`): 123 old/new в tl (dialogs 106 + thoughts 11 + choices 5 + overlays 1); overlay K=165; `【条件分岐】`scene0197→menu с PS2-текстами scene0196 (PROVISIONAL/???), `【選択肢】`scene0199→menu 3→*sel_join; `update_sympathy(±10,louise)` + `tndl(±80)`; CG ev48/ev48a/ev48b/BGA30A, BGM bgm25/bgm23/bgmb09, SE seb04, `shake_fx`; 105 `ch16.3_*` + 105 ogg; `check_project`→OK errors=0 warnings=45; `audio_converter` convert/check→OK; `check_tl_pair_integrity`/`old_sync`/`language_bucket`/`typography`/`duplicates`→OK; `omission_precheck` evidence (raw-дубли FALSE POSITIVE); Ren'Py SDK compile не запускался; PROVISIONAL/??? в `log.md`; отчёт `ch16/3.md`.
- [x] `script-ch16_4.rpy` `ch16_4` ✅ EN/JA/RU · **113/113** голосов (scenes 0200+0201+0202+0203; S4, конец главы 16; `label ch16_4`; заменяет PROVISIONAL-стаб; `【選択肢】`3×3→menu→*sel_join; `update_sympathy` anl/ere/louise ±10 + `tndl(±80/±60)`, `ere+5`, `liz?…`; overlay K=166 `The World of Eternity` once; BGM bgm08/bgmb11/bgm04/bgm06, SE seb27, `shake_fx`, symbolic sprites PROVISIONAL; `stop music fadeout 2.0`/`stop sound`; 113 `ch16.4_*` + 113 ogg; 128 уникальных `{#ch16_4_*}` old/new в tl/japanese + tl/russian; `check_project`→OK `errors=0 warnings=45`; `audio_converter` convert/check→OK; отчёт `ch16/4.md`; журнал `log.md`. **END CHAPTER 16 → `return` PROVISIONAL + log; `label ch17` not ported; `jump ch17` would be E7; no scene 0204 invented.**

## Глава 17 — `chapter_17_scenes0204-0215` (PROVISIONAL; scenes 0204..0215, 352 голоса)

- [x] `script-ch17_1.rpy` `ch17` ✅ EN/JA/RU · **90/90** голосов + 123 строки (scenes 0204+0205+0206; 49+27+14; `label ch17`; `→ next scene 205/206` linear, `→ next scene 207`→`jump ch17_2`; `【選択肢】`×3→menu+3 ветки+`ch17_1_0205_join`; симпатия по events_full: syl+10/cat+5/sie+10, riz±10+tndl±80; overlay K=167 «Trouble Dungeon»/«Данж проблем» PROVISIONAL; символические BG/CG/спрайты/BGM/SE PROVISIONAL, `t{K-1}`/`id(K)` не применялись; 90 `ch17_*` + 90 ogg (манифест/конвертер/сверка OK); old/new 123 пары на язык; отчёт `ch17/1.md`; журнал `log.md`; **исправлено по events_full: `cat +` 10→5, реплика 4080 перенесена в ветку 左, W1-артефакт устранён**; `check_project` по части 0 ERROR/0 WARNING (442 ERROR проекта — из 17_2, не трогалась); `check_renpy_syntax`/tl/old_sync/typography/duplicate/omission/audio → OK; PROVISIONAL/`???` (аномалии JA `new` — не редактировались; `-сан`; ассеты) в отчёте и журнале).


- [x] `script-ch17_3.rpy` `ch17_3` ✅ EN/JA/RU · **116/116** голосов (scenes 0210-0214; `label ch17_3`→`jump ch17_4`; `【選択肢】`×4→menu+`ch17.3_0210/0212/0213/0214_join`; симпатия по events_full: 0210 riz±10+tndl±80, 0212 tndl±60, 0213 syl/riz+10+tndl±80/-80, 0214 cat+5/+10/-10+tndl∓80/+80; `tundere→tndl`/`sie→siesta`/`cat→cattleya`). Скрипт пересобран склейкой разбитых EN-фрагментов: **одна voice-строка = одна каноническая реплика** (s40 g20 il20 l25 c11 = 116, по `ch17_3_voice_canon.csv`), теги диалогов 001-116, мысли 20; `tl` dialogs 116 + thoughts 20 + choices 12 на язык; 116 `ch17.3_*` в манифесте + 116 ogg (STV→wav→ogg); `check_project` глобально **errors=0 RESULT: OK**; `omission_precheck` 116 «FULL» = **FALSE POSITIVE** (в источнике два текста главы 17 → JA-id считаются дважды); `PROVISIONAL` символические ассеты; отчёт `ch17/3.md`.

- [x] `script-ch17_4.rpy` `ch17_4` ✅ EN/JA/RU · **19/19** голосов (scene 0215; `label ch17_4`; `【選択肢】`×3→menu+3 ветки+`ch17.4_0215_join`; симпатия точно по events_full: `sie+10`→update_sympathy(10,siesta) start, `*sel1_1`+5+tndl(-60), `*sel1_2`+5+tndl(-60), `*sel1_3`-10+tndl(80); `sie→siesta`/`tundere→tndl`; `洞窟内神殿`/`bgm05`/`flblack` symbolic PROVISIONAL; `[LAYER]`/`[TRANS]` not ported; **исправлено: 28 разбитых voice-строк склеены в 19 канонических**, имена/теги перенумерованы, `tl` dialogs перегенерированы (19 пар; RU собран из прежних фрагментных переводов), 19 `ch17.4_*` в манифесте + 19 ogg; `check_renpy_syntax`/`check_tl_pair_integrity`/`check_old_sync`/`check_language_bucket`/`check_untranslated_filtered`→OK; `jump ch17_4` из 17_3 закрыт). **END CHAPTER 17 → `return` PROVISIONAL** (`jump ch18`/scene0216 не выдуман, E7); отчёт `ch17/4.md`.
- [x] `script-ch17_2.rpy` `ch17_2` ✅ EN/JA/RU · **127/127** голосов + 159 строк (scenes 0207+0208+0209; 45+19+63; `label ch17_2`→`jump ch17_3`; `【選択肢】`×3→menu+3 ветки+`ch17_2_0207_join`; симпатия riz±10+tndl±80 по events_full; `[voice 17071]` добавлен — пропущенная реплика `{#ch17_2_086}`, нумерация s_039..057/tags 086..127 приведена к порядку источника; EN 095 дополнено «с песком» по JA; overlay K=168; 127 `ch17.2_*` + 127 ogg (STV→wav→ogg, манифест/конвертер/сверка OK); old/new 159 пар на язык в 8 бакетах; отчёт `ch17/2.md`; `check_project` errors=0/warnings=45 baseline; все механические проверки + omission/audio → OK; PROVISIONAL (символические ассеты, `-сан`, заголовок) в отчёте и журнале).

## Глава 18 — `chapter_18_scenes0216-0227` (scenes 0216..0227, 392 голоса)

- [x] `script-ch18_1.rpy` `ch18_1` ✅ EN/JA/RU · **123/123** голосов (scenes 0216+0217+0218 = 30+39+54; s51 l38 h19 k7 si8; `label ch18_1`→`jump ch18_2`; `【選択肢】`×3 в 0218→`menu`+`ch18_1_0218_join`; симпатия по events_full: 0217 anl+10→henrietta, 0218 start sie+10→siesta, sel1_2 riz-10+tndl-80+anl-10+sie-10, sel1_3 riz+10+tndl+80; `K=169` заголовок «Maidly Maid»/«Горничная горничной» PROVISIONAL; символические BG/BGM/SE/спрайты PROVISIONAL; 123 `ch18_*` в манифесте + 123 ogg (STV→wav→ogg); `tl` dialogs 123 + thoughts 12 + choices 3 + overlays 1 на язык; `check_project`→OK errors=0 warnings=45; `check_renpy_syntax`/`tl_pair_integrity`/`old_sync`/`language_bucket`/`untranslated`/`duplicates`/typography/placeholders/assets → OK; `renpy_gui_smoke compile` rc=0 parse_errors=0; отчёт `ch18/1.md`; журнал `log.md`; `script-ch18_2.rpy` — PROVISIONAL-стаб).
- [x] `script-ch18_2.rpy` `ch18_2` ✅ EN/JA/RU · **139/139** голосов (scenes 0219+0220+0221+0222 = 9+29+59+42; s62 l50 si9 k10 h8; `label ch18_2`→`jump ch18_3`; `menu`×2 (0221, 0222)+`ch18_2_0221_join`/`ch18_2_0222_join`; симпатия по events_full: 0221 sel1_1 riz-10+tndl-80, sel1_2 riz-10+tndl-80, sel1_3 riz+10+tndl+80; 0222 sel1_1 riz+10+tndl+80, sel1_2 riz-10+tndl-80, sel1_3 none; `【移動】` 0219 не портирован (цели scene ? неизвестны, PROVISIONAL); CG ev33/ev33a `fade_fx`/`dissolve_fx` type=cg; 139 `ch18.2_*` в манифесте + 139 ogg; `tl` dialogs 139 + thoughts 16 + choices 6 на язык; `check_project`→OK errors=0 warnings=45; `check_renpy_syntax`/`tl_pair_integrity`/`old_sync`/`language_bucket`/`untranslated`/`duplicates` → OK; `renpy_gui_smoke compile` rc=0 parse_errors=0; отчёт `ch18/2.md`; журнал `log.md`; `script-ch18_3.rpy` — PROVISIONAL-стаб).
- [x] `script-ch18_3.rpy` `ch18_3` ✅ EN/JA/RU · **130/130** голосов (scenes 0223+0224+0225+0226+0227 = 34+26+27+24+19; s55 l18 si21 k16 h20; `label ch18_3`; `menu`×4 (0224-0227)+`ch18_3_0224/0225/0226/0227_join`; симпатия по events_full: 0224 riz+10 start, sel1_1 riz+10+tndl+80, sel1_2 riz-10+tndl-80; 0225 sie+10 start, sel1_1 sie+10+tndl-80, sel1_3 sie-10+tndl+80; 0226 anl+10 start, sel1_2 anl-10+tndl+80, sel1_3 anl+10+tndl-80; 0227 sel1_2 tndl-60, sel1_3 tndl+60; CG ev34/ev34a/ev34b/ev34A/ev34C symbolic; 130 `ch18.3_*` в манифесте + 130 ogg; `tl` dialogs 130 + thoughts 14 + choices 12 на язык; `check_project`→OK errors=0 warnings=45; `check_renpy_syntax`/`tl_pair_integrity`/`old_sync`/`language_bucket`/`untranslated`/`duplicates`→OK; `renpy_gui_smoke compile` rc=0 parse_errors=0; отчёт `ch18/3.md`; журнал `log.md`). **END CHAPTER 18 → `return` PROVISIONAL** (scene 0228/`jump ch19` не выдуманы, E7).

## Глава 19 — `chapter_19_pr00` (пролог, scene 0228, 5 голосов)

- [x] `script-ch19_1.rpy` `ch19` ✅ EN/JA/RU (пролог, scene 0228) · **1/1** текстовая реплика + 1 мысль (из 5 голосов источника: 4 voice-over 4985-4988 без текста к PRTEXT00-05 не портированы, PROVISIONAL); `label ch19`; K=170 «Prologue»/«Пролог»; `f.tundere=245` → `zero_tundele=245` PROVISIONAL; `ch19_unk_001`↔4989 + ogg; `tl` dialogs 1/thoughts 1/overlays 1 на язык; `check_project`→OK; `check_renpy_syntax`/`tl_pair_integrity`/`old_sync`/`language_bucket`→OK; `renpy_gui_smoke compile` rc=0; отчёт `ch19/1.md`; журнал. **END CHAPTER 19 → `return` PROVISIONAL** (scene 0229 = глава 20).

## Глава 20 — `chapter_20_scenes0229-0252` (scenes 0229..0252, 24 сцены, 517 голосов)

- [x] `script-ch20_1.rpy` `ch20_1` ✅ EN/JA/RU · **121/121** голосов (scenes 0229+0230+0231+0232+0233 = 15+26+42+22+16; s28 l44 df4 k5 t1 g1 m1 si3 co14 e8 c3 os9; `label ch20_1`→`jump ch20_2`; `menu`×1 (0231, riz/tndl) + `【条件分岐】`→PROVISIONAL menu «ツンデレシステム» explanation 10 голосов; симпатия по events_full: 0231 sel1_1 riz+10+tndl+80, sel1_3 riz-10+tndl-80; 0229 `f.tundere=245` direct SET→`zero_tundele=245` PROVISIONAL; `[MOVIE movie(0)]` не портирован; `【移動】` 0233→`sprite_choice` targets scene0245..0248_ch20_4 (в 20_4); K=171 «The End of the Beginning»/«Начало конца»; новые говорящие df/co/os зарегистрированы; символические ассеты PROVISIONAL; 121 `ch20.1_*` в манифесте + 121 ogg; `tl` dialogs 121 + thoughts 19 + choices 5(+4 sprite_choice) + overlays 1 на язык; `check_project`→OK errors=0 warnings=45; `check_renpy_syntax`/`tl_pair_integrity`/`old_sync`/`language_bucket`/`untranslated`/`duplicates`→OK; `renpy_gui_smoke compile` rc=0 parse_errors=0; отчёт `ch20/1.md`; журнал `log.md`; `script-ch20_2.rpy` — PROVISIONAL-стаб).
- [x] `script-ch20_2.rpy` `ch20_2` ✅ EN/JA/RU · **113/113** голосов (scenes 0234+0235+0236+0237+0238+0239 = 0+8+35+24+36+10; s28 l37 df2 h12 riv28 tex5 unk1; `label ch20_2`→`jump ch20_3`; `menu`×1 (0238: sel1_1 riz-10+tndl-80, sel1_2 riz+10+tndl+80, sel1_3 none); новые говорящие riv/tex зарегистрированы (Rivel/Texte PROVISIONAL); `？？？` 4990→unk; голоса Генриетты PS2 id 0-11; символические ассеты PROVISIONAL; 113 `ch20.2_*` в манифесте + 113 ogg; `tl` dialogs 113 + thoughts 11 + choices 3 на язык; `check_project`→OK errors=0 warnings=45; `check_renpy_syntax`/`tl_pair_integrity`/`old_sync`/`language_bucket`/`untranslated`/`duplicates`→OK; `renpy_gui_smoke compile` rc=0; отчёт `ch20/2.md`; журнал; `script-ch20_3.rpy` — PROVISIONAL-стаб).
- [x] `script-ch20_3.rpy` `ch20_3` ✅ EN/JA/RU · **136/136** голосов (scenes 0240+0241+0242+0243 = 47+41+26+22; si41 s45 l35 riv4 tex1 df10; `label ch20_3`→`jump ch20_4`; `menu`×2 (0240: sel1_1 riz+10+tndl+80, sel1_2 riz-10+sie+10+tndl-80, sel1_3 riz-10+sie-10+tndl-100; 0243: sel1_1 riz+10+tndl+80, sel1_2 sie+10+tndl-80, sel1_3 riz-10+sie-10+tndl-80); `【移動】` 0243→`sprite_choice` scene0249/0250_ch20_4, scene0251/0252_ch20_5; символические ассеты PROVISIONAL; 136 `ch20.3_*` в манифесте + 136 ogg; `tl` dialogs 136 + thoughts 12 + choices 6(+4 sprite_choice) на язык; `check_project`→OK errors=0 warnings=45; `check_renpy_syntax`/`tl_pair_integrity`/`old_sync`/`language_bucket`/`untranslated`/`duplicates`→OK; `renpy_gui_smoke compile` rc=0; отчёт `ch20/3.md`; журнал; `script-ch20_4.rpy` — PROVISIONAL-стаб).
- [x] `script-ch20_4.rpy` `ch20_4` ✅ EN/JA/RU · **115/115** голосов (scenes 0244-0250 = 25+22+21+21+24+1+1; отчёт `ch20/4.md`).
- [x] `script-ch20_5.rpy` `ch20_5` ✅ EN/JA/RU · **32/32** голосов (scenes 0251+0252 = 0+32; unk1 s17 si12 df2; `label ch20_5` — финал главы 20, `return` PROVISIONAL; `menu`×2 (0251: три варианта поиска; 0252: sel1_1 нет, sel1_2 sie+10+tndl-80, sel1_3 sie-10+tndl+80); символические ассеты PROVISIONAL; 32 `ch20.5_*` в манифесте + 32 ogg; `tl` dialogs 32 + thoughts 10 + choices 6 на язык; `check_project`→OK errors=0 warnings=45; `check_renpy_syntax`/`tl_pair_integrity`/`old_sync`/`language_bucket`/`untranslated`/`duplicates`→OK; `renpy_gui_smoke compile` rc=0; отчёт `ch20/5.md`; журнал). **ГЛАВА 20 ЗАВЕРШЕНА: 517/517 голосов.**

## Глава 21 — `chapter_21_scenes0253-0261` (scenes 0253..0261, 9 сцен, 320 голосов)

- [x] `script-ch21_1.rpy` `ch21_1` ✅ EN/JA/RU · **107/107** голосов (scenes 0253+0254+0255 = 26+61+20; s46 df9 l3 tex13 riv24 os7 co5; `label ch21_1`→`jump ch21_2` PROVISIONAL-стаб; `f.tundere=245` в начале главы → PROVISIONAL/RECONCILE; символические ассеты ev00/ev01a, bgmb27/17/21/bgm30, seb12/13 PROVISIONAL; 107 `ch21.1_*` в манифесте + 107 ogg; `tl` dialogs 107 + thoughts 6 на язык; `check_project`→OK errors=0 warnings=45; `check_renpy_syntax`/`tl_pair_integrity`/`old_sync`/`language_bucket`/`untranslated`/`duplicates`→OK; `renpy_gui_smoke compile` rc=0; отчёт `ch21/1.md`; журнал `log.md`; `script-ch21_2.rpy` — PROVISIONAL-стаб).
- [x] `script-ch21_2.rpy` `ch21_2` ✅ EN/JA/RU · **103/103** голосов (scenes 0256+0257 = 70+33; l2 s34 df8 k13 t16 tf3 g7 m7 si13; `label ch21_2`→`jump ch21_3` PROVISIONAL-стаб; 6 мыслей (null 0256 + 5 в 0257); символические ассеты ev00, bgm18/bgmb02/bgm29, seb13 PROVISIONAL; 103 `ch21.2_*` в манифесте + 103 ogg; `tl` dialogs 103 + thoughts 6 на язык; `check_project`→OK errors=0 warnings=45; `check_renpy_syntax`/`tl_pair_integrity`/`old_sync`/`language_bucket`/`untranslated`/`duplicates`→OK; `renpy_gui_smoke compile` rc=0; отчёт `ch21/2.md`; журнал `log.md`; `script-ch21_3.rpy` — PROVISIONAL-стаб).
- [x] `script-ch21_3.rpy` `ch21_3` ✅ EN/JA/RU · **110/110** голосов (scenes 0258+0259+0260+0261 = 46+58+6+0; k4 t12 s22 riv10 tex23 m3 g2 il8 tf1 h13 e9 c3; `label ch21_3` — финал главы 21, `return` PROVISIONAL; `menu`×1 0259: sel1_1 anl+20+tndl-80, sel1_2 anl-20+tndl+80, sel1_3 anl+10; 15 мыслей; `[MOVIE movie(3)]` не портирован, `[COFFEE]`→`pause` PROVISIONAL; символические ассеты ev02/EV04, bgmb27/02/18/13/01, bgm19/26, seb12/13/20 PROVISIONAL; 110 `ch21.3_*` в манифесте + 110 ogg; `tl` dialogs 110 + thoughts 15 + choices 3 на язык; `check_project`→OK errors=0 warnings=45; `check_renpy_syntax`/`tl_pair_integrity`/`old_sync`/`language_bucket`/`untranslated`/`duplicates`→OK; `renpy_gui_smoke compile` rc=0; отчёт `ch21/3.md`; журнал `log.md`). **ГЛАВА 21 ЗАВЕРШЕНА: 320/320 голосов.**

## Глава 22 — `chapter_22_scenes0262-0266` (scenes 0262..0266, 5 сцен, 69 голосов)

- [x] `script-ch22_1.rpy` `ch22` ✅ EN/JA/RU · **69/69** голосов (scenes 0262+0263+0264+0265+0266 = 18+48+2+1+0; l3 s26 riv8 tex1 k13 il2 t9 si7; `label ch22` — финал главы 22, `return` PROVISIONAL; `menu`×1 0263: sel1_1 sie+10+tav+10+tndl-80, sel1_2 нет, sel1_3 sie-10+tndl+80; 13 мыслей; `f.tundere=245` PROVISIONAL; `[MOVIE movie(3)]` не портирован, `[COFFEE]`→`pause` PROVISIONAL; символические ассеты ev00/BGA30B, bgmb27/18/24/02, seb12/13/20 PROVISIONAL; 69 `ch22_*` в манифесте + 69 ogg; `tl` dialogs 69 + thoughts 13 + choices 3 на язык; `check_project`→OK errors=0 warnings=45; `check_renpy_syntax`/`tl_pair_integrity`/`old_sync`/`language_bucket`/`untranslated`/`duplicates`→OK; `renpy_gui_smoke compile` rc=0; отчёт `ch22/1.md`; журнал `log.md`). **ГЛАВА 22 ЗАВЕРШЕНА: 69/69 голосов.**

## Глава 23 — `chapter_23_scenes0267-0272` (scenes 0267..0272, 6 сцен, 169 голосов)

- [x] `script-ch23_1.rpy` `ch23_1` ✅ EN/JA/RU · **90/90** голосов (scenes 0267+0268 = 21+69; s35 e19 c4 k6 t5 tex19 si2; `label ch23_1`→`jump ch23_2` PROVISIONAL-стаб; `menu`×1 0268: sel1_1 ere+10+tndl-80, sel1_2 ere-10+tndl+80, sel1_3 нет; 21 мысль; JA `new` дословно из `events_full`; `f.tundere=245` PROVISIONAL; символические ассеты PROVISIONAL; 90 `ch23.1_*` в манифесте + 90 ogg; `tl` dialogs 90 + thoughts 21 + choices 3 на язык; все проверки → OK; `check_project` errors=0; `renpy_gui_smoke compile` rc=0; отчёт `ch23/1.md`; журнал `log.md`).
- [x] `script-ch23_2.rpy` `ch23_2` ✅ EN/JA/RU · **79/79** голосов (scenes 0269+0270+0271+0272 = 2+2+36+39; riv5 s32 tex29 df4 l9; `label ch23_2` — финал главы 23, `return` PROVISIONAL; `menu`×1 0272: sel1_1 tndl-60, sel1_2 нет, sel1_3 tndl+60; 7 мыслей; `[MOVIE movie(3)]` не портирован, `[COFFEE]`→`pause` PROVISIONAL; JA `new` дословно из `events_full`; 79 `ch23.2_*` в манифесте + 79 ogg; `tl` dialogs 79 + thoughts 7 + choices 3 на язык; все проверки → OK; `check_project` errors=0; `renpy_gui_smoke compile` rc=0; отчёт `ch23/2.md`; журнал `log.md`). **ГЛАВА 23 ЗАВЕРШЕНА: 169/169 голосов.**

## Глава 24 — `chapter_24_scenes0273-0277` (scenes 0273..0277, 5 сцен, 95 голосов)

- [x] `script-ch24_1.rpy` `ch24` ✅ EN/JA/RU · **95/95** голосов (scenes 0273+0274+0275+0276+0277 = 37+49+7+2+0; si10 l16 s24 tex4 riv39 tf2; `label ch24` — финал главы 24, `return` PROVISIONAL; `menu`×1 0274: sel1_1 нет, sel1_2 tndl-60, sel1_3 tndl+60; 31 мысль; JA `new` дословно из `events_full`; `f.tundere=245` PROVISIONAL; `[MOVIE movie(3)]` не портирован, `[COFFEE]`→`pause` PROVISIONAL; 95 `ch24_*` в манифесте + 95 ogg; `tl` dialogs 95 + thoughts 31 + choices 3 на язык; все проверки → OK; `check_project` errors=0; `renpy_gui_smoke compile` rc=0; отчёт `ch24/1.md`; журнал `log.md`). **ГЛАВА 24 ЗАВЕРШЕНА: 95/95 голосов.**

## Глава 25 — `chapter_25_scenes0278-0285` (scenes 0278..0285, 8 сцен, 221 голос)

- [x] `script-ch25_1.rpy` `ch25_1` ✅ EN/JA/RU · **122/122** голосов (scenes 0278+0279+0280 = 33+48+41; s50 l5 tf16 t27 il24; `label ch25_1`→`jump ch25_2` PROVISIONAL-стаб; `menu`×2: 0279 sel1_1 tav+10+tndl-80, sel1_2 tav-10+tndl+80, sel1_3 нет; 0280 sel1_1 tav+10+syl-10+tndl-80, sel1_2 syl-10+tndl-60, sel1_3 syl+20+syl-10+tndl-80; 18 мыслей; JA `new` из `events_full`; 122 `ch25.1_*` в манифесте + 122 ogg; `tl` dialogs 122 + thoughts 18 + choices 6 на язык; все проверки → OK; `check_project` errors=0; `renpy_gui_smoke compile` rc=0; отчёт `ch25/1.md`; журнал `log.md`).

## Глава 25 — продолжение

- [x] `script-ch25_2.rpy` `ch25_2` ✅ EN/JA/RU · **99/99** голосов (scenes 0281–0285 = 34+9+1+26+29; s38 si10 k5 tf4 t1 il3 riv4 l2 tex18 unk12 df2; `label ch25_2`→`return` конец главы; `menu`×1: 0285 sel1_1 riz+10+tndl+80, sel1_2 riz-10+tndl-80, sel1_3 нет; 13 мыслей; JA `new` из `events_full`; 99 `ch25.2_*` в манифесте + 99 ogg; `tl` dialogs 99 + thoughts 13 + choices 3 на язык; все проверки → OK; `check_project` errors=0; `renpy_gui_smoke compile` rc=0; отчёт `ch25/2.md`; журнал `log.md`). **Глава 25 завершена.**

## Глава 26 — `chapter_26_scenes0286-0291` (scenes 0286..0291, 6 сцен, 186 голосов)

- [x] `script-ch26_1.rpy` `ch26_1` ✅ EN/JA/RU · **111/111** голосов (scenes 0286+0287+0288+0289 = 51+43+15+2; k19 t6 si4 tf2 s30 tex11 h16 c4 e6 df3 riv10; `label ch26_1`→`jump ch26_2` PROVISIONAL-стаб; `menu`×1: 0286 sel1_1 tndl+60, sel1_3 tndl-60, sel1_2 нет; 13 мыслей; JA `new` из `events_full`; 111 `ch26.1_*` в манифесте + 111 ogg; `tl` dialogs 111 + thoughts 13 + choices 3 на язык; все проверки → OK; `check_project` errors=0; `renpy_gui_smoke compile` rc=0; отчёт `ch26/1.md`; журнал `log.md`).

- [x] `script-ch26_2.rpy` `ch26_2` ✅ EN/JA/RU · **75/75** голосов (scenes 0290+0291 = 64+11; s33 l31 riv5 unk6; `label ch26_2`→`return` конец главы; `menu`×1: 0290 sel1_1 riz+10+tndl+80, sel1_2 riz-10+tndl-80, sel1_3 нет; 9 мыслей; JA `new` из `events_full` (одинарный `\n`); 75 `ch26.2_*` в манифесте + 75 ogg; `tl` dialogs 75 + thoughts 9 + choices 3 на язык; BGM bgmb03/bgm28/bgmb02/bgmb21 портированы, VIBRATE→`shake_fx`, SE seb13/seb20 не портированы (USER DECISION открыт); все проверки → OK; `check_project` errors=0; `renpy_gui_smoke compile` rc=0; отчёт `ch26/2.md`; журнал `log.md`). **Глава 26 завершена: 186/186 голосов.**

## Глава 27 — `chapter_27_scenes0292-0301` (scenes 0292..0301, 10 сцен, 422 голоса)

Резка: P1 0292+0293=117 · P2 0294+0295+0296=113 (хаб 【移動】 в конце 0294) · P3 0297+0298+0299=129 (0297 завершает основную линию → `return`) · P4 0300+0301=63 (финальная часть <90 — допустимо, прецедент ch26_2=75).

- [x] `script-ch27_1.rpy` `ch27` ✅ EN/JA/RU · **117/117** голосов (scenes 0292+0293 = 58+59; s35 l32 si23 h6 k4 t3 tf4 c3 e3 df4; `label ch27`→`jump ch27_2` (стаб); `menu`×1 без симпатии (e01/e02/e03, join `ch27_0293_join:`); 9 мыслей (t001–t008 + t900); LIKE-оценки 0292 → `zero_tundele=245` PROVISIONAL, сбросы like_X не портированы (RECONCILE); BGM bgmb02/bgmb03/bgmb15 портированы; SE seb13 не портирован (USER DECISION открыт), `[TITLE]` не портирован; self-caught fix tag 027 (субъект: Site дразнит Derflinger); ??? t001 (妹 referent); 117 `ch27_*` в манифесте + 117 ogg; `tl` dialogs 117 + thoughts 9 + choices 3 на язык; все проверки → OK; `check_project` errors=0; `renpy_gui_smoke compile` rc=0; отчёт `ch27/1.md`; журнал `log.md`).
- [x] `script-ch27_2.rpy` `ch27_2` ✅ EN/JA/RU · **113/113** голосов (scenes 0294+0295+0296 = 38+35+40; s50 l31 df15 tex17; `label ch27_2`→`jump ch27_3` (стаб); 18 мыслей t001–t018; CG ev52→ev52a/BGC02B/BGA30C, BGM bgm29/bgm10/bgmb20; хаб 【移動】 → `sprite_choice` с 4 целями в P3/P4; симпатии/CHOICE в этих сценах нет; 113 `ch27.2_*` в манифесте + 113 ogg; `tl` dialogs 113 + thoughts 18 + choices 4 на язык; коллизия Library разрешена как "The library"/«Библиотека»; v2690 ??? PROVISIONAL, L2828 judgment call, SE seb11/12/13 не портированы (USER DECISION open); все проверки → OK: `chapter_pipeline --run` rc=0, `check_project` errors=0, `compile` rc=0, coverage 113/113; отчёт `ch27/2.md`; журнал `log.md`).
- [x] `script-ch27_3.rpy` `ch27_3` ✅ EN/JA/RU · **129/129** голосов (scenes 0297+0298+0299 = 34+45+50; s53 l42 si14 h12 tex5 df3; `label ch27_3` = 0297 → `return` (конец основной линии, без `jump ch28`); `scene0298_ch27_3`/`scene0299_ch27_3` — цели `sprite_choice` из 27_2, `scene0300_ch27_4`/`scene0301_ch27_4` оставались неопределёнными до 27_4 (ныне определены); 4 мысли t001–t004; `menu`×3 (e01–e09) → 6 ветвей + 3 точки схода; симпатий нет; BGM bgm26/bgm08/bgm29; TITLE×3/WAIT/RESET er/SKIP/stage/crossfade/COFFEE/SE seb12 не портируются (USER DECISION open); 129 `ch27.3_*` в манифесте + 129 ogg; `tl` dialogs 129 + thoughts 4 + choices 9 на язык; coverage 129/129; все проверки → OK: `chapter_pipeline --run` rc=0, `check_project` errors=0, `compile` rc=0; отчёт `ch27/3.md`; журнал `log.md`).
- [x] `script-ch27_4.rpy` `ch27_4` ✅ EN/JA/RU · **63/63** голосов (scenes 0300+0301 = 28+35; s31 l23 riv9; файл создан с нуля; `label ch27_4` — стаб (основная линия завершилась `return` в 27_3); `scene0300_ch27_4`/`scene0301_ch27_4` — боковые вылазки, цели `sprite_choice` из 27_2, обе → `return` (висячие ссылки устранены); конец главы → `return` PROVISIONAL, без `jump ch28`; 5 мыслей t001–t005 + t900 (`null：・…`); `menu`×2 (e01–e06) → 6 ветвей + 2 точки схода; симпатий нет; BGM bgmb18/bgm04; L1398 `ルーブル` PROVISIONAL, L1404 `きかっけ` JA не правился, t005 犬 PROVISIONAL; TITLE×2/WAIT/RESET er/SKIP/stage/crossfade/SE mid-scene stop не портируются (USER DECISION open); 63 `ch27.4_*` в манифесте + 63 ogg; `tl` dialogs 63 + thoughts 6 + choices 6 на язык; coverage 63/63; все проверки → OK: `chapter_pipeline --run` rc=0, `check_project` errors=0, `compile` rc=0; отчёт `ch27/4.md` с итоговой сводкой по главе; журнал `log.md`). **Глава 27 завершена: 422/422 голоса.**

## Глава 28 — `chapter_28_scenes0302-0311` (scenes 0302..0311, 10 сцен, 587 голосов)

**Резка (PROVISIONAL):** 5 частей, contiguous rendered-scene order, no scene split; hard window 90..140, target 115±25; strict scan: no perfect contiguous scene-boundary partition at k=5; minimum-deviation choice. Посчитаны 92+114+97+13+50+27+53+62+34+45=587. Окно отклонения: P5=141 (+1); все прочие показанные P1–P4 внутри; no invented scene cuts. Runtime `【移動】` / `【選択肢】` routes noted; no `extra scenes`; no `【好感度】`; no `【デート】`; no `[COFFEE]` in scene 302 (`[COFFEE]` scene 307); source `COFFEE`→`$ pause(1.0)` later.

- [x] `script-ch28_1.rpy` `ch28` ✅ EN/JA/RU · **92/92** голосов (scene **0302**; s32 si23 l11 riv19 tex7; `label ch28`→`jump ch28_2`; rendered **104** lines = 95 spoken +9 thoughts; unvoiced 3 spoken +9; 92 `[voice]`; scene `→ next scene 303`. `LIKE f.tundere=245`→`zero_tundele` PROVISIONAL; BG `控え室２ 昼` + `bgmb02`; title `Siesta and Rivel` K172; sprite scene + service fields per project; no menu/choice/sympathy in scene; no MOVIE/COFFEE/item/battle. Temporary `label ch28_2` reservation inside part1; **not** part2; replace with real script-ch28_2. 92 `ch28_*` +92 ogg; `tl` per language dialogs 95 + thoughts 9 + overlays 1 + choices 0. `check_project` errors=0 warnings=45 baseline; `chapter_pipeline` rc=0; `renpy_gui_smoke compile` rc=0; `audio_converter check` OK. `PROVISIONAL`/`???` in `ch28/1.md` + `log.md`.)

- [x] `script-ch28_2.rpy` `ch28_2` ✅ EN/JA/RU · **114/114** голосов (scene **0303**; s49 si60 l5; `label ch28_2` → 4-目标 `sprite_choice` (市場→scene0308_ch28_4 / 裏通り→scene0309_ch28_5 / 街道→scene0310_ch28_5 / 街→scene0311_ch28_5) + `jump ch28_3`; 118 произнесённых строк (114 с голосом +4 без) +22 мысли; BGM bgmb03/bgm17; title K173; временный `label ch28_2` в 28_1 удалён; 114 `ch28.2_*` в манифесте +114 ogg; `tl` dialogs 118 + thoughts 22 + choices 4 + overlays 1 на язык; E11 `duplicate old "Market"` FIXED уникализацией EN-хабов; `chapter_pipeline --run` rc=0, `check_project` errors=0, `compile` rc=0, coverage 114/114; отчёт `ch28/2.md`; PROVISIONAL/USER DECISION в `log.md`.)
- [x] `script-ch28_3.rpy` `ch28_3` ✅ EN/JA/RU · **110/110** голосов (scenes **0304 + 0305**; 97+13; si31 s47 l24 df2 riv4 tex2; `label ch28_3` → `jump ch28_4` + временная E7-резервация `label ch28_4` в конце файла; 113 реплик (110 с голосом +3 без) +15 мыслей +2 титра; BG `控え室２ 夕方`/`図書館内部 夕方`, BGM bgmb03→bgm28→bgmb18/bgmb18, VIBRATE ×3 → `shake_fx`; SE seb20/seb25 не портируются (USER DECISION); 110 `ch28.3_*` в манифесте +110 ogg, coverage 110/110; `tl` dialogs 113 + thoughts 15 + overlays 2 на язык; `chapter_pipeline --run` rc=0, `check_project` ERROR 0, `compile` rc=0, титры K174/175; отчёт `ch28/3.md`; PROVISIONAL/USER DECISION в `log.md`.)
- [x] `script-ch28_4.rpy` `ch28_4` ✅ EN/JA/RU · **130/130** голосов (scenes **0306 + 0307 + 0308**; 49+27+54; s43 si40 l13 tex16 riv12 om6; `label ch28_4` → `jump ch28_5`, хаб из 28_2 закрыт лейблом `scene0308_ch28_4` → `return`; 132 реплики (130 с голосом +2 без) +10 мыслей; `【選択肢】`×2 → 2 menu + 6 ветвей + `*sel_join`; `[VIBRATE vibrate(2)]`→`shake_fx`; CG ev57/ev57a; `[COFFEE]`→`pause(1.0)`; 4 титра K=176..179; новый говорящий `om` зарегистрирован PROVISIONAL; 130 `ch28.4_*` + 130 ogg; `tl` dialogs 132 + thoughts 10 + choices 6 + overlays 4 на язык; `chapter_pipeline --run` rc=0, `check_project` ERROR 0/WARNING 45 baseline; E1 duplicate `ch28_5` FIXED; отчёт `ch28/4.md`; PROVISIONAL/USER DECISION в `log.md`.)
- [x] `script-ch28_5.rpy` `ch28_5` ✅ EN/JA/RU · **141/141** голосов (scenes **0309 + 0310 + 0311**; 62+34+45; s69 si72; 141 реплика +16 мыслей +3 menu (9 вариантов); `label ch28_5` → `return`, хабы 28_2 закрыты `scene0309/0310/0311_ch28_5` → return; `*sel_join` уникализированы; `[VIBRATE vibrate(1)]`→`shake_fx(strength=1)`; 6 титров K=180..185; E7-стаб в 28_4 удалён; 141 `ch28.5_*` в манифесте +141 ogg, JA-канон сверен 141/141 +16/16; `tl` dialogs 282 + thoughts 16 + choices 9 + overlays 6 на язык; `chapter_pipeline --run` rc=0, `check_project` ERROR 0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch28/5.md`; PROVISIONAL/USER DECISION в `log.md`.)
**Глава 28 progress:** 28_1 + 28_2 + 28_3 + 28_4 + 28_5 = **587/587 голосов** — глава 28 завершена.

## Глава 29 — `chapter_29_scenes0312-0321` (scenes 0312..0321, 10 сцен, 344 голоса по `events_full`)

**Резка (PROVISIONAL):** 3 части по 128 / 119 / 97 голосов; сильные границы — конец сцены 0315 (`【移動】`), конец сцены 0318; сцена 0317 пустая (0 голосов), портируется проходом в 29_2.

- [x] `script-ch29_1.rpy` `ch29_1` ✅ EN/JA/RU · **128/128** голосов (scenes **0312 + 0313 + 0314 + 0315**; 29+24+23+52; h41 s30 l8 riv12 si24 tex5 tf8; 128 реплик +13 мыслей +1 menu (3 варианта); `label ch29_1` → `sprite_choice` (4 цели в 29_2/29_3) → `jump ch29_2` + PROVISIONAL-стаб `ch29_2`; 4 титра K=186..189; CG ev03B/ev03C/ev00C/ev00B → `dissolve_fx`; 128 `ch29_*` в манифесте +128 ogg; JA-канон сверен 128/128 +13/13; `tl` dialogs 128 + thoughts 13 + choices 7 + overlays 4 на язык; `chapter_pipeline --run` rc=0, `check_project` ERROR 0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch29/1.md`; PROVISIONAL/USER DECISION в `log.md`.)
- [x] `script-ch29_2.rpy` `ch29_2` ✅ EN/JA/RU · **119/119** голосов (scenes **0316 + 0317 + 0318**; 76+0+43; h31 s34 d38 df3 si13; 119 реплик +13 мыслей +2 menu (6 вариантов); `label ch29_2` → `jump ch29_3` + PROVISIONAL-стаб; хаб 29_1 закрыт лейблом `scene0318_ch29_2` → return; новый говорящий `d` (ダンプリメ) зарегистрирован PROVISIONAL; 3 титра K=190..192; 119 `ch29.2_*` в манифесте +119 ogg; JA-канон сверен 119/119 +13/13; `tl` dialogs 162 + thoughts 13 + choices 6 + overlays 3 на язык; `chapter_pipeline --run` rc=0, `check_project` ERROR 0, SDK compile rc=0, `audio_converter check` OK; E1 duplicate `ch29_2` FIXED удалением стаба из 29_1; отчёт `ch29/2.md`; PROVISIONAL/USER DECISION в `log.md`.)
- [x] `script-ch29_3.rpy` `ch29_3` ✅ EN/JA/RU · **97/97** голосов (scenes **0319 + 0320 + 0321**; 33+27+37; s42 tf8 h24 tex8 l15; 97 реплик +23 мыслей +3 menu (9 вариантов); `label ch29_3` → `return` (конец главы); хабы 29_1 закрыты `scene0319/0320/0321_ch29_3` → return; CG ev03c/ev03b/ev00b → `dissolve_fx`; 6 титров K=193..198; E7-стаб в 29_2 удалён; 97 `ch29.3_*` в манифесте +97 ogg; JA-канон сверен 97/97 +23/23; `tl` dialogs 194 + thoughts 23 + choices 9 + overlays 6 на язык; `chapter_pipeline --run` rc=0 (часть и вся глава), `check_project` ERROR 0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch29/3.md` с итоговой сводкой; PROVISIONAL/USER DECISION в `log.md`.)

**Глава 29 progress:** 29_1 + 29_2 + 29_3 = **344/344 голосов** — глава 29 завершена.

## Глава 30 — `chapter_30_scenes0322-0331` (scenes 0322..0331, 10 сцен, 441 голос по `events_full`)

**Резка (PROVISIONAL):** 4 части 120 / 124 / 97 / 100; сильные границы — концы сцен 0323, 0326, 0328; в сцене 0325 есть `【移動】` (хаб в 30_2).

- [x] `script-ch30_1.rpy` `ch30_1` ✅ EN/JA/RU · **120/120** голосов (scenes **0322 + 0323**; 66+54; k15 s45 il5 t10 si6 df3 riv36; 120 реплик +33 мыслей +1 menu (3 варианта); `label ch30_1` → `jump ch30_2` + PROVISIONAL-стаб; 2 титра K=199..200; VIBRATE → `shake_fx(strength=1)`; 120 `ch30_*` в манифесте +120 ogg; JA-канон сверен 120/120 +33/33; `tl` dialogs 120 + thoughts 33 + choices 3 + overlays 2 на язык; `chapter_pipeline --run` rc=0, `check_project` ERROR 0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch30/1.md`; PROVISIONAL/USER DECISION в `log.md`.)
- [x] `script-ch30_2.rpy` `ch30_2` ✅ EN/JA/RU · **124/124** голосов (scenes **0324 + 0325 + 0326**; 35+46+43; k11 s60 t46 si3 il4; 124 реплик +42 мыслей +1 menu (3 варианта) +4 хаба; `label ch30_2` → `jump ch30_3` + PROVISIONAL-стаб; 3 титра K=201..203; 124 `ch30.2_*` в манифесте +124 ogg; JA-канон сверен 124/124 +42/42; `tl` dialogs 124 + thoughts 42 + choices 7 на язык; `chapter_pipeline --run` rc=0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch30/2.md`; удалён стаб `ch30_2` из 30_1; PROVISIONAL/USER DECISION в `log.md`.)
- [x] `script-ch30_3.rpy` `ch30_3` ✅ EN/JA/RU · **97/97** голосов (scenes **0327 + 0328**; 70+27; s33 k26 t23 si10 il5; 97 реплик +30 мыслей +1 menu (3 варианта); `label ch30_3` → `jump ch30_4` + PROVISIONAL-стаб; 2 титра K=205..206; CG `ev72*`/`ev71*` PROVISIONAL; 97 `ch30.3_*` в манифесте +97 ogg; JA-канон сверен 97/97 +30/30; `tl` dialogs 97 + thoughts 30 + choices 3 + overlays 2 на язык; `chapter_pipeline --run` rc=0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch30/3.md`; удалён стаб `ch30_3` из 30_2; PROVISIONAL/USER DECISION в `log.md`.)
- [x] `script-ch30_4.rpy` `ch30_4` ✅ EN/JA/RU · **100/100** голосов (scenes **0329 + 0330 + 0331**; 45+35+20; s52 t38 ch10; 100 реплик +39 мыслей +3 menu (9 вариантов); финал главы → `return`; 3 титра K=207..209; новый говорящий `ch` (子供, PROVISIONAL) в `characters.rpy`; 100 `ch30.4_*` в манифесте +100 ogg; JA-канон сверен 100/100 +39/39; `tl` dialogs 100 + thoughts 39 + choices 9 + overlays 3 на язык; `chapter_pipeline --run` rc=0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch30/4.md` + итог главы; удалён стаб `ch30_4` из 30_3; PROVISIONAL/USER DECISION в `log.md`.)

**Глава 30 progress:** 30_1 + 30_2 + 30_3 + 30_4 = **441/441 голосов — глава 30 завершена ✅**.

## Глава 31 — `chapter_31_scenes0332-0341` (scenes 0332..0341, 10 сцен, 388 голосов по `events_full`)

**Резка (PROVISIONAL):** 3 части 129 / 119 / 140; сильные границы — концы сцен 0335 (хаб `【移動】`), 0338; `chapter_31_st08e.txt` — сырой дамп, не канон.

- [x] `script-ch31_1.rpy` `ch31_1` ✅ EN/JA/RU · **129/129** голосов (scenes **0332 + 0333 + 0334 + 0335**; 2+58+20+49; s59 tf32 si21 df12 l5; 129 реплик +21 мысль +1 menu (3 варианта) +4 хаба; `label ch31_1` → `jump ch31_2` + PROVISIONAL-стаб; 4 титра K=210..213; CG `ev00B`/`ev00a`; 129 `ch31_*` в манифесте +129 ogg; JA-канон сверен 129/129 +21/21; `tl` dialogs 129 + thoughts 21 + choices 7 + overlays 4 на язык; `chapter_pipeline --run` rc=0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch31/1.md`; PROVISIONAL/USER DECISION в `log.md`.)
- [x] `script-ch31_2.rpy` `ch31_2` ✅ EN/JA/RU · **119/119** голосов (scenes **0336 + 0337 + 0338**; 77+0+42; s52 tf42 si17 l8; 119 реплик +21 мысль +2 menu (6 вариантов); пустая сцена 0337 → `pass`; `label ch31_2` → `jump ch31_3` + PROVISIONAL-стаб; 2 титра K=214..215; CG `ERROR`/`EV75A`/`ev75`/`ev75a`; VIBRATE ×3 → `shake_fx(strength=2)`; 119 `ch31.2_*` в манифесте +119 ogg; JA-канон сверен 119/119 +21/21; `tl` dialogs 119 + thoughts 21 + choices 6 + overlays 2 на язык; `chapter_pipeline --run` rc=0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch31/2.md`; удалён стаб `ch31_2` из 31_1; PROVISIONAL/USER DECISION в `log.md`.)
- [x] `script-ch31_3.rpy` `ch31_3` ✅ EN/JA/RU · **140/140** голосов (scenes **0339 + 0340 + 0341**; 31+47+62; s44 tf29 h28 k15 t14 il10; 140 реплик +40 мыслей +3 menu (9 вариантов); финал главы → `return`; 3 титра K=216..218; CG `ev76*`; VIBRATE ×3 → `shake_fx(strength=1)`; 140 `ch31.3_*` в манифесте +140 ogg; JA-канон сверен 140/140 +40/40; `tl` dialogs 140 + thoughts 40 + choices 9 + overlays 3 на язык; `chapter_pipeline --run` rc=0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch31/3.md` + итог главы; удалён стаб `ch31_3` из 31_2; PROVISIONAL/USER DECISION в `log.md`.)

**Глава 31 progress:** 31_1 + 31_2 + 31_3 = **388/388 голосов — глава 31 завершена ✅**.

## Глава 32 — `chapter_32_scenes0342-0352` (scenes 0342..0352, 11 сцен, 350 голосов по `events_full`)

**Резка (PROVISIONAL):** 3 части 115 / 105 / 130; сильные границы — концы сцен 0345 (хаб `【移動】`), 0348; `chapter_32_st08f.txt` — сырой дамп, не канон.

- [x] `script-ch32_1.rpy` `ch32_1` ✅ EN/JA/RU · **115/115** голосов (scenes **0342 + 0343 + 0344 + 0345**; 13+52+21+29; s50 e31 c29 si5; 115 реплик +31 мысль +1 menu (3 варианта) +4 хаба; `label ch32_1` → `jump ch32_2` + PROVISIONAL-стаб; 4 титра K=219..222; CG `ev04*`; 115 `ch32_*` в манифесте +115 ogg; JA-канон сверен 115/115 +31/31; `tl` dialogs 115 + thoughts 31 + choices 7 + overlays 4 на язык; `chapter_pipeline --run` rc=0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch32/1.md`; PROVISIONAL/USER DECISION в `log.md`.)
- [x] `script-ch32_2.rpy` `ch32_2` ✅ EN/JA/RU · **105/105** голосов (scenes **0346 + 0347 + 0348**; 16+55+34; c49 s39 e11 si6; 105 реплик +27 мыслей +1 menu (3 варианта); `label ch32_2` → `$ pause(1.0)` + `return # E7: end of chapter 32` (COFFEE сцены 0348 не портирован); 3 титра K=223..225; CG `ev81`/`ev82*`/`BGA30C`; VIBRATE ×2; 105 `ch32.2_*` в манифесте +105 ogg; JA-канон сверен 105/105 +27/27; `tl` dialogs 105 + thoughts 27 + choices 3 + overlays 3 на язык; `chapter_pipeline --run` rc=0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch32/2.md`; удалён стаб `ch32_2` из 32_1; PROVISIONAL/USER DECISION в `log.md`.)
- [x] `script-ch32_3.rpy` `ch32_3` ✅ EN/JA/RU · **130/130** голосов (scenes **0349 + 0350 + 0351 + 0352**; 29+29+43+29; c61 s69; 130 реплик +56 мыслей +4 menu (12 вариантов); side-container: стаб `ch32_3`→return, hub-цели `scene0349..0352_ch32_3` из sprite_choice сцены 0345 (E7), каждая боковая метка → `return`; 4 титра K=226..229; 130 `ch32.3_*` в манифесте +130 ogg; JA-канон сверен 130/130 +56/56; `tl` dialogs 130 + thoughts 56 + choices 12 + overlays 4 на язык; `chapter_pipeline --run` rc=0, SDK compile rc=0, `audio_converter check` OK; отчёт `ch32/3.md`; внутренние кавычки t026 экранированы `\"`; симпатий в M00–M03 нет (сверено); PROVISIONAL/USER DECISION в `log.md`.)

**Глава 32 progress:** 32_1 + 32_2 + 32_3 = **350/350 голосов — глава 32 завершена ✅**.

### Глава 33 (источник chapter_33, scenes 0353–0363, st08g; 279 голосов)

**Резка (решение оркестратора):** P1 = 0353–0358 → **111 голосов** (пустая 0355 = `pass`; hub в конце 0357, конвергенция 0358, COFFEE выброшен); P2 = 0359–0362 → **168 голосов** (side-container M00–M03; превышение окна +28 ПРИНЯТО по прецеденту ch28_5). Сцена 0363 (tndlcheck, системный route-hub) исключена — прецедент ch26_2. Титры: K=**230..238** (ch32 занят до 229 включительно). Handoff: `.tmp/ch33_handoff.md`.

- [ ] `script-ch33_1.rpy` `ch33_1` `[ ]` **111** (scenes 0353+0354+0355+0356+0357+0358; 2 menu ×3; hub sprite_choice → scene0359..0362_ch33_2).
- [ ] `script-ch33_2.rpy` `ch33_2` `[ ]` **168** (scenes 0359+0360+0361+0362; 4 menu ×3; side-container: 4 метки sceneNNNN_ch33_2 с `return`).

### Глобальный фикс hub-целей (ch20/30/31) — в работе
E7 расширен (коммит a9b33f4): проверяет targets `sprite_choice`/`portrait_choice` (раньше — только jump/call). Найдено 14 висящих целей: ch20_3 (scene0251/0252_ch20_5), ch30_2 (scene0328..0331), ch31_1 (scene0338..0341), ch32_1 (scene0349..0352). Фикс по эталону ch15_3/ch28_4-5 (side-container + метки с `return`): ch20/30/31 — субагент в работе; ch32 — после верификации 32_3.
