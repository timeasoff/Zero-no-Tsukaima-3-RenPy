# ============================================================
# Chapter 16, part 2 — script-ch16_2.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_16_scenes0190-0203.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_16_scenes0190-0203.txt
# Chapter 16 = source chapter_16 (scenes 0190..0203, 14 scenes, 432 voices total).
# Part 2 = scenes 0193 + 0194 + 0195 + 0196 = 94 voices + remarks w/o voice. label ch16_2; jump ch16_3.
# 16_1 = scenes 0190-0192 -> jump ch16_2 (NOT rewritten). NOT ported here: scenes 0197-0203, scenes 200-203 (BK6B_M00-M03).
# [TITLE title("『えいえんのせかい』")] scene 0193 -> call overlay_screen("title", ...K=164); title-card internals not ported;
#   repeated [TITLE] per scene NOT ported (only once, K=164; convention ch16_1 K=163).
# 【選択肢】scene 0194 + scene 0196 -> menu:; *sel1_1/_2/_3 + *sel_join reconverge. 【移動】scene 0195 -> menu (4);
#   PS2 move targets scenes 200-203 (BK6B_M00-M03) NOT in part -> PROVISIONAL, all options proceed in-part (scene 0196);
#   moveinit bgm=BGMB03 NOT ported (scenes 200-203 not in part); PROVISIONAL.
# 【好感度】riz -> update_sympathy(±10, char_key="louise"); `riz -?`->-10, `riz +`->+10 (events_full f.like_riz±10);
#   【好感度】tundere ±80 -> $ tndl(±80) (separate mechanic; canon; sympathy.rpy NOT edited);
#   PS2 clamp f.like_riz=0/255 NOT separate (inside update_sympathy; PROVISIONAL); f.BK6B_06_SEL=1/2 NOT ported (ch16_3 scene 0197; PROVISIONAL).
# Speakers k/l/s/e/h + th (all defined in characters.rpy). scene 0193 `null` no-voice `・・・` -> th "…" PROVISIONAL; not in voice total.
# Sprite tags PROVISIONAL symbolic (no proven image file); service flags removed; [SPRITE hide] omitted; allchar->show_sprites(None).
# No [BG stage image=...]/[EVENT_CG image=...] in scenes; no CG; id(K) NOT used; no numeric +K in events_full (PROVISIONAL).
# BGM symbolic PROVISIONAL (no numeric K / no proven file); [BGM stop=N]->stop music fadeout N/1000; stop=0+play kept.
# [SE se stop=true]->stop sound; no SE-play in part. [TRANS]/[LAYER]/black fades/hideall/crossfade/wait/msgon/... not ported.
# Voices ch16.2_<spk>_<NNN> (per-speaker from 001; no .ogg in line); manifest WORKFLOW/references/voice_id_map.csv += rows.
# ============================================================

