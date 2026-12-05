# ============================================================
# Chapter 14, part 1 — script-ch14_1.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_14_scenes0164-0176.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_14_scenes0164-0176.txt
# Chapter 14 = source chapter_14 (scenes 0164..0176, 13 scenes, 469 voices total).
# Part 1 = scenes 0164 + 0165 + 0166 + 0167  = 107 voices.
#   scene 0164 (30) -> scene 0165 (0) -> scene 0166 (26) -> scene 0167 (51)
#   boundary: scene 0164 ends `-> next scene 165`;
#             scene 0165 ends `-> next scene 166`;
#             scene 0166 ends `-> next scene 167`;
#             scene 0167 ends `-> next scene 168` (+ 【移動】 branch end; scenes 0173-0176 targets).
#   107 voices in window 90..140; first strong boundary >=90; cut NOT inside scene-0166
#   【選択肢】 branch, NOT inside scene-0167 【移動】 branch. (AGENTS.md §3, ps2-source §7)
# End of part: `jump ch14_2`. Label of part: `ch14`.
#
# PROVISIONAL (see WORKFLOW/reports/ch14/1.md + WORKFLOW/reports/log.md):
#   - symbolic BG names (喫茶店 昼 / 日本空 昼 / stage) - no proven image mapping; NOT id(K)-guessed.
#   - symbolic BGM (bgma19 / bgma15 / bgmb08; `[BGM play=...]` symbolic; numeric K absent in events_full;
#     `t{K-1}` not applied; BGM folder empty) - PROVISIONAL.
#   - sprite tags = tagname + true fields in source order, service flags 出/左/右/中/中央 removed; PROVISIONAL
#     (no proven sprite tag -> file mapping). Latin codes NOT invented.
#   - chapter title EN "Toward the Church" (JA 『教会に向かって』); no canonical EN in dictionary.md - PROVISIONAL.
#   - 【移動】 scene-0167 targets scenes 0173-0176 (part 14_4); sprite_choice targets named labels.
#   - [SE se play=seb17] ported `play sound seb17` PROVISIONAL (no seb17 file in sfx); [SE se stop]->`stop sound`.
#   - scene 0165 restores bg 日本空 昼 (events_full; readable JA omits [BG]) - from events_full.
#
# Not ported (AGENTS.md §6 / renpy-remaster-api §4), one line each:
#   - [TITLE] title-card internals (BOOKTITLE_15 / laytitle* / opacity timings): ported as `call overlay_screen`.
#   - [LAYER blackbase/layblackbase/laytitle/laytitlebase ...]: black fade-outs + hideall + [TRANS crossfade];
#     precise opacity/timing NOT copied; [LAYER->flash_fx/transition] only where meaningful.
#   - `scene-end` 黒 hideall crossfade at scene ends: not ported (scene separation handled by jump/fade).
#   - msgon/msgoff, waitAction/wact, wait(time), savepoint, er/reset, nosync, RESETSEL/beginskip/endskip: not ported.
#   - scene 0164 bgm `stop=0` then `play=bgma19`; scene 0167 `stop=0` then `play=bgmb08`: only final state kept.
#   - [BG stage hide]/[EVENT_CG hide]/[SPRITE ... hide]/[SPRITE allchar hide]: handled; no per-field x/y copied.
#   - [BGM bgm stop=N] -> `stop music fadeout ...`; [SE se stop=true] -> `stop sound`.
#   - no MOVIE; no COFFEE; no item; no battle*.  (none in part 1)
#   - `moveinit(count="2", back=..., storage="BK5C_04", ...)` back-convergence bookkeeping: not ported;
#     convergence = scene 0168 (part 14_2). `pose=TCG01_1E1/TCG03_1E1/TCG33_1E1/TCG32_1E1` (move-pose images):
#     not ported as images; sprite_choice has no pose field here. PROVISIONAL.
# ============================================================

