# ============================================================
# Chapter 14, part 3 — script-ch14_3.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_14_scenes0164-0176.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_14_scenes0164-0176.txt
# Chapter 14 = source chapter_14 (scenes 0164..0176, 13 scenes, 469 voices total).
# Part 3 = scenes 0171 + 0172 = 116 voices.   (task: part 3 = scenes 0171..., ~90-140, strong boundary)
#   scene 0171 (48) -> scene 0172 (68)
#   boundary: part 2 (scene 0170) ends `-> next scene 171` (part 14_2 ends `jump ch14_3`);
#             scene 0171 ends `-> next scene 172` (events_full `next(storage="bk5c_08.ks")`);
#             scene 0172 ends scene-end black + `bookdone` (NOT ported; no next-scene out of 0172 in readable JA;
#             events_full scene 0172 has no GOTO to scene 0173 at stream end) + then part 14_4 = `jump ch14_4`.
#   `-> next scene 172` INSIDE scene 0172 = `goto *sel_join` / `goto *sel1_*`, NOT `next(172)`; NOT extra boundaries
#     (proven by events_full; same pattern as scene-0166 in part 1, scene-0168 in part 2).
#   116 voices in window 90..140; cut on strong boundary; NOT inside scene-0172 【選択肢】 branch.
#   scenes 0173-0176 -> part 14_4 (`scene173_ch14_4` / `scene174_ch14_4` / `scene175_ch14_4` / `scene176_ch14_4`); NOT in this part.
#   scene-0167 【移動】 (part 1) targets scenes 0173-0176 in part 14_4; scene-0172 `bookdone` not ported.
# End of part: `jump ch14_4`. Label of part: `ch14_3`. Replaces PROVISIONAL `label ch14_3: return`.
#
# PROVISIONAL (see WORKFLOW/reports/ch14/3.md + WORKFLOW/reports/log.md):
#   - symbolic BG names (生徒会室 昼 / 教会 昼 / stage / flblack) - no proven image mapping; NOT id(K)-guessed.
#   - symbolic BGM (bgm11 / bgmb22; `[BGM play=...]` symbolic; numeric K absent in events_full;
#     `t{K-1}` not applied; BGM folder empty) - PROVISIONAL. `[BGM bgm stop=2000]` -> `stop music fadeout 2.0`.
#   - symbolic CG names (ev45 / ev45a / ev45b / ev45c / BGA30A) - no proven image mapping; NOT id(K)-guessed.
#   - sprite tags = tagname + true fields in source order, service flags 出/消去/左/右/中/中央 removed; PROVISIONAL
#     (no proven sprite tag -> file mapping). Latin codes NOT invented. scene-0171 `[SPRITE サイト image=...]`
#     without スーツ -> スーツ dropped from tag (readable JA literal); scene-0172 `[SPRITE サイト image=怒り,ポーズＢ]`.
#   - chapter title EN "Toward the Church" (JA 『教会に向かって』); reuses part-1/2 PROVISIONAL EN;
#     uniqueness tag {#ch14_3_title}/{#ch14_3_title2}; K=157/K=158 (overlay K next_free=157; max was 156).
#   - scene 0171 `[SPRITE シエスタ image=...]` `[SPRITE サイト image=...]`; `[SPRITE allchar image=hide]`->`show_sprites(None)`.
#   - 【選択肢】 scene-0172 sel1_1/sel1_2/sel1_3 -> *sel_join; 【好感度】 exact from events_full.
#   - 【好感度】riz + -> f.like_riz+=10 + clamp 255 -> update_sympathy(10, char_key="louise");
#     【好感度】riz -? -> f.like_riz-=10 + clamp 0 -> update_sympathy(-10, char_key="louise");
#     【好感度】tundere +80 / -80 (ツンデレパラメータ) -> tndl(+80) / tndl(-80); render PROVISIONAL.
#     `f.like_riz=255 clamp`/`f.like_riz=0 clamp` extra bookkeeping not separately ported (clamp via update_sympathy/tndl).
#   - [SE se play=seb20, buf=0] -> `play sound seb20` PROVISIONAL (no seb20 file in sfx); [SE se stop=true] -> `stop sound`.
#   - [VIBRATE vibrate(1)] -> `$ shake_fx(...)`; `[BG stage image=stage, level=200]` scene-0172 sel1_3:
#     symbolic bg `stage` not re-applied (no proven image); shake on current bg; per-field not copied.
#   - [LAYER lay01 image=ev45][LAYER lay02 image=ev45a] scene-0172 -> two dissolve CGs + hide; layered overlay
#     not faithfully reproducible; PROVISIONAL; symbolic; then `[EVENT_CG event image=ev45b]`.
#   - [LAYER blackbase...] black fades + `[LAYER lay01/lay02...]` + `[EVENT_CG event hide]` + hideall + `[TRANS crossfade]`
#     + `SET 黒` scene-end black: not fully ported; scene separation handled by fade/jump.
#   - `[EVENT_CG event image=BGA30A]` scene-end CG: `$ dissolve_fx("BGA30A", type="cg")`; symbolic; PROVISIONAL.
#
# Not ported (AGENTS.md §6 / renpy-remaster-api §4), one line each:
#   - [TITLE title(...)] title-card internals (flblack / BOOKTITLE_15 / BOOKTITLE_BASE / laytitle* / opacity timing):
#     `call overlay_screen`; scene-0171/0172 repeat title -> emitted once per part; title-card repeat not re-emitted.
#   - [LAYER blackbase/layblackbase/laytitle/laytitlebase/lay01/lay02 ...] black fades + hideall + `[TRANS crossfade]`;
#     precise opacity/timing NOT copied; `flblack` symbolic.
#   - `scene-end` 黒 hideall crossfade at scene ends: not ported (scene separation handled by jump/fade).
#   - `SET 黒`, `hideall`, `bookdone`; `[SPRITE ... x=/y=/setPos/setOpacity/setLevel/origin/dir/nosync...]` -> show_sprites.
#   - msgon/msgoff, waitAction/wact, wait(time), savepoint, er/reset, nosync, RESETSEL/beginskip/endskip, dellay,
#     begintrans/endtrans, `SET stage 揺れ０`, `SET ev/allchar 揺れ０`, `stopaction`, `SET scene-name` extra fields.
#   - [BGM bgm stop=N] -> `stop music fadeout ...`; [SE se stop=true] -> `stop sound`; `bgm(stop=0)`.
#   - no MOVIE; no COFFEE; no item; no battle*.  (none in part 3)
#   - 【好感度】 extra bookkeeping `f.like_riz=255/=0 clamp`, `好感度(action=...)`, `ツンデレパラメータ`; clamp via update_sympathy/tndl.
#   - scene-0171 `[SPRITE ...]` `中央`,`左`,`右`,`出`,`消去` service flags; `[SPRITE allchar image=hide]`.
# ============================================================

