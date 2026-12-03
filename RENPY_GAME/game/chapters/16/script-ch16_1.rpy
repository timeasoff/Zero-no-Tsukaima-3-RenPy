# ============================================================
# Chapter 16, part 1 — script-ch16_1.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_16_scenes0190-0203.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_16_scenes0190-0203.txt
# Chapter 16 = source chapter_16 (scenes 0190..0203, 14 scenes, 432 voices total).
# Part 1 = scenes 0190 + 0191 + 0192 = 120 voices + remarks w/o voice. label ch16; jump ch16_2.
# Scene 0190 -> 0191 -> 0192 linear; → next scene 193 => jump ch16_2. No 【選択肢】/【移動】/menu in part.
# 【好感度】ere +5 => update_sympathy(5, char_key="eleonore"); 【好感度】anl +10 => update_sympathy(10, char_key="henrietta").
# Speakers k/l/s/e/h + th (all defined in characters.rpy). Sprite tags PROVISIONAL symbolic (no proven image file).
# BGM symbolic PROVISIONAL (no numeric K / no proven file); [BGM stop=N] => stop music fadeout N/1000.
# title-card internals not ported; [TITLE] => call overlay_screen("title", ...K=163).
# ============================================================

label ch16:


    # ============================ SCENE 0190 ============================
    call overlay_screen("title", "The World of Eternity{#ch16_1_title}") from _call_overlay_screen_163
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ fade_fx("ジャングル 昼")  # symbolic BG PROVISIONAL
    stop music fadeout 0.0
    play music "bgmb09"  # symbolic BGM PROVISIONAL, no proven file
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    $ show_sprites("キュルケ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_k_001"
    k "Aaaah…{#ch16_1_001}"
    voice "ch16_l_001"
    l "What's wrong? Why are you slumped over here like that?{#ch16_1_002}"
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16_k_002"
    k "I can't take it anymore! I've hit my limit!{#ch16_1_003}"
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_002"
    l "Huh? What are you talking about?{#ch16_1_004}"
    voice "ch16_l_003"
    l "Doctor Henrietta the researcher and Doctor Eleonore would understand.{#ch16_1_005}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_004"
    l "Kirche, my bodyguard! What good is it if you're worn out!{#ch16_1_006}"
    $ show_sprites("キュルケ 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_k_003"
    k "I'm not worn out! I'm just bored! Because, this adventure isn't fun at all!{#ch16_1_007}"
    $ show_sprites("キュルケ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_k_004"
    k "No treasure, no thrilling excitement. Just walking every single day.{#ch16_1_008}"
    $ show_sprites("ルイズ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_005"
    l "That's true. After all, our goal is to head for the end of the world.{#ch16_1_009}"
    $ show_sprites("ルイズ 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_006"
    l "You knew that from the start, didn't you? Don't come crying now!{#ch16_1_010}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch16_l_007"
    l "Besides, investigating the end of the world is a direct request from Her Majesty… in other words, an imperial order! It's a great honor.{#ch16_1_011}"
    $ show_sprites("キュルケ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_k_005"
    k "Walking through cities was nice. But walking through this untamed forest forever, I've had enough.{#ch16_1_012}"
    # [SPRITE ルイズ hide] omitted (no paired sprite image proven)
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    th "That's right. We were welcomed inside this book with a mission to head for the end of the world.{#ch16_1_013}"
    th "The captain is Louise. The princess and the big sisters are the doctors. Myself and Kirche are the bodyguards, that's the arrangement.{#ch16_1_014}"
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_k_006"
    k "Hey, darling. You've had enough too, haven't you?{#ch16_1_015}"
    $ show_sprites("サイト 照れ ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_s_001"
    s "W-why are you leaning your chest against me…?{#ch16_1_016}"
    $ show_sprites("キュルケ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16_k_007"
    k "Oh my, skinship, skinship.{#ch16_1_017}"
    # [SPRITE サイト hide] omitted (no paired sprite image proven)
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16_l_008"
    l "H-hey! I'm the one who hired this attendant! Don't bother me without asking!{#ch16_1_018}"
    $ show_sprites("キュルケ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_k_008"
    k "Oh, are you jealous?{#ch16_1_019}"
    $ show_sprites("ルイズ 照れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_009"
    l "Of course not!{#ch16_1_020}"
    $ show_sprites("キュルケ ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16_k_009"
    k "I see, then I'll do as I please.{#ch16_1_021}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_010"
    l "W-wait!{#ch16_1_022}"
    $ show_sprites("キュルケ 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch16_k_010"
    k "Even if you hired me, it doesn't mean love is forbidden, right?{#ch16_1_023}"
    $ show_sprites("ルイズ ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch16_l_011"
    l "R-reee, what are you even saying at a time like this!{#ch16_1_024}"
    # [SPRITE キュルケ hide] omitted (no paired sprite image proven)
    $ show_sprites("エレオノール ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    $ update_sympathy(5, char_key="eleonore")  # 【好感度】ere +5; clamp f.like_X=255 not ported
    voice "ch16_e_001"
    e "Right, right. The farce is over. Let's move on quickly.{#ch16_1_025}"
    # [SPRITE ルイズ hide] omitted (no paired sprite image proven)
    $ show_sprites("アンリエッタ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    $ update_sympathy(10, char_key="henrietta")  # 【好感度】anl +10; clamp f.like_X=255 not ported
    voice "ch16_h_001"
    h "I smell water. There must be a watering hole a little further ahead. Shall we rest there? Kirche-san.{#ch16_1_026}"
    # [SPRITE エレオノール hide] omitted (no paired sprite image proven)
    $ show_sprites("キュルケ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_k_011"
    k "S-sure…{#ch16_1_027}"
    $ show_sprites("アンリエッタ ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16_h_002"
    h "That's fine, isn't it? Captain Louise too?{#ch16_1_028}"
    # [SPRITE キュルケ hide] omitted (no paired sprite image proven)
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_l_012"
    l "Y-yes. We've shown something embarrassing…{#ch16_1_029}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    th "Searching for the end of the world… huh.{#ch16_1_030}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ fade_fx("空 昼")  # symbolic BG PROVISIONAL
    th "At first I thought it was a joke, but apparently, it's serious.{#ch16_1_031}"
    th "But in the first place, does the end of the world even exist?{#ch16_1_032}"
    th "If the world just continues on forever with no end, what are they planning to do?{#ch16_1_033}"
    th "But in the story, Louise probably won't give up halfway…{#ch16_1_034}"
    th "If there's no end, and she won't give up halfway, then it means she'll just keep walking like this forever…{#ch16_1_035}"
    th "Thinking about it, it's scary…{#ch16_1_036}"
    stop sound
    stop music fadeout 2.0
    $ show_sprites(None)  # [SPRITE allchar hide]

    # ============================ SCENE 0191 ============================
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ fade_fx("キャンプ場 昼")  # symbolic BG PROVISIONAL
    stop music fadeout 0.0
    play music "bgm17"  # symbolic BGM PROVISIONAL, no proven file
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch16_l_013"
    l "Well then, we'll rest here for a bit.{#ch16_1_037}"
    voice "ch16_k_012"
    k "Should we take a dip at the watering hole, darling, together too?{#ch16_1_038}"
    # [SPRITE ルイズ hide] omitted (no paired sprite image proven)
    $ show_sprites("サイト 照れ ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_s_002"
    s "Huh?{#ch16_1_039}"
    $ show_sprites("サイト 照れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    th "That's a tempting offer, but… wouldn't it be improper?{#ch16_1_040}"
    # [SPRITE サイト hide] omitted (no paired sprite image proven)
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16_l_014"
    l "No way!{#ch16_1_041}"
    $ show_sprites("キュルケ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_k_013"
    k "Why is Louise refusing?{#ch16_1_042}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_015"
    l "Because I'm Saito's master!{#ch16_1_043}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16_l_016"
    l "Besides, bathing together, a man and a woman, it's utterly indecent!{#ch16_1_044}"
    $ show_sprites("キュルケ 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch16_k_014"
    k "Is that so? I think it's fine if both sides agree.{#ch16_1_045}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_017"
    l "That's not fine! And I, the captain, forbid it!{#ch16_1_046}"
    $ show_sprites("キュルケ ポーズＡ 呆れ")  # PROVISIONAL symbolic
    voice "ch16_k_015"
    k "At a time like this, what does being captain have to do with anything?{#ch16_1_047}"
    $ show_sprites("ルイズ ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch16_l_018"
    l "It has! Keeping the squad's discipline is also the captain's duty!{#ch16_1_048}"
    $ show_sprites("キュルケ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_k_016"
    k "…Squad discipline, huh. You've found a good excuse.{#ch16_1_049}"
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_l_019"
    l "Enough, go take your bath first. I'll protect the two researchers.{#ch16_1_050}"
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch16_k_017"
    k "Right, right. Then three of us will go bathe. See you later, darling.{#ch16_1_051}"
    # [SPRITE キュルケ hide] omitted (no paired sprite image proven)
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_s_003"
    s "Ah, aah…{#ch16_1_052}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    th "She's gone… Farewell, paradise…{#ch16_1_053}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16_l_020"
    l "Well then, attendant Saito!{#ch16_1_054}"
    $ show_sprites("ルイズ 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_021"
    l "Just so you know, her in particular is no good!{#ch16_1_055}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    th "It's not like I want to do anything with Kirche…{#ch16_1_056}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    th "No… Well, I did think a little about bathing together…{#ch16_1_057}"
    $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
    th "Anyway, when I'm told no out of the blue like that, it makes me angry.{#ch16_1_058}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_s_004"
    s "It's not like Louise has any right to say that to me…{#ch16_1_059}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_l_022"
    l "…{#ch16_1_060}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    th "Ah, huh, suddenly looking down… did I say too much?{#ch16_1_061}"
    voice "ch16_l_023"
    l "You stupid dog…{#ch16_1_062}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_s_005"
    s "Huh?{#ch16_1_063}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16_l_024"
    l "You dog! You stupid dog! Why won't you listen to your master!{#ch16_1_064}"
    stop sound
    play sound seb27  # PROVISIONAL no SE file proven
    stop sound
    play sound seb27  # PROVISIONAL no SE file proven
    $ show_sprites("サイト ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_s_006"
    s "W-wait a second! Don't swing that sword around!{#ch16_1_065}"
    $ show_sprites("ルイズ 照れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_025"
    l "Th-this is that thing, see. There's a need to properly cut it off.{#ch16_1_066}"
    $ show_sprites("サイト ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch16_s_007"
    s "What is 'that thing'!?{#ch16_1_067}"
    $ show_sprites("ルイズ ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch16_l_026"
    l "'That thing' is that thing! I'll castrate you, you stray dog!{#ch16_1_068}"
    $ show_sprites("サイト ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_s_008"
    s "W-wait! Spare me! Here I am, please forgive me!{#ch16_1_069}"
    voice "ch16_l_027"
    l "I can't trust that! Stupid, stupid!{#ch16_1_070}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_s_009"
    s "Then what would make you trust me?{#ch16_1_071}"
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_028"
    l "…{#ch16_1_072}"
    voice "ch16_s_010"
    s "First, calm down. Okay.{#ch16_1_073}"
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_l_029"
    l "R-right. Understood.{#ch16_1_074}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_030"
    l "B-but, don't get the wrong idea! I don't think anything of you at all!{#ch16_1_075}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_s_011"
    s "…I know that.{#ch16_1_076}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    th "Good grief… what a hopeless master.{#ch16_1_077}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_s_012"
    s "Uh, hey. There's something I want to ask.{#ch16_1_078}"
    $ show_sprites("ルイズ 照れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_031"
    l "Wha!? S-something you want to ask!?{#ch16_1_079}"
    $ show_sprites("ルイズ 照れ ポーズＡ")  # PROVISIONAL symbolic
    voice "ch16_l_032"
    l "W-what!? It's not like you can ask about girls' secrets or weird things just because we're alone!{#ch16_1_080}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_s_013"
    s "It's not about that…{#ch16_1_081}"
    $ show_sprites("ルイズ 照れ ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_l_033"
    l "B-but, if it's just one thing… you'll answer even weird questions.{#ch16_1_082}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_s_014"
    s "N-no, I wouldn't ask weird questions.{#ch16_1_083}"
    voice "ch16_l_034"
    l "…{#ch16_1_084}"
    s "…{#ch16_1_085}"
    voice "ch16_l_035"
    l "…{#ch16_1_086}"
    $ show_sprites("ルイズ 平常 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_036"
    l "A-alright. Ask me anything.{#ch16_1_087}"
    $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_s_015"
    s "Well then, taking you up on that… You guys are searching for the end of the world, right?{#ch16_1_088}"
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_l_037"
    l "…Yeah.{#ch16_1_089}"
    voice "ch16_s_016"
    s "Does it really exist?{#ch16_1_090}"
    $ show_sprites("ルイズ 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_038"
    l "Let me tell you, you ignorant one. There's no such thing as infinity. So it exists!{#ch16_1_091}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_s_017"
    s "Isn't that just because you have to force yourself to believe, since it's an order from the king?{#ch16_1_092}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_l_039"
    l "…{#ch16_1_093}"
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_l_040"
    l "…I don't believe anything by force. Surely, you don't think the end of the world doesn't exist, Saito?{#ch16_1_094}"
    $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    th "I don't know. The earth is round for sure, so there's no end of the world…{#ch16_1_095}"
    th "But what about this world? It's only a world inside a book, after all…{#ch16_1_096}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_s_018"
    s "I'm not doubting that, but… I'm a little uneasy. Isn't the end of the world dangerous?{#ch16_1_097}"
    $ show_sprites("ルイズ ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16_l_041"
    l "Oh, I see. It's fine then. Since I'm the captain, I'll protect you.{#ch16_1_098}"
    # [SPRITE サイト hide] omitted (no paired sprite image proven)
    $ show_sprites("アンリエッタ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_h_003"
    h "I went ahead and took a bath first.{#ch16_1_099}"
    $ show_sprites("ルイズ 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch16_l_042"
    l "Welcome back.{#ch16_1_100}"
    $ show_sprites("アンリエッタ 平常 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_h_004"
    h "Next, you two go ahead.{#ch16_1_101}"
    $ show_sprites("ルイズ 照れ ポーズＡ")  # PROVISIONAL symbolic
    voice "ch16_l_043"
    l "T-two? W-what are you saying!?{#ch16_1_102}"
    $ show_sprites("アンリエッタ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch16_h_005"
    h "Ufufu, no! That's not what I meant about bathing together.{#ch16_1_103}"
    $ show_sprites("アンリエッタ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_h_006"
    h "Wouldn't it be dangerous going alone?{#ch16_1_104}"
    voice "ch16_h_007"
    h "You'll keep watch for Saito-san.{#ch16_1_105}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_l_044"
    l "Ah, watch…{#ch16_1_106}"
    $ show_sprites("アンリエッタ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_h_008"
    h "Of course, gentleman Saito-san won't peek at Louise bathing, will he?{#ch16_1_107}"
    # [SPRITE ルイズ hide] omitted (no paired sprite image proven)
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch16_s_019"
    s "Of course. Besides, seeing something flat-chested like this wouldn't please me anyway.{#ch16_1_108}"
    $ show_sprites("アンリエッタ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16_h_009"
    h "Oh my, Saito-san, you really are…{#ch16_1_109}"
    # [SPRITE サイト hide] omitted (no paired sprite image proven)
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 疑念")  # PROVISIONAL symbolic
    stop music fadeout 0.5
    voice "ch16_l_045"
    l "Flat-chested…{#ch16_1_110}"
    # [SPRITE アンリエッタ hide] omitted (no paired sprite image proven)
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_s_020"
    s "…!{#ch16_1_111}"
    $ show_sprites("サイト ポーズＡ 怒り")  # PROVISIONAL symbolic
    th "Oops! I let my mouth run too far!{#ch16_1_112}"
    stop music fadeout 0.0
    play music "bgm28"  # symbolic BGM PROVISIONAL, no proven file
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch16_l_046"
    l "Saito, stand there. I'll teach you properly what it means to be an attendant. Ufufu…{#ch16_1_113}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 疑念")  # PROVISIONAL symbolic
    th "Your smile is kinda scary though…{#ch16_1_114}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_s_021"
    s "Uh… Louise-sama. Why are you drawing your sword to teach me?{#ch16_1_115}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch16_l_047"
    l "Why do you think?{#ch16_1_116}"
    voice "ch16_s_022"
    s "Drilling it into my body, huh…{#ch16_1_117}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_l_048"
    l "Exactly! Prepare yourself!{#ch16_1_118}"
    $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_s_023"
    s "H-hiiiiiiiiiiiiii!{#ch16_1_119}"
    stop sound
    stop music fadeout 2.0
    $ show_sprites(None)  # [SPRITE allchar hide]

    # ============================ SCENE 0192 ============================
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ fade_fx("ジャングル 昼")  # symbolic BG PROVISIONAL
    stop music fadeout 0.0
    play music "bgm27"  # symbolic BGM PROVISIONAL, no proven file
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_s_024"
    s "Phew…{#ch16_1_120}"
    th "Made it through the meal safely.{#ch16_1_121}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    th "Seriously… what's with discipline?{#ch16_1_122}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    th "If everyone hadn't stopped me, I'd have been chopped up before the meal…{#ch16_1_123}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("キュルケ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    $ show_sprites("サイト ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_k_018"
    k "…Huh? How's the cleanup coming along?{#ch16_1_124}"
    voice "ch16_s_025"
    s "Hm?{#ch16_1_125}"
    $ show_sprites("サイト 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch16_s_026"
    s "Oh, it's Kirche. Well, as always.{#ch16_1_126}"
    $ show_sprites("キュルケ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_k_019"
    k "Darling, shall I help you?{#ch16_1_127}"
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    th "Kirche…? You never even tried to help once, so what's this about…?{#ch16_1_128}"
    th "There might be something behind it, but I guess I should accept the kindness honestly.{#ch16_1_129}"
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_s_027"
    s "Then, can you grab that can over there?{#ch16_1_130}"
    voice "ch16_k_020"
    k "This one. Here you go.{#ch16_1_131}"
    voice "ch16_s_028"
    s "Thanks.{#ch16_1_132}"
    $ show_sprites("キュルケ 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch16_k_021"
    k "Hey, darling.{#ch16_1_133}"
    voice "ch16_s_029"
    s "What's wrong?{#ch16_1_134}"
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_k_022"
    k "Do you think the end of the world really exists?{#ch16_1_135}"
    $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_s_030"
    s "Who knows? It's only inside this book, right? Maybe it does.{#ch16_1_136}"
    $ show_sprites("キュルケ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_k_023"
    k "How should I put it? I flipped through the literature, but it's hard to prove.{#ch16_1_137}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_s_031"
    s "I see…{#ch16_1_138}"
    voice "ch16_s_032"
    s "If there's no end, what would happen?{#ch16_1_139}"
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16_k_024"
    k "Surely you'd give up halfway, wouldn't you?{#ch16_1_140}"
    voice "ch16_s_033"
    s "Would Louise give up? She thinks the imperial order is such an honor, you know!{#ch16_1_141}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_s_034"
    s "Wouldn't she give up even at death?{#ch16_1_142}"
    $ show_sprites("キュルケ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16_k_025"
    k "R-right…{#ch16_1_143}"
    k "…{#ch16_1_144}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_s_035"
    s "…Kirche?{#ch16_1_145}"
    $ show_sprites("キュルケ ポーズＡ 呆れ")  # PROVISIONAL symbolic
    voice "ch16_k_026"
    k "…{#ch16_1_146}"
    th "We're lost in thought.{#ch16_1_147}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    th "Aren't you helping with the meal cleanup?{#ch16_1_148}"
    th "Well, I wasn't expecting it anyway…{#ch16_1_149}"
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16_k_027"
    k "I was thinking lightly, but this could be a serious problem…{#ch16_1_150}"
    th "Yeah, that's right…{#ch16_1_151}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    th "The problem of the end of the world… whether we can keep traveling like this…{#ch16_1_152}"
    th "We've been traveling a long time. It might be time to think seriously…{#ch16_1_153}"
    stop sound
    stop music fadeout 2.0
    $ show_sprites(None)  # [SPRITE allchar hide]

    # part boundary 16_1 -> 16_2 (scene 0192 `→ next scene 193`; scene-end hideall/crossfade not ported)
    jump ch16_2

    return