label ch14:

    # ============================ SCENE 0164 (bk5c_00) ============================
    # [TITLE title("『教会に向かって』")]; scene starts black + title-card (not exactly ported)
    call overlay_screen("title", "Toward the Church") from _call_overlay_screen_155
    # [BGM bgm play=bgma19]; symbolic bgm - PROVISIONAL
    # [BG stage hide]/[EVENT_CG event hide] then scene bg; [SPRITE ...] ルイズ+サイト
    $ fade_fx("flblack", new_music="bgma19", sprites=("ルイズ スーツ 平常 ポーズＡ", "サイト スーツ 平常 ポーズＡ"), hide=True)
    # symbolic BG 喫茶店 昼 (events_full SET 喫茶店(昼=true)) - PROVISIONAL, no proven image name
    $ fade_fx("喫茶店 昼")

    voice "ch14_l_001"
    l "This way."

    voice "ch14_s_001"
    s "Hey. What's up with the sudden call?"

    # [SPRITE ルイズ image=ポーズＢ]
    $ show_sprites(("ルイズ ポーズＢ", "サイト スーツ 平常 ポーズＡ"))
    voice "ch14_l_002"
    l "W-What do you want?"

    voice "ch14_s_002"
    s "Coffee."

    # [SPRITE サイト image=スーツ,ポーズＡ,笑い]
    $ show_sprites(("ルイズ ポーズＢ", "サイト スーツ ポーズＡ 笑い"))
    voice "ch14_s_003"
    s "Man, I'm exhausted. Being a reporter is no joke, you know."

    # [SPRITE サイト image=スーツ,平常,ポーズＡ]
    $ show_sprites(("ルイズ ポーズＢ", "サイト スーツ 平常 ポーズＡ"))
    # thought (JA （...） -> `th`); no [voice]
    th "So in this book, my position is a reporter. Louise is a coworker at the same company, too."

    # [SPRITE ルイズ image=ポーズＡ,悲しみ]
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト スーツ 平常 ポーズＡ"))
    voice "ch14_l_003"
    l "Y-Yeah."

    voice "ch14_s_004"
    s "We run around gathering stories, get shouted at by our editor, slave over the write-up, and no one knows anything about it."

    # [SPRITE サイト image=平常,ポーズＢ]
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト 平常 ポーズＢ"))
    voice "ch14_s_005"
    s "They just take it for granted that our articles get published. Never once think about how hard we're working, I bet."

    voice "ch14_l_004"
    l "I guess…"

    voice "ch14_s_006"
    s "Well, I never thought about it before this job either."

    # [SPRITE ルイズ image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト 平常 ポーズＢ"))
    voice "ch14_l_005"
    l "I see…"

    # [SPRITE サイト image=ポーズＡ,笑い]
    $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト ポーズＡ 笑い"))
    voice "ch14_s_007"
    s "A break this small, just drinking coffee between shifts… it's sad, honestly."

    # [SPRITE ルイズ image=スーツ,平常,ポーズＡ]
    $ show_sprites(("ルイズ スーツ 平常 ポーズＡ", "サイト ポーズＡ 笑い"))
    voice "ch14_l_006"
    l "Yeah, well…"

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("ルイズ スーツ 平常 ポーズＡ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14_s_008"
    s "…Louise, what's with you? You've been quiet the whole time, grumbling over and over."

    # [SPRITE ルイズ image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("ルイズ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14_l_007"
    l "Mm…"

    # [SPRITE サイト image=スーツ,平常,ポーズＡ]
    $ show_sprites(("ルイズ スーツ ポーズＡ 悲しみ", "サイト スーツ 平常 ポーズＡ"))
    voice "ch14_s_009"
    s "Come on, again."

    # [SPRITE ルイズ image=スーツ,平常,ポーズＡ]
    $ show_sprites(("ルイズ スーツ 平常 ポーズＡ", "サイト スーツ 平常 ポーズＡ"))
    voice "ch14_l_008"
    l "Um…{#ch14_1_um}"

    voice "ch14_s_010"
    s "What is it. Say it already."

    # [SPRITE ルイズ image=ポーズＢ,悲しみ]
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "サイト スーツ 平常 ポーズＡ"))
    voice "ch14_l_009"
    l "With that person…"

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14_s_011"
    s "That person?"

    # [SPRITE ルイズ image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("ルイズ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14_l_010"
    l "Um, well… I…"

    # [SPRITE サイト image=ポーズＢ]
    $ show_sprites(("ルイズ スーツ ポーズＡ 悲しみ", "サイト ポーズＢ"))
    voice "ch14_s_012"
    s "???{#ch14_1_n022}"

    # [SPRITE ルイズ image=ポーズＡ,悲しみ]
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＢ"))
    voice "ch14_l_011"
    l "Next time… I'm going to…"

    # [SPRITE サイト image=ポーズＡ,呆れ]
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＡ 呆れ"))
    voice "ch14_s_013"
    s "…What?"

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    th "What did I… just hear?"

    voice "ch14_l_012"
    l "……"

    # thought; no [voice]
    th "Louise raised a finger. On that finger… on her left ring finger… there was a ring…"

    # [SPRITE ルイズ image=スーツ,照れ,ポーズＡ]
    $ show_sprites(("ルイズ スーツ 照れ ポーズＡ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14_l_013"
    l "I… I'm getting married…"

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("ルイズ スーツ 照れ ポーズＡ", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14_s_014"
    s "Ah… ahh… so that's it…"

    # [SPRITE ルイズ image=ポーズＡ,悲しみ]
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14_l_014"
    l "Yeah… that's right."

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14_s_015"
    s "C… congratulations…"

    # [SPRITE ルイズ image=ポーズＢ,悲しみ]
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14_l_015"
    l "Yeah…"

    # [SPRITE サイト image=ポーズＢ]
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "サイト ポーズＢ"))
    s "……"

    th "Marriage, huh…"

    # [SE se stop=true]; [BGM bgm stop=2000]; black; hideall; crossfade (not fully ported)
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)

    # ============================ SCENE 0165 (bk5c_01) ============================
    # scene `→ next scene 165`; [BGM bgm play=bgma15]; symbolic bgm - PROVISIONAL
    # [BG stage hide]; scene bg 日本空 昼 (events_full SET 日本空(昼=true)) - symbolic, PROVISIONAL
    $ fade_fx("日本空 昼", new_music="bgma15", hide=True)
    $ show_sprites(None)

    th "We're colleagues at the same company: Siesta, Montmorency…"
    th "And Éléonore-san too, and Cattleya-san."
    th "When Louise suddenly told me she has a boyfriend and they're dating, even knowing it's inside a book, I was shocked."
    th "Such a Louise, marrying her boyfriend…"
    th "I guess that means the book will wrap up now, so maybe it's a good thing…"
    th "But I just can't accept it…"

    # [SE se stop=true]; [BGM bgm stop=2000]; black; hideall; crossfade (not fully ported)
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)

    # ============================ SCENE 0166 (bk5c_02) ============================
    # scene `→ next scene 166`; [BGM bgm play=bgma19]; symbolic bgm - PROVISIONAL
    # [BG stage hide]; scene bg 喫茶店 昼 - symbolic, PROVISIONAL
    $ fade_fx("喫茶店 昼", new_music="bgma19", hide=True)

    # [SPRITE ルイズ ...]; [SPRITE サイト ...]
    $ show_sprites(("ルイズ スーツ 怒り ポーズＢ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14_l_016"
    l "Hey, are you listening?"

    # [SPRITE サイト image=ポーズＢ,悲しみ]
    $ show_sprites(("ルイズ スーツ 怒り ポーズＢ", "サイト ポーズＢ 悲しみ"))
    voice "ch14_s_016"
    s "Huh? Ah, ahh, sorry."

    # [SPRITE ルイズ image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("ルイズ スーツ ポーズＡ 悲しみ", "サイト ポーズＢ 悲しみ"))
    voice "ch14_l_017"
    l "…And so… um… …about… whether… it is… how…"

    # [SPRITE サイト image=呆れ,ポーズＢ]
    $ show_sprites(("ルイズ スーツ ポーズＡ 悲しみ", "サイト 呆れ ポーズＢ"))
    voice "ch14_s_017"
    s "About… what…"

    # [SPRITE ルイズ image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト 呆れ ポーズＢ"))
    voice "ch14_l_018"
    l "That I'm getting married…"

    # [SPRITE サイト image=ポーズＡ,悲しみ]
    $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト ポーズＡ 悲しみ"))
    voice "ch14_s_018"
    s "Well…"

    # ================= 【選択肢】 scene-0166 (sel1_1/sel1_2/sel1_3 -> *sel_join) =================
    # [CHOICE seladd x3 -> select]; menu NOT glued to previous line; sympathy inside branches (events_full)
    # `-> next scene 166` inside scene-0166 = `goto *sel...` / `goto *sel_join`, NOT next(166); not extra boundaries.
    $ choice_result = None
    menu:
        "I don't know":
            $ choice_result = "a"
            # sel1_1 (*sel1_1): no sympathy change
            # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
            $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14_s_019"
            s "…I don't know."

            # [SPRITE ルイズ image=ポーズＡ,怒り]
            $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14_l_019"
            l "'Don't know'… what's that supposed to mean?"

            # [SPRITE サイト image=スーツ,ポーズＡ,怒り]
            $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト スーツ ポーズＡ 怒り"))
            voice "ch14_s_020"
            s "It's between you and your partner, right? As a third party, I'm not going to weigh in, am I?"

            # [SPRITE ルイズ image=スーツ,ポーズＡ,悲しみ]
            $ show_sprites(("ルイズ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 怒り"))
            voice "ch14_l_020"
            l "But…!"

            # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
            $ show_sprites(("ルイズ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
            voice "ch14_s_021"
            s "Do you want me to do something for you?"

            # [SPRITE ルイズ image=スーツ,ポーズＢ,悲しみ]
            $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
            voice "ch14_l_021"
            l "That's… ……"

        "I don't know.":
            $ choice_result = "b"
            # sel1_2 (*sel1_2): LIKE f.like_riz+=10 (clamp 255) + tndl(+80)
            $ update_sympathy(10, char_key="louise")  # source `f.like_riz+=10` + clamp
            $ tndl(80)                                # source ツンデレパラメータ +80
            # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
            $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
            voice "ch14_s_022"
            s "What's that supposed to mean. I don't know."

            voice "ch14_s_023"
            s "Told you out of the blue, and expect me to react…!"

            # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
            $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
            voice "ch14_s_024"
            s "What am I supposed to say. Other than 'congratulations', what is there to say?"

            # [SPRITE ルイズ image=スーツ,ポーズＢ,悲しみ]
            $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
            voice "ch14_l_022"
            l "……"

        "Isn't it fine?":
            $ choice_result = "c"
            # sel1_3 (*sel1_3): LIKE f.like_riz-=10 (clamp 0) + tndl(-80)
            $ update_sympathy(-10, char_key="louise")  # source `f.like_riz-=10` + clamp
            $ tndl(-80)                                # source ツンデレパラメータ -80
            # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
            $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14_s_025"
            s "Well… if you're doing it, then… isn't it fine?"

            # [SPRITE ルイズ image=スーツ,ポーズＡ,怒り]
            $ show_sprites(("ルイズ スーツ ポーズＡ 怒り", "サイト スーツ 呆れ ポーズＢ"))
            voice "ch14_l_023"
            l "What's that supposed to mean!"

            # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
            $ show_sprites(("ルイズ スーツ ポーズＡ 怒り", "サイト スーツ ポーズＡ 呆れ"))
            voice "ch14_s_026"
            s "Come on… You're the one getting married. It's not up to me to say anything, is it?"

            # [SPRITE ルイズ image=スーツ,ポーズＢ,悲しみ]
            $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
            voice "ch14_l_024"
            l "That's true… but…{#ch14_1_n091}"

    # *sel_join (convergence after scene-0166 【選択肢】; choice_result kept for reference)
    # [SPRITE ルイズ image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("ルイズ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14_l_025"
    l "I'm sorry."

    # [SPRITE サイト image=スーツ,平常,ポーズＢ]
    $ show_sprites(("ルイズ スーツ ポーズＡ 悲しみ", "サイト スーツ 平常 ポーズＢ"))
    voice "ch14_s_027"
    s "No… there's nothing to apologize for. If you're marrying, everything's going to get tough from here."

    voice "ch14_s_028"
    s "If work gets any harder, say the word, and I'll pitch in for a bit."

    # [SPRITE ルイズ image=ポーズＡ,悲しみ]
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト スーツ 平常 ポーズＢ"))
    voice "ch14_l_026"
    l "Mm…"

    # [SPRITE サイト image=平常,ポーズＡ]
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト 平常 ポーズＡ"))
    voice "ch14_s_029"
    s "Then let's go. Break time's about to end."

    voice "ch14_l_027"
    l "…Right…"

    # [SE se stop=true]; [BGM bgm stop=2000]; black; hideall; crossfade (not fully ported)
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)

    # ============================ SCENE 0167 (bk5c_03) ============================
    # scene `→ next scene 167`; [BGM bgm play=bgmb08]; symbolic bgm - PROVISIONAL
    # [BG stage hide]; scene bg 喫茶店 昼; later [BG stage image=stage] -> `stage` symbolic - PROVISIONAL
    $ fade_fx("喫茶店 昼", new_music="bgmb08", hide=True)

    # [SPRITE サイト image=スーツ,出,平常,中央,ポーズＢ]
    $ show_sprites("サイト スーツ 平常 ポーズＢ")
    voice "ch14_s_030"
    s "Alright, break's over, back to work… hm."

    # [SPRITE allchar hide]; [SPRITE モンモランシー ...]; [SPRITE サイト ...]
    $ show_sprites(None)
    $ show_sprites(("モンモランシー スーツ ポーズＡ 怒り", "サイト スーツ 平常 ポーズＢ"))
    voice "ch14_m_001"
    m "Hold on, hold on. Heard about Louise?"

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("モンモランシー スーツ ポーズＡ 怒り", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14_s_031"
    s "What now… I know, I know. Just heard it myself a moment ago."

    # [SPRITE モンモランシー image=スーツ,平常,ポーズＡ]
    $ show_sprites(("モンモランシー スーツ 平常 ポーズＡ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14_m_002"
    m "Then it's quick. What's really happening?"

    # [SPRITE サイト image=ポーズＢ]
    $ show_sprites(("モンモランシー スーツ 平常 ポーズＡ", "サイト ポーズＢ"))
    voice "ch14_s_032"
    s "Happening… nothing really."

    # [SPRITE モンモランシー image=怒り,ポーズＢ]
    $ show_sprites(("モンモランシー 怒り ポーズＢ", "サイト ポーズＢ"))
    voice "ch14_m_003"
    m "There's not 'nothing really'. Even if it's inside a book, Louise is getting married! Aren't you feeling anything?"

    # [SPRITE サイト image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("モンモランシー 怒り ポーズＢ", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14_s_033"
    s "What are you even getting at?"

    # [SPRITE モンモランシー image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("モンモランシー スーツ ポーズＡ 呆れ", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14_m_004"
    m "Oh, sure."

    # [SPRITE モンモランシー hide]; [SPRITE シエスタ ...]; LIKE f.like_sie+=10
    $ show_sprites(None)
    $ update_sympathy(10, char_key="siesta")  # source `f.like_sie+=10` + clamp; `【好感度】sie +`
    # [SPRITE シエスタ image=スーツ,出,怒り,ポーズＢ,左]; [SPRITE サイト image=スーツ,出,平常,ポーズＢ,右]
    $ show_sprites(("シエスタ スーツ 怒り ポーズＢ", "サイト スーツ 平常 ポーズＢ"))
    voice "ch14_si_001"
    si "Saito-san! Have you heard, about Miss Vallière?!"

    # [SPRITE サイト image=ポーズＡ,呆れ]
    $ show_sprites(("シエスタ スーツ 怒り ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch14_s_034"
    s "Ah, we were just on that topic."

    # [SPRITE シエスタ image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト ポーズＡ 呆れ"))
    voice "ch14_si_002"
    si "Do you know anything about the person?"

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14_s_035"
    s "It's the type who's been going steady for a while, right?"

    voice "ch14_si_003"
    si "That's right.{#ch14_1_n069}"

    # [SPRITE シエスタ image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14_si_004"
    si "Their parents are friendly and decided it behind her back, they say. So what are you going to do, Saito-san?"

    # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14_s_036"
    s "You say 'what am I going to do', but…"

    # [SPRITE シエスタ image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 怒り ポーズＢ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14_si_005"
    si "You have to do something, or Miss Vallière is really going to get married! Is that okay?!"

    voice "ch14_s_037"
    s "No… there's nothing good or bad about it… it's inside a book, right?"

    # [SPRITE シエスタ hide]; [SPRITE カトレア ...]; LIKE f.like_cat+=5
    $ show_sprites(None)
    $ update_sympathy(5, char_key="cattleya")  # source `f.like_cat+=5` + clamp; `【好感度】cat +`
    # [SPRITE カトレア image=スーツ,出,ポーズＡ,悲しみ,左]
    $ show_sprites(("カトレア スーツ ポーズＡ 悲しみ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14_c_001"
    c "Saito-san.{#ch14_1_n074}"

    # [SPRITE サイト hide]; [SPRITE エレオノール ...]; LIKE f.like_ere+=5
    $ show_sprites(None)
    $ update_sympathy(5, char_key="eleonore")  # source `f.like_ere+=5` + clamp; `【好感度】ere +`
    # [SPRITE エレオノール image=スーツ,出,平常,ポーズＡ,右]; [SPRITE カトレア hide]; [SPRITE サイト ...]
    $ show_sprites(("エレオノール スーツ 平常 ポーズＡ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14_e_001"
    e "Have you heard, about Louise?"

    # [SPRITE サイト image=スーツ,出,呆れ,ポーズＢ,左]
    $ show_sprites(("エレオノール スーツ 平常 ポーズＡ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14_s_038"
    s "Another noisy one…"

    # [SPRITE エレオノール image=スーツ,ポーズＡ,怒り]
    $ show_sprites(("エレオノール スーツ ポーズＡ 怒り", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14_e_002"
    e "What did you say?!"

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("エレオノール スーツ ポーズＡ 怒り", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14_s_039"
    s "N-no… it's nothing…"

    # [SPRITE エレオノール image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("エレオノール スーツ 怒り ポーズＢ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14_e_003"
    e "What have you done to my Louise?!"

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("エレオノール スーツ 怒り ポーズＢ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14_s_040"
    s "W-What do you mean 'my Louise'… N-no, I said, it's inside a book."

    # [SPRITE エレオノール image=ポーズＡ,怒り]
    $ show_sprites(("エレオノール ポーズＡ 怒り", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14_e_004"
    e "As my sister, I cannot overlook what's happening this time!"

    voice "ch14_e_005"
    e "Getting married in secret behind my back… I absolutely won't accept it!"

    # [SPRITE サイト hide]; [SPRITE モンモランシー ...]
    $ show_sprites(None)
    $ show_sprites(("モンモランシー スーツ ポーズＡ 呆れ", "エレオノール ポーズＡ 怒り"))
    voice "ch14_m_005"
    m "It's just that I hate getting married off before you…"

    # [SE se stop=true]; [SE se play=seb17 buf=0]; [BG stage image=stage]; [VIBRATE vibrate(2)]; [BG stage image=stage]
    stop sound
    play sound seb17  # PROVISIONAL: JA SE seb17; no file in sfx
    # symbolic BG `stage` - PROVISIONAL; repeated `[BG stage image=stage]` -> single change
    $ shake_fx("stage", duration=0.7, hide=True)  # [VIBRATE vibrate(2)] + bg stage
    $ show_sprites(("エレオノール スーツ 怒り ポーズＢ", "モンモランシー スーツ 怒り ポーズＢ"))

    # [SPRITE エレオノール image=スーツ,怒り,ポーズＢ]
    voice "ch14_e_006"
    e "Did you say something?!"

    # [SPRITE モンモランシー image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("エレオノール スーツ 怒り ポーズＢ", "モンモランシー スーツ 怒り ポーズＢ"))
    voice "ch14_m_006"
    m "N-no, no no no no…!"

    # [SPRITE エレオノール image=スーツ,ポーズＢ,笑い]
    $ show_sprites(("エレオノール スーツ ポーズＢ 笑い", "モンモランシー スーツ 怒り ポーズＢ"))
    voice "ch14_e_007"
    e "Miss Montmorency, we'll talk properly later."

    # [SPRITE モンモランシー image=悲しみ]
    $ show_sprites(("エレオノール スーツ ポーズＢ 笑い", "モンモランシー 悲しみ"))
    voice "ch14_m_007"
    m "Y-yes…"

    # [SPRITE エレオノール hide]; [SPRITE サイト ...]
    $ show_sprites(None)
    # [SPRITE サイト image=スーツ,出,ポーズＢ,悲しみ,右]
    $ show_sprites(("サイト スーツ ポーズＢ 悲しみ", "モンモランシー 悲しみ"))
    th "Momon, stay strong."

    # [SPRITE モンモランシー hide]; [SPRITE カトレア ...]
    $ show_sprites(None)
    # [SPRITE カトレア image=スーツ,出,ポーズＢ,悲しみ,左]
    $ show_sprites(("カトレア スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14_c_002"
    c "I feel the same as my older sister. Even if it's inside a book, we can't keep our peace, can we?"

    # [SPRITE カトレア hide]; [SPRITE シエスタ ...]
    $ show_sprites(None)
    # [SPRITE シエスタ image=スーツ,出,ポーズＡ,怒り,左]
    $ show_sprites(("シエスタ スーツ ポーズＡ 怒り", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14_si_006"
    si "So, so! What are you going to do with Miss Vallière, Saito-san?!"

    # [SPRITE サイト image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 怒り", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14_s_041"
    s "That again!"

    # [SPRITE シエスタ image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14_si_007"
    si "But but…"

    # [SPRITE サイト hide]; [SPRITE エレオノール ...]
    $ show_sprites(None)
    # [SPRITE エレオノール image=スーツ,出,ポーズＡ,呆れ,右]
    $ show_sprites(("エレオノール スーツ ポーズＡ 呆れ", "シエスタ スーツ ポーズＢ 悲しみ"))
    voice "ch14_e_008"
    e "Saito-san. As for you personally, what do you think?"

    # [SPRITE シエスタ hide]; [SPRITE カトレア ...]
    $ show_sprites(None)
    # [SPRITE カトレア image=スーツ,出,ポーズＡ,悲しみ,左]
    $ show_sprites(("カトレア スーツ ポーズＡ 悲しみ", "エレオノール スーツ ポーズＡ 呆れ"))
    voice "ch14_c_003"
    c "I had thought that she and you would go well together…"

    # [SPRITE エレオノール image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("カトレア スーツ ポーズＡ 悲しみ", "エレオノール スーツ 怒り ポーズＢ"))
    voice "ch14_e_009"
    e "That can't be! It can't happen! I won't permit it!"

    # [SPRITE カトレア hide]; [SPRITE シエスタ ...]
    $ show_sprites(None)
    # [SPRITE シエスタ image=スーツ,出,ポーズＢ,笑い,左]
    $ show_sprites(("シエスタ スーツ ポーズＢ 笑い", "エレオノール スーツ 怒り ポーズＢ"))
    voice "ch14_si_008"
    si "Right? And as for me…"

    # [SPRITE allchar hide]; [SPRITE ルイズ ...]
    $ show_sprites(None)
    # [SPRITE ルイズ image=スーツ,出,ポーズＡ,中央,笑い]
    $ show_sprites("ルイズ スーツ ポーズＡ 笑い")
    voice "ch14_l_028"
    l "Everyone's gathered, what's the meeting about?"

    # [SPRITE allchar hide]; [SPRITE サイト ...]; [SPRITE エレオノール ...]
    $ show_sprites(None)
    $ show_sprites(("サイト スーツ 怒り ポーズＢ", "エレオノール スーツ ポーズＢ 疑念"))
    voice "ch14_s_042"
    s "Waah?!"

    voice "ch14_e_010"
    e "W-well, I've got a meeting…"

    # [SPRITE サイト hide]; [SPRITE カトレア ...]
    $ show_sprites(None)
    # [SPRITE カトレア image=スーツ,出,ポーズＢ,疑念,右]
    $ show_sprites(("カトレア スーツ ポーズＢ 疑念", "エレオノール スーツ ポーズＢ 疑念"))
    voice "ch14_c_004"
    c "I've got to go cover the zoo…"

    # [SPRITE エレオノール hide]; [SPRITE シエスタ ...]
    $ show_sprites(None)
    # [SPRITE シエスタ image=スーツ,出,ポーズＢ,左,疑念]
    $ show_sprites(("シエスタ スーツ ポーズＢ 疑念", "カトレア スーツ ポーズＢ 疑念"))
    voice "ch14_si_009"
    si "Work, work. Cleaning, cleaning."

    # [SPRITE カトレア hide]; [SPRITE モンモランシー ...]
    $ show_sprites(None)
    # [SPRITE モンモランシー image=スーツ,出,ポーズＡ,疑念,右]
    $ show_sprites(("モンモランシー スーツ ポーズＡ 疑念", "シエスタ スーツ ポーズＢ 疑念"))
    voice "ch14_m_008"
    m "I'm going to go cover something too!"

    # [SPRITE allchar hide]; [SPRITE ルイズ ...]; [SPRITE サイト ...]
    $ show_sprites(None)
    $ show_sprites(("ルイズ スーツ 呆れ ポーズＢ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14_l_029"
    l "…What's with everyone?"

    voice "ch14_s_043"
    s "Beats me."

    # [SPRITE ルイズ image=スーツ,ポーズＢ,笑い]
    $ show_sprites(("ルイズ スーツ ポーズＢ 笑い", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14_l_030"
    l "Come on, let's work. We'll get chewed out by the chief editor."

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("ルイズ スーツ ポーズＢ 笑い", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14_s_044"
    s "Ahh…"

    # [SPRITE allchar hide]; [SPRITE サイト image=スーツ,出,ポーズＡ,呆れ,中央]
    $ show_sprites(None)
    s "……"

    # [SPRITE サイト ...]; thoughts; no [voice]
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")
    th "…Wait, everyone…!"
    th "Pretending to back off, just staring at us!"

    # [SPRITE allchar hide]; [SPRITE ルイズ ...]; [SPRITE サイト ...]
    $ show_sprites(None)
    $ show_sprites(("ルイズ スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14_l_031"
    l "What's with you?"

    voice "ch14_s_045"
    s "N-no…"

    # [SPRITE allchar hide]; [SPRITE サイト image=スーツ,出,ポーズＡ,中央,悲しみ]
    $ show_sprites(None)
    $ show_sprites("サイト スーツ ポーズＡ 悲しみ")
    th "I want to tell them to go away, but if I do, Louise would find out…"
    th "Ah… I'm being stared at too much, I can't work…"
    th "Should I go somewhere quiet?"

    # [SE se stop=true]; [BGM bgm stop=2000]; black; hideall; crossfade; scene end `-> next scene 168`
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)

    # ================= 【移動】 scene-0167 (scene-end) =================
    # [MAPDEST moveinit count=2 back=BGC13A storage=BK5C_04 bgm=BGMB03 + moveadd x4 + move]
    # `moveadd text/pose`: pose images TCG01_1E1/TCG03_1E1/TCG33_1E1/TCG32_1E1 not ported; PROVISIONAL.
    # `-> scene 173/174/175/176` -> labels in part 14_4 (scenes 0173-0176); convergence scene 0168 (part 14_2).
    # sprite_choice uses renpy.call(target): target ends `return`, execution returns after sprite_choice.
    # `back-convergence` bookkeeping not ported; NOT a part-1 boundary inside branch; `jump ch14_2` at part end.
    $ sprite_choice([
        {"char": "s", "text": "Corridor", "target": "scene173_ch14_4"},          # 【移動】廊下 -> scene 173
        {"char": "s", "text": "Conference room", "target": "scene174_ch14_4"},   # 【移動】会議室 -> scene 174
        {"char": "s", "text": "Corridor", "target": "scene175_ch14_4"},          # 【移動】廊下 -> scene 175
        {"char": "s", "text": "Editing room", "target": "scene176_ch14_4"},      # 【移動】編集室 -> scene 176
    ])

    # end of part 1 -> part 14_2 (scene 0168). PROVISIONAL stub script-ch14_2.rpy `label ch14_2: return` for E7;
    # replaced by part 14_2. `return` after `jump` mirrors reference structure.
    jump ch14_2

    return
