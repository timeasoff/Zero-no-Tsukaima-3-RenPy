# ============================================================
# Chapter 14, part 4 — script-ch14_4.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_14_scenes0164-0176.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_14_scenes0164-0176.txt
# Chapter 14 = source chapter_14 (scenes 0164..0176, 13 scenes, 469 voices total).
# Part 4 = scenes 0173 + 0174 + 0175 + 0176  = 148 voices.   (task said ~90-140; actual = 148, last part, no strong boundary inside;
#   scenes verified events_full + JA, NOT trusting prompt; NOT re-cutting parts 1-3; NOT crossing boundaries; NOT inventing scene-0177.)
#   scene 0173 (35) -> scene 0174 (33) -> scene 0175 (30) -> scene 0176 (50)
#   boundary: scene 0173 follows scene-0172 end (events_full scene-0172 has no GOTO to 0173 at stream end; `bookdone` NOT ported;
#             part 3 `jump ch14_4`); scenes 0173->0174->0175->0176 linear (no `→ next scene 017X` between 0173/4/5/6 readable;
#             events_full each scene ends `MAPDEST move`, NOT `next(scene 017X)`; verified events_full + JA);
#             scene-0173 has NO `【移動】`; 【移動】 scene-0167 (part 1) targets scenes 0173-0176 -> `scene173_ch14_4`...`scene176_ch14_4`.
#   scene-0173 renders NO `[BG stage image=...]`; events_full `SET 学校廊下(昼=true)` -> `学校廊下 昼` (symbolic PROVISIONAL).
#   scene-0174 scene bg `生徒会室 昼`; scene-0175 scene bg `学校廊下 昼`; scene-0176 scene bg `生徒会室 昼`; scene-end re-hide black NOT ported.
#   `→ next scene 173/174/175/176` inside scenes = `goto *sel_join` / `goto *sel1_*`, NOT `next(scene)`; NOT extra boundaries
#     (proven by events_full; same pattern as parts 1-3). 【選択肢】 branches: sel1_1/sel1_2/sel1_3 -> `*sel_join`, NOT scene transitions!
#   `MAPDEST move(tagname="move")` at each scene end = back-convergence (`moveinit` part-1 `*sel_join`/scene-0168 convergence);
#     `moveinit/move` NOT ported (PROVISIONAL; once-only semantics `???`; see WORKFLOW/reports/log.md; part-1 scene-0167 sprite_choice
#     uses `renpy.call` + `return` convergence + `jump ch14_2`). scene labels end `return`.
# End of chapter: NO scene-0177. events_full scene-0176 ends `MAPDEST move` + scene-end black + `SET 学校廊下` + crossfade (not ported);
#   no `GOTO`/`next` out of chapter-14. Next chapter `label ch15` NOT present (`jump ch15` would break E7) -> `return` PROVISIONAL + log.
#   (task: `jump ch15 if next chapter exists else return`.)
# Label of part: `ch14_4`. Replaces PROVISIONAL `label ch14_4: return`. Entry `jump ch14_4` (part 3); `scene173_ch14_4` called from
#   part-1 scene-0167 `sprite_choice`. Location names `scene173_ch14_4`/`scene174_ch14_4`/`scene175_ch14_4`/`scene176_ch14_4`
#   (approved part-1 targets + task; task `scene0173_*` vs `scene173_*` conflict -> `scene173_ch14_4` per part-1; RECONCILE log).
# `【好感度】` exact from events_full (PROVISIONAL render; clamps `f.like_X=255/0` NOT separately ported; `tndl` + clamp via `update_sympathy`/`tndl`):
#   scene-0173 riz + -> f.like_riz+=10 + clamp255 -> update_sympathy(10, char_key="louise");
#     riz + (sel1_1) +10; riz -? (sel1_3) -> f.like_riz-=10 + clamp0 -> update_sympathy(-10, char_key="louise");
#     tundere +80 sel1_1; tundere -80 sel1_3 -> tndl(+80)/tndl(-80). (JA `【好感度】tundere 80`.)
#   scene-0174 sie + -> f.like_sie+=10 + clamp255 -> update_sympathy(10, char_key="siesta"); sie + (sel1_2) +10;
#     sie -? (sel1_1) -> -10 -> update_sympathy(-10, char_key="siesta"); sel1_1 tundere +80; sel1_2 tundere -80 -> tndl. sel1_3 no sympathy.
#   scene-0175 cat + -> f.like_cat+=5 + clamp255 -> update_sympathy(5, char_key="cattleya"); cat -? (sel1_1) -> -10;
#     cat + (sel1_3) -> +10; sel1_1 tundere +80; sel1_3 tundere -80 -> tndl. sel1_2 no sympathy. (scene-start cat +5, NOT +10!)
#   scene-0176 ere + -> f.like_ere+=5 + clamp255 -> update_sympathy(5, char_key="eleonore"); sel1_2 ere -? -> -10;
#     sel1_3 ere + -> +20 then ere -? -> -10 (TWO changes); sel1_1 no sympathy; sel1_2 tundere +80; sel1_3 tundere -100 then tundere +60.
#   ツンデレパラメータ -> `tndl(±N)`. `f.like_X=255/=0 clamp`, `好感度(action=...)` NOT separately ported. char_key `eleonore` (project; not in `sympathy_characters`, fallback var).
# `【選択肢】` menu texts in `tl/.../choices`. NOT glued to previous line. `menu:` (NOT sprite_choice; scene-0167 part-1 used sprite_choice, scenes use select/seladd).
# `[TITLE title("『教会に向かって』")]` x4 -> ONE `call overlay_screen("title", "Toward the Church{#ch14_4_title}")` K=158; repeat per scene NOT re-emitted;
#   chapter title EN "Toward the Church" reused PROVISIONAL; `overlays` tl. `bookdone`/`BOOKTITLE_15`/`laytitle*` internals not ported.
# Sprite tags = tagname + true fields in source order, service flags 出/消去/左/右/中/中央 removed; PROVISIONAL (no proven sprite->file); Latin codes NOT invented.
#   scene-0173 `[SPRITE サイト image=出,怒り,右]` (no スーツ) -> `サイト 怒り`; `[SPRITE ルイズ image=ポーズＡ,怒り]`->`ルイズ ポーズＡ 怒り`;
#   `[SPRITE サイト image=怒り,ポーズＢ]`->`サイト 怒り ポーズＢ`; `[SPRITE allchar image=hide]`->`show_sprites(None)`; `[SPRITE X hide]`->omit X.
#   scene-0174 sel1_3 `SET 萌え(昼=true)` bg `萌え 昼` (symbolic PROVISIONAL; readable JA does not render; events_full); back `生徒会室 昼`;
#     scene-0176 `[SPRITE モンモランシー 消去]`/`[SPRITE モンモランシー hide]`/`[SPRITE サイト hide]`->omit; `[SPRITE allchar image=hide]`->`show_sprites(None)`.
# BGM symbolic `[BGM play=...]`; numeric K absent in events_full; `t{K-1}` NOT applied (PROVISIONAL); `[BGM bgm stop=N]`->`stop music fadeout N/1000`;
#   `[BGM bgm stop=0]`+play -> `$ fade_fx(..., new_music=...)` only final state; BGM names symbolic `bgm04`/`bgm05`/`bgm15`/`bgmb10`/`bgmb11`.
#   scene-0173 `bgm04`; scene-0174 `bgm05`; scene-0174 sel1_3 `bgm15`+`bgm05`; scene-0175 `bgmb10`; scene-0176 `bgmb11`; scene-end `stop=2000`->2.0; sel `stop=500`->0.5.
# `[SE se stop=true]`->`stop sound`; `[SE se play=seb20/seb36/seb17 buf=0]`->`play sound sebX` PROVISIONAL (no file in sfx; events `seb20/seb36/seb17`).
# `[VIBRATE vibrate(1/2)]`->`$ shake_fx(...)`; `[BG stage image=stage,level=200]`+[...again] around vibrate not re-applied (no proven image `stage`); per-field not copied.
# `[LAYER blackbase/lay0...]` black fades + `[TRANS crossfade]` + `SET 黒` + `hideall` + `bookdone` + `SET 学校廊下` scene-end + `msgon/msgoff` + `wait*`/`wact` + `savepoint`/`er` +
#   `nosync` + `dellay` + `begintrans/endtrans` + `RESETSEL/beginskip/endskip` + `screenShow` + `stopaction` + `揺れ*` + `dir/origin/x/y` + `SET 黒`: NOT ported (scene separation).
#   `[LAYER blackbase image=flblack...]` scene start/end black: `$ fade_fx("flblack", hide=True)` only where meaningful; no `flblack` scene.
# No MOVIE; no COFFEE; no item; no battle*. `waitAction/waitSEStop/waitLoad/sync/create/setZoom/setRotate/setAffineOrigin/swapLayers/screenShow/msgon/msgoff/beginSkip/endSkip`: NOT ported.
# `moveinit/move` + `moveadd` + `MAPDEST` + `bookdone` + `scene-name` + `LIKE` extra bookkeeping + `【好感度】` clamp lines: NOT ported.
# `（……）` thoughts -> `th` (no parens EN/RU; JA `new` keeps `（…）`); no `[voice]` for thoughts. scene-0176 `null：・・・` (events_full no `talk`; LINEBREAK+PAGE)
#   -> `th "・　・　・"` PROVISIONAL (`null` no-name narrative; no voice; not in voice totals).
# ミス・エレオノール->Miss Éléonore/мисс Элеонора; ミス・モンモランシー->Miss Montmorency/мисс Монморанси; モンモン->Momon; お姉さん->Onee-san; サイトさん->Saito-san.
# PROVISIONAL + ??? in WORKFLOW/reports/log.md + report WORKFLOW/reports/ch14/4.md. `dictionary.md`/`addresses.md` NOT edited.
# ============================================================

