# ============================================================
# Chapter 14, part 2 — script-ch14_2.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_14_scenes0164-0176.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_14_scenes0164-0176.txt
# Chapter 14 = source chapter_14 (scenes 0164..0176, 13 scenes, 469 voices total).
# Part 2 = scenes 0168 + 0169 + 0170 = 98 voices.
#   scene 0168 (62) -> scene 0169 (27) -> scene 0170 (9)
#   boundary: scene 0167 (part 1) ends `-> next scene 168`;
#             scene 0168 ends `-> next scene 169` (+ 【選択肢】 branch end *sel_join; sympathy);
#             scene 0169 ends `-> next scene 170`;
#             scene 0170 ends `-> next scene 171` (part 14_3).
#   98 voices in window 90..140; first strong boundary >=90; cut NOT inside scene-0168 【選択肢】 branch.
#   (AGENTS.md §3, ps2-source §7; part 1 = scenes 0164-0167 = 107 voices `label ch14`.)
# End of part: `jump ch14_3`. Label of part: `ch14_2`. Replaces PROVISIONAL `label ch14_2: return`.
#
# PROVISIONAL (see WORKFLOW/reports/ch14/2.md + WORKFLOW/reports/log.md):
#   - symbolic BG names (事務所 夕 / 日本空 夕 / 日本空 昼 / 事務所 昼 / stage) - no proven image mapping; NOT id(K)-guessed.
#   - symbolic BGM (bgma13 / bgm20 / bgma12; `[BGM play=...]` symbolic; numeric K absent in events_full;
#     `t{K-1}` not applied; BGM folder empty) - PROVISIONAL.
#   - sprite tags = tagname + true fields in source order, service flags 出/消去/左/右/中/中央 removed; PROVISIONAL
#     (no proven sprite tag -> file mapping). Latin codes NOT invented.
#   - chapter title EN "Toward the Church" (JA 『教会に向かって』); reuses part-1 PROVISIONAL EN; uniqueness tag {#ch14_2_title}.
#   - scene 0168/0169/0170 repeat `[TITLE title("『教会に向かって』")]`; title-card emitted once (part-1 convention). see report.
#   - scene 0169 events_full has SET 日本空(夕) ... SET 事務所(夕) inside scene; readable JA omits [BG]; from events_full.
#   - scene 0170 events_full has SET 日本空(昼) ... SET 事務所(昼) inside scene; readable JA omits [BG]; from events_full.
#   - 【選択肢】 scene-0168 sel1_1/sel1_2/sel1_3 -> *sel_join; sympathy exact from events_full.
#   - 【好感度】cat -10 + clamp=0; +10 + clamp=255; tndl +80 / -80 (ツンデレパラメータ); `tundere` render PROVISIONAL -> tndl.
#
# Not ported (AGENTS.md §6 / renpy-remaster-api §4), one line each:
#   - [TITLE title(...)] title-card internals (flblack / BOOKTITLE_15 / laytitle* / opacity timing): `call overlay_screen`.
#   - [LAYER blackbase/layblackbase/laytitle/laytitlebase ...] black fades + hideall + [TRANS crossfade]; precise opacity/timing NOT copied;
#     `flblack` symbolic; scene-end 黒 hideall crossfade -> jump/fade; not fully ported.
#   - `scene-end` 黒 hideall crossfade at scene ends: not ported (scene separation handled by jump/fade).
#   - msgon/msgoff, waitAction/wact, wait(time), savepoint, er/reset, nosync, RESETSEL/beginskip/endskip, dellay, begintrans/endtrans: not ported.
#   - `SET 黒` / `hideall` / `scene-end`; `[SPRITE ... x=/y=/setPos/setOpacity/setLevel/origin/dir/nosync...]` -> show_sprites; no per-field copy.
#   - [SPRITE ... hide]/[SPRITE allchar hide]/`allchar image=hide`: handled (show_sprites(None)); no per-field x/y.
#   - [BGM bgm stop=N] -> `stop music fadeout ...`; [SE se stop=true] -> `stop sound`; `bgm(stop=0)`.
#   - no MOVIE; no COFFEE; no item; no battle*.  (none in part 2)
#   - `【好感度】` extra bookkeeping `f.like_cat=0/=255 clamp`, `好感度(action=...)`, `ツンデレパラメータ` render `tundere`; clamp via update_sympathy/tndl.
# ============================================================