label ch16_2:


    # ============================ SCENE 0193 ============================
    call overlay_screen("title", "The World of Eternity{#ch16_2_title}") from _call_overlay_screen_164
    $ show_sprites(None)  # [SPRITE allchar hide] / [BG stage hide] / [EVENT_CG hide]
    stop music fadeout 0.0
    play music "bgm29"  # symbolic BGM PROVISIONAL, no proven file
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_s_001"
    s "This much is enough water for breakfast. Now, shall we head back to camp?{#ch16_2_001}"
    voice "ch16.2_l_001"
    l "W-what did you say! Say that again!{#ch16_2_002}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    th "W-what!? A fight? I've got to hurry!{#ch16_2_003}"
    stop music fadeout 0.5  # [BGM bgm stop=500]
    # scene-end + scene-start black fades / [LAYER] / hideall / [TRANS crossfade] not ported (convention ch16_1)
    # scene 0193 `null` no-voice `・・・` -> th "…" PROVISIONAL; not in voice total
    th "…{#ch16_2_004}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    stop music fadeout 0.0
    play music "bgm26"  # symbolic BGM PROVISIONAL, no proven file
    voice "ch16.2_k_001"
    k "Fine. I'll say it as many times as you want.{#ch16_2_005}"
    $ show_sprites("キュルケ 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_k_002"
    k "You keep going on about an imperial order, but isn't this mission just a convenient island exile?{#ch16_2_006}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_l_002"
    l "…!{#ch16_2_007}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.2_l_003"
    l "T-that's not it! Her Majesty said that only I can carry out the mission to find the end of the world…{#ch16_2_008}"
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_k_003"
    k "The royal palace has talent shining like stars. Do you really think only you can do it among all of them?{#ch16_2_009}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_l_004"
    l "W-well…{#ch16_2_010}"
    $ show_sprites("キュルケ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_k_004"
    k "You were a noble, weren't you? Since you couldn't just shove it off blatantly, didn't they give you a mission you can't come back from?{#ch16_2_011}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_l_005"
    l "No way!{#ch16_2_012}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    th "I get what she's saying, but it feels like she's going a bit too far…{#ch16_2_013}"
    # [SPRITE サイト hide] omitted (no paired sprite image proven)
    $ show_sprites("ルイズ")  # PROVISIONAL symbolic
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_k_005"
    k "What I'm trying to say is, there's no need to take this mission seriously.{#ch16_2_014}"
    $ show_sprites("キュルケ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_k_006"
    k "Think carefully about whether to continue with the mission.{#ch16_2_015}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    th "…I see. She said that to make Louise abandon the mission.{#ch16_2_016}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    $ show_sprites("キュルケ")  # PROVISIONAL symbolic
    voice "ch16.2_l_006"
    l "I see… you were just nitpicking because you want to go home…{#ch16_2_017}"
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_k_007"
    k "That's not it… Well, that part's true too.{#ch16_2_018}"
    $ show_sprites("キュルケ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_k_008"
    k "But what I said isn't that wrong. Think it over.{#ch16_2_019}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_l_007"
    l "Ugh!{#ch16_2_020}"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]
    $ show_sprites(None)  # [SPRITE allchar hide]

    # ============================ SCENE 0194 ============================
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    stop music fadeout 0.0
    play music "bgm25"  # symbolic BGM PROVISIONAL, no proven file
    voice "ch16.2_l_008"
    l "I-I will definitely not give up on this mission!{#ch16_2_021}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.2_k_009"
    k "You don't have to assume that from the start. I'll say again, this mission might be pointless, you know?{#ch16_2_022}"
    $ show_sprites("キュルケ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_l_009"
    l "W-why are you saying that!?{#ch16_2_023}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_k_010"
    k "Because, considering the situation, I just thought so.{#ch16_2_024}"
    voice "ch16.2_l_010"
    l "That's not it! You say that because you're doubting Her Majesty's words that gave us this mission!{#ch16_2_025}"
    $ show_sprites("キュルケ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_k_011"
    k "Huh? Is that so…?{#ch16_2_026}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_l_011"
    l "That's right! That's the same as insulting Her Majesty!{#ch16_2_027}"
    voice "ch16.2_l_012"
    l "You can insult me. But I won't forgive anyone for insulting Her Majesty!{#ch16_2_028}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.2_l_013"
    l "Kirche! A duel!{#ch16_2_029}"
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_k_012"
    k "…You say.{#ch16_2_030}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_s_002"
    s "A-A duel?{#ch16_2_031}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("ルイズ")  # PROVISIONAL symbolic
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_s_003"
    s "Louise, calm down. I understand you're angry because you're being insulted, but…{#ch16_2_032}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_l_014"
    l "It's not because I was insulted—it's because Her Majesty was insulted!{#ch16_2_033}"
    $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    th "Good grief… if she says it like that, there's no stopping him…{#ch16_2_034}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_s_004"
    s "Kirche, Louise says that, but act like an adult.{#ch16_2_035}"
    # [SPRITE ルイズ hide] omitted (no paired sprite image proven)
    $ show_sprites("キュルケ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_k_013"
    k "Yes, I know.{#ch16_2_036}"
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    th "So Kirche isn't really going to duel. Good.{#ch16_2_037}"
    $ show_sprites("キュルケ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_k_014"
    k "I don't mean to insult Her Majesty, but when you challenge me to a duel, I'm not the one who runs away!{#ch16_2_038}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    th "That's not acting like an adult!{#ch16_2_039}"
    $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_s_005"
    s "You two, nothing good comes from fighting. In the first place, humans can understand each other by talking, mostly.{#ch16_2_040}"
    # [SPRITE キュルケ hide] omitted (no paired sprite image proven)
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_l_015"
    l "You, step aside! The duel is on!{#ch16_2_041}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 疑念")  # PROVISIONAL symbolic
    voice "ch16.2_s_006"
    s "…{#ch16_2_042}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    th "I don't think I can stop them anymore. Someone…{#ch16_2_043}"
    # [SPRITE ルイズ hide] omitted (no paired sprite image proven)
    $ show_sprites("アンリエッタ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_h_001"
    h "Oh, what's the matter?{#ch16_2_044}"
    # [SPRITE サイト hide] omitted (no paired sprite image proven)
    $ show_sprites("エレオノール ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_e_001"
    e "Hm? Another farce?{#ch16_2_045}"
    # [SPRITE エレオノール hide] omitted (no paired sprite image proven)
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    th "Just in time! The two have come back from scouting the area.{#ch16_2_046}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.2_s_007"
    s "The two of them said they're going to duel! Please stop them!{#ch16_2_047}"
    $ show_sprites("アンリエッタ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_h_002"
    h "Oh my…{#ch16_2_048}"
    # [SPRITE サイト hide] omitted (no paired sprite image proven)
    $ show_sprites("エレオノール 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_e_002"
    e "If you have grievances, duel or whatever, venting is better.{#ch16_2_049}"
    voice "ch16.2_e_003"
    e "I have papers to sort, so I'm going to a quiet place. Call me when you're done.{#ch16_2_050}"
    # [SPRITE エレオノール hide] omitted (no paired sprite image proven)
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_s_008"
    s "Big sister…{#ch16_2_051}"
    voice "ch16.2_s_009"
    s "D-do you think, Princess, dueling is a bad idea, right?{#ch16_2_052}"
    $ show_sprites("アンリエッタ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_h_003"
    h "…You're right. Then I'll try to persuade them.{#ch16_2_053}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    th "Oh! You're my only hope!{#ch16_2_054}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("アンリエッタ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch16.2_h_004"
    h "You two, fighting isn't good.{#ch16_2_055}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    $ show_sprites("アンリエッタ")  # PROVISIONAL symbolic
    voice "ch16.2_l_016"
    l "Doctor Henrietta… I must fight to preserve Her Majesty's honor.{#ch16_2_056}"
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_l_017"
    l "Therefore, I can't back down here.{#ch16_2_057}"
    $ show_sprites("アンリエッタ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_h_005"
    h "I see. Then it can't be helped.{#ch16_2_058}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    th "Please don't agree so readily!{#ch16_2_059}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    $ show_sprites("サイト")  # PROVISIONAL symbolic
    voice "ch16.2_k_015"
    k "So when is the duel?{#ch16_2_060}"
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    th "W-well… Letting them fight it out once might actually be a way to settle things cleanly…{#ch16_2_061}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    th "But I don't want to see the two of them fight!{#ch16_2_062}"
    $ show_sprites("サイト ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_s_010"
    s "W-wait!{#ch16_2_063}"
    th "There's no persuading stubborn Louise. In that case, I'll do something with Kirche…{#ch16_2_064}"

    # 【選択肢】scene 0194 (all -> *sel_join; reconverge) ; scene `【好感度】` on sel1_1 / sel1_3
    menu:
        "A duel wouldn't accomplish anything.{#ch16_2_c01}":
            voice "ch16.2_s_011"
            s "A duel wouldn't mean anything.{#ch16_2_065}"
            # 【好感度】riz -? -> -10 ; 【好感度】tundere -80 -> tndl(-80)
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.2_k_016"
            k "If it's pointless, well, it is, but sometimes you have to do it. You don't understand, darling?{#ch16_2_066}"
            $ show_sprites("キュルケ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
        "Is that really okay?{#ch16_2_c02}":
            voice "ch16.2_s_012"
            s "Is that really okay?{#ch16_2_067}"
            $ show_sprites("キュルケ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.2_k_017"
            k "…What?{#ch16_2_068}"
            $ show_sprites("サイト ポーズＢ 笑い")  # PROVISIONAL symbolic
            voice "ch16.2_s_013"
            s "When asked 'Is that really okay?', you reconsider. That's a promise, right?{#ch16_2_069}"
            $ show_sprites("キュルケ 呆れ ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.2_k_018"
            k "I don't know any such promise.{#ch16_2_070}"
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
        "Stop fighting.{#ch16_2_c03}":
            voice "ch16.2_s_014"
            s "Stop fighting. If someone gets hurt, that's bad, right?{#ch16_2_071}"
            # 【好感度】riz + -> +10 ; 【好感度】tundere +80 -> tndl(80)
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            $ show_sprites("キュルケ 照れ ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch16.2_k_019"
            k "You're worried about me? I'm happy.{#ch16_2_072}"
            $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.2_s_015"
            s "Of course. So don't go having a duel.{#ch16_2_073}"
            $ show_sprites("キュルケ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch16.2_k_020"
            k "Darling says so, but… Louise, do you actually want to stop?{#ch16_2_074}"
            # [SPRITE サイト hide] omitted (no paired sprite image proven)
            $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic

    voice "ch16.2_l_018"
    l "No.{#ch16_2_075}"
    $ show_sprites("キュルケ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_k_021"
    k "…That's how it is. Sorry, darling.{#ch16_2_076}"
    # [SPRITE ルイズ hide] omitted (no paired sprite image proven)
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_s_016"
    s "…{#ch16_2_077}"
    # [SPRITE キュルケ hide] omitted (no paired sprite image proven)
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_l_019"
    l "Well, no complaints now. Then let's have the duel in the evening.{#ch16_2_078}"
    # [SPRITE サイト hide] omitted (no paired sprite image proven)
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.2_k_022"
    k "Evening, huh. Prepare yourself and wait till then!{#ch16_2_079}"
    $ show_sprites("ルイズ 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_l_020"
    l "You'd better think up your epitaph!{#ch16_2_080}"
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch16.2_k_023"
    k "Fufufufufu…{#ch16_2_081}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch16.2_l_021"
    l "Fufufufufu…{#ch16_2_082}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    th "Ah, what's going to happen…{#ch16_2_083}"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]

    # ============================ SCENE 0195 ============================
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    stop music fadeout 0.0
    play music "bgmb09"  # symbolic BGM PROVISIONAL, no proven file
    th "Where did Kirche go?{#ch16_2_084}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    th "After lunch, she just wandered off somewhere.{#ch16_2_085}"
    th "I did mean to talk to her properly once…{#ch16_2_086}"
    th "If I remember right, she was around here…{#ch16_2_087}"
    $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_s_017"
    s "Kirche!{#ch16_2_088}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    $ show_sprites("サイト")  # PROVISIONAL symbolic
    voice "ch16.2_k_024"
    k "What is it, darling? I'm busy preparing for the duel.{#ch16_2_089}"
    $ show_sprites("サイト ポーズＡ 呆れ")  # PROVISIONAL symbolic
    voice "ch16.2_s_018"
    s "About that duel…{#ch16_2_090}"
    voice "ch16.2_s_019"
    s "I think this mission is weird too, and I think what Kirche said makes sense.{#ch16_2_091}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_s_020"
    s "I understand how you feel, so please stop the duel.{#ch16_2_092}"
    $ show_sprites("キュルケ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.2_k_025"
    k "…I see. But is it really okay to stop?{#ch16_2_093}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_s_021"
    s "Huh?{#ch16_2_094}"
    $ show_sprites("キュルケ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_k_026"
    k "I'm sure Louise will keep going, carrying out Her Majesty's mission without thinking. Isn't that pitiful?{#ch16_2_095}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_s_022"
    s "…{#ch16_2_096}"
    $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    th "So the duel is for that. That was the intention…{#ch16_2_097}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_s_023"
    s "Wait… so that means… Kirche is dueling thinking of Louise's sake?{#ch16_2_098}"
    $ show_sprites("キュルケ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.2_k_027"
    k "For Louise's sake? W-well, that's part of what I mean.{#ch16_2_099}"
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.2_k_028"
    k "But my main goal is to crush that cocky nose of hers.{#ch16_2_100}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 疑念")  # PROVISIONAL symbolic
    voice "ch16.2_s_024"
    s "…{#ch16_2_101}"
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    th "Well, I shouldn't have been taken in.{#ch16_2_102}"
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.2_k_029"
    k "Anyway, that's the situation. I'm not stopping the duel.{#ch16_2_103}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    th "Looks like Kirche's thinking about all sorts of things, in her own way.{#ch16_2_104}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    th "Still, my feeling that I want to stop the duel hasn't changed…{#ch16_2_105}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    th "I'll take a little walk around and think things over.{#ch16_2_106}"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]

    # 【移動】scene 0195 (PS2 move targets scenes 200-203 BK6B_M00-M03 NOT in part; PROVISIONAL; reconverge scene 0196)
    # moveinit(count=2, back=BGC04A, storage=BK6B_06, bgm=BGMB03) NOT ported; moveadd pose/target NOT ported.
    menu:
        "Lake{#ch16_2_c04}":
            pass
        "Forest{#ch16_2_c05}":
            pass
        "Forest{#ch16_2_c06}":
            pass
        "Road{#ch16_2_c07}":
            pass

    # ============================ SCENE 0196 ============================
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    stop music fadeout 0.0
    play music "bgm22"  # symbolic BGM PROVISIONAL, no proven file
    th "Louise and Kirche facing each other. Then, a gust of wind blew…{#ch16_2_107}"
    th "In the end, I couldn't stop the two of them.{#ch16_2_108}"
    th "As long as neither of them gets hurt…{#ch16_2_109}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.2_l_022"
    l "I won't forgive you even if you cry and apologize!{#ch16_2_110}"
    voice "ch16.2_k_030"
    k "That's my line!{#ch16_2_111}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    th "Someone had seemed ready to mediate, but the princess isn't here either.{#ch16_2_112}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    th "At this point, I should probably root for one side and guide it to a quick finish.{#ch16_2_113}"

    # 【選択肢】scene 0196 (both -> *sel_join; reconverge); scene `【好感度】` on each branch; f.BK6B_06_SEL=1/2 NOT ported (PROVISIONAL)
    menu:
        "Root for Louise.{#ch16_2_c08}":
            th "I should root for Louise.{#ch16_2_114}"
            $ show_sprites("サイト ポーズＡ 怒り")  # PROVISIONAL symbolic
            voice "ch16.2_s_025"
            s "Louise! If it drags on, you'll lose on stamina. Go all out from the start!{#ch16_2_115}"
            $ show_sprites(None)  # [SPRITE allchar hide]
            $ show_sprites("ルイズ 照れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
            # 【好感度】riz + -> +10 ; 【好感度】tundere +80 -> tndl(80)
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch16.2_l_023"
            l "Huh? Y-yeah.{#ch16_2_116}"
            $ show_sprites("キュルケ 怒り ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.2_k_031"
            k "D-darling, you betrayed me!{#ch16_2_117}"
            $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
            voice "ch16.2_l_024"
            l "Of course I'd root for my master!{#ch16_2_118}"
            $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
            voice "ch16.2_l_025"
            l "Well, fine! Here I go, Kirche!{#ch16_2_119}"
        "Root for Kirche.{#ch16_2_c09}":
            th "Rooting for Kirche would settle it faster.{#ch16_2_120}"
            $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.2_s_026"
            s "Kirche! Stay unshaken, don't let Louise's movements throw you, and you'll be fine!{#ch16_2_121}"
            $ show_sprites(None)  # [SPRITE allchar hide]
            $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
            $ show_sprites("キュルケ 照れ ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
            # 【好感度】riz -? -> -10 ; 【好感度】tundere -80 -> tndl(-80)
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            voice "ch16.2_k_032"
            k "Thank you. Ufufu, darling, you're on my side after all.{#ch16_2_122}"
            $ show_sprites("ルイズ 怒り ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.2_l_026"
            l "H-how could you betray my master!{#ch16_2_123}"
            voice "ch16.2_l_027"
            l "Fine! By winning, I'll make clear who's right!{#ch16_2_124}"
            $ show_sprites("ルイズ ポーズＡ 怒り")  # PROVISIONAL symbolic
            voice "ch16.2_l_028"
            l "Here I go!{#ch16_2_125}"

    # *sel_join
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]

    # part boundary 16_2 -> 16_3 (scene 0196 `→ next scene 197`; scene-end hideall/crossfade not ported)
    jump ch16_3
