# ============================================================
# Chapter 16, part 3 — script-ch16_3.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_16_scenes0190-0203.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_16_scenes0190-0203.txt
# Chapter 16 = source chapter_16 (scenes 0190..0203, 14 scenes, 432 voices total).
# Part 3 = scenes 0197 + 0198 + 0199 = 105 voices (+ 11 unvoiced thoughts + 1 unvoiced
#   dialogue + 3 choices + 1 title = 121 translatable strings). label ch16_3; jump ch16_4.
# 16_1 = 0190-0192, 16_2 = 0193-0196 (both NOT rewritten); scenes 0200-0203 NOT ported.
# [TITLE] scene 0197 -> call overlay_screen("title", ... K=165) once; repeated [TITLE]
#   in scenes 0198/0199 NOT ported (convention 16_1/16_2); title-card internals not ported.
# 【条件分岐】scene 0197: PS2 f.BK6B_06_SEL == 1 -> *sel_ru (Louise wins),
#   flag value 2 -> *sel_cu (Kirche wins), both -> *join_point. Flag SET in scene 0196
#   (16_2) but 16_2 did not port the variable and must not be rewritten; the two
#   original PS2 choice texts of scene 0196 are offered here as a PROVISIONAL menu so
#   both canonical branches remain reachable. PROVISIONAL/??? in log + report.
# 【選択肢】scene 0199 -> menu: (*sel1_1/_2/_3 -> *sel_join); `riz -?`/`tundere -80`
#   -> update_sympathy(-10,louise)/tndl(-80); `riz +`/`tundere 80` -> +10/tndl(80).
#   PS2 clamps f.like_riz=0/255 NOT separate (inside update_sympathy); PROVISIONAL.
# Voices ch16.3_<spk>_<NNN> (per-speaker from 001; k/l/s/e/h; parts 2+ form).
# Symbolic sprite tags PROVISIONAL (no proven image file); service flags 出/左/右/中央
#   dropped; [SPRITE hide] omitted; allchar->show_sprites(None).
# Symbolic CG/BGM/SE names PROVISIONAL (ev48/ev48a/ev48b/BGA30A, bgm25/bgm23/bgmb09,
#   seb04/flwhite/flblack); no numeric +K -> no id(K), no t{K-1} invented.
# [LAYER]/[TRANS]/hideall/crossfade/wait/msgon/savepoint/etc. not ported (convention).
# Speakers k/l/s/e/h + th all defined in characters.rpy (not edited).
# ============================================================

label ch16_3:

    # ============================ SCENE 0197 ============================
    call overlay_screen("title", "The World of Eternity{#ch16_3_title}") from _call_overlay_screen_165
    # [LAYER blackbase image=flblack, opacity=...] not ported (black fade via flblack below)
    $ show_sprites(None)  # [EVENT_CG hide] / [BG stage hide]
    $ fade_fx("ev48", type="cg")  # [EVENT_CG image=ev48] PROVISIONAL symbolic
    stop music fadeout 0.0  # [BGM stop=0]
    play music "bgm25"  # symbolic BGM PROVISIONAL
    # [LAYER blackbase opacity=0]/[LAYER hide] not ported
    voice "ch16.3_l_001"
    l "Aaaaaaaaaaaaah!{#ch16_3_001}"
    voice "ch16.3_k_001"
    k "Taaaaaaaaaaaah!{#ch16_3_002}"
    $ fade_fx("stage")  # [BG stage image=stage]
    $ shake_fx(strength=2)  # [VIBRATE vibrate(2)]
    $ fade_fx("stage")  # [BG stage image=stage] (duplicate in source)
    stop sound  # [SE se stop=true]
    play sound "seb04"  # [SE se play=seb04] symbolic PROVISIONAL
    # 【条件分岐】f.BK6B_06_SEL == 1 / == 2 (see header; PROVISIONAL menu)
    stop sound
    play sound "seb04"
    menu:
        "Cheer for Louise.{#ch16_3_c01}":
            jump ch16_3_louise_wins
        "Cheer for Kirche.{#ch16_3_c02}":
            jump ch16_3_kirche_wins

    # ---------- *sel_ru: Louise wins (f.BK6B_06_SEL == 1) ----------