label ch14_2:

    # ============================ SCENE 0168 (bk5c_04) ============================
    # [TITLE title("『教会に向かって』")]; scene starts black + title-card (not exactly ported)
    call overlay_screen("title", "Toward the Church{#ch14_2_title}") from _call_overlay_screen_156
    # [LAYER blackbase flblack] fade; [EVENT_CG event hide]; [BG stage hide]; [BGM bgm stop=0]+play=bgma13
    # [BG `事務所 夕`] (events_full SET 事務所(夕=true)) - symbolic, PROVISIONAL, no proven image name
    # [SPRITE ルイズ…]+[SPRITE サイト…]
    $ fade_fx("flblack", hide=True)
    $ fade_fx("事務所 夕", new_music="bgma13", hide=True)
    $ show_sprites(("ルイズ スーツ 平常 ポーズＡ", "サイト スーツ ポーズＢ 悲しみ"))

    # thought; no [voice] (scene start `（それから……）`)
    th "And so… for a while, we passed busy hours… The outside was already dyed with the colors of evening."

    # [SPRITE ルイズ image=ポーズＢ]
    $ show_sprites(("ルイズ ポーズＢ", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.2_l_001"
    l "Oh, it's already off hours. Then I'm going home."

    # [SPRITE サイト image=ポーズＡ]
    $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＡ"))
    voice "ch14.2_s_001"
    s "Yeah… good work."

    voice "ch14.2_l_002"
    l "Good work. Go ahead."

    # [SPRITE ルイズ image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト ポーズＡ"))
    voice "ch14.2_l_003"
    l "…………{#ch14_2_dots01}"

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("ルイズ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.2_s_002"
    s "What's wrong?"

    # [SPRITE ルイズ image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("ルイズ スーツ 怒り ポーズＢ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.2_l_004"
    l "It's nothing! Then, farewell!"

    # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
    $ show_sprites(("ルイズ スーツ 怒り ポーズＢ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.2_s_003"
    s "After this, your boyfriend… no wait, fiancé… you're going to meet him, right?"

    # [SPRITE ルイズ image=スーツ,ポーズＡ,怒り]
    $ show_sprites(("ルイズ スーツ ポーズＡ 怒り", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.2_l_005"
    l "T-That's right! I'll meet him properly…"

    # [SPRITE サイト image=スーツ,平常,ポーズＢ]
    $ show_sprites(("ルイズ スーツ ポーズＡ 怒り", "サイト スーツ 平常 ポーズＢ"))
    voice "ch14.2_s_004"
    s "Good. Have fun."

    # [SPRITE ルイズ image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("ルイズ スーツ 怒り ポーズＢ", "サイト スーツ 平常 ポーズＢ"))
    voice "ch14.2_l_006"
    l "……!"

    voice "ch14.2_l_007"
    l "Yeah, I'll have fun! He's a reaaally wonderful person! A hundred times more wonderful than you!"

    # [SPRITE サイト image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("ルイズ スーツ 怒り ポーズＢ", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14.2_s_005"
    s "……Really. Well, good for you! Have a good time!"

    # [SPRITE ルイズ image=スーツ,ポーズＡ,怒り]
    $ show_sprites(("ルイズ スーツ ポーズＡ 怒り", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14.2_l_008"
    l "Yeah! I'll have a blast! So is that okay now?! Idiot!"

    # [SPRITE ルイズ hide]; [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
    $ show_sprites("サイト スーツ 呆れ ポーズＢ")
    voice "ch14.2_s_006"
    s "……Why are you calling me an idiot. And she's already gone…"

    # [SPRITE シエスタ image=スーツ,出,ポーズＡ,悲しみ,左]
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.2_si_001"
    si "She's gone, Miss Vallière."

    # [SPRITE サイト image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14.2_s_007"
    s "W-What?!"

    # [SPRITE シエスタ image=スーツ,平常,ポーズＡ]
    $ show_sprites(("シエスタ スーツ 平常 ポーズＡ", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14.2_si_002"
    si "Is something wrong?"

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("シエスタ スーツ 平常 ポーズＡ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.2_s_008"
    s "No…"

    # [SPRITE シエスタ hide]; [SPRITE モンモランシー image=スーツ,出,呆れ,ポーズＢ,左]
    $ show_sprites(("モンモランシー スーツ 呆れ ポーズＢ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.2_m_001"
    m "She went home, Louise. Is it okay?"

    # [SPRITE サイト image=スーツ,ポーズＡ,怒り]
    $ show_sprites(("モンモランシー スーツ 呆れ ポーズＢ", "サイト スーツ ポーズＡ 怒り"))
    voice "ch14.2_s_009"
    s "So what do you mean, it's okay?!"

    # [SPRITE モンモランシー image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("モンモランシー スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 怒り"))
    voice "ch14.2_m_002"
    m "Well…{#ch14_2_z01}"

    # [SPRITE サイト hide]; [SPRITE シエスタ image=スーツ,出,ポーズＢ,悲しみ,右]
    $ show_sprites(("モンモランシー スーツ ポーズＡ 悲しみ", "シエスタ スーツ ポーズＢ 悲しみ"))
    voice "ch14.2_si_003"
    si "Hey."

    # [SPRITE モンモランシー hide]; [SPRITE カトレア image=スーツ,出,平常,ポーズＡ,左]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "カトレア スーツ 平常 ポーズＡ"))
    voice "ch14.2_c_001"
    c "Saito-san.{#ch14_2_y01}"

    # [SPRITE シエスタ hide]; [SPRITE サイト image=スーツ,出,呆れ,ポーズＢ,右]
    $ show_sprites(("カトレア スーツ 平常 ポーズＡ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.2_s_010"
    s "Even Cattleya-san…"

    # [SPRITE カトレア hide]; [SPRITE エレオノール image=スーツ,出,平常,ポーズＢ,左]
    $ show_sprites(("エレオノール スーツ 平常 ポーズＢ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.2_e_001"
    e "Hold on, Saito. Louise…"

    # [SPRITE サイト image=スーツ,出,ポーズＡ,怒り,右]
    $ show_sprites(("エレオノール スーツ 平常 ポーズＢ", "サイト スーツ ポーズＡ 怒り"))
    voice "ch14.2_s_011"
    s "Ugh, enough already!"

    voice "ch14.2_s_012"
    s "Why is everyone surrounding me! If Louise marries, then the book wraps up nicely, and we can all call it a happy ending, right?"

    # [SPRITE エレオノール hide]; [SPRITE モンモランシー image=スーツ,出,ポーズＢ,悲しみ,左]
    $ show_sprites(("モンモランシー スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 怒り"))
    voice "ch14.2_m_003"
    m "Are you sure?"

    # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
    $ show_sprites(("モンモランシー スーツ ポーズＢ 悲しみ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.2_s_013"
    s "Huh…?"

    # [SPRITE モンモランシー hide]; [SPRITE カトレア image=スーツ,出,ポーズＢ,悲しみ,左]
    $ show_sprites(("カトレア スーツ ポーズＢ 悲しみ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.2_c_002"
    c "Everyone is worried."

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("カトレア スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_s_014"
    s "Worried about… Louise?"

    # [SPRITE カトレア hide]; [SPRITE モンモランシー image=スーツ,出,ポーズＡ,悲しみ,左]
    $ show_sprites(("モンモランシー スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_m_004"
    m "Of course, but still."

    # [SPRITE サイト hide]; [SPRITE カトレア image=スーツ,出,ポーズＢ,悲しみ,右]
    $ show_sprites(("モンモランシー スーツ ポーズＡ 悲しみ", "カトレア スーツ ポーズＢ 悲しみ"))
    voice "ch14.2_c_003"
    c "Right.{#ch14_2_004}"

    # [SPRITE モンモランシー hide]; [SPRITE エレオノール image=スーツ,出,怒り,ポーズＢ,左]
    $ show_sprites(("エレオノール スーツ 怒り ポーズＢ", "カトレア スーツ ポーズＢ 悲しみ"))
    voice "ch14.2_e_002"
    e "You! You!"

    # [SPRITE エレオノール image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("エレオノール スーツ ポーズＡ 呆れ", "カトレア スーツ ポーズＢ 悲しみ"))
    voice "ch14.2_e_003"
    e "Honestly… why is your head working so poorly?"

    # [SPRITE カトレア hide]; [SPRITE サイト image=スーツ,出,ポーズＡ,悲しみ,右]
    $ show_sprites(("エレオノール スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_s_015"
    s "Terrible…"

    # [SPRITE エレオノール hide]; [SPRITE シエスタ image=スーツ,出,ポーズＡ,呆れ,左]
    $ show_sprites(("シエスタ スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_si_004"
    si "Now, now, Saito-san.{#ch14_2_y02} But what everyone's saying is true."

    # [SPRITE シエスタ image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_si_005"
    si "Everyone wants to hear."

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.2_s_016"
    s "Hear… what?"

    # [SPRITE シエスタ image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 怒り ポーズＢ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.2_si_006"
    si "Of course, Saito-san, your feelings!"

    # サイト sprite unchanged `スーツ,ポーズＡ,呆れ`; s_017
    $ show_sprites(("シエスタ スーツ 怒り ポーズＢ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.2_s_017"
    s "Mine…?"

    # [SPRITE シエスタ image=ポーズＡ,怒り]
    $ show_sprites(("シエスタ ポーズＡ 怒り", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.2_si_007"
    si "Saito-san, I'll ask straight! Saito-san, are you really okay with Miss Vallière getting married?"

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ ポーズＡ 怒り", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.2_s_018"
    s "Ugh…{#ch14_2_005}"

    # thoughts; no [voice]
    th "Looking around, everyone around me was staring down at me."
    th "Unpleasant sweat beaded up…"

    # [SPRITE サイト image=ポーズＡ]
    $ show_sprites(("シエスタ ポーズＡ 怒り", "サイト ポーズＡ"))
    voice "ch14.2_s_019"
    s "That's… well…"

    # ================= 【選択肢】 scene-0168 (sel1_1/sel1_2/sel1_3 -> *sel_join) =================
    # [CHOICE seladd x3 -> select]; menu NOT glued to previous line; sympathy inside branches (events_full)
    # `→ next scene 168` inside scene-0168 = `goto *sel1_*` / `goto *sel_join`, NOT next(168); not extra boundaries.
    $ choice_result = None
    menu:
        "It's fine, whatever":
            $ choice_result = "a"
            # sel1_1 (*sel1_1): no sympathy change
            # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
            $ show_sprites(("シエスタ ポーズＡ 怒り", "サイト スーツ ポーズＢ 悲しみ"))
            voice "ch14.2_s_020"
            s "……It's fine."

            # [SPRITE シエスタ hide]; [SPRITE モンモランシー image=スーツ,出,呆れ,ポーズＢ,左]
            $ show_sprites(("モンモランシー スーツ 呆れ ポーズＢ", "サイト スーツ ポーズＢ 悲しみ"))
            voice "ch14.2_m_005"
            m "Hmm, is that so…"

            # [SPRITE モンモランシー hide]; [SPRITE カトレア image=スーツ,出,ポーズＡ,悲しみ,左]
            # [好感度]cat -10 + clamp=0; tndl +80
            $ show_sprites(("カトレア スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
            $ update_sympathy(-10, char_key="cattleya")  # source `f.like_cat-=10` + clamp `=0 if <0`
            $ tndl(80)                                  # source ツンデレパラメータ +80
            voice "ch14.2_c_004"
            c "Is that really true?"

            voice "ch14.2_s_021"
            s "Yeah.{#ch14_2_006}"

            # [SPRITE サイト image=ポーズＡ,呆れ]
            $ show_sprites(("カトレア スーツ ポーズＡ 悲しみ", "サイト ポーズＡ 呆れ"))
            voice "ch14.2_s_022"
            s "If she decided, then I don't have any say."

            voice "ch14.2_s_023"
            s "I'm not giving permission. I wasn't even consulted; it's just an after-the-fact report that she decided."

            # [SPRITE カトレア image=ポーズＢ,悲しみ]
            $ show_sprites(("カトレア ポーズＢ 悲しみ", "サイト ポーズＡ 呆れ"))
            voice "ch14.2_c_005"
            c "I see…{#ch14_2_007}"

        "I'm a single noble myself…":
            $ choice_result = "b"
            # sel1_2 (*sel1_2): no sympathy change in source
            # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
            $ show_sprites(("カトレア ポーズＢ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
            voice "ch14.2_s_024"
            s "It's not bad, is it? I'm aiming for being a single noble…"

            # [SPRITE サイト hide]; [SPRITE エレオノール image=スーツ,出,呆れ,ポーズＢ,右]
            $ show_sprites(("エレオノール スーツ 呆れ ポーズＢ",))
            voice "ch14.2_e_004"
            e "…………{#ch14_2_dots02}"

            # [SPRITE シエスタ image=スーツ,ポーズＡ,呆れ]
            $ show_sprites(("シエスタ スーツ ポーズＡ 呆れ", "エレオノール スーツ 呆れ ポーズＢ"))
            voice "ch14.2_si_008"
            si "Sigh…"

            # [SPRITE エレオノール hide]; [SPRITE カトレア image=スーツ,出,呆れ,ポーズＢ,右]
            $ show_sprites(("シエスタ スーツ ポーズＡ 呆れ", "カトレア スーツ 呆れ ポーズＢ"))
            voice "ch14.2_c_006"
            c "…………{#ch14_2_dots03}"

            # [SPRITE シエスタ hide]; [SPRITE モンモランシー image=スーツ,出,ポーズＡ,呆れ,左]
            $ show_sprites(("モンモランシー スーツ ポーズＡ 呆れ", "カトレア スーツ 呆れ ポーズＢ"))
            voice "ch14.2_m_006"
            m "Honestly… what a shame. Please think of a better reason, will you?"

            # [SPRITE カトレア hide]; [SPRITE サイト image=スーツ,出,ポーズＡ,悲しみ,右]
            $ show_sprites(("モンモランシー スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＡ 悲しみ"))
            voice "ch14.2_s_025"
            s "Ugh… you're right… sorry, yes…"

        "It's not good, but…":
            $ choice_result = "c"
            # sel1_3 (*sel1_3): 好感度cat +10 + clamp=255; tndl -80
            # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
            $ show_sprites(("モンモランシー スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＢ 悲しみ"))
            voice "ch14.2_s_026"
            s "It's not really good, but…"

            voice "ch14.2_s_027"
            s "It's already decided. So even if I say something now, what's going to change anyway…"

            # [SPRITE シエスタ hide]; [SPRITE カトレア image=スーツ,出,呆れ,ポーズＢ,左]
            # [好感度]cat +10 + clamp=255; tndl -80
            $ show_sprites(("カトレア スーツ 呆れ ポーズＢ", "サイト スーツ ポーズＢ 悲しみ"))
            $ update_sympathy(10, char_key="cattleya")   # source `f.like_cat+=10` + clamp `=255 if >255`
            $ tndl(-80)                                 # source ツンデレパラメータ -80
            voice "ch14.2_c_007"
            c "Well…{#ch14_2_z02}"

            # [SPRITE サイト hide]; [SPRITE モンモランシー image=スーツ,出,ポーズＡ,呆れ,右]
            $ show_sprites(("カトレア スーツ 呆れ ポーズＢ", "モンモランシー スーツ ポーズＡ 呆れ"))
            voice "ch14.2_m_007"
            m "…………{#ch14_2_dots04}"

    # *sel_join (convergence after scene-0168 【選択肢】; choice_result kept for reference)
    # [SPRITE allchar image=hide]; [SPRITE サイト image=スーツ,出,中央,怒り,ポーズＢ]
    $ show_sprites("サイト スーツ 怒り ポーズＢ")
    voice "ch14.2_s_028"
    s "I'm sorry already, leave me alone! I still have work left!"

    # [SE se stop=true]; [BGM bgm stop=2000]; black; hideall; crossfade (not fully ported); `-> next scene 169`
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)

    # ============================ SCENE 0169 (bk5c_05) ============================
    # scene `→ next scene 169`; [TITLE title("『教会に向かって』")] (title-card repeat not re-emitted; see report)
    # [LAYER blackbase] black; [EVENT_CG event hide]; [BG stage hide]; [BGM bgm stop=0]+play=bgm20
    # [BG `日本空 夕`] (events_full SET 日本空(夕=true); readable JA omits [BG]) - symbolic, PROVISIONAL
    $ fade_fx("flblack", hide=True)
    $ fade_fx("日本空 夕", new_music="bgm20", hide=True)
    $ show_sprites(None)

    # thoughts; no [voice] (scene 0169 stream)
    th "Well, sure, even inside a book, Louise is Louise…"
    th "Since coming to this world, we've gone on plenty of assignments together… Sometimes we even wrote articles together."
    th "We've fought plenty, too."
    th "Once she says she'll do something, she absolutely won't back down."
    th "On our days off, we'd go have fun."
    th "A theme park that just opened."
    th "It's because it's for work, she said, you insisted you had to come, and then she said you were cheeky."
    th "And yet, she was the one being way more excited."
    th "She'd wave her hand saying 'Saito, look, look!'"
    th "When leaving, she'd say she had fun and look satisfied."
    th "Ah, but right after, she'd shake her head fiercely, turn bright red."
    th "She'd shout, 'It's not that, don't misunderstand!'"
    th "Even though it's so obvious, she could just be honest."
    th "Honestly, she's not cute, especially with this whole thing."
    th "Speaking of which, we've had all-night arguments over work before, too."

    # [LAYER blackbase] black; [EVENT_CG hide]; hideall; crossfade; [BG `事務所 夕`]; [SPRITE サイト…]
    # events_full scene-0169 SET 事務所(夕=true); readable JA omits [BG]; symbolic, PROVISIONAL
    $ fade_fx("flblack", hide=True)
    $ fade_fx("事務所 夕", hide=True)

    # [SPRITE サイト image=スーツ,出,ポーズＡ,呆れ,中央]
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")

    # thoughts; no [voice]
    th "Partway through, we didn't even know what we were arguing about anymore, and it turned into talk about life views and ideals and stuff."
    th "Before long, she was the first to collapse face-down on the desk and fall asleep…"

    # [SPRITE サイト image=ポーズＢ]
    $ show_sprites("サイト ポーズＢ")
    th "Figuring she couldn't be helped, I put a jacket on her, and I ended up dozing off myself…"

    # thoughts; no [voice]
    th "Before I knew it, it was morning."
    th "……And Louise had kicked me awake."

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")
    th "It's so unreasonable, she said, leave me alone, what are you sleeping for! ……completely unfair…"
    th "Honestly, she's unfair."

    # [SPRITE サイト image=スーツ,平常,ポーズＢ]
    $ show_sprites("サイト スーツ 平常 ポーズＢ")
    th "And this time, too…"

    # [SPRITE サイト image=スーツ,怒り,ポーズＢ]
    $ show_sprites("サイト スーツ 怒り ポーズＢ")
    th "Marriage! Marriage!"
    th "It's not something you can do alone, you need a partner!"

    # [SPRITE サイト image=ポーズＡ,怒り]
    $ show_sprites("サイト ポーズＡ 怒り")
    th "And she's pushing it forward behind my back, deciding the date on her own!"

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites("サイト スーツ ポーズＡ 悲しみ")
    th "What's with showing off a ring."

    # thoughts; no [voice]
    th "And what kind of reaction was she expecting from me."
    th "……Phew…"

    # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
    $ show_sprites("サイト スーツ 呆れ ポーズＢ")
    th "Marriage, huh…{#ch14_2_012}"

    # thoughts; no [voice]
    th "That Louise, huh…"

    # [SPRITE サイト image=ポーズＡ]
    $ show_sprites("サイト ポーズＡ")
    th "Marriage… getting married to another man…"

    # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
    $ show_sprites("サイト スーツ 呆れ ポーズＢ")
    th "Even inside a book, I have to bless her."

    # [SPRITE サイト image=スーツ,ポーズＡ,笑い]
    $ show_sprites("サイト スーツ ポーズＡ 笑い")
    th "Of course. Marriage is a happy thing. And the story wraps up safely, too!"

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites("サイト スーツ ポーズＢ 悲しみ")
    th "……But."

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites("サイト スーツ ポーズＡ 悲しみ")
    th "I can't… bring myself to bless her…"

    # thoughts; no [voice]
    th "Even though I have to happily applaud Louise walking down the bridal path…"
    th "I don't even want to think about it…"

    # [SPRITE サイト image=呆れ,ポーズＢ]
    $ show_sprites("サイト 呆れ ポーズＢ")
    th "Ah, but she decided herself, so I have no right to say anything…"

    voice "ch14.2_s_029"
    s "Hmm…{#ch14_2_x01}"

    # [SPRITE allchar image=hide]; [SPRITE シエスタ…]; [SPRITE サイト…]
    $ show_sprites(None)
    $ show_sprites(("シエスタ スーツ 平常 ポーズＡ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_si_009"
    si "Saito-san.{#ch14_2_y03}"

    # [SPRITE サイト image=ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ 平常 ポーズＡ", "サイト ポーズＢ 悲しみ"))
    voice "ch14.2_s_030"
    s "Mmm…"

    # [SPRITE シエスタ image=スーツ,平常,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 平常 ポーズＢ", "サイト ポーズＢ 悲しみ"))
    voice "ch14.2_si_010"
    si "Saito… san."

    # [SPRITE サイト image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 平常 ポーズＢ", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14.2_s_031"
    s "……Ah, enough already!"

    # [SPRITE シエスタ image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 怒り ポーズＢ", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14.2_si_011"
    si "Saito-san!"

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ スーツ 怒り ポーズＢ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_s_032"
    s "W-What?! What? Everyone's gone!"

    # [SPRITE シエスタ image=スーツ,呆れ,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 呆れ ポーズＢ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_si_012"
    si "Everyone's already gone home."

    # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 呆れ ポーズＢ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.2_s_033"
    s "What… when did that happen."

    # [SPRITE シエスタ image=スーツ,呆れ,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 呆れ ポーズＢ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.2_si_013"
    si "Because you've been staring at the ceiling, deep in thought, this whole time."

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ スーツ 呆れ ポーズＢ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_s_034"
    s "Is that so?{#ch14_2_015}"

    # [SPRITE シエスタ image=スーツ,ポーズＢ,笑い]
    $ show_sprites(("シエスタ スーツ ポーズＢ 笑い", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_si_014"
    si "Yes!{#ch14_2_016}"

    # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 笑い", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.2_s_035"
    s "……Why are you laughing there?"

    # [SPRITE シエスタ image=スーツ,ポーズＡ,笑い]
    $ show_sprites(("シエスタ スーツ ポーズＡ 笑い", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.2_si_015"
    si "Say, who knows?"

    # [SPRITE シエスタ image=スーツ,照れ,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.2_si_016"
    si "If you'd like to know… after this, what will you do? If you'd like, shall we have dinner together?"

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.2_s_036"
    s "……No… sorry, another time."

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_s_037"
    s "I still have work left, I want to finish it."

    # thought; no [voice]
    th "For now, I don't want to think about unnecessary things."

    # [SPRITE シエスタ image=スーツ,平常,ポーズＡ]
    $ show_sprites(("シエスタ スーツ 平常 ポーズＡ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_si_017"
    si "Is that so. Then let's look forward to another time."

    voice "ch14.2_s_038"
    s "Ah. See you tomorrow then. Good work."

    # [SPRITE シエスタ image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_si_018"
    si "……By the way, Saito-san.{#ch14_2_y04} Have you seen the wedding invitation yet?"

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.2_s_039"
    s "…………{#ch14_2_dots05}"

    # [SPRITE サイト image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14.2_s_040"
    s "No.{#ch14_2_018}"

    # [SPRITE シエスタ image=ポーズＡ,呆れ]
    $ show_sprites(("シエスタ ポーズＡ 呆れ", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14.2_si_019"
    si "It's right there. Miss Vallière should have just handed it to you directly."

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("シエスタ ポーズＡ 呆れ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.2_s_041"
    s "Don't know, don't care about her…"

    # [SPRITE シエスタ image=スーツ,平常,ポーズＡ]
    $ show_sprites(("シエスタ スーツ 平常 ポーズＡ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.2_si_020"
    si "Tomorrow. Well then, excuse me."

    # [SPRITE シエスタ hide]; [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites("サイト スーツ ポーズＡ 悲しみ")
    voice "ch14.2_s_042"
    s "Ah, tomorrow…"

    # [SPRITE allchar image=hide]; [SPRITE サイト image=スーツ,出,ポーズＡ,呆れ,中央]
    $ show_sprites(None)
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")

    # thoughts; no [voice]
    th "Something about Siesta just now, she said it kind of weird."

    # [SPRITE サイト image=スーツ,怒り,ポーズＢ]
    $ show_sprites("サイト スーツ 怒り ポーズＢ")

    # thoughts; no [voice]
    th "Nah, never mind. I don't even want to think about Louise."

    voice "ch14.2_s_043"
    s "Come on, to work, to work!"

    # [SE se stop=true]; [BGM bgm stop=2000]; black; hideall; crossfade; `-> next scene 170`
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)

    # ============================ SCENE 0170 (bk5c_06) ============================
    # scene `→ next scene 170`; [TITLE title("『教会に向かって』")] (title-card repeat not re-emitted; see report)
    # [LAYER blackbase] black; [EVENT_CG event hide]; [BG stage hide]; [BGM bgm stop=0]+play=bgma12
    # [BG `日本空 昼`] (events_full SET 日本空(昼=true); readable JA omits [BG]) - symbolic, PROVISIONAL
    $ fade_fx("flblack", hide=True)
    $ fade_fx("日本空 昼", new_music="bgma12", hide=True)
    $ show_sprites(None)

    # thought; no [voice]
    th "Hmm…{#ch14_2_x02}"

    voice "ch14.2_s_044"
    s "Whoa?!"

    # [LAYER blackbase] black; [EVENT_CG hide]; hideall; crossfade
    $ fade_fx("flblack", hide=True)

    # [SPRITE サイト image=スーツ,出,呆れ,中央,ポーズＢ]; [BG `事務所 昼`] (events_full; readable JA omits [BG]); symbolic
    # events_full order: 日本空 昼 -> black -> 事務所 昼 + sprite; readable order shown; PROVISIONAL
    $ fade_fx("事務所 昼", hide=True)

    # thoughts; no [voice]
    th "I see… I kept working and fell asleep like that."

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites("サイト スーツ ポーズＡ 悲しみ")

    # thought; no [voice]
    th "Ugh… my body aches. I really need to lie down properly."

    # [SPRITE サイト image=スーツ,ポーズＢ]
    $ show_sprites("サイト スーツ ポーズＢ")
    voice "ch14.2_s_045"
    s "Ah…{#ch14_2_020}"

    # thought; no [voice]
    th "There's a pure white envelope on the side of the desk, out of place. As Siesta said, it's—"

    # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
    $ show_sprites("サイト スーツ 呆れ ポーズＢ")
    voice "ch14.2_s_046"
    s "……Invitation, huh. Louise's wedding…"

    s "…………{#ch14_2_dots06}"

    # thought; no [voice]
    th "I almost wanted to toss it in the trash."

    # [SPRITE サイト image=ポーズＡ,悲しみ]
    $ show_sprites("サイト ポーズＡ 悲しみ")

    # thoughts; no [voice]
    th "But I thought, well, it's fine if I just look."
    th "If I throw it away without looking, it'll feel like I lost."

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites("サイト スーツ ポーズＢ 悲しみ")

    # thoughts; no [voice]
    th "I'm not against it, since she's the one who decided to marry someone else herself, anyway."
    th "So it's fine even if I see it."

    # [SPRITE サイト image=スーツ,ポーズＢ,笑い]
    $ show_sprites("サイト スーツ ポーズＢ 笑い")
    voice "ch14.2_s_047"
    s "Ah, it's fine!"

    # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
    $ show_sprites("サイト スーツ 呆れ ポーズＢ")

    # thoughts; no [voice]
    th "Opening it with a penknife—"
    th "Sure enough, it's a wedding invitation. Louise's name is clearly written."

    # [SPRITE サイト image=ポーズＡ,悲しみ]
    $ show_sprites("サイト ポーズＡ 悲しみ")

    # thoughts; no [voice]
    th "'Come,' it says, but… Since I'm invited, I guess I should go, but…"

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites("サイト スーツ ポーズＢ 悲しみ")

    # thoughts; no [voice]
    th "I don't feel like it."
    th "Oh, I could just say I caught a cold and skip it."

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")

    # thoughts; no [voice]
    th "But then Louise would hold a grudge. She'd keep nagging me."

    # thoughts; no [voice]
    th "No no… since Louise is getting married and the book is supposed to end, maybe I don't have to worry about that…"

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites("サイト スーツ ポーズＢ 悲しみ")

    # thoughts; no [voice]
    th "Maybe I don't have to worry…"

    # thoughts; no [voice]
    th "But there are scenes after, and I can't imagine her just living at home quietly as a housewife either."

    # [SPRITE サイト image=スーツ,ポーズＡ,怒り]
    $ show_sprites("サイト スーツ ポーズＡ 怒り")

    # thoughts; no [voice]
    th "'Welcome home, dear!' Would she come out in an apron?! Ugh, just imagining it gives me goosebumps!"

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")

    # thoughts; no [voice]
    th "She can't cook, can't clean properly… Thinking about it, I've been doing everything."

    # [SPRITE サイト image=怒り,ポーズＢ]
    $ show_sprites("サイト 怒り ポーズＢ")

    # thoughts; no [voice]
    th "Mending, laundry, even that…!"
    th "And Louise in this world is like that too. Just send her own underwear to the cleaners herself!"

    # [SPRITE サイト image=ポーズＡ,悲しみ]
    $ show_sprites("サイト ポーズＡ 悲しみ")

    # thoughts; no [voice]
    th "Wait. If she marries, would she wash her husband's clothes?"

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")

    # thoughts; no [voice]
    th "Ugh, poor thing. Every piece of clothing he owns would fall apart fast."

    # thoughts; no [voice]
    th "No matter how much money he has, it wouldn't be enough, would it?"

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites("サイト スーツ ポーズＢ 悲しみ")

    # thoughts; no [voice]
    th "Come to think of it, what kind of person is he anyway? Was there a photo on the invitation?"

    # [SPRITE サイト image=スーツ,怒り,ポーズＢ]
    $ show_sprites("サイト スーツ 怒り ポーズＢ")
    voice "ch14.2_s_048"
    s "Huh?! Wait, no, not that!"

    # thoughts; no [voice]
    th "Today?! The wedding date… is today!"

    # [SPRITE サイト image=ポーズＡ]
    $ show_sprites("サイト ポーズＡ")
    voice "ch14.2_s_049"
    s "No way…!"

    # [SPRITE allchar image=hide]; [SPRITE シエスタ…]; [SPRITE サイト…]
    $ show_sprites(None)
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 怒り"))

    voice "ch14.2_si_021"
    si "Today is Miss Vallière's wedding."

    voice "ch14.2_s_050"
    s "Siesta?! Since when?!"

    # [SPRITE シエスタ image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 怒り"))
    voice "ch14.2_si_022"
    si "Saito-san was worried, so I came out early."

    # [SE se stop=true]; [BGM bgm stop=2000]; black; hideall; crossfade; `-> next scene 171` (part 14_3)
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)

    # end of part 2 -> part 14_3 (scene 0171). PROVISIONAL stub script-ch14_3.rpy `label ch14_3: return` for E7;
    # replaced by part 14_3. `return` after `jump` mirrors reference structure.
    jump ch14_3

    return