label ch14_3:

    # ============================ SCENE 0171 (bk5c_07) ============================
    # [TITLE title("『教会に向かって』")]; scene starts black + title-card (not exactly ported)
    call overlay_screen("title", "Toward the Church{#ch14_3_title}") from _call_overlay_screen_157
    # [LAYER blackbase flblack]; [EVENT_CG event hide]; [BG stage hide]; [BGM bgm stop=0]+play=bgm11
    # [BG 生徒会室 昼] (events_full SET 生徒会室(昼=true); readable JA `[BG stage hide]` then bg) - symbolic, PROVISIONAL
    # [SPRITE シエスタ...]+[SPRITE サイト...]
    $ fade_fx("flblack", hide=True)
    $ fade_fx("生徒会室 昼", new_music="bgm11", hide=True)
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))

    voice "ch14.3_si_001"
    si "I've prepared breakfast. It's nothing fancy, but please help yourself."

    voice "ch14.3_s_001"
    s "Thanks…"

    # [SPRITE サイト image=ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト ポーズＡ 悲しみ"))
    # thoughts; no [voice]
    th "But… I don't feel hungry…"
    th "No… it's worse than that."
    # [サイト] no voice; `…………。`
    s "…………{#ch14_3_dots01}"

    # [SPRITE シエスタ image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト ポーズＡ 悲しみ"))
    voice "ch14.3_si_002"
    si "Are you curious about Miss Vallière?"

    # [SPRITE サイト image=スーツ,怒り,ポーズＢ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ 怒り ポーズＢ"))
    voice "ch14.3_s_002"
    s "That's…!"

    voice "ch14.3_si_003"
    si "The wedding's about to begin."

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.3_s_003"
    s "Ugh… no… nothing to do with me…"

    # [SPRITE シエスタ image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.3_si_004"
    si "…Saito-san. May I… tell you something important?"

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.3_s_004"
    s "Important…? Sure… what is it?"

    # [SPRITE シエスタ image=スーツ,照れ,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.3_si_005"
    si "I… like you, Saito-san."

    # [SPRITE サイト image=スーツ,照れ,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ 照れ ポーズＢ"))
    voice "ch14.3_s_005"
    s "Eh…"

    # [SPRITE シエスタ image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 呆れ", "サイト スーツ 照れ ポーズＢ"))
    voice "ch14.3_si_006"
    si "I'm serious. Hadn't you noticed?"

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.3_s_006"
    s "No… I mean… I kind of suspected…"

    # [SPRITE サイト image=スーツ,照れ,ポーズＡ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 呆れ", "サイト スーツ 照れ ポーズＡ"))
    voice "ch14.3_s_007"
    s "Maybe… I was wondering if that might be it… and if so, I'd be happy, but… what would I even do…?"

    # [SPRITE シエスタ image=スーツ,ポーズＡ,笑い]
    $ show_sprites(("シエスタ スーツ ポーズＡ 笑い", "サイト スーツ 照れ ポーズＡ"))
    voice "ch14.3_si_007"
    si "I really love you, Saito-san."

    # [SPRITE シエスタ image=スーツ,照れ,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ 照れ ポーズＡ"))
    voice "ch14.3_si_008"
    si "If we're alone like this… I'd be fine with anything…"

    # [SPRITE サイト image=スーツ,ポーズＡ,怒り]
    $ show_sprites(("シエスタ スーツ 照れ ポーズＢ", "サイト スーツ ポーズＡ 怒り"))
    voice "ch14.3_s_008"
    s "Wh-what do you mean… anything…!?"

    # [SPRITE シエスタ image=スーツ,照れ,ポーズＡ]
    $ show_sprites(("シエスタ スーツ 照れ ポーズＡ", "サイト スーツ ポーズＡ 怒り"))
    voice "ch14.3_si_009"
    si "If it's you, Saito-san… even if you're forceful…"

    # [SPRITE サイト image=怒り,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 照れ ポーズＡ", "サイト 怒り ポーズＢ"))
    voice "ch14.3_s_009"
    s "Forceful…!"

    # [SPRITE シエスタ image=スーツ,呆れ,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 呆れ ポーズＢ", "サイト 怒り ポーズＢ"))
    voice "ch14.3_si_010"
    si "—But."

    voice "ch14.3_si_011"
    si "Not now."

    # [SPRITE シエスタ image=ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ ポーズＡ 悲しみ", "サイト 怒り ポーズＢ"))
    voice "ch14.3_si_012"
    si "Do you understand why?"

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ ポーズＡ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.3_s_010"
    s "…………{#ch14_3_dots02}"

    # [SPRITE シエスタ image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.3_si_013"
    si "Because Miss Vallière is going to get married."

    # [SPRITE サイト image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.3_s_011"
    s "Huh{#ch14_3_s011}?"

    # [SPRITE シエスタ image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＡ 呆れ"))
    voice "ch14.3_si_014"
    si "Miss Vallière in this book. She's actually in love with you, Saito-san. Did you know that?"

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.3_s_012"
    s "Well… if that's… true, then… I'd be happy…"

    # [SPRITE シエスタ image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.3_si_015"
    si "Miss Vallière and I are rivals. Romantic rivals."

    voice "ch14.3_si_016"
    si "We've even… had grappling fights over you, Saito-san. You wouldn't know, would you?"

    # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ 呆れ ポーズＢ"))
    voice "ch14.3_s_013"
    s "Ugh… no way…"

    # [SPRITE サイト image=スーツ,ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.3_s_014"
    s "But that Louise… she's going to get married, you know."

    # [SPRITE シエスタ image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.3_si_017"
    si "Yes… with a partner her parents chose on their own. My romantic rival has just walked off the stage of her own accord."

    voice "ch14.3_si_018"
    si "So even if I end up with you, Saito-san… I'm not happy at all."

    # [SPRITE シエスタ image=スーツ,ポーズＡ,呆れ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 呆れ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.3_si_019"
    si "I want Miss Vallière to stand and fight, not run away."

    voice "ch14.3_si_020"
    si "And if she doesn't win your love that way, I…"

    # [SPRITE シエスタ image=ポーズＡ,悲しみ]
    $ show_sprites(("シエスタ ポーズＡ 悲しみ", "サイト スーツ ポーズＡ 悲しみ"))
    voice "ch14.3_si_021"
    si "…I don't think I'll ever have confidence that you love me, Saito-san."

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ ポーズＡ 悲しみ", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.3_s_015"
    s "Siesta{#ch14_3_s015}…"

    # [SPRITE シエスタ image=スーツ,平常,ポーズＢ]
    $ show_sprites(("シエスタ スーツ 平常 ポーズＢ", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.3_si_022"
    si "So… please, go."

    # [SPRITE シエスタ image=スーツ,ポーズＡ,怒り]
    $ show_sprites(("シエスタ スーツ ポーズＡ 怒り", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.3_si_023"
    si "There's still time. Please go and fetch Miss Vallière."

    # [SPRITE シエスタ image=スーツ,ポーズＢ,笑い]
    $ show_sprites(("シエスタ スーツ ポーズＢ 笑い", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.3_si_024"
    si "Surely she's waiting for you too, Saito-san. That invitation… that's what it means, I'm sure. It's saying 'take her from me…' …'save her.'"

    # [SPRITE サイト image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites(("シエスタ スーツ ポーズＢ 笑い", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.3_s_016"
    s "I… see…"

    # [SPRITE シエスタ image=スーツ,ポーズＡ,怒り]
    $ show_sprites(("シエスタ スーツ ポーズＡ 怒り", "サイト スーツ ポーズＢ 悲しみ"))
    voice "ch14.3_si_025"
    si "Please go, Saito-san."

    # [SPRITE サイト image=スーツ,呆れ,ポーズＢ]
    $ show_sprites(("シエスタ スーツ ポーズＡ 怒り", "サイト スーツ 呆れ ポーズＢ"))
    # thoughts; no [voice]
    th "I…{#ch14_3_th_i}"
    th "I stood up and picked up my hat."

    # [SPRITE サイト image=スーツ,ポーズＢ,笑い]
    $ show_sprites(("シエスタ スーツ ポーズＡ 怒り", "サイト スーツ ポーズＢ 笑い"))
    voice "ch14.3_s_017"
    s "Thank you, Siesta."

    voice "ch14.3_s_018"
    s "I'll go."

    # [SPRITE allchar image=hide]; [SPRITE シエスタ...] (hide then re-add)
    $ show_sprites(None)
    # [SPRITE シエスタ image=スーツ,出,ポーズＡ,中央,笑い]
    $ show_sprites("シエスタ スーツ ポーズＡ 笑い")
    voice "ch14.3_si_026"
    si "Have a good trip."

    # [SPRITE シエスタ image=スーツ,平常,ポーズＢ]
    $ show_sprites("シエスタ スーツ 平常 ポーズＢ")
    voice "ch14.3_si_027"
    si "…………{#ch14_3_dots03}"

    # [SPRITE シエスタ image=スーツ,ポーズＢ,悲しみ]
    $ show_sprites("シエスタ スーツ ポーズＢ 悲しみ")
    voice "ch14.3_si_028"
    si "Hah… what am I even doing…"

    # [SPRITE シエスタ image=スーツ,ポーズＡ,怒り]
    $ show_sprites("シエスタ スーツ ポーズＡ 怒り")
    voice "ch14.3_si_029"
    si "Oh well. Even if Saito-san chooses Miss Vallière!"

    # [SPRITE シエスタ image=スーツ,ポーズＢ,笑い]
    $ show_sprites("シエスタ スーツ ポーズＢ 笑い")
    voice "ch14.3_si_030"
    si "For now, that's only inside this book. In the real world, the contest is still wide open. I'll work hard!"

    # [SE se stop=true]; [BGM bgm stop=2000]; black; [EVENT_CG event hide]; hideall; [TRANS crossfade]; `-> next scene 172`
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)

    # ============================ SCENE 0172 (bk5c_08) ============================
    # scene `-> next scene 172` (events_full `next(storage="bk5c_08.ks")`); [TITLE title("『教会に向かって』")] (repeat not re-emitted; part-1 convention)
    # [LAYER blackbase] black; [EVENT_CG event hide]; [BG stage hide]; [BGM bgm stop=0]+play=bgmb22
    # [BG 教会 昼] (events_full SET 教会(昼=true); readable JA `[BG stage hide]` then bg) - symbolic, PROVISIONAL
    # [SPRITE サイト...] sprite
    $ fade_fx("flblack", hide=True)
    $ fade_fx("教会 昼", new_music="bgmb22", hide=True)
    # [SPRITE サイト image=スーツ,出,中央,怒り,ポーズＢ]
    $ show_sprites("サイト スーツ 怒り ポーズＢ")

    voice "ch14.3_s_019"
    s "Hah, hah, hah… There it is! Make it in time, Louise… don't go rushing the ring exchange…!"

    # [SPRITE サイト image=スーツ,平常,ポーズＡ]
    $ show_sprites("サイト スーツ 平常 ポーズＡ")
    # thoughts; no [voice]
    th "…Ah!!"
    th "There she is! Louise!"

    # [SPRITE サイト image=スーツ,ポーズＡ,怒り]
    $ show_sprites("サイト スーツ ポーズＡ 怒り")
    voice "ch14.3_s_020"
    s "Louiseeeeee!!"

    # [LAYER lay01 image=ev45 level=3][LAYER lay02 image=ev45a level=2] overlays (PROVISIONAL symbolic; layered not truly reproducible)
    $ dissolve_fx("ev45", type="cg")
    $ dissolve_fx("ev45a", type="cg")

    voice "ch14.3_l_001"
    l "Saito!? Y-you idiot! What are you doing here now!"

    voice "ch14.3_s_021"
    s "I came to pick you up."

    voice "ch14.3_l_002"
    l "Pick me up? What's that even mean. And why are you at someone's wedding in those worn-out, off-work clothes?"

    voice "ch14.3_s_022"
    s "Sorry. Didn't have time to change."

    voice "ch14.3_s_023"
    s "More than that, Louise. I have a request."

    # [EVENT_CG event image=ev45b level=500]; [LAYER lay01 hide]; [LAYER lay02 hide]
    $ dissolve_fx("ev45b", type="cg")

    voice "ch14.3_l_003"
    l "A request? What's that supposed to mean! Don't be ridiculous!"

    voice "ch14.3_l_004"
    l "Barging in like that and asking a favor? What do you think this sacred wedding is?! How shameless can you get!"

    voice "ch14.3_s_024"
    s "Yeah, I'll apologize for all of that. I mean it…"

    # ================= 【選択肢】 scene-0172 (sel1_1/sel1_2/sel1_3 -> *sel_join) =================
    # [CHOICE seladd x3 -> select]; menu NOT glued to previous line; sympathy inside branches (events_full)
    # `→ next scene 172` inside scene-0172 = `goto *sel1_*` / `goto *sel_join`, NOT next(172); not extra boundaries.
    $ choice_result = None
    menu:
        "Marry me.":
            $ choice_result = "a"
            # sel1_1 (*sel1_1): no sympathy change
            # `... :ここは何も言わず、俺と結婚してくれ！` (JA ここは何も言わず、俺と結婚してくれ！)
            voice "ch14.3_s_025"
            s "Say nothing! Just marry me!"

            # [EVENT_CG event image=ev45c level=500]
            $ dissolve_fx("ev45c", type="cg")

            voice "ch14.3_l_005"
            l "Wh…!"

            voice "ch14.3_s_026"
            s "Let's get married, Louise!"

            voice "ch14.3_l_006"
            l "Wh-wh-what are you saying, all of a sudden!"

            voice "ch14.3_l_007"
            l "Do you even know where we are?! Do you know what's going on?! What are you even thinking, you idiot, you dimwit, you blockhead, you clueless…!"

            voice "ch14.3_s_027"
            s "I'll let you say all the incantations you want later, come on!"

            # [EVENT_CG event image=ev45b level=500]
            $ dissolve_fx("ev45b", type="cg")

            voice "ch14.3_l_008"
            l "I already have someone, and people have come to attend too. Of course not!"

            voice "ch14.3_s_028"
            s "Don't you want to marry me?"

            voice "ch14.3_l_009"
            l "I-idiot, idiot, idiot! No way I could say that in a place like this!"

            voice "ch14.3_s_029"
            s "Ah… that's true."

            voice "ch14.3_s_030"
            s "Yeah. Sorry. I got ahead of myself."

        "Run away with me.":
            $ choice_result = "b"
            # sel1_2 (*sel1_2): 【好感度】riz + (+10, clamp 255) + tundere +80
            voice "ch14.3_s_031"
            s "Let's run away."

            voice "ch14.3_l_010"
            l "…Huh?{#ch14_3_l010}"

            voice "ch14.3_s_032"
            s "Run away with me. Right now. From here."

            # 【好感度】riz + -> f.like_riz+=10 + clamp 255; 【好感度】tundere +80
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)

            voice "ch14.3_l_011"
            l "H-huh, um, that is… that's…"

            voice "ch14.3_s_033"
            s "Even if you say no, I'll take you!"

            voice "ch14.3_l_012"
            l "Eh!? Wait, no, wait, right now?! I mean, I'm in a dress, people came to attend, wait, please, no!"

            voice "ch14.3_s_034"
            s "Don't you want to be kidnapped by me?"

            voice "ch14.3_l_013"
            l "…I can't say."

            voice "ch14.3_l_014"
            l "There's no way I'd ever say that to someone who's already this late!"

            voice "ch14.3_s_035"
            s "That's… sorry. I apologize."

        "Let me wear your dress.":
            $ choice_result = "c"
            # sel1_3 (*sel1_3): 【好感度】riz -? (-10, clamp 0) + tundere -80; falls through to *sel_join
            voice "ch14.3_s_036"
            s "Let me wear that dress too."

            # 【好感度】riz -? -> f.like_riz-=10 + clamp 0; 【好感度】tundere -80
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)

            voice "ch14.3_l_015"
            l "…………?{#ch14_3_dots04}"

            voice "ch14.3_l_016"
            l "You… what are you saying?"

            voice "ch14.3_s_037"
            s "Huh, missed? It was my ultimate Tristain joke to lighten the mood, though."

            voice "ch14.3_l_017"
            l "…You idiot! Idiot! You stupid dog!"

            # [SE se stop=true]; [SE se play=seb20 buf=0]; [BG stage image=stage]+[VIBRATE vibrate(1)]+[BG stage image=stage]
            # symbolic bg `stage` not re-applied (no proven image); shake on current bg; PROVISIONAL
            stop sound
            play sound seb20  # PROVISIONAL: JA SE seb20; no file in sfx
            $ shake_fx(duration=0.7)

    # *sel_join (convergence after scene-0172 【選択肢】; choice_result kept for reference)
    voice "ch14.3_s_038"
    s "Eeeeek!{#ch14_3_s038}"

    voice "ch14.3_s_039"
    s "Well, um, once more."

    voice "ch14.3_l_018"
    l "…What?{#ch14_3_l018}"

    voice "ch14.3_s_040"
    s "I want you to wait on that wedding."

    voice "ch14.3_s_041"
    s "I'm not saying to stop. But not right now… just wait a little."

    voice "ch14.3_s_042"
    s "Give me time."

    voice "ch14.3_l_019"
    l "Time? What time?"

    voice "ch14.3_s_043"
    s "Because I… I'm going to run for your partner too. Give me time to choose… an election period."

    voice "ch14.3_l_020"
    l "Huh… You… do you even know what you're saying?"

    voice "ch14.3_s_044"
    s "Yeah.{#ch14_3_s044}"

    voice "ch14.3_s_045"
    s "If after considering it, you still decide to go ahead with the wedding as planned, I won't say anything."

    voice "ch14.3_s_046"
    s "But if you're willing to at least consider me a little…"

    voice "ch14.3_s_047"
    s "…I want you to add me to the list of your marriage candidates."

    voice "ch14.3_s_048"
    s "…no… could it be{#ch14_3_s048}?"

    voice "ch14.3_l_021"
    l "…………{#ch14_3_dots05}"

    voice "ch14.3_l_022"
    l "There's no 'no'… and nothing."

    voice "ch14.3_s_049"
    s "I guess it's no after all… it's too late now that things have come this far…"

    voice "ch14.3_l_023"
    l "Yes, it's late! Too late! Why are you taking this long!?"

    voice "ch14.3_s_050"
    s "Yes…?{#ch14_3_s050}"

    voice "ch14.3_l_024"
    l "I… {i}sniff{/i} I… how long do you think I've been waiting to hear those words!?"

    voice "ch14.3_l_025"
    l "I've been waiting forever for you to say that…!"

    voice "ch14.3_s_051"
    s "Waiting? You've never once said anything like that!"

    voice "ch14.3_l_026"
    l "Figure it out, you idiot… you stupid dog…!"

    voice "ch14.3_s_052"
    s "…then, you'll hold off on this wedding, right?"

    # [EVENT_CG event image=ev45c level=500]
    $ dissolve_fx("ev45c", type="cg")

    voice "ch14.3_l_027"
    l "…Yeah.{#ch14_3_l027}"

    voice "ch14.3_s_053"
    s "Will you make me one of the candidates?"

    voice "ch14.3_l_028"
    l "Yeah…{#ch14_3_l028}"

    voice "ch14.3_s_054"
    s "Will you choose me?"

    voice "ch14.3_l_029"
    l "Uh… what!"

    # [EVENT_CG event image=ev45b level=500]
    $ dissolve_fx("ev45b", type="cg")

    voice "ch14.3_l_030"
    l "What are you trying to make me say in all this confusion!"

    voice "ch14.3_s_055"
    s "So close!"

    # [EVENT_CG event image=ev45c level=500]
    $ dissolve_fx("ev45c", type="cg")

    voice "ch14.3_l_031"
    l "…Come on. Idiot."

    # [LAYER blackbase] black; [EVENT_CG event hide]; hideall; [TRANS crossfade]; then `bookdone` (not ported)
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)

    # [EVENT_CG event image=BGA30A level=500] (after black; symbolic CG; PROVISIONAL; no proven image name)
    $ dissolve_fx("BGA30A", type="cg")

    # thoughts; no [voice]
    th "And so, I who had completely wrecked the wedding… for some reason, the book ended right there."
    th "Maybe… this was the happy ending."

    # [SE se stop=true]; [BGM bgm stop=2000]; black; [EVENT_CG event hide]; hideall; [TRANS crossfade]
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)

    # `bookdone` (events_full SET bookdone) not ported; scene-end black + crossfade not ported.
    # scene 0172 ends book inside chapter; part 3 -> part 14_4 (scenes 0173-0176 `scene17*_ch14_4`).
    # end of part 3 -> part 14_4. `label ch14_4: return` PROVISIONAL stub script-ch14_4.rpy for E7; replaced by part 14_4.
    jump ch14_4

    return
