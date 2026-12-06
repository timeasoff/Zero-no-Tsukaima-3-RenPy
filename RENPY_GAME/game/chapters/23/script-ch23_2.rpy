# ============================================================
# Chapter 23, part 2 — script-ch23_2.rpy (final part)
# JA canon: chapter_23_scenes0267-0272.txt, scenes 0269+0270+0271+0272 = 2+2+36+39 = 79 voices.
# label ch23_2; menu in 0272; END -> return PROVISIONAL. JA verbatim from events_full.
# Sympathy 0272: sel1_1 tndl-60; sel1_2 none; sel1_3 tndl+60.
# ============================================================

label ch23_2:

    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb27"
    $ show_sprites("リーヴル 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 ポーズＡ 悲しみ 右")
    voice "ch23.2_riv_001"
    riv "Then let's begin. Saito, please choose a book.{#ch23_2_001}"
    voice "ch23.2_s_001"
    s "……I understand.{#ch23_2_002}"
    th "I don't know what will happen, but this is all I can do now.{#ch23_2_t001}"
    th "I slowly reached toward one of the books.{#ch23_2_t002}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb02"
    $ show_sprites("リーヴル 基本服 平常 中央 ポーズＢ")
    voice "ch23.2_riv_002"
    riv "This book, then? Very well.{#ch23_2_003}"
    voice "ch23.2_riv_003"
    riv "Then, everyone—have a good journey.{#ch23_2_004}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    # [MOVIE movie(3)] not ported (no video file)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb27"
    $ show_sprites("リーヴル 基本服 平常 ポーズＢ 左")
    $ show_sprites("サイト 基本服 平常 ポーズＡ 右")
    voice "ch23.2_riv_004"
    riv "Welcome back. How was it?{#ch23_2_005}"
    voice "ch23.2_s_002"
    s "Ah, it seems to have gone well somehow.{#ch23_2_006}"
    $ show_sprites("リーヴル ポーズＡ 笑い")
    voice "ch23.2_riv_005"
    riv "That's…… good to hear.{#ch23_2_007}"
    $ show_sprites("サイト 呆れ")
    th "She still knows something, doesn't she?{#ch23_2_t003}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch23.2_s_003"
    s "Say, Rivel. You've been hiding something from us……{#ch23_2_008}"
    $ show_sprites(None)
    $ show_sprites("テクスト 基本服 ポーズＡ 怒り 左")
    voice "ch23.2_tex_001"
    tex "Saito! Lady Louise has woken up!{#ch23_2_009}"
    $ show_sprites("サイト 笑い")
    voice "ch23.2_s_004"
    s "Really!?{#ch23_2_010}"
    $ show_sprites(None)
    $ show_sprites("デルフリンガー 基本服 ポーズＡ 笑い 左")
    voice "ch23.2_df_001"
    df "Well done, partner!{#ch23_2_011}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 悲しみ 左")
    voice "ch23.2_tex_002"
    tex "It's true. But……{#ch23_2_012}"
    $ show_sprites("サイト 悲しみ")
    voice "ch23.2_s_005"
    s "But what?{#ch23_2_013}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    th "・　・　・{#ch23_2_t900}"
    $ fade_fx("flblack", hide=True)
    play music "bgmb21"
    $ fade_fx("ev03", type="cg")
    $ show_sprites("サイト 基本服 ポーズＡ")
    voice "ch23.2_s_006"
    s "Louise!{#ch23_2_014}"
    voice "ch23.2_l_001"
    l "‥‥‥‥。{#ch23_2_015}"
    voice "ch23.2_s_007"
    s "Louise, thank goodness…… You finally woke up!{#ch23_2_016}"
    voice "ch23.2_l_002"
    l "……Mm.{#ch23_2_017}"
    voice "ch23.2_l_003"
    l "Who…… are you?{#ch23_2_018}"
    voice "ch23.2_s_008"
    s "Eh? What are you saying? It's me! I'm Saito, your familiar!{#ch23_2_019}"
    voice "ch23.2_s_009"
    s "Are you all right? Pull yourself together, mistress!{#ch23_2_020}"
    voice "ch23.2_l_004"
    l "M-mistress……? Is that my name?{#ch23_2_021}"
    voice "ch23.2_s_010"
    s "Hey, stop fooling around! We were worried sick while you were asleep!?{#ch23_2_022}"
    voice "ch23.2_l_005"
    l "I-I'm sorry…… But I really don't understand……{#ch23_2_023}"
    voice "ch23.2_l_006"
    l "My name, and what kind of person I was……{#ch23_2_024}"
    voice "ch23.2_l_007"
    l "And who you are, too……{#ch23_2_025}"
    th "She's frightened…… Louise is……{#ch23_2_t004}"
    voice "ch23.2_s_011"
    s "What the hell……{#ch23_2_026}"
    voice "ch23.2_l_008"
    l "But why do you worry about me?{#ch23_2_027}"
    voice "ch23.2_s_012"
    s "……Louise! Snap out of it! Or are you teasing me? Come back to your usual self!{#ch23_2_028}"
    voice "ch23.2_l_009"
    l "Kyaa! Stop it!{#ch23_2_029}"
    $ fade_fx("flblack")
    $ show_sprites("サイト 基本服 ポーズＡ 怒り 左")
    $ show_sprites("デルフリンガー 基本服 ポーズＡ 怒り 右")
    voice "ch23.2_df_002"
    df "Calm down, partner! She doesn't look like she's teasing you!{#ch23_2_030}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch23.2_s_013"
    s "Then what is this!?{#ch23_2_031}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 呆れ 右")
    voice "ch23.2_tex_003"
    tex "Derf is right, Saito.{#ch23_2_032}"
    voice "ch23.2_s_014"
    s "Texte!{#ch23_2_033}"
    voice "ch23.2_tex_004"
    tex "She means no harm. Forgive her.{#ch23_2_034}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch23.2_s_015"
    s "What's going on!? We finished several Old Books—wasn't Louise supposed to be back to normal!?{#ch23_2_035}"
    $ show_sprites("テクスト 悲しみ")
    voice "ch23.2_tex_005"
    tex "About that…… Say, shall we go to the tavern?{#ch23_2_036}"
    $ show_sprites("サイト hide")
    $ show_sprites("デルフリンガー 出 平常 左")
    voice "ch23.2_df_003"
    df "My, my. So this is a story you can't tell here?{#ch23_2_037}"
    voice "ch23.2_tex_006"
    tex "Well, partly. I called a maid to look after Lady Louise.{#ch23_2_038}"
    $ show_sprites("テクスト 呆れ")
    voice "ch23.2_tex_007"
    tex "Let's go to the tavern at once. The sooner we talk, the better.{#ch23_2_039}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 呆れ 中央 ポーズＢ")
    voice "ch23.2_s_016"
    s "……I understand.{#ch23_2_040}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb26"
    $ show_sprites("テクスト 基本服 ポーズＡ 笑い 左")
    $ show_sprites("サイト 基本服 ポーズＡ 悲しみ 右")
    voice "ch23.2_tex_008"
    tex "Wine, a bottle. Ah, this boy is paying.{#ch23_2_041}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch23.2_s_017"
    s "Paying!? I mean, this is no time to be drinking!{#ch23_2_042}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch23.2_s_018"
    s "We finished several books—wasn't Louise supposed to return to normal!? Why doesn't she recognize me!{#ch23_2_043}"
    $ show_sprites("テクスト 平常")
    voice "ch23.2_tex_009"
    tex "Calm down, Saito. Regarding Lady Louise, this is expected, in a sense.{#ch23_2_044}"
    $ show_sprites("サイト 呆れ")
    voice "ch23.2_s_019"
    s "That's expected!?{#ch23_2_045}"
    voice "ch23.2_tex_010"
    tex "Think about it. We didn't finish every Old Book that absorbed her magic.{#ch23_2_046}"
    voice "ch23.2_tex_011"
    tex "Her power isn't fully back yet. Just waking up is quite something.{#ch23_2_047}"
    voice "ch23.2_tex_012"
    tex "The greater her original power, the greater the backlash from losing it.{#ch23_2_048}"
    $ show_sprites("サイト 悲しみ")
    voice "ch23.2_s_020"
    s "……So I have to keep doing this?{#ch23_2_049}"
    $ show_sprites("テクスト 呆れ")
    voice "ch23.2_tex_013"
    tex "Don't want to?{#ch23_2_050}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch23.2_s_021"
    s "I'll do anything to save Louise. But…… no offense, your master, Rivel……{#ch23_2_051}"
    $ show_sprites("テクスト 悲しみ")
    voice "ch23.2_tex_014"
    tex "That's what I wanted to talk about today—my master. Didn't I say I'd investigate too?{#ch23_2_052}"
    $ show_sprites("テクスト 照れ")
    voice "ch23.2_tex_015"
    tex "Not that the blue-haired lady is crazy about me or anything.{#ch23_2_053}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch23.2_s_022"
    s "……I see. So what happened?{#ch23_2_054}"
    $ show_sprites("テクスト 平常")
    voice "ch23.2_tex_016"
    tex "While you were inside the book, it seems she met someone else.{#ch23_2_055}"
    $ show_sprites("サイト 呆れ")
    voice "ch23.2_s_023"
    s "Who?{#ch23_2_056}"
    $ show_sprites("テクスト 悲しみ")
    voice "ch23.2_tex_017"
    tex "I don't know, and I couldn't quite hear the conversation.{#ch23_2_057}"
    voice "ch23.2_tex_018"
    tex "It might just be a librarian—but I've seen them come several times.{#ch23_2_058}"
    voice "ch23.2_tex_019"
    tex "They might be connected to this incident somehow.{#ch23_2_059}"
    $ show_sprites(None)
    $ show_sprites("デルフリンガー 基本服 平常 ポーズＡ 右")
    voice "ch23.2_df_004"
    df "Well, that's all we can say for now, I suppose.{#ch23_2_060}"
    voice "ch23.2_tex_020"
    tex "Yes. We need more information. So, Saito—I have a favor to ask.{#ch23_2_061}"
    menu:
        "I want to keep my chastity{#ch23_2_c01}":
            $ show_sprites(None)
            $ show_sprites("サイト 出 ポーズＡ 怒り 右")
            voice "ch23.2_s_024"
            s "No way! First a man—and a penguin at that! Spare me!{#ch23_2_062}"
            voice "ch23.2_tex_021"
            tex "No, I don't go for men. That's not what I wanted to ask.{#ch23_2_063}"
            $ show_sprites("サイト 平常")
            $ tndl(-60)
            voice "ch23.2_s_025"
            s "I get it. You want me to keep going into the books, right?{#ch23_2_064}"
            jump ch23_2_0272_join
    menu:
        "No money{#ch23_2_c02}":
            $ show_sprites(None)
            $ show_sprites("サイト 出 ポーズＡ 悲しみ 右")
            voice "ch23.2_s_026"
            s "Look, sorry, but I've got no money.{#ch23_2_065}"
            $ show_sprites("テクスト 平常")
            voice "ch23.2_tex_022"
            tex "I know. You don't exactly look like you carry money, do you?{#ch23_2_066}"
            $ show_sprites("サイト 怒り")
            voice "ch23.2_s_027"
            s "Oh, if you know, then cancel the bottle!!{#ch23_2_067}"
            $ show_sprites("テクスト 悲しみ")
            voice "ch23.2_tex_023"
            tex "Could you not……? That's not what I meant……{#ch23_2_068}"
            $ show_sprites("サイト 平常")
            th "I get it. You want me to keep going into the books, right?{#ch23_2_t005}"
            jump ch23_2_0272_join
    menu:
        "You want me to enter the book, don't you?{#ch23_2_c03}":
            $ show_sprites(None)
            $ show_sprites("サイト 出 平常 ポーズＡ 右")
            $ tndl(60)
            voice "ch23.2_s_028"
            s "You want me to keep entering the book, don't you?{#ch23_2_069}"
            $ show_sprites("テクスト 平常")
            voice "ch23.2_tex_024"
            tex "Exactly.{#ch23_2_070}"
            voice "ch23.2_tex_025"
            tex "From what we've seen, there's no other way to restore Lady Louise.{#ch23_2_071}"
            voice "ch23.2_tex_026"
            tex "Meanwhile, I'll continue my investigation.{#ch23_2_072}"
            $ show_sprites("サイト ポーズＢ 悲しみ")
            voice "ch23.2_s_029"
            s "……I understand. Still, we both have it rough with our mistresses, don't we?{#ch23_2_073}"
            $ show_sprites("テクスト 笑い")
            voice "ch23.2_tex_027"
            tex "But that's what makes it good. Don't you agree?{#ch23_2_074}"
            jump ch23_2_0272_join
    label ch23_2_0272_join:
    $ show_sprites("サイト ポーズＡ 笑い")
    voice "ch23.2_s_030"
    s "Heh, well, yeah. All right, now that that's settled—let's eat something!{#ch23_2_075}"
    $ show_sprites("テクスト 笑い")
    voice "ch23.2_tex_028"
    tex "Ah, this place is known for its grilled dishes.{#ch23_2_076}"
    voice "ch23.2_s_031"
    s "Huh.{#ch23_2_077}"
    voice "ch23.2_tex_029"
    tex "Like poultry dishes, for instance.{#ch23_2_078}"
    voice "ch23.2_s_032"
    s "Why would you come to a place like that!?{#ch23_2_079}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    # scene: title card + [COFFEE] -> $ pause(1.0), PROVISIONAL
    $ pause(1.0)
    th "・　・　・{#ch23_2_t901}"
    return  # END CHAPTER 23 — PROVISIONAL
