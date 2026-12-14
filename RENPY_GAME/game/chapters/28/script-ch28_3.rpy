# ============================================================
# Chapter 28, part 3 - script-ch28_3.rpy
# JA canon: chapter_28_scenes0302-0311.txt, scenes 0304 (97 voiced) + 0305 (13 voiced).
# 128 talk() = 110 voiced + 3 unvoiced + 15 thoughts; labels: ch28_3 -> jump ch28_4.
# Naming per AGENTS.md §3: part 2+ -> `ch28.3_<spk>_<NNN>`, tags
# `{#ch28_3_NNN}` / `{#ch28_3_tNNN}`; manifest part = ch28_3.
# PROVISIONAL: sprite tags (sprite_tag_map.csv empty), symbolic BGM names,
#   title cards, BG names; SE plays not ported (USER DECISION, as in 28_1/28_2).
# ============================================================

label ch28_3:

    call overlay_screen("title", "Siesta and Rivel{#ch28_3_title1}") from _call_overlay_screen_174
    $ fade_fx("控え室２ 夕方", hide=True, new_music="bgmb03")  # BG/BGM symbolic PROVISIONAL
    $ show_sprites("シエスタ_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_呆れ_poseA_right")
    voice "ch28.3_si_001"
    si "I'm home!{#ch28_3_001}"
    voice "ch28.3_s_001"
    s "E-Eh… I'm… I'm back…{#ch28_3_002}"
    th "Caught up in Siesta's momentum,\nI said the greeting too, without thinking…\nBut this isn't my house, is it?{#ch28_3_t001}"
    th "It's not like this is my home or anything…{#ch28_3_t002}"
    $ show_sprites(None)
    $ show_sprites("ルイズ_基本服_笑い_poseA_center")
    voice "ch28.3_l_001"
    l "Saito!!!{#ch28_3_003}"
    $ show_sprites(None)
    $ show_sprites("シエスタ_怒り_left")
    $ show_sprites("サイト_平常_right")
    $ shake_fx(strength=1)
    voice "ch28.3_s_002"
    s "Whoa—!\nLouise, you were awake?{#ch28_3_004}"
    voice "ch28.3_si_002"
    si "Wait!\nMiss Vallière!\nHugging Saito so suddenly—!{#ch28_3_005}"
    voice "ch28.3_s_003"
    s "Now, now…\nCalm down, Siesta…{#ch28_3_006}"
    voice "ch28.3_si_003"
    si "I can't calm down!\nAmbushing me like that… that's cheating!!{#ch28_3_007}"
    $ show_sprites("サイト_呆れ")
    voice "ch28.3_s_004"
    s "Cheating? If we're talking about that, then\nwhile we were shopping, Siesta, you were\ncheating too, I think…{#ch28_3_008}"
    $ show_sprites("シエスタ_呆れ")
    voice "ch28.3_si_004"
    si "Ugh…\nTh-That's…{#ch28_3_009}"
    $ show_sprites("サイト_平常_poseB")
    voice "ch28.3_s_005"
    s "Besides, Louise doesn't have her memories right now.{#ch28_3_010}"
    $ show_sprites("シエスタ_悲しみ")
    voice "ch28.3_si_005"
    si "…Yes, I understand.{#ch28_3_011}"
    voice "ch28.3_s_006"
    s "Thank you.{#ch28_3_012}"
    $ show_sprites("シエスタ_poseB")
    voice "ch28.3_si_006"
    si "I-It's only for now, though…!{#ch28_3_013}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_悲しみ_poseB_left")
    voice "ch28.3_l_002"
    l "…………{#ch28_3_014}"
    $ show_sprites("サイト_poseA")
    voice "ch28.3_s_007"
    s "So… Louise, what happened?\nYou suddenly jumped on me.{#ch28_3_015}"
    voice "ch28.3_l_003"
    l "I thought… you had disappeared.{#ch28_3_016}"
    $ show_sprites("サイト_呆れ")
    voice "ch28.3_s_008"
    s "Huh? Me?\nWhy?{#ch28_3_017}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch28.3_l_004"
    l "Because when I woke up, no one was here…\nNo matter how long I waited, you didn't come back…{#ch28_3_018}"
    $ show_sprites("サイト_悲しみ")
    th "Maybe… they woke up right after we left…{#ch28_3_t003}"
    voice "ch28.3_l_005"
    l "Going outside is a little scary,\nbut being alone is unsettling too…{#ch28_3_019}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_悲しみ_poseA_right")
    voice "ch28.3_si_007"
    si "Miss Vallière…{#ch28_3_020}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("サイト_left")
    th "She must be anxious about all sorts of things\nbecause she has no memories…{#ch28_3_t004}"
    $ show_sprites("サイト_怒り")
    th "Damn… Even though I got her heart back,\nwhy…?{#ch28_3_t005}"
    voice "ch28.3_si_008"
    si "Saito-san, please don't panic.\nWe decided we just have to wait for now,\ndidn't we?{#ch28_3_021}"
    $ show_sprites("サイト_平常")
    voice "ch28.3_s_009"
    s "…A-Ah.\nYeah, you're right… Sorry.{#ch28_3_022}"
    $ show_sprites("サイト hide")
    $ show_sprites("ルイズ_悲しみ_poseA_left")
    voice "ch28.3_l_006"
    l "…Saito?{#ch28_3_023}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_right")
    voice "ch28.3_s_010"
    s "No, it's nothing.\nYou don't need to worry, Louise.{#ch28_3_024}"
    voice "ch28.3_s_011"
    s "More importantly, Louise.\nAren't you hungry?{#ch28_3_025}"
    $ show_sprites("ルイズ_平常")
    voice "ch28.3_l_007"
    l "…My stomach?\nNow that you mention it, maybe a little…{#ch28_3_026}"
    voice "ch28.3_s_012"
    s "Good.\nI bought all sorts of ingredients,\nso dinner's going to be a feast.{#ch28_3_027}"
    $ show_sprites("ルイズ_笑い")
    voice "ch28.3_l_008"
    l "Really? I'm happy…{#ch28_3_028}"
    s "…………{#ch28_3_029}"
    $ show_sprites("サイト_悲しみ_poseB")
    th "Hmm… she's too honest.\nEven though she looks the same,\nshe doesn't seem like Louise…{#ch28_3_t006}"
    $ show_sprites("サイト_照れ")
    th "But…\nThis innocent-looking Louise is\nnice in her own way, too…{#ch28_3_t007}"
    $ show_sprites("ルイズ_悲しみ_poseB")
    voice "ch28.3_l_009"
    l "…Saito?{#ch28_3_030}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_悲しみ_poseA_right")
    voice "ch28.3_si_009"
    si "…Saito-san?{#ch28_3_031}"
    s "…………{#ch28_3_032}"
    th "Until her memories come back,\nI'll just have this cute Louise around…\nThat's fresh and nice, isn't it!?{#ch28_3_t008}"
    stop music fadeout 0.5
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_照れ_poseA_right")
    voice "ch28.3_s_013"
    s "…Heh heh heh.{#ch28_3_033}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("シエスタ_怒り_left")
    stop music fadeout 0.0
    play music "bgm28"  # symbolic BGM PROVISIONAL
    voice "ch28.3_si_010"
    si "————!!\nSaito-san!!!{#ch28_3_034}"
    $ shake_fx(strength=1)
    $ show_sprites("サイト_怒り")
    voice "ch28.3_s_014"
    s "Owowowowowowow!!!{#ch28_3_035}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_悲しみ_left")
    voice "ch28.3_l_010"
    l "Kyaa!!{#ch28_3_036}"
    voice "ch28.3_s_015"
    s "Hey now!!\nWhat do you think you're doing, all of a sudden…!{#ch28_3_037}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("シエスタ_疑念_left")
    si "…………{#ch28_3_038}"
    voice "ch28.3_s_016"
    s "…………{#ch28_3_039}"
    voice "ch28.3_si_011"
    si "What do you mean, 'doing'…?{#ch28_3_040}"
    $ show_sprites("サイト_悲しみ_poseB")
    voice "ch28.3_s_017"
    s "Wh-What do you… Um… Er…{#ch28_3_041}"
    th "Dear Mother…\nRight now, I know exactly how a frog\nfeels when a snake glares at it.{#ch28_3_t009}"
    th "Whoa…\nSo it really does happen — being\nparalyzed with fear…{#ch28_3_t010}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_悲しみ_poseB_left")
    voice "ch28.3_l_011"
    l "Saito?\nWhat's wrong?{#ch28_3_042}"
    $ show_sprites("サイト_笑い")
    voice "ch28.3_s_018"
    s "What do you mean, what's wrong…\nA-Ah, ha, ha ha ha…{#ch28_3_043}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("シエスタ_疑念_poseB_left")
    voice "ch28.3_si_012"
    si "Sai—to—san…{#ch28_3_044}"
    $ show_sprites("サイト_poseA")
    voice "ch28.3_s_019"
    s "N-No, look, it's just…\nSiesta… Er…{#ch28_3_045}"
    voice "ch28.3_si_013"
    si "What… were you thinking about?{#ch28_3_046}"
    $ show_sprites("サイト_呆れ")
    voice "ch28.3_s_020"
    s "Ugh… Th-That's…{#ch28_3_047}"
    th "If I tell her the truth here,\nmy life is over right on the spot…\nThat's what I feel, anyway…{#ch28_3_t011}"
    voice "ch28.3_si_014"
    si "…………{#ch28_3_048}"
    $ show_sprites("サイト_平常")
    voice "ch28.3_s_021"
    s "N-No, I mean…\nI was just surprised that Louise\nlooks different from usual…{#ch28_3_049}"
    voice "ch28.3_si_015"
    si "So you were thinking… that this Miss Vallière\nis cute and could be nice…?{#ch28_3_050}"
    $ show_sprites("サイト_照れ")
    voice "ch28.3_s_022"
    s "Yeah!\nI meant it's nice, too—ah…{#ch28_3_051}"
    $ show_sprites("サイト_怒り")
    th "Damn!\nShe baited me!!{#ch28_3_t012}"
    $ show_sprites("サイト hide")
    $ show_sprites("ルイズ_照れ_right")
    voice "ch28.3_l_012"
    l "C-Cute… Don't say that…{#ch28_3_052}"
    $ show_sprites("シエスタ_poseA")
    voice "ch28.3_si_016"
    si "Heeh… Is that so, I see…{#ch28_3_053}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.3_si_017"
    si "In short, to sum it up…\nSaito-san, you don't need dinner, is that right?{#ch28_3_054}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("サイト_悲しみ_poseA_right")
    voice "ch28.3_s_023"
    s "Eh!?\nTh-That's… that's…{#ch28_3_055}"
    $ show_sprites("シエスタ_疑念")
    voice "ch28.3_si_018"
    si "…What?{#ch28_3_056}"
    $ show_sprites("サイト_poseB")
    voice "ch28.3_s_024"
    s "I-I mean, of course I want dinner…!\n…It's just…{#ch28_3_057}"
    $ show_sprites("シエスタ_poseB")
    voice "ch28.3_si_019"
    si "…………{#ch28_3_058}"
    $ show_sprites("サイト_笑い_poseA")
    voice "ch28.3_s_025"
    s "The food Siesta makes is really delicious.\nIf I can't eat it anymore,\nmy life would be meaningless…{#ch28_3_059}"
    voice "ch28.3_s_026"
    s "I've been a fan of Siesta's cooking\nthis whole time!{#ch28_3_060}"
    $ show_sprites("サイト hide")
    $ show_sprites("ルイズ_疑念_right")
    voice "ch28.3_l_013"
    l "…………{#ch28_3_061}"
    $ show_sprites("シエスタ_疑念_poseA")
    voice "ch28.3_si_020"
    si "Are you reflecting on it?{#ch28_3_062}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("サイト_怒り_right")
    voice "ch28.3_s_027"
    s "Yes, I'm reflecting!\nI won't have impure thoughts again!{#ch28_3_063}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("デルフリンガー_基本服_笑い_poseA_left")
    voice "ch28.3_df_001"
    df "I see.\nEven a Gandálfr who silences crying children\ncan't beat hunger, can he!{#ch28_3_064}"
    voice "ch28.3_df_002"
    df "This one's a masterpiece!\nUuh-hah-hah-hah…{#ch28_3_065}"
    $ show_sprites("サイト_疑念")
    th "Damn, that Derf…\nHe says whatever he wants.\nBut I can't argue with the truth…{#ch28_3_t013}"
    $ show_sprites("デルフリンガー hide")
    $ show_sprites("ルイズ_怒り_left")
    voice "ch28.3_l_014"
    l "…………{#ch28_3_066}"
    $ show_sprites("サイト_平常_poseA")
    voice "ch28.3_s_028"
    s "Louise?\nIs something wrong?{#ch28_3_067}"
    voice "ch28.3_l_015"
    l "————!!{#ch28_3_068}"
    $ shake_fx(strength=1)
    $ show_sprites("サイト_怒り_poseB")
    voice "ch28.3_s_029"
    s "Ow!!{#ch28_3_069}"
    th "My shin!!\nM-My shin is killing me!!!{#ch28_3_t014}"
    $ show_sprites("サイト_悲しみ_poseA")
    voice "ch28.3_s_030"
    s "L-Louise… why…?{#ch28_3_070}"
    $ show_sprites("ルイズ_怒り_poseA")
    voice "ch28.3_l_016"
    l "Don't know!\nHmph!!{#ch28_3_071}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_怒り_right")
    voice "ch28.3_si_021"
    si "Miss Vallière!\nCould your memory be…?{#ch28_3_072}"
    $ show_sprites("ルイズ_poseB")
    voice "ch28.3_l_017"
    l "Looking at Saito,\nI suddenly felt so irritable!\nThere's no other reason!{#ch28_3_073}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_呆れ_right")
    voice "ch28.3_s_031"
    s "I-Irritable… That's so unreasonable…!{#ch28_3_074}"
    th "Well, Louise being unreasonable is,\nin a way, business as usual, isn't it?{#ch28_3_t015}"
    stop music fadeout 0.5
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_悲しみ_right")
    stop music fadeout 0.0
    play music "bgmb18"  # symbolic BGM PROVISIONAL
    voice "ch28.3_si_022"
    si "Haa… So your memories haven't\ncome back, I see…{#ch28_3_075}"
    $ show_sprites("ルイズ_平常_poseA")
    voice "ch28.3_l_018"
    l "Eh? What?{#ch28_3_076}"
    voice "ch28.3_si_023"
    si "No… It's nothing.{#ch28_3_077}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.3_si_024"
    si "All right!\nNow then, let's start preparing dinner.{#ch28_3_078}"
    voice "ch28.3_si_025"
    si "I'll make a delicious stew,\nso look forward to it.{#ch28_3_079}"
    $ show_sprites("ルイズ_笑い")
    voice "ch28.3_l_019"
    l "Stew! Mm!{#ch28_3_080}"
    voice "ch28.3_si_026"
    si "While we're at it, I would have liked to\ninvite Miss Rivel and the others, too…\nSince they've helped us so much…{#ch28_3_081}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("サイト_呆れ_left")
    voice "ch28.3_s_032"
    s "Well, they went home before we\nleft to do the shopping…{#ch28_3_082}"
    voice "ch28.3_si_027"
    si "I thought so…{#ch28_3_083}"
    $ show_sprites("サイト hide")
    $ show_sprites("ルイズ_平常_left")
    voice "ch28.3_l_020"
    l "Eh?\nRivel and Texte are still here.{#ch28_3_084}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_平常_right")
    voice "ch28.3_s_033"
    s "Eh? They are?{#ch28_3_085}"
    voice "ch28.3_l_021"
    l "Yes, while I was awake,\nthey came to check on me a few times.{#ch28_3_086}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("シエスタ_呆れ_left")
    voice "ch28.3_si_028"
    si "Could they have come back\nbecause they forgot something?{#ch28_3_087}"
    voice "ch28.3_s_034"
    s "Who knows?\nWell, if they're here,\nthat works out nicely, doesn't it?{#ch28_3_088}"
    voice "ch28.3_si_029"
    si "…That's true, too.{#ch28_3_089}"
    $ show_sprites("サイト_poseB")
    voice "ch28.3_s_035"
    s "Then I'll go call the two of them,\nand you handle the cooking, Siesta.{#ch28_3_090}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.3_si_030"
    si "Yes, I understand.\nSorry, but please do.{#ch28_3_091}"
    voice "ch28.3_s_036"
    s "Got it… Now, Louise.\nWhere in the library those two are…{#ch28_3_092}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_悲しみ_poseB_left")
    voice "ch28.3_l_022"
    l "…I'm sorry.\nI haven't left this room, so…{#ch28_3_093}"
    $ show_sprites("サイト_poseA")
    voice "ch28.3_s_037"
    s "Ah, it's fine.\nI'll just search every corner and I'll find them.{#ch28_3_094}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("シエスタ_left")
    voice "ch28.3_si_031"
    si "It won't be right away,\nso there's no need to rush.{#ch28_3_095}"
    voice "ch28.3_s_038"
    s "So I've been told…\nI'll go look around, then.{#ch28_3_096}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_poseA_left")
    voice "ch28.3_l_023"
    l "Um… Can I help, too?{#ch28_3_097}"
    voice "ch28.3_s_039"
    s "No, Louise, you take it easy.\nIf anything happened to you now, that'd be bad.{#ch28_3_098}"
    voice "ch28.3_l_024"
    l "…Mm.\nIf Saito says so…{#ch28_3_099}"
    $ show_sprites("サイト_笑い")
    voice "ch28.3_s_040"
    s "Well then, I'm off!{#ch28_3_100}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)

    call overlay_screen("title", "Siesta and Rivel{#ch28_3_title2}") from _call_overlay_screen_175
    $ fade_fx("図書館内部 夕方", hide=True, new_music="bgmb18")  # BG/BGM symbolic PROVISIONAL
    $ show_sprites("サイト_基本服_呆れ_poseA_center")
    voice "ch28.3_s_041"
    s "Boy… This library is huge.\nIt's so big, you'd think a ghost\nmight show up—.{#ch28_3_101}"
    voice "ch28.3_riv_001"
    riv "Did you say something about a ghost?{#ch28_3_102}"
    $ show_sprites(None)
    $ show_sprites("リーヴル_基本服_平常_poseA_left")
    $ show_sprites("サイト_怒り_right")
    voice "ch28.3_s_042"
    s "Whoa!\nIt's just Rivel, though.\nDon't sneak up on me.{#ch28_3_103}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("テクスト_基本服_笑い_poseA_left")
    voice "ch28.3_tex_001"
    tex "Saito.\nI'm here too, you know?{#ch28_3_104}"
    $ show_sprites("サイト_平常")
    voice "ch28.3_s_043"
    s "Eh, ah… Good work.{#ch28_3_105}"
    $ show_sprites("テクスト hide")
    $ show_sprites("リーヴル_poseB_left")
    voice "ch28.3_riv_002"
    riv "Saito-san, what's wrong?\nYou're making a strange face…{#ch28_3_106}"
    $ show_sprites("サイト_笑い")
    voice "ch28.3_s_044"
    s "Ah, no, it's just that Siesta\nmade dinner.{#ch28_3_107}"
    voice "ch28.3_s_045"
    s "And since you two are staying\nlate today, I thought you might\nlike to join us for a meal.{#ch28_3_108}"
    $ show_sprites("リーヴル_悲しみ_poseA")
    voice "ch28.3_riv_003"
    riv "Dinner…?{#ch28_3_109}"
    $ show_sprites("サイト_悲しみ")
    voice "ch28.3_s_046"
    s "Well, that is…\nIf it's inconvenient, I won't force you,\nbut…{#ch28_3_110}"
    $ show_sprites("リーヴル_平常_poseA")
    voice "ch28.3_riv_004"
    riv "No, it's fine.\nMay we intrude?{#ch28_3_111}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("テクスト_left")
    voice "ch28.3_tex_002"
    tex "A lady's home cooking, huh…\nThat's something to look forward to.{#ch28_3_112}"
    $ show_sprites("サイト_笑い")
    voice "ch28.3_s_047"
    s "Ah, yes!\nOf course!{#ch28_3_113}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)


    # printed → next scene 306; convergence continues in part 28_4.
    jump ch28_4