label ch14_4:

    # linear entry from part 3 (scene-0172 end; `jump ch14_4`); scene labels end `return`.
    call scene173_ch14_4
    call scene174_ch14_4
    call scene175_ch14_4
    call scene176_ch14_4

    # END OF CHAPTER 14. no scene-0177; no next-scene out of 0176; next chapter `label ch15` not ported -> `return` PROVISIONAL + log.
    return

# ============================ scene 0173 (bk5c_m00; symbolic bg `学校廊下 昼`; `SET 学校廊下`; no readable [BG stage image]) ============================
label scene173_ch14_4:
    # [TITLE title("『教会に向かって』")]; scene starts black + title-card; title emitted once (part); repeat not re-emitted
    call overlay_screen("title", "Toward the Church{#ch14_4_title}") from _call_overlay_screen_158
    # [LAYER blackbase flblack]; [EVENT_CG hide]; [BG stage hide]; [BGM bgm stop=0]+play=bgm04; `stop=0` only-final-state; symbolic `学校廊下 昼` PROVISIONAL
    $ fade_fx("flblack", hide=True)
    $ fade_fx("学校廊下 昼", new_music="bgm04", hide=True)
    $ show_sprites("サイト スーツ 平常 ポーズＢ")

    voice "ch14.4_s_001"
    s "Well then, a change of pace…"

    voice "ch14.4_l_001"
    l "Wait, Saito."

    $ show_sprites(("ルイズ スーツ 平常 ポーズＡ", "サイト 怒り"))
    # 【好感度】riz + -> f.like_riz+=10 + clamp 255
    $ update_sympathy(10, char_key="louise")

    voice "ch14.4_s_002"
    s "Wha…!?"

    $ show_sprites(("ルイズ スーツ 平常 ポーズＡ", "サイト スーツ ポーズＢ 悲しみ"))
    # no voice
    th "It would be pointless if you came along! …But I can't say that."

    $ show_sprites(("ルイズ スーツ 呆れ ポーズＢ", "サイト スーツ ポーズＢ 悲しみ"))

    voice "ch14.4_l_002"
    l "Hey, Saito. You've been acting weird lately. You're restless, and not your usual self…"

    # no voice
    th "It's your fault! …If I could say that to your face, things would be simpler, but…"

    $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))

    voice "ch14.4_l_003"
    l "Hey, are you really okay?"

    $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト スーツ 呆れ ポーズＢ"))

    voice "ch14.4_s_003"
    s "What, you're noisy."

    $ show_sprites(("ルイズ スーツ ポーズＡ 怒り", "サイト スーツ 呆れ ポーズＢ"))

    voice "ch14.4_l_004"
    l "What's that supposed to mean! You were being so thoughtful, and now…!"

    voice "ch14.4_l_005"
    l "Sitting at the desk next to me with that gloomy face, it's rubbing off on me!"

    $ show_sprites(("ルイズ スーツ 怒り ポーズＢ", "サイト スーツ 呆れ ポーズＢ"))

    voice "ch14.4_l_006"
    l "…Anyway, if there's something on your mind, spit it all out! Holding it in won't do you any good!"

    $ show_sprites(("ルイズ スーツ 怒り ポーズＢ", "サイト スーツ ポーズＡ 呆れ"))

    voice "ch14.4_s_004"
    s "But…{#ch14_4_but}"

    voice "ch14.4_l_007"
    l "Come on. Even the reason for your gloomy face, you can tell me!"

    $ show_sprites(("ルイズ スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＡ 呆れ"))

    voice "ch14.4_l_008"
    l "Or is it some dangerous incident you can't tell me about!?"

    $ show_sprites(("ルイズ スーツ ポーズＡ 呆れ", "サイト 呆れ ポーズＢ"))

    voice "ch14.4_s_005"
    s "Ugh, seriously…"

    # ================= 【選択肢】 scene-0173 (sel1_1/sel1_2/sel1_3 -> *sel_join) =================
    # `→ next scene 173` inside scene-0173 = `goto *sel1_*` / `goto *sel_join`, NOT next(173); not extra boundaries (events_full).
    $ choice_result = None
    menu:
        "I'm curious about your marriage!":
            $ choice_result = "a"
            # sel1_1 (*sel1_1): 【好感度】riz + (+10, clamp 255) + tundere +80; `goto *sel_join`
            $ show_sprites(("ルイズ スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＡ 怒り"))
            # no voice
            th "It's because you said you're going to marry!"
            $ update_sympathy(10, char_key="louise")
            $ tndl(+80)
            $ show_sprites(("ルイズ スーツ ポーズＡ 呆れ", "サイト スーツ 呆れ ポーズＢ"))
            # no voice
            th "…Saying that, it's meaningless."
            # no voice
            th "Trying to stay away from that talk, and yet… I left work."

        "My stomach hurts!":
            $ choice_result = "b"
            # sel1_2 (*sel1_2): no sympathy change; `goto *sel_join`
            $ show_sprites(("ルイズ スーツ 呆れ ポーズＢ", "サイト スーツ 怒り ポーズＢ"))
            voice "ch14.4_s_007"
            s "Knock it off! What are you even saying!?"
            $ show_sprites(("ルイズ スーツ ポーズＡ 怒り", "サイト スーツ 怒り ポーズＢ"))
            voice "ch14.4_l_010"
            l "Knock it off, knock it off, what do you mean!?"
            $ show_sprites(("ルイズ スーツ ポーズＡ 怒り", "サイト スーツ ポーズＡ 悲しみ"))
            voice "ch14.4_s_008"
            s "…My stomach, it hurts."
            $ show_sprites(("ルイズ スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＡ 悲しみ"))
            voice "ch14.4_l_011"
            l "Your stomach?"
            $ show_sprites(("ルイズ スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＡ 怒り"))
            voice "ch14.4_s_009"
            s "It's been hurting since a while ago. It's bad! Dangerous! Right on the edge of bursting! You get it!?"
            $ show_sprites(("ルイズ スーツ 怒り ポーズＢ", "サイト スーツ 怒り ポーズＢ"))
            voice "ch14.4_l_012"
            l "Y-You say something like that to a girl!? The lowest!"
            voice "ch14.4_s_010"
            s "You're the one who came along!"
            $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト スーツ 怒り ポーズＢ"))
            voice "ch14.4_l_013"
            l "Come on, just go somewhere already! Idiot!"

        "You don't have enough chest, and it worries me!":
            $ choice_result = "c"
            # sel1_3 (*sel1_3): 【好感度】riz -? (-10, clamp 0) + tundere -80; `goto *sel_join`
            $ show_sprites(("ルイズ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
            voice "ch14.4_s_011"
            s "I… I'm worried."
            $ show_sprites(("ルイズ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
            voice "ch14.4_l_014"
            l "W-What… worried, you say… could it be…"
            $ show_sprites(("ルイズ スーツ 照れ ポーズＢ", "サイト スーツ ポーズＡ 悲しみ"))
            voice "ch14.4_l_015"
            l "Saito, you… about me…"
            $ show_sprites(("ルイズ スーツ 照れ ポーズＢ", "サイト ポーズＢ 悲しみ"))
            voice "ch14.4_s_012"
            s "Your petite, plains-and-prairie chest…"
            $ show_sprites(("ルイズ スーツ 呆れ ポーズＢ", "サイト ポーズＢ 悲しみ"))
            voice "ch14.4_l_016"
            l "Petite… plains…"
            voice "ch14.4_s_013"
            s "…………。{#ch14_4_dots8}"
            $ show_sprites(("ルイズ スーツ 怒り ポーズＢ", "サイト スーツ ポーズＡ 悲しみ"))
            # 【好感度】riz -? -> f.like_riz-=10 + clamp 0; 【好感度】tundere -80
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            voice "ch14.4_l_017"
            l "Saaaiii~t~ooo~!!!"
            $ show_sprites(("ルイズ スーツ 怒り ポーズＢ", "サイト スーツ ポーズＡ 悲しみ"))
            voice "ch14.4_s_014"
            s "Hi…!?"
            $ show_sprites(("ルイズ スーツ ポーズＡ 怒り", "サイト スーツ ポーズＡ 怒り"))
            voice "ch14.4_l_018"
            l "You idiot! Idiot! Idiot dog! Idiot dog idiot dog idiooooot!!"
            # `[SE se stop=true]`; `[SE se play=seb20 buf=0]`; `[BG stage image=stage,level=200]`+`[VIBRATE vibrate(1)]`+`[BG stage image=stage]`
            # symbolic bg `stage` not re-applied; shake on current bg; PROVISIONAL; `seb20` no file in sfx
            stop sound
            play sound seb20
            $ shake_fx(duration=0.7)
            $ show_sprites(("サイト 怒り ポーズＢ", "ルイズ 怒り ポーズＢ"))
            voice "ch14.4_s_015"
            s "Gwaaaaaah!"
            $ show_sprites(("サイト 怒り ポーズＢ", "ルイズ 怒り ポーズＢ"))
            voice "ch14.4_l_019"
            l "I don't care anymore!"
            voice "ch14.4_l_020"
            l "Whether it's past the horizon or in the Andromeda Nebula, go anywhere you like!"
            # `[SE se stop=true]`; `[SE se play=seb36 buf=0]`; `[SPRITE allchar image=hide]`; `[SPRITE サイト image=スーツ,出,呆れ,中央,ポーズＢ]`
            stop sound
            play sound seb36
            $ show_sprites(None)
            $ show_sprites("サイト スーツ 呆れ ポーズＢ")
            # no voice
            th "…Phew… is it over…? Geez, not even a change of pace. Let's change location."

    # *sel_join (convergence after scene-0173 【選択肢】; choice_result kept for reference)
    $ show_sprites(("ルイズ スーツ 呆れ ポーズＢ", "サイト スーツ ポーズＡ 呆れ"))

    voice "ch14.4_s_006"
    s "Men have their own share of troublesome things. Come on, go back already. The editor's gonna blow a fuse."

    $ show_sprites(("ルイズ スーツ 呆れ ポーズＢ", "サイト スーツ ポーズＡ 呆れ"))

    voice "ch14.4_l_009"
    l "What, acting all high and mighty. Fine, whatever."

    # `[SE se stop=true]`; `[BGM bgm stop=2000]`; `[LAYER blackbase flblack]`; `[EVENT_CG event hide]`; hideall; `[TRANS crossfade]`; scene-end black; `MAPDEST move`
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)
    return

# ============================ scene 0174 (bk5c_m01; symbolic bg `生徒会室 昼`; `SET 生徒会室`) ============================
label scene174_ch14_4:
    # [TITLE title("『教会に向かって』")]; repeat not re-emitted
    # [LAYER blackbase flblack]; [EVENT_CG hide]; [BG stage hide]; [BGM bgm stop=0]+play=bgm05; symbolic `生徒会室 昼` PROVISIONAL
    $ fade_fx("flblack", hide=True)
    $ fade_fx("生徒会室 昼", new_music="bgm05", hide=True)
    $ show_sprites("サイト スーツ 平常 ポーズＡ")

    voice "ch14.4_s_016"
    s "This should be fine… let's see."

    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ 平常 ポーズＡ"))
    # 【好感度】sie + -> f.like_sie+=10 + clamp 255
    $ update_sympathy(10, char_key="siesta")

    voice "ch14.4_si_001"
    si "Hyee~n! Ah, I made another mistake…!"

    voice "ch14.4_s_017"
    s "Siesta? What are you doing?"

    $ show_sprites(("シエスタ スーツ 平常 ポーズＢ", "サイト スーツ 平常 ポーズＡ"))

    voice "ch14.4_si_002"
    si "Proofreading. I'm fixing typos."

    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ 平常 ポーズＡ"))

    voice "ch14.4_si_003"
    si "But I can't type well… I'm not good with machines."

    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ 呆れ ポーズＢ"))

    # no voice
    th "Ah, picking through the characters one by one with her index finger."

    voice "ch14.4_s_018"
    s "Sounds rough."

    $ show_sprites(("シエスタ スーツ ポーズＡ 笑い", "サイト スーツ 呆れ ポーズＢ"))

    voice "ch14.4_si_004"
    si "But I have to do it properly, or Miss Éléonore will get angry! I'll do my best!"

    $ show_sprites(("シエスタ スーツ ポーズＡ 笑い", "サイト スーツ 平常 ポーズＢ"))

    voice "ch14.4_s_019"
    s "Indeed. That woman's checking is no joke."

    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ 平常 ポーズＢ"))

    voice "ch14.4_si_005"
    si "But it's just one mistake after another—"

    # ================= 【選択肢】 scene-0174 (sel1_1/sel1_2/sel1_3 -> *sel_join) =================
    # `→ next scene 174` inside scene-0174 = `goto *sel1_*` / `goto *sel_join`, NOT next(174); not extra boundaries (events_full).
    $ choice_result = None
    menu:
        "Yeah, do your best.":
            $ choice_result = "a"
            # sel1_1 (*sel1_1): 【好感度】sie -? (-10, clamp 0) + tundere +80
            $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト ポーズＡ 笑い"))
            voice "ch14.4_s_020"
            s "Yeah. Do your best."
            $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト ポーズＡ 笑い"))
            $ update_sympathy(-10, char_key="siesta")
            $ tndl(+80)
            voice "ch14.4_si_006"
            si "Aww, you're not going to help me? You know I'd really improve if you taught me, Saito-san!"
            $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
            voice "ch14.4_s_021"
            s "I'd really love to, but… my own work is piling up too… sorry."
            $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
            voice "ch14.4_si_007"
            si "Well, there's no helping it. Please do your best."

        "Sure, I'll help.{#ch14_4_help_menu}":
            $ choice_result = "b"
            # sel1_2 (*sel1_2): 【好感度】sie + (+10, clamp 255) + tundere -80
            $ show_sprites(("シエスタ スーツ ポーズＢ 笑い", "サイト スーツ ポーズＢ 笑い"))
            voice "ch14.4_s_022"
            s "Sure, I'll help."
            $ show_sprites(("シエスタ スーツ 平常 ポーズＢ", "サイト スーツ 平常 ポーズＡ"))
            voice "ch14.4_s_023"
            s "I'll do the typing, and have you swap out the vermillion-corrected manuscripts and gather the typed ones."
            $ show_sprites(("シエスタ スーツ 平常 ポーズＢ", "サイト スーツ 平常 ポーズＡ"))
            voice "ch14.4_si_008"
            si "Yes!{#ch14_4_yes}"
            voice "ch14.4_s_024"
            s "Hoi, hoi, hoi, hoi!"
            $ show_sprites(("シエスタ スーツ 平常 ポーズＡ", "サイト スーツ ポーズＡ 笑い"))
            voice "ch14.4_si_009"
            si "Wow, as expected of you, Saito-san, amazing!"
            $ show_sprites(("シエスタ スーツ ポーズＢ 笑い", "サイト スーツ ポーズＡ 笑い"))
            voice "ch14.4_s_025"
            s "Nah, not really."
            $ show_sprites(("シエスタ スーツ ポーズＢ 笑い", "サイト スーツ ポーズＢ 笑い"))
            voice "ch14.4_si_010"
            si "You're amazing, really! The work is clearing away in no time~!"
            $ show_sprites(("シエスタ スーツ 呆れ ポーズＢ", "サイト スーツ ポーズＢ 笑い"))
            # no voice
            th "W-What…? It's like Siesta's body is slowly getting closer…?"
            $ show_sprites(("シエスタ スーツ 照れ ポーズＡ", "サイト スーツ 呆れ ポーズＢ"))
            # 【好感度】sie + (+10, clamp 255) + tundere -80
            $ update_sympathy(10, char_key="siesta")
            $ tndl(-80)
            voice "ch14.4_si_011"
            si "Ufu, it's kind of nice, working together with you, Saito-san… hehe."
            # no voice
            th "Not a coincidence! She's really leaning in, close enough to breathe on me…!"
            $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ 照れ ポーズＢ"))
            # no voice
            th "My body, my… this soft, squishy feeling, could it be…!?"
            $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ 照れ ポーズＢ"))
            voice "ch14.4_si_012"
            si "Saito…san…"
            voice "ch14.4_s_026"
            s "U…!"
            $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ 怒り ポーズＢ"))
            # no voice
            th "Not good!"
            $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ 平常 ポーズＡ"))
            voice "ch14.4_s_027"
            s "I think this is enough! Well then!"
            $ show_sprites(("シエスタ スーツ ポーズＡ 呆れ", "サイト スーツ 平常 ポーズＡ"))
            voice "ch14.4_si_013"
            si "Aww, Saito-san…!"
            $ show_sprites(("シエスタ スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＡ 悲しみ"))
            # no voice
            th "Not good, if I stay here any longer I'll cross the line, I'm definitely going to cross it!"

        "Just the two of us, huh…":
            $ choice_result = "c"
            # sel1_3 (*sel1_3): no sympathy change; `→ next scene 174`->`goto *sel_join`
            $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ 照れ ポーズＡ"))
            # no voice
            th "Now that I think about it, it's just the two of us here… this flow…"

            # `[BGM bgm stop=500]`; black; `SET 萌え(昼=true)` bg `萌え 昼`; `[SPRITE シエスタ 照れ ポーズＢ 左]`+`[SPRITE サイト 照れ ポーズＢ 右]`; `[BGM play=bgm15]`
            stop music fadeout 0.5
            $ fade_fx("flblack", hide=True)
            $ fade_fx("萌え 昼", new_music="bgm15", hide=True)
            $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ 照れ ポーズＢ"))

            voice "ch14.4_si_014"
            si "Saito-san… Actually, I… change when I get dressed, you know?"

            voice "ch14.4_s_028"
            s "Is that true? I mean, even without that… you're amazing already…"

            voice "ch14.4_si_015"
            si "No one comes into this room. Will you only look at my secret, just for you, Saito-san…?"

            $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ 照れ ポーズＡ"))
            # no voice
            th "What in the world!!"

            # `[BGM bgm stop=500]`; black; `SET 生徒会室(昼=true)`; `[SPRITE シエスタ 呆れ ポーズＢ 左]`+`[SPRITE サイト 照れ ポーズＡ 右]`; `[BGM play=bgm05]`
            stop music fadeout 0.5
            $ fade_fx("flblack", hide=True)
            $ fade_fx("生徒会室 昼", new_music="bgm05", hide=True)
            $ show_sprites(("シエスタ スーツ 呆れ ポーズＢ", "サイト スーツ 照れ ポーズＡ"))

            voice "ch14.4_si_016"
            si "W-What's wrong? Saito-san. You're grinning all by yourself."

            $ show_sprites(("シエスタ スーツ 呆れ ポーズＢ", "サイト スーツ ポーズＡ 呆れ"))

            voice "ch14.4_s_029"
            s "Eh, eh, eh?"

            $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))

            voice "ch14.4_si_017"
            si "I have to finish before the time, or Miss Éléonore will get angry."

            voice "ch14.4_si_018"
            si "If Saito-san won't help, I'll just do my best on my own…"

            $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))

            voice "ch14.4_s_030"
            s "U…!{#ch14_4_s030}"

    # *sel_join (convergence after scene-0174 【選択肢】; choice_result kept for reference)
    # NOTE sel1_3 plays `萌え 昼`+`生徒会室 昼`; `*sel_join` `SET 生徒会室(昼=true)` again on source; bg set per branch above (sel1_1/1_2 `生徒会室 昼`; sel1_3 ends `生徒会室 昼`); not re-applied
    # `[LAYER blackbase flblack]`; `[EVENT_CG event hide]`; `[SPRITE サイト image=スーツ,出,平常,ポーズＡ,中央]`; scene `萌え 昼` bg restored `生徒会室 昼` on sel1_3; symbolic PROVISIONAL
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    # no voice
    th "Phew… well, I think it served as at least a bit of a change of pace."

    # `[SE se stop=true]`; `[BGM bgm stop=2000]`; `[LAYER blackbase flblack]`; `[EVENT_CG event hide]`; hideall; `[TRANS crossfade]`; scene-end black; `MAPDEST move`
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ fade_fx("学校廊下 昼", hide=True)
    $ show_sprites(None)
    return

