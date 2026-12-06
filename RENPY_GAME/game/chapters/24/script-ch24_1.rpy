# ============================================================
# Chapter 24 — script-ch24_1.rpy (single part, 95 voices)
# JA canon: chapter_24_scenes0273-0277.txt, scenes 0273+0274+0275+0276+0277 = 37+49+7+2+0 = 95 voices.
# label ch24; menu in 0274; END -> return PROVISIONAL. JA verbatim from events_full.
# Sympathy 0274: sel1_1 none; sel1_2 tndl-60; sel1_3 tndl+60.
# ============================================================

label ch24:

    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb02"
    $ fade_fx("ev00", type="cg")
    $ show_sprites("シエスタ 基本服 出 平常 ポーズＡ")
    voice "ch24_si_001"
    si "Mmnya…… I must be tired from nursing Miss Vallière.{#ch24_001}"
    voice "ch24_si_002"
    si "I overslept. If I don't hurry, Saito-san will have a hard time alone.{#ch24_002}"
    voice "ch24_si_003"
    si "Good morning, Saito-san, Miss Vallière. How are you feeling……?{#ch24_003}"
    voice "ch24_l_001"
    l "A-um……! Stop! Give me back my clothes!{#ch24_004}"
    voice "ch24_s_001"
    s "Why!? You always tell me to do your laundry, don't you!{#ch24_005}"
    voice "ch24_l_002"
    l "I can wash my own things!{#ch24_006}"
    voice "ch24_l_003"
    l "B-besides…… having a man wash them is…… really embarrassing.{#ch24_007}"
    voice "ch24_s_002"
    s "Ah, underwear? True, lately you stopped letting me wash them, but before, you always did, didn't you?{#ch24_008}"
    voice "ch24_l_004"
    l "Eeh!? I-I did such a thing!? To you!?{#ch24_009}"
    th "Wait—this could be a good chance.{#ch24_t001}"
    th "If I make Louise angry here, she'll say the usual—punishment!{#ch24_t002}"
    th "While she's whipping me with the crop, maybe my memory will come back?{#ch24_t003}"
    th "That's it—the thing that happens in manga all the time! In a pinch, rely on manga knowledge—that's the rule!{#ch24_t004}"
    th "All right, I'll deliberately……{#ch24_t005}"
    th "I should say—it's not that I want to be punished. No, really……{#ch24_t006}"
    th "Wait, who am I making excuses to?{#ch24_t007}"
    voice "ch24_s_003"
    s "What are you on about now……{#ch24_010}"
    th "Well, anyway—operation \"cut the bone, sever the flesh\" begins! ……Though something feels off about that.{#ch24_t008}"
    th "It came! \"Stupid dog\" came! Thank you, god of Japanese manga!{#ch24_t009}"
    th "Eh?{#ch24_t010}"
    voice "ch24_l_005"
    l "Ah, that didn't work……{#ch24_011}"
    th "I guess not……{#ch24_t011}"
    voice "ch24_s_004"
    s "S-so what if……? Ah, you know all about my clothes—the types, the sizes, everything……{#ch24_012}"
    voice "ch24_s_005"
    s "That's not quite……{#ch24_013}"
    voice "ch24_l_006"
    l "W-well, of course! From color to pattern—I know even the sizes, all of it.{#ch24_014}"
    voice "ch24_l_007"
    l "W-what!? Th-th-th-th——!{#ch24_015}"
    voice "ch24_l_008"
    l "That I let you do such a thing! How embarrassing!{#ch24_016}"
    voice "ch24_l_009"
    l "I'm truly sorry. That my past self forced this on you……{#ch24_017}"
    voice "ch24_tex_001"
    tex "Apologizing now doesn't fix it—but you must have hated it too, didn't you? I'm sorry.{#ch24_018}"
    voice "ch24_tex_002"
    tex "Think about it. We didn't finish every Old Book that absorbed her magic.{#ch24_019}"
    voice "ch24_tex_003"
    tex "Her power isn't fully back yet. Waking up is enough of a miracle.{#ch24_020}"
    voice "ch24_tex_004"
    tex "The greater her original magic, the greater the backlash from losing it.{#ch24_021}"
    voice "ch24_si_004"
    si "While you were inside the book, it seems she met someone else.{#ch24_022}"
    voice "ch24_s_006"
    s "Saito-san……{#ch24_023}"
    voice "ch24_si_005"
    si "Siesta…… Sorry, could you watch over Louise?{#ch24_024}"
    voice "ch24_s_007"
    s "Ah, yes, that's fine—but where are you going, Saito-san?{#ch24_025}"
    voice "ch24_si_006"
    si "To talk with Rivel.{#ch24_026}"
    voice "ch24_l_010"
    l "Ah, Saito-san!? ……He left.{#ch24_027}"
    voice "ch24_si_007"
    si "Good morning, Siesta.{#ch24_028}"
    voice "ch24_l_011"
    l "Good morn——!? Haah…… What has happened to you, Miss Vallière……?{#ch24_029}"
    voice "ch24_si_008"
    si "……I'm sorry.{#ch24_030}"
    voice "ch24_l_012"
    l "Eh?{#ch24_031}"
    voice "ch24_l_013"
    l "Apparently, my losing my memories makes everyone sad.{#ch24_032}"
    voice "ch24_l_014"
    l "And everyone still shows me a smile. That's what hurts the most……{#ch24_033}"
    voice "ch24_l_015"
    l "That I remember nothing about the people who worried about me so……{#ch24_034}"
    voice "ch24_l_016"
    l "Especially that Sai—to…… was it?{#ch24_035}"
    voice "ch24_si_009"
    si "The sight of his sad face is the hardest……{#ch24_036}"
    voice "ch24_si_010"
    si "Miss Vallière, it's all right! Saito-san will surely—surely restore your memories!{#ch24_037}"
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb11"
    $ show_sprites("リーヴル 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 ポーズＡ 悲しみ 右")
    voice "ch24_s_008"
    s "Rivel!{#ch24_038}"
    voice "ch24_riv_001"
    riv "Oh, Saito—what is it? The next book isn't ready yet.{#ch24_039}"
    voice "ch24_s_009"
    s "I need to talk.{#ch24_040}"
    voice "ch24_riv_002"
    riv "With me? Very well. I'll listen. What is it about?{#ch24_041}"
    voice "ch24_s_010"
    s "Um……{#ch24_042}"
    th "……How should I put this?{#ch24_t012}"
    menu:
        "What are you plotting?{#ch24_c01}":
            $ flash_fx("flwhite")
            $ show_sprites("リーヴル 基本服 ポーズＡ 呆れ 左")
            $ show_sprites("サイト 基本服 ポーズＡ 怒り 右")
            $ flash_fx("flwhite", hide=True)
            play music "bgmb20"
            voice "ch24_s_011"
            s "What are you plotting? What do you intend to do to Louise?{#ch24_043}"
            $ show_sprites("リーヴル ポーズＢ 悲しみ")
            voice "ch24_riv_003"
            riv "……Louise was in the way. As long as she's here, you won't become mine……{#ch24_044}"
            $ show_sprites("サイト 呆れ")
            voice "ch24_s_012"
            s "Rivel? What on earth do you mean?{#ch24_045}"
            $ show_sprites("リーヴル 照れ ポーズＡ")
            voice "ch24_riv_004"
            riv "From the moment I first saw you at the castle, I…… I……{#ch24_046}"
            $ show_sprites("サイト 笑い")
            voice "ch24_s_013"
            s "So that's it! Fine—come here, jump into my arms!{#ch24_047}"
            voice "ch24_riv_005"
            riv "Saito-san!{#ch24_048}"
            $ flash_fx("flwhite")
            $ show_sprites("リーヴル 基本服 ポーズＡ 呆れ 左")
            $ show_sprites("サイト 基本服 ポーズＡ 怒り 右")
            $ flash_fx("flwhite", hide=True)
            play music "bgmb18"
            th "Like hell! This daydream is too long!{#ch24_t013}"
            th "Well, for now. If I asked outright, she wouldn't tell the truth……{#ch24_t014}"
            $ show_sprites("サイト 呆れ")
            $ show_sprites("リーヴル 平常")
            jump ch24_0274_join
    menu:
        "Start with a softer topic{#ch24_c02}":
            $ show_sprites("サイト 呆れ ポーズＢ")
            th "Better than plunging in—I should get her to open up with a softer topic.{#ch24_t015}"
            $ tndl(-60)
            $ show_sprites("サイト 平常")
            voice "ch24_s_014"
            s "Rivel.{#ch24_049}"
            $ show_sprites("リーヴル 平常")
            voice "ch24_riv_006"
            riv "Yes.{#ch24_050}"
            $ show_sprites("サイト 照れ ポーズＡ")
            voice "ch24_s_015"
            s "Um…… so, your three sizes?{#ch24_051}"
            $ show_sprites("サイト 怒り")
            th "Ah, that's right—I'm an idiot. What about that was a soft topic!{#ch24_t016}"
            $ show_sprites("リーヴル 怒り ポーズＢ")
            voice "ch24_riv_007"
            riv "Three sizes…… What does that have to do with the book?{#ch24_052}"
            $ show_sprites("サイト 平常")
            voice "ch24_s_016"
            s "Aaaaah, sorry, I was joking! Don't be so angry!{#ch24_053}"
            $ show_sprites("リーヴル 疑念")
            voice "ch24_riv_008"
            riv "Is that all you wanted to ask? If not……{#ch24_054}"
            $ show_sprites("リーヴル 平常 ポーズＡ")
            jump ch24_0274_join
    menu:
        "Who is she meeting?{#ch24_c03}":
            $ show_sprites("サイト 呆れ ポーズＢ")
            th "Wait. How do I know Rivel is meeting someone?{#ch24_t017}"
            $ tndl(60)
            $ show_sprites("サイト 悲しみ")
            th "If I said it, Texte would be in a tight spot.{#ch24_t018}"
            $ show_sprites("サイト ポーズＡ 怒り")
            th "He's a penguin and a dirty old bird—but he's a fellow familiar, Texte is! He couldn't betray us.{#ch24_t019}"
            $ show_sprites("リーヴル ポーズＢ 悲しみ")
            voice "ch24_riv_009"
            riv "Saito-san?{#ch24_055}"
            $ show_sprites("サイト ポーズＡ 笑い")
            voice "ch24_s_017"
            s "Eh, ah, no, I mean…… is our comrade Texte well?{#ch24_056}"
            $ show_sprites("リーヴル 平常")
            voice "ch24_riv_010"
            riv "Eh? Yes. As always.{#ch24_057}"
            voice "ch24_riv_011"
            riv "Is that all you wanted to ask? If not……{#ch24_058}"
            voice "ch24_riv_012"
            riv "Then why not listen to my story, to pass the time? I was just looking for someone to talk to.{#ch24_059}"
            $ show_sprites("サイト 平常 ポーズＡ")
            th "This is the pattern where truth is mixed into the story!{#ch24_t020}"
            th "Rivel, who can't tell the truth with a hostage——if this story is the clue to solving the case……{#ch24_t021}"
            th "Wait, if it were only a story, we'd be saved…… No, that can't be.{#ch24_t022}"
            stop music fadeout 0.5
            $ show_sprites("リーヴル ポーズＢ 悲しみ")
            play music "bgmb24"
            voice "ch24_riv_013"
            riv "Long, long ago, there was a small—a truly small—kingdom.{#ch24_060}"
            voice "ch24_riv_014"
            riv "The queen who ruled it cared for her people, and the people loved their queen.{#ch24_061}"
            $ show_sprites("サイト ポーズＡ")
            th "A Halkeginia folktale?{#ch24_t023}"
            voice "ch24_riv_015"
            riv "The queen had a daughter. She cherished that princess dearly……{#ch24_062}"
            $ show_sprites("リーヴル 呆れ")
            voice "ch24_riv_016"
            riv "One day, the princess fell ill. Neither magic nor herbs worked—she only grew weaker.{#ch24_063}"
            voice "ch24_riv_017"
            riv "The queen, unable to bear it, went to a cave. There, her ancestors had sealed a demon.{#ch24_064}"
            voice "ch24_riv_018"
            riv "The queen broke the seal and said:{#ch24_065}"
            $ show_sprites("リーヴル ポーズＡ 悲しみ")
            voice "ch24_riv_019"
            riv "\"Cure my daughter's illness. I will give you my life in return, if you wish.\"{#ch24_066}"
            voice "ch24_riv_020"
            riv "But the demon answered: \"Your life is of no use to me.\"{#ch24_067}"
            voice "ch24_riv_021"
            riv "\"Instead, I will take what you hold most dear.\"{#ch24_068}"
            $ show_sprites("サイト 呆れ ポーズＢ")
            voice "ch24_s_018"
            s "Hah?{#ch24_069}"
            $ show_sprites("リーヴル 呆れ ポーズＢ")
            voice "ch24_riv_022"
            riv "The princess was cured, as the queen wished. Holding her healthy daughter, the queen rejoiced.{#ch24_070}"
            voice "ch24_riv_023"
            riv "But outside the castle where the queen was, the whole kingdom burned, and the people were taken by the demon one after another.{#ch24_071}"
            $ show_sprites("リーヴル 悲しみ")
            voice "ch24_riv_024"
            riv "Not only the kingdom—the countries surrounding it……{#ch24_072}"
            voice "ch24_riv_025"
            riv "Even nameless lands at the ends of the world were destroyed the same way.{#ch24_073}"
            voice "ch24_riv_026"
            riv "Watching this, the queen said to her daughter:{#ch24_074}"
            $ show_sprites("リーヴル ポーズＡ 笑い")
            voice "ch24_riv_027"
            riv "\"Oh, I am so glad your illness is cured!\"{#ch24_075}"
            $ show_sprites("リーヴル 呆れ")
            voice "ch24_riv_028"
            riv "And so the world died out—everyone but the queen and her daughter. ……The end.{#ch24_076}"
            stop music fadeout 0.5
            $ show_sprites("サイト ポーズＡ 悲しみ")
            play music "bgmb18"
            voice "ch24_s_019"
            s "……What a nasty story. Even as a made-up tale, that queen is far too selfish.{#ch24_077}"
            $ show_sprites("リーヴル 平常 ポーズＢ")
            voice "ch24_riv_029"
            riv "Is she? No one but the demon could cure her daughter, could they?{#ch24_078}"
            voice "ch24_riv_030"
            riv "If her daughter were saved, any price……{#ch24_079}"
            $ show_sprites("サイト 怒り")
            voice "ch24_s_020"
            s "T-that may be so, but dragging innocent people into it is wrong, isn't it?{#ch24_080}"
            voice "ch24_riv_031"
            riv "Others are others. Between a loved one and the world—there's no need for scales. Which is heavier is obvious.{#ch24_081}"
            $ show_sprites("リーヴル 悲しみ")
            voice "ch24_riv_032"
            riv "Without a loved one, the world means nothing……{#ch24_082}"
            $ show_sprites("サイト 呆れ ポーズＢ")
            voice "ch24_s_021"
            s "‥‥‥‥。{#ch24_083}"
            $ show_sprites("リーヴル 平常 ポーズＡ")
            voice "ch24_riv_033"
            riv "……I seem to have talked too much. The next book will be ready soon. Please prepare as well.{#ch24_084}"
            voice "ch24_riv_034"
            riv "……For the sake of someone dear.{#ch24_085}"
            $ show_sprites("サイト ポーズＡ")
            voice "ch24_s_022"
            s "‥‥‥‥。{#ch24_086}"
            jump ch24_0274_join
    label ch24_0274_join:
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb26"
    $ show_sprites("リーヴル 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 ポーズＡ 右")
    th "Having finished my preparations, I headed to the usual place for the ceremony.{#ch24_t024}"
    th "The princess, Tifa and the others were already gathered.{#ch24_t025}"
    th "Everyone was cooperating like this because they worried about Louise.{#ch24_t026}"
    th "But…… Rivel's words wouldn't leave my ears.{#ch24_t027}"
    th "I think it's wrong. And yet…… I can't deny it from the bottom of my heart.{#ch24_t028}"
    th "Even if Louise recovers by entering books like this, would that truly be a good thing……{#ch24_t029}"
    th "I kept going without ever knowing the answer.{#ch24_t030}"
    voice "ch24_riv_035"
    riv "Others are others. Between a loved one and the world——{#ch24_087}"
    voice "ch24_riv_036"
    riv "Without a loved one, the world means nothing……{#ch24_088}"
    voice "ch24_tf_001"
    tf "Saito-san? You seem low—are you all right?{#ch24_089}"
    voice "ch24_s_023"
    s "A, ah. I'm fine. Just a little tired.{#ch24_090}"
    voice "ch24_tf_002"
    tf "Well, if you say so……{#ch24_091}"
    voice "ch24_riv_037"
    riv "Then let's begin. Saito, please choose a book.{#ch24_092}"
    voice "ch24_s_024"
    s "……I understand.{#ch24_093}"
    th "I slowly reached out toward one of the books.{#ch24_t031}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb02"
    $ show_sprites("リーヴル 基本服 平常 中央 ポーズＢ")
    voice "ch24_riv_038"
    riv "This book, then? Very well.{#ch24_094}"
    voice "ch24_riv_039"
    riv "Then, everyone—have a good journey.{#ch24_095}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    # [MOVIE movie(3)] not ported (no video file)
    # scene 0277: title card + [COFFEE] -> $ pause(1.0), PROVISIONAL
    $ pause(1.0)
    th "・　・　・{#ch24_t900}"
    return  # END CHAPTER 24 — PROVISIONAL