label ch16_3_louise_wins:

    $ flash_fx("flwhite", duration=1)  # [LAYER flashbase flwhite]
    $ show_sprites(None)  # [EVENT_CG hide] / [SPRITE allchar hide]
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    th "Oh! Louise knocked Kirche's sword aside!{#ch16_3_003}"
    th "Louise won!{#ch16_3_004}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_002"
    l "Y-yes! I did it!{#ch16_3_005}"
    voice "ch16.3_k_002"
    k "N-no way… that I should lose…{#ch16_3_006}"
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_l_003"
    l "A duel is about proving that you're right.{#ch16_3_007}"
    $ show_sprites("ルイズ ポーズＡ 笑い")  # PROVISIONAL symbolic
    voice "ch16.3_l_004"
    l "And since I won, that means I was right!{#ch16_3_008}"
    $ show_sprites("キュルケ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_k_003"
    k "Gh…!{#ch16_3_009}"
    $ show_sprites("ルイズ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_l_005"
    l "Now apologize for insulting me and Her Majesty!{#ch16_3_010}"
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_k_004"
    k "I never meant to insult Her Majesty.{#ch16_3_011}"
    $ show_sprites("キュルケ ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch16.3_k_005"
    k "So I won't apologize. Besides, didn't Louise say insulting her was fine?{#ch16_3_012}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_006"
    l "That's…{#ch16_3_013}"
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch16.3_k_006"
    k "Heh, hehehe…!{#ch16_3_014}"
    $ show_sprites("キュルケ ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16.3_k_007"
    k "I should have made a deal that the loser does anything the winner says!{#ch16_3_015}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_007"
    l "Grrrr!{#ch16_3_016}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_l_008"
    l "Then let's duel again with that condition!{#ch16_3_017}"
    stop sound
    play sound "seb04"
    $ fade_fx("ev48b", type="cg")  # [EVENT_CG image=ev48b] PROVISIONAL symbolic
    jump ch16_3_join  # → next scene 197 → *join_point

    # ---------- *sel_cu: Kirche wins (f.BK6B_06_SEL == 2) ----------
label ch16_3_kirche_wins:

    stop sound
    play sound "seb04"
    $ flash_fx("flwhite", duration=1)  # [LAYER flashbase flwhite]
    $ show_sprites(None)  # [EVENT_CG hide] / [SPRITE allchar hide]
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    th "Oh! Kirche knocked Louise's sword aside!{#ch16_3_018}"
    th "Kirche won!{#ch16_3_019}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    $ show_sprites("キュルケ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16.3_k_008"
    k "Hmph. A natural result.{#ch16_3_020}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_009"
    l "I lost. Even though I'm the one who's right…{#ch16_3_021}"
    $ show_sprites("キュルケ ポーズＡ 笑い")  # PROVISIONAL symbolic
    voice "ch16.3_k_009"
    k "Ufufu… Now, what am I to do with you?{#ch16_3_022}"
    $ show_sprites("キュルケ 平常 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_k_010"
    k "Louise, about what we talked about before…{#ch16_3_023}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_l_010"
    l "W-wait a moment!{#ch16_3_024}"
    $ show_sprites("キュルケ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_k_011"
    k "Don't tell me you won't admit you lost? You're a sore loser.{#ch16_3_025}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_011"
    l "I admit I lost. I admit it freely.{#ch16_3_026}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.3_l_012"
    l "But think about it — I hadn't staked anything on the duel!{#ch16_3_027}"
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_k_012"
    k "Eh?{#ch16_3_028}"
    voice "ch16.3_l_013"
    l "I never promised to turn back if I lost, or to do as you said.{#ch16_3_029}"
    $ show_sprites("キュルケ 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_k_013"
    k "…Well, you would say that.{#ch16_3_030}"
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.3_k_014"
    k "Then let's have a rematch — the loser obeys the winner!{#ch16_3_031}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_l_014"
    l "That's just what I want!{#ch16_3_032}"
    stop sound
    play sound "seb04"
    $ fade_fx("ev48a", type="cg")  # [EVENT_CG image=ev48a] PROVISIONAL symbolic

    # ---------- *join_point ----------
label ch16_3_join:

    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase flblack]
    $ show_sprites(None)  # [EVENT_CG hide]
    # scene 0197 -> 0198: black fades / [TRANS crossfade]/hideall not ported

    # ============================ SCENE 0198 ============================
    # [TITLE] repeated — not ported (K=165 once)
    $ fade_fx("flblack")
    $ show_sprites(None)  # [EVENT_CG hide] / [BG stage hide]
    $ fade_fx("ev48", type="cg")  # [EVENT_CG image=ev48, level=0] PROVISIONAL symbolic
    stop music fadeout 0.0
    play music "bgm23"  # symbolic BGM PROVISIONAL
    voice "ch16.3_h_001"
    h "That's enough!{#ch16_3_033}"
    voice "ch16.3_l_015"
    l "—!?{#ch16_3_034}"
    voice "ch16.3_k_015"
    k "—!?{#ch16_3_035}"
    $ fade_fx("flblack")
    $ show_sprites(None)  # [EVENT_CG hide]
    $ show_sprites("アンリエッタ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_h_002"
    h "You've blown off steam, haven't you? Any more than this will leave bad blood.{#ch16_3_036}"
    th "Oh, Princess. When did she get here?{#ch16_3_037}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    $ show_sprites("アンリエッタ")  # PROVISIONAL symbolic
    voice "ch16.3_l_016"
    l "But it isn't settled yet!{#ch16_3_038}"
    $ show_sprites("アンリエッタ ポーズＡ")  # PROVISIONAL symbolic
    voice "ch16.3_h_003"
    h "In a brawl, both sides are to blame. That's the end of it.{#ch16_3_039}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_017"
    l "B-but…{#ch16_3_040}"
    $ show_sprites("アンリエッタ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_h_004"
    h "Those who fight must know when to stop.{#ch16_3_041}"
    voice "ch16.3_h_005"
    h "Besides, Captain Louise. A captain is the one who holds everyone together. You mustn't force your will on them.{#ch16_3_042}"
    $ show_sprites("アンリエッタ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_h_006"
    h "Kirche-san, as a member of the squad, you too must show that you cooperate with your captain.{#ch16_3_043}"
    $ show_sprites("アンリエッタ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_h_007"
    h "We're comrades, aren't we?{#ch16_3_044}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_018"
    l "…{#ch16_3_045}"
    $ show_sprites("アンリエッタ 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch16.3_h_008"
    h "Captain Louise!{#ch16_3_046}"
    $ show_sprites("ルイズ ポーズＡ 呆れ")  # PROVISIONAL symbolic
    voice "ch16.3_l_019"
    l "…No, you're right.{#ch16_3_047}"
    $ show_sprites("アンリエッタ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_h_009"
    h "Kirche-san understands too?{#ch16_3_048}"
    # [SPRITE ルイズ hide] omitted (no paired sprite image proven)
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_k_016"
    k "Y-yes…{#ch16_3_049}"
    th "Such dignity…{#ch16_3_050}"
    $ show_sprites("アンリエッタ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch16.3_h_010"
    h "Then, a handshake.{#ch16_3_051}"
    # [SPRITE キュルケ hide] omitted
    $ show_sprites("ルイズ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_l_020"
    l "C-come on, give me your hand.{#ch16_3_052}"
    # [SPRITE アンリエッタ hide] omitted
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_k_017"
    k "…I suppose I have no choice.{#ch16_3_053}"
    voice "ch16.3_l_021"
    l "I'm the one with no choice.{#ch16_3_054}"
    th "The air is awkward, but they're shaking hands. Does that mean the duel fuss is over…?{#ch16_3_055}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("アンリエッタ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_h_011"
    h "Yes. That's good.{#ch16_3_056}"
    $ show_sprites("アンリエッタ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16.3_h_012"
    h "What we should do from now on — let's all think about it, shall we?{#ch16_3_057}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("アンリエッタ")  # PROVISIONAL symbolic
    $ show_sprites("エレオノール 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_e_001"
    e "Sadly, it seems you no longer need to think.{#ch16_3_058}"
    th "Big sister again. She said she was going on ahead — when did she get back?{#ch16_3_059}"
    # [SPRITE アンリエッタ hide] omitted
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_022"
    l "…What do you mean?{#ch16_3_060}"
    $ show_sprites("エレオノール 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_e_002"
    e "It means our journey is over.{#ch16_3_061}"
    # [SPRITE ルイズ hide] omitted
    $ show_sprites("アンリエッタ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_h_013"
    h "Could it be…?{#ch16_3_062}"
    $ show_sprites("エレオノール ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16.3_e_003"
    e "Yes. That's it.{#ch16_3_063}"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM stop=2000]
    $ fade_fx("flblack")
    $ show_sprites(None)  # [EVENT_CG hide]

    # ============================ SCENE 0199 ============================
    # [TITLE] repeated — not ported (K=165 once)
    $ fade_fx("flblack")
    $ show_sprites(None)  # [EVENT_CG hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM stop=0]
    play music "bgmb09"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    $ show_sprites("エレオノール 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_l_023"
    l "Wh-what are you saying!? Don't beat around the bush!{#ch16_3_064}"
    $ show_sprites("エレオノール 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_e_004"
    e "Then I'll tell you. Louise, do you recognize these trees in the forest?{#ch16_3_065}"
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_l_024"
    l "…{#ch16_3_066}"
    $ show_sprites("ルイズ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_l_025"
    l "These are… trees we often see in our country, too?{#ch16_3_067}"
    $ show_sprites("エレオノール 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_e_005"
    e "Not quite. They're trees from our country.{#ch16_3_068}"
    # [SPRITE ルイズ hide] omitted
    $ show_sprites("キュルケ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_k_018"
    k "'Trees from our country'…? Don't tell me we've come back home!?{#ch16_3_069}"
    voice "ch16.3_e_006"
    e "Yes. Once we pass through the forest ahead, you'll see the royal castle's distinctive spires.{#ch16_3_070}"
    # [SPRITE キュルケ hide] omitted
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.3_l_026"
    l "Wh-what!?{#ch16_3_071}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_l_027"
    l "We kept heading east this whole time — did we take a wrong turn somewhere and U-turn back here!?{#ch16_3_072}"
    $ show_sprites("エレオノール 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_e_007"
    e "No. We didn't U-turn.{#ch16_3_073}"
    $ show_sprites("エレオノール ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_e_008"
    e "Louise. I know it's hard for you to understand, but calm down and listen.{#ch16_3_074}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_028"
    l "…{#ch16_3_075}"
    $ show_sprites("エレオノール 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_e_009"
    e "There's a theory that this world is a sphere. And it seems that was true.{#ch16_3_076}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.3_l_029"
    l "A sphere!? What does that mean!? Won't people at the bottom fall off!?{#ch16_3_077}"
    # [SPRITE エレオノール hide] omitted
    $ show_sprites("アンリエッタ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_h_014"
    h "A sphere has a spell called 'gravity' that pulls everything toward its center.{#ch16_3_078}"
    voice "ch16.3_h_015"
    h "So people at the bottom don't fall. Though, actually, there's no up or down.{#ch16_3_079}"
    # [SPRITE ルイズ hide] omitted
    $ show_sprites("キュルケ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_k_019"
    k "Um… so you mean we went all the way around the sphere?{#ch16_3_080}"
    # [SPRITE キュルケ hide] omitted
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.3_l_030"
    l "N-no way! That can't be true!{#ch16_3_081}"
    # [SPRITE アンリエッタ hide] omitted
    $ show_sprites("エレオノール 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_e_010"
    e "It's the truth. Can't you believe your own journey?{#ch16_3_082}"
    $ show_sprites("エレオノール ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16.3_e_011"
    e "What you saw and experienced matters more than what you think.{#ch16_3_083}"
    $ show_sprites("エレオノール 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_e_012"
    e "Your own ideas are bound to be betrayed sooner or later.{#ch16_3_084}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_031"
    l "No way…{#ch16_3_085}"
    # [SPRITE エレオノール hide] omitted
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_s_001"
    s "I didn't really follow the complicated part, but I think what big sister said is right.{#ch16_3_086}"
    $ show_sprites("サイト 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch16.3_s_002"
    s "This was the answer to our journey. Let's face the reality we've seen.{#ch16_3_087}"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_032"
    l "Saito…{#ch16_3_088}"
    $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_s_003"
    s "Wrong? Our journey had no lies in it, did it?{#ch16_3_089}"
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_l_033"
    l "…Yes. I don't know if it's a sphere, but at least, if you keep going straight, you can circle the world — that seems to be true…{#ch16_3_090}"
    voice "ch16.3_l_034"
    l "Which means there was no end…{#ch16_3_091}"
    voice "ch16.3_s_004"
    s "That's it.{#ch16_3_092}"

    # 【選択肢】scene 0199 (all -> *sel_join; reconverge); sympathy on sel1_2/_3
    menu:
        "That was a good experience.{#ch16_3_c03}":
            $ show_sprites("サイト ポーズＡ 笑い")  # PROVISIONAL symbolic
            voice "ch16.3_s_005"
            s "That was a good experience.{#ch16_3_093}"
            $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.3_l_035"
            l "It was no such thing!{#ch16_3_094}"
            jump ch16_3_choice_join
        "Accomplished the mission.{#ch16_3_c04}":
            $ show_sprites("サイト ポーズＡ 笑い")  # PROVISIONAL symbolic
            voice "ch16.3_s_006"
            s "Accomplished the mission.{#ch16_3_095}"
            $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
            # 【好感度】riz -? -> -10 ; tundere -80
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            voice "ch16.3_l_036"
            l "Don't be an idiot! The mission was to find 'the end of the world'! We didn't find it, so we didn't accomplish it!{#ch16_3_096}"
            jump ch16_3_choice_join
        "The trip was fun.{#ch16_3_c05}":
            $ show_sprites("サイト ポーズＡ 笑い")  # PROVISIONAL symbolic
            voice "ch16.3_s_007"
            s "The trip was fun.{#ch16_3_097}"
            $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
            # 【好感度】riz + -> +10 ; tundere 80
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch16.3_l_037"
            l "Fun has nothing to do with it!{#ch16_3_098}"
            # *sel1_3 falls through into *sel_join (no `→ next` in source)

    # ---------- *sel_join ----------
label ch16_3_choice_join:

    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_038"
    l "All our hard work ended up wasted…{#ch16_3_099}"
    # [SPRITE サイト hide] omitted
    $ show_sprites("アンリエッタ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_h_016"
    h "No, that's not right. The fact that we all kept traveling this far can't be wasted.{#ch16_3_100}"
    $ show_sprites("アンリエッタ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_h_017"
    h "It will be a treasure for the rest of your lives.{#ch16_3_101}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.3_l_039"
    l "That's… true, but…{#ch16_3_102}"
    voice "ch16.3_h_018"
    h "Besides, finding out that there was no end to the world is a real achievement in itself.{#ch16_3_103}"
    $ show_sprites("アンリエッタ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch16.3_h_019"
    h "Her Majesty is sure to approve.{#ch16_3_104}"
    $ show_sprites("ルイズ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_l_040"
    l "R-really?{#ch16_3_105}"
    # [SPRITE アンリエッタ hide] omitted
    $ show_sprites("キュルケ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_k_020"
    k "Well, then we're not exactly achieving nothing, are we?{#ch16_3_106}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_l_041"
    l "R-really…?{#ch16_3_107}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16.3_l_042"
    l "Then let's all go home in triumph!{#ch16_3_108}"
    # [SPRITE キュルケ hide] omitted
    $ show_sprites("エレオノール ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16.3_e_013"
    e "Honestly… you're quick to cheer up.{#ch16_3_109}"
    # [SPRITE エレオノール hide] omitted
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    s "…{#ch16_3_110}"
    th "Just a little more, and my role as a familiar will be over too…{#ch16_3_111}"
    $ show_sprites("ルイズ 照れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.3_l_043"
    l "S-say, Saito… Even when the journey ends, I'll hire you again.{#ch16_3_112}"
    $ show_sprites("サイト 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch16.3_s_008"
    s "Eh?{#ch16_3_113}"
    # [SPRITE ルイズ hide] omitted
    $ show_sprites("キュルケ 照れ ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.3_k_021"
    k "No, you won't. Next he's mine. Right, darling?{#ch16_3_114}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.3_s_009"
    s "W-wait a second! Don't pull my arm!!{#ch16_3_115}"
    $ fade_fx("flblack")
    $ show_sprites(None)  # [EVENT_CG hide]
    $ fade_fx("BGA30A", type="cg")  # [EVENT_CG image=BGA30A] PROVISIONAL symbolic
    th "One story has come to an end, but…{#ch16_3_116}"
    th "My life as a familiar doesn't seem to be over yet…{#ch16_3_117}"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM stop=2000]
    $ fade_fx("flblack")
    $ show_sprites(None)  # [EVENT_CG hide]

    # end of part 3 -> part 4 (scenes 0200-0203, BK6B_M00-M03, NOT ported here)
    jump ch16_4