# ============================ scene 0175 (bk5c_m02; symbolic bg `学校廊下 昼`; `SET 学校廊下`) ============================
label scene175_ch14_4:
    # [TITLE title("『教会に向かって』")]; repeat not re-emitted
    # [LAYER blackbase flblack]; [EVENT_CG hide]; [BG stage hide]; [BGM bgm stop=0]+play=bgmb10; symbolic `学校廊下 昼` PROVISIONAL
    $ fade_fx("flblack", hide=True)
    $ fade_fx("学校廊下 昼", new_music="bgmb10", hide=True)
    $ show_sprites(("カトレア スーツ 平常 ポーズＡ", "サイト スーツ 平常 ポーズＢ"))

    voice "ch14.4_s_031"
    s "Ah…{#ch14_4_s031}"

    # 【好感度】cat + -> f.like_cat+=5 + clamp 255
    $ update_sympathy(5, char_key="cattleya")

    voice "ch14.4_c_001"
    c "Oh, Saito-san.{#ch14_4_c001}"

    $ show_sprites(("カトレア スーツ ポーズＢ 笑い", "サイト スーツ 平常 ポーズＢ"))

    voice "ch14.4_c_002"
    c "Good timing."

    $ show_sprites(("カトレア スーツ ポーズＢ 笑い", "サイト スーツ 平常 ポーズＡ"))

    voice "ch14.4_s_032"
    s "Hm? Something you need from me?"

    $ show_sprites(("カトレア スーツ ポーズＡ 悲しみ", "サイト スーツ 平常 ポーズＡ"))

    voice "ch14.4_c_003"
    c "Of course, it's about Louise. She's seemed troubled for a long time… but this time, she's finally going to get married."

    $ show_sprites(("カトレア スーツ ポーズＢ 悲しみ", "サイト スーツ 平常 ポーズＡ"))

    voice "ch14.4_c_004"
    c "In the book she's a stranger, but still my sister. So worried, so worried…"

    $ show_sprites(("カトレア スーツ ポーズＢ 悲しみ", "サイト ポーズＢ 悲しみ"))

    voice "ch14.4_s_033"
    s "Probably so."

    $ show_sprites(("カトレア スーツ ポーズＡ 悲しみ", "サイト ポーズＢ 悲しみ"))

    voice "ch14.4_c_005"
    c "She's like that, and you too, Saito-san."

    $ show_sprites(("カトレア スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))

    voice "ch14.4_s_034"
    s "Me…?"

    $ show_sprites(("カトレア スーツ 平常 ポーズＡ", "サイト スーツ ポーズＡ 呆れ"))

    voice "ch14.4_c_006"
    c "If it's you, I'd be at ease… but."

    $ show_sprites(("カトレア スーツ 平常 ポーズＡ", "サイト 平常 ポーズＢ"))

    # no voice
    th "Eh… what does that mean?"

    # ================= 【選択肢】 scene-0175 (sel1_1/sel1_2/sel1_3 -> *sel_join) =================
    # `→ next scene 175` inside scene-0175 = `goto *sel1_*` / `goto *sel_join`, NOT next(175); not extra boundaries (events_full).
    $ choice_result = None
    menu:
        "So you mean I want to marry you?":
            $ choice_result = "a"
            # sel1_1 (*sel1_1): 【好感度】cat -? (-10, clamp 0) + tundere +80
            $ show_sprites(("カトレア スーツ ポーズＢ 笑い", "サイト スーツ ポーズＡ 笑い"))
            voice "ch14.4_s_035"
            s "So you mean, Cattleya wants to marry me!?"
            $ show_sprites(("カトレア スーツ ポーズＢ 笑い", "サイト スーツ 照れ ポーズＡ"))
            $ update_sympathy(-10, char_key="cattleya")
            $ tndl(+80)
            voice "ch14.4_c_007"
            c "Oh, that's fine."
            $ show_sprites(("カトレア スーツ ポーズＢ 笑い", "サイト スーツ 照れ ポーズＡ"))
            voice "ch14.4_s_036"
            s "Wha!?"
            $ show_sprites(("カトレア スーツ 平常 ポーズＢ", "サイト スーツ 照れ ポーズＡ"))
            voice "ch14.4_c_008"
            c "If you can say that in front of everyone. Especially from your own mouth to Louise."
            $ show_sprites(("カトレア スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
            voice "ch14.4_s_037"
            s "W-Well, that's…"
            $ show_sprites(("カトレア スーツ ポーズＡ 笑い", "サイト スーツ ポーズＢ 悲しみ"))
            voice "ch14.4_c_009"
            c "Ufufu."

        "So you mean I would've been the right match for Louise?":
            $ choice_result = "b"
            # sel1_2 (*sel1_2): no sympathy change
            $ show_sprites(("カトレア スーツ ポーズＡ 呆れ", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14.4_s_038"
            s "You mean… it'd be reassuring if I were Louise's partner, or something!?"
            $ show_sprites(("カトレア スーツ ポーズＡ 怒り", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14.4_c_010"
            c "Shh."
            $ show_sprites(("カトレア スーツ ポーズＡ 怒り", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14.4_s_039"
            s "???{#ch14_4_qmarks}"
            $ show_sprites(("カトレア スーツ ポーズＢ 悲しみ", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14.4_c_011"
            c "Things like that aren't something to say so loudly. My feelings are the same as everyone's."
            $ show_sprites(("カトレア スーツ 平常 ポーズＡ", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14.4_c_012"
            c "It'll be reassuring when things become as they should be."
            $ show_sprites(("カトレア スーツ ポーズＡ 笑い", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14.4_c_013"
            c "…Louise, I ask you."
            $ show_sprites(("カトレア スーツ ポーズＡ 笑い", "サイト スーツ ポーズＡ 呆れ"))
            voice "ch14.4_s_040"
            s "Hah…{#ch14_4_s040}"
            $ show_sprites(("サイト ポーズＢ 悲しみ",))
            # no voice
            th "Told me that, huh…"

        "So you mean I don't need to worry?":
            $ choice_result = "c"
            # sel1_3 (*sel1_3): 【好感度】cat + (+10, clamp 255) + tundere -80
            $ show_sprites(("カトレア スーツ ポーズＡ 笑い", "サイト スーツ 平常 ポーズＡ"))
            voice "ch14.4_s_041"
            s "You mean it's fine even without worrying, I'm at ease. I get it. It's fine."
            $ show_sprites(("カトレア スーツ ポーズＡ 笑い", "サイト スーツ ポーズＡ 呆れ"))
            voice "ch14.4_s_042"
            s "It's not like I need you to say it, either…"
            $ show_sprites(("カトレア スーツ ポーズＡ 笑い", "サイト スーツ 呆れ ポーズＢ"))
            $ update_sympathy(10, char_key="cattleya")
            $ tndl(-80)
            voice "ch14.4_c_014"
            c "Ufufu.{#ch14_4_c014}"
            $ show_sprites(("カトレア スーツ 平常 ポーズＢ", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14.4_s_043"
            s "What's this. Not a place to laugh."
            $ show_sprites(("カトレア スーツ 平常 ポーズＢ", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14.4_c_015"
            c "Well, with that look, it seems you won't need worrying."
            $ show_sprites(("カトレア スーツ ポーズＡ 笑い", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14.4_c_016"
            c "Ufufu. I have expectations."
            $ show_sprites(("サイト 呆れ ポーズＢ",))
            voice "ch14.4_s_044"
            s "What is it, seriously…"

    # *sel_join (convergence after scene-0175 【選択肢】; choice_result kept for reference)
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")
    # no voice
    th "This person's always messing me up… can't help it, let's change location."

    # `[SE se stop=true]`; `[BGM bgm stop=2000]`; `[LAYER blackbase flblack]`; `[EVENT_CG event hide]`; `[SPRITE allchar hide]`; `[TRANS crossfade]`; `SET 黒`; scene-end black; `MAPDEST move`
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)
    return

# ============================ scene 0176 (bk5c_m03; symbolic bg `生徒会室 昼`; `SET 生徒会室`) ============================
label scene176_ch14_4:
    # [TITLE title("『教会に向かって』")]; repeat not re-emitted
    # [LAYER blackbase flblack]; [EVENT_CG hide]; [BG stage hide]; [BGM bgm stop=0]+play=bgmb11; symbolic `生徒会室 昼` PROVISIONAL
    $ fade_fx("flblack", hide=True)
    $ fade_fx("生徒会室 昼", new_music="bgmb11", hide=True)
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")

    # no voice
    th "Coming here… would it be a change of pace?"
    $ show_sprites("サイト スーツ 平常 ポーズＢ")
    # no voice
    th "…Hm?"

    # `[SPRITE allchar image=hide]`; `[SPRITE モンモランシー image=スーツ,出,ポーズＡ,悲しみ,左]`+`[SPRITE エレオノール image=スーツ,出,ポーズＡ,怒り,右]`
    $ show_sprites(None)
    $ show_sprites(("モンモランシー スーツ ポーズＡ 悲しみ", "エレオノール スーツ ポーズＡ 怒り"))
    # 【好感度】ere + -> f.like_ere+=5 + clamp 255
    $ update_sympathy(5, char_key="eleonore")

    voice "ch14.4_m_001"
    m "So, Saito, you're terrible."

    voice "ch14.4_e_001"
    e "Well… that much too!"

    $ show_sprites(("モンモランシー スーツ ポーズＡ 呆れ", "エレオノール スーツ ポーズＡ 怒り"))

    voice "ch14.4_m_002"
    m "And then Saito… whisper whisper."

    $ show_sprites(("モンモランシー スーツ ポーズＡ 呆れ", "エレオノール 怒り ポーズＢ"))

    voice "ch14.4_e_002"
    e "W-W-What did you say!?"

    # no voice
    th "W-What, what are they even talking about, Momon!?"

    $ show_sprites(("モンモランシー スーツ ポーズＡ 怒り", "エレオノール 怒り ポーズＢ"))

    voice "ch14.4_m_003"
    m "Ah!{#ch14_4_m003}"

    # no voice
    th "Damn, found out!"

    $ show_sprites(("モンモランシー スーツ ポーズＡ 怒り", "エレオノール スーツ ポーズＢ 笑い"))

    voice "ch14.4_e_003"
    e "…You've come at a good time."

    # `[SPRITE モンモランシー hide]`; `[SPRITE サイト image=スーツ,出,ポーズＡ,怒り,左]`
    $ show_sprites(("エレオノール スーツ ポーズＢ 笑い", "サイト スーツ ポーズＡ 怒り"))

    voice "ch14.4_s_045"
    s "Excuse me!"

    # `[SE se stop=true]`; `[SE se play=seb17 buf=0]`; `[BG stage image=stage,level=200]`+`[VIBRATE vibrate(2)]`+`[BG stage image=stage]`
    # symbolic bg `stage` not re-applied; shake on current bg; PROVISIONAL; `seb17` no file in sfx
    stop sound
    play sound seb17
    $ shake_fx(duration=0.7)
    $ show_sprites(("サイト スーツ ポーズＡ 悲しみ", "エレオノール スーツ ポーズＡ 怒り"))

    voice "ch14.4_s_046"
    s "Gwah!"

    $ show_sprites(("サイト スーツ ポーズＡ 悲しみ", "エレオノール スーツ 平常 ポーズＡ"))

    voice "ch14.4_e_004"
    e "Come over here. Or it'll be terrible."

    $ show_sprites(("サイト ポーズＢ 悲しみ", "エレオノール スーツ 平常 ポーズＡ"))

    voice "ch14.4_s_047"
    s "Already terrible…"

    $ show_sprites(("サイト ポーズＢ 悲しみ", "エレオノール スーツ ポーズＡ 怒り"))

    voice "ch14.4_e_005"
    e "Noisy."

    $ show_sprites(("サイト ポーズＢ 悲しみ", "エレオノール スーツ 平常 ポーズＢ"))

    voice "ch14.4_e_006"
    e "Miss Montmorency, close that door."

    # `[SPRITE サイト hide]`; `[SPRITE モンモランシー image=スーツ,出,怒り,ポーズＢ,左]`
    $ show_sprites(("エレオノール スーツ 平常 ポーズＢ", "モンモランシー スーツ 怒り ポーズＢ"))

    voice "ch14.4_m_004"
    m "Y-Yes!!"

    # `[SPRITE モンモランシー hide]`; `[SPRITE サイト image=スーツ,出,ポーズＡ,悲しみ,左]`
    $ show_sprites(("エレオノール スーツ 平常 ポーズＢ", "サイト スーツ ポーズＡ 悲しみ"))

    voice "ch14.4_s_048"
    s "H-Hii!? Onee-san, no way!?"

    $ show_sprites(("エレオノール スーツ 怒り ポーズＢ", "サイト スーツ ポーズＡ 悲しみ"))

    voice "ch14.4_e_007"
    e "That's no way, indeed."

    $ show_sprites(("エレオノール スーツ ポーズＡ 怒り", "サイト スーツ 怒り ポーズＢ"))

    voice "ch14.4_s_049"
    s "Stop it! I haven't done anything yet!"

    $ show_sprites(("エレオノール スーツ ポーズＡ 怒り", "サイト スーツ ポーズＡ 悲しみ"))

    voice "ch14.4_e_008"
    e "Noisy! No objections!"

    # `[SE se stop=true]`; `[SE se play=seb17 buf=0]`; `[BG stage image=stage,level=200]`+`[VIBRATE vibrate(2)]`+`[BG stage image=stage]`
    stop sound
    play sound seb17
    $ shake_fx(duration=0.7)
    $ show_sprites(("サイト スーツ ポーズＢ 悲しみ", "エレオノール スーツ 怒り ポーズＢ"))

    voice "ch14.4_s_050"
    s "Gwaaaah!"

    $ show_sprites(("サイト スーツ ポーズＢ 悲しみ", "エレオノール スーツ 怒り ポーズＢ"))

    voice "ch14.4_e_009"
    e "I heard you. That you were doing indecent things at work…"

    $ show_sprites(("サイト スーツ ポーズＡ 怒り", "エレオノール スーツ ポーズＡ 悲しみ"))

    voice "ch14.4_e_010"
    e "I was sure you wouldn't… but, really…!"

    $ show_sprites(("サイト スーツ ポーズＡ 怒り", "エレオノール スーツ ポーズＡ 悲しみ"))

    voice "ch14.4_s_051"
    s "W-Wait, Momon, what did you even say…? And you're gone!"

    $ show_sprites(("サイト スーツ ポーズＡ 怒り", "エレオノール スーツ 平常 ポーズＡ"))

    voice "ch14.4_e_011"
    e "I myself am not a devil. I'll give you one chance to make your case."

    $ show_sprites(("サイト スーツ ポーズＡ 怒り", "エレオノール 怒り ポーズＢ"))

    voice "ch14.4_e_012"
    e "However, depending on the content, I'll burn you to the marrow! Be prepared!"

    $ show_sprites(("サイト スーツ ポーズＡ 悲しみ", "エレオノール 怒り ポーズＢ"))

    voice "ch14.4_s_052"
    s "That's not fair!"

    voice "ch14.4_e_013"
    e "No excuses."

    $ show_sprites(("サイト スーツ ポーズＡ 悲しみ", "エレオノール ポーズＡ 怒り"))

    voice "ch14.4_e_014"
    e "Come on, hurry up and tell my Louise about the indecent things you did, and repent!"

    # ================= 【選択肢】 scene-0176 (sel1_1/sel1_2/sel1_3 -> *sel_join) =================
    # `→ next scene 176` inside scene-0176 = `goto *sel1_*` / `goto *sel_join`, NOT next(176); not extra boundaries (events_full).
    $ choice_result = None
    menu:
        "What do you mean, indecent!?":
            $ choice_result = "a"
            # sel1_1 (*sel1_1): no sympathy change
            $ show_sprites(("サイト スーツ 怒り ポーズＢ", "エレオノール スーツ 怒り ポーズＢ"))
            voice "ch14.4_s_053"
            s "First!"
            voice "ch14.4_s_054"
            s "What do you mean, indecent!? Momon made it all up!"
            $ show_sprites(("サイト スーツ 怒り ポーズＢ", "エレオノール スーツ 怒り ポーズＢ"))
            voice "ch14.4_e_015"
            e "What did you say!? You're trying to weasel out of it now!"
            $ show_sprites(("サイト ポーズＡ 怒り", "エレオノール スーツ ポーズＡ 怒り"))
            voice "ch14.4_s_055"
            s "No, no, no, no!"
            $ show_sprites(("サイト ポーズＡ 怒り", "エレオノール スーツ ポーズＡ 怒り"))
            voice "ch14.4_e_016"
            e "No objections! Be prepared!"
            $ show_sprites(("サイト スーツ ポーズＡ 悲しみ", "エレオノール 怒り ポーズＢ"))
            voice "ch14.4_s_056"
            s "Waaaaait!"

        "I wouldn't do enough to make it worth it!":
            $ choice_result = "b"
            # sel1_2 (*sel1_2): 【好感度】ere -? (-10, clamp 0) + tundere +80
            $ show_sprites(("サイト スーツ 呆れ ポーズＢ", "エレオノール スーツ 怒り ポーズＢ"))
            voice "ch14.4_s_057"
            s "Whether it's indecent or whatever, you wouldn't be a match for Louise in my book."
            $ show_sprites(("サイト スーツ 呆れ ポーズＢ", "エレオノール スーツ 怒り ポーズＢ"))
            $ update_sympathy(-10, char_key="eleonore")
            $ tndl(+80)
            voice "ch14.4_e_017"
            e "…What did you say!? My Louise, and you… like that…!"
            $ show_sprites(("サイト スーツ 呆れ ポーズＢ", "エレオノール スーツ ポーズＡ 怒り"))
            voice "ch14.4_e_018"
            e "I won't forgive you!"
            $ show_sprites(("サイト スーツ ポーズＡ 怒り", "エレオノール スーツ ポーズＡ 怒り"))
            voice "ch14.4_s_058"
            s "Waaaaaaaaait! You were the one angry about touching…! It's insane!"
            $ show_sprites(("サイト スーツ ポーズＡ 怒り", "エレオノール 怒り ポーズＢ"))
            voice "ch14.4_e_019"
            e "No objections! Be prepared!{#ch14_4_e019}"
            $ show_sprites(("サイト スーツ ポーズＢ 悲しみ", "エレオノール 怒り ポーズＢ"))
            voice "ch14.4_s_059"
            s "Gwaaaaaaaaaaaaah!"

        "Actually, I'm curious about you":
            $ choice_result = "c"
            # sel1_3 (*sel1_3): 【好感度】ere + (+20, clamp 255) + tundere -100 THEN ere -? (-10, clamp 0) + tundere +60
            $ show_sprites(("サイト スーツ 平常 ポーズＢ", "エレオノール スーツ 平常 ポーズＢ"))
            # no voice
            th "Hm.{#ch14_4_hm}"
            voice "ch14.4_s_060"
            s "Actually… let's tell the truth."
            $ show_sprites(("サイト スーツ 照れ ポーズＢ", "エレオノール スーツ ポーズＡ 呆れ"))
            voice "ch14.4_e_020"
            e "W-What!?"
            $ show_sprites(("サイト スーツ 照れ ポーズＢ", "エレオノール スーツ 照れ ポーズＡ"))
            voice "ch14.4_s_061"
            s "Everything you heard, it's really… to catch the attention of the one I'm truly after…"
            voice "ch14.4_s_062"
            s "Yes, me, Hiraga Saito… the one truly after the single most beautiful woman… you."
            $ show_sprites(("サイト スーツ 照れ ポーズＢ", "エレオノール スーツ 照れ ポーズＡ"))
            $ update_sympathy(20, char_key="eleonore")
            $ tndl(-100)
            voice "ch14.4_e_021"
            e "Eh… eeh!?"
            $ show_sprites(("サイト スーツ 照れ ポーズＡ", "エレオノール スーツ 照れ ポーズＡ"))
            voice "ch14.4_s_063"
            s "I fell for you the moment we first met."
            $ show_sprites(("サイト スーツ 照れ ポーズＡ", "エレオノール スーツ 照れ ポーズＢ"))
            voice "ch14.4_e_022"
            e "Wait, but… that's… sudden like that, my heart isn't ready…!"
            $ show_sprites(("サイト スーツ 呆れ ポーズＢ", "エレオノール スーツ 照れ ポーズＢ"))
            # no voice
            th "…You're serious, huh… what do I do."
            $ show_sprites(("サイト スーツ 呆れ ポーズＢ", "エレオノール スーツ ポーズＡ 怒り"))
            $ update_sympathy(-10, char_key="eleonore")
            $ tndl(+60)
            voice "ch14.4_e_023"
            e "…What did you say?{#ch14_4_ewd}"
            $ show_sprites(("サイト ポーズＡ 悲しみ", "エレオノール スーツ ポーズＡ 怒り"))
            voice "ch14.4_s_064"
            s "Damn, you heard!"
            $ show_sprites(("サイト ポーズＡ 悲しみ", "エレオノール スーツ ポーズＢ 笑い"))
            voice "ch14.4_e_024"
            e "…You, are you already insured for life insurance?"
            $ show_sprites(("サイト スーツ 怒り ポーズＢ", "エレオノール スーツ ポーズＢ 笑い"))
            voice "ch14.4_s_065"
            s "Hi…hiiiiiiii!?"

    # *sel_join (convergence after scene-0176 【選択肢】; choice_result kept for reference)
    # `[SE se stop=true]`; `[SE se play=seb17 buf=0]`; `[BG stage image=stage,level=200]`+`[VIBRATE vibrate(2)]`+`[BG stage image=stage]`; then black; `LINEBREAK r x3 + PAGE`
    stop sound
    play sound seb17
    $ shake_fx(duration=0.7)
    $ show_sprites(None)
    # `[LAYER blackbase flblack]`; `[EVENT_CG event hide]`; `SET 黒`; hideall; `[TRANS crossfade]`; black; `null：・・・`; scene-end black
    $ fade_fx("flblack", hide=True)
    # null：・・・ (events_full no `talk`; LINEBREAK+PAGE; no voice; PROVISIONAL)
    th "・　・　・"
    # `[LAYER blackbase flblack]`; `[EVENT_CG event hide]`; `SET 黒`; hideall; `[TRANS crossfade]`; `[SPRITE サイト image=スーツ,出,ポーズＡ,中央,悲しみ]`
    $ fade_fx("flblack", hide=True)
    $ show_sprites("サイト スーツ ポーズＡ 悲しみ")

    voice "ch14.4_s_066"
    s "U… uaah…"

    # no voice
    th "Geez, what was Momon even talking about… somewhere else… let's run away…"

    # `[SE se stop=true]`; `[BGM bgm stop=2000]`; `[LAYER blackbase flblack]`; `[EVENT_CG event hide]`; `SET 黒`; hideall; `[TRANS crossfade]`; scene-end black; `MAPDEST move`; `SET 学校廊下`
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)
    return

# `MAPDEST move` back-convergence + scene-end black + `SET 学校廊下` + `hideall` + `[TRANS crossfade]` + `bookdone` (scene-0176/scene-0173): NOT ported;
#   scene labels end `return`; convergence for part-1 `sprite_choice` (`renpy.call`); `moveinit/move` PROVISIONAL + `???`; `MAPDEST move` not re-emitted per scene here (Ren'Py structure).
