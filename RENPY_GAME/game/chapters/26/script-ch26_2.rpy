# ============================================================
# Chapter 26, part 2 - script-ch26_2.rpy
# JA canon: chapter_26_scenes0286-0291.txt, scenes 0290-0291 = 64+11 = 75 voices.
# label ch26_2; return (end of chapter). JA verbatim from events_full.
# Sympathy: 0290 sel1_1(kiss) riz+10+tndl+80, sel1_2(hypnosis) riz-10+tndl-80, sel1_3 none.
# TITLE card per scene = chapter-title artifact (not ported, same as ch25).

label ch26_2:

    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb03"
    $ fade_fx("flblack")
    $ show_sprites("サイト_基本服_悲しみ_poseA_center")
    th "Phew, I think we got through this time too.{#ch26_2_t001}"
    th "Right, what about Louise's memories!?{#ch26_2_t002}"
    $ show_sprites("サイト_基本服_悲しみ_poseA_center")
    voice "ch26.2_s_001"
    s "Louise!{#ch26_2_001}"
    $ show_sprites("サイト hide")
    $ show_sprites("ルイズ_基本服_笑い_poseA_center")
    voice "ch26.2_l_001"
    l "Ah, welcome back. I'm glad you returned safely!{#ch26_2_002}"
    $ show_sprites("サイト_right")
    voice "ch26.2_s_002"
    s "Did you…… remember anything?{#ch26_2_003}"
    $ show_sprites("ルイズ_沈黙")
    voice "ch26.2_l_002"
    l "‥‥‥‥。{#ch26_2_004}"
    $ show_sprites("サイト_悲しみ")
    voice "ch26.2_s_003"
    s "I see…… As I thought, it's not that easy……{#ch26_2_005}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch26.2_l_003"
    l "I'm sorry……{#ch26_2_006}"
    $ show_sprites("サイト_平常")
    voice "ch26.2_s_004"
    s "That's not something you should apologize for. Don't make that sad face.{#ch26_2_007}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch26.2_l_004"
    l "But……{#ch26_2_008}"
    th "Fool, I am! Louise is suffering too, and I'm making her even more depressed!{#ch26_2_t003}"
    th "At times like these, I need bright topics. Bright topics, bright topics…… That's it!!{#ch26_2_t004}"
    voice "ch26.2_s_005"
    s "Ah, that's it!{#ch26_2_009}"
    $ show_sprites("ルイズ_驚き")
    voice "ch26.2_l_005"
    l "Wh-what's wrong!?{#ch26_2_010}"
    $ show_sprites("サイト_笑い")
    voice "ch26.2_s_006"
    s "In the manga from my world, if you hit someone on the head with a hammer, their memories come back!{#ch26_2_011}"
    $ show_sprites("ルイズ_驚き")
    voice "ch26.2_l_006"
    l "Wh-what!?{#ch26_2_012}"
    $ show_sprites("サイト_照れ")
    voice "ch26.2_s_007"
    s "Want to try? Just kidding. Hahaha.{#ch26_2_013}"
    $ show_sprites("ルイズ_怒り")
    voice "ch26.2_l_007"
    l "I don't want that!{#ch26_2_014}"
    $ show_sprites("サイト_平常")
    voice "ch26.2_s_008"
    s "You really can't?{#ch26_2_015}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch26.2_l_008"
    l "Of course…… Don't be mean like that.{#ch26_2_016}"
    $ show_sprites("サイト_笑い")
    voice "ch26.2_s_009"
    s "Then……{#ch26_2_017}"
    menu:
        "How about a kiss{#ch26_2_e01}":
            $ show_sprites("サイト_笑い")
            voice "ch26.2_s_010"
            s "Then, how about I just give you a kiss!?{#ch26_2_018}"
            stop music fadeout 0.5
            play music "bgm28"
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            $ show_sprites("ルイズ_驚き")
            voice "ch26.2_l_009"
            l "Wh-what!? How did that follow!?{#ch26_2_019}"
            $ show_sprites("サイト_平常")
            voice "ch26.2_s_011"
            s "Well, I thought the bigger the shock, the better.{#ch26_2_020}"
            $ show_sprites("ルイズ_困り")
            voice "ch26.2_l_010"
            l "No, um, that is…… I'm not prepared for that, and I'm troubled when you come closer.{#ch26_2_021}"
            $ show_sprites("サイト_笑い")
            voice "ch26.2_s_012"
            s "Well, this is also a medical procedure.{#ch26_2_022}"
            th "……This is bad, I can't stop. Normally Louise would slap me and that would be the end……{#ch26_2_t005}"
            th "If this continues, I'll just kiss her! Damn, comedy duos are difficult!{#ch26_2_t006}"
            stop music fadeout 0.5
            $ shake_fx()
            voice "ch26.2_s_013"
            s "Huh?{#ch26_2_023}"
            jump ch26_2_0290_join
        "Maybe hypnosis{#ch26_2_e02}":
            $ show_sprites("サイト_笑い")
            voice "ch26.2_s_014"
            s "Then, that is, the only thing left is hypnosis.{#ch26_2_024}"
            $ show_sprites("ルイズ_驚き")
            voice "ch26.2_l_011"
            l "Hypnosis? What is that?{#ch26_2_025}"
            $ show_sprites("サイト_平常")
            voice "ch26.2_s_015"
            s "Well, you know, if I go munya munya, I can put people to sleep. And then I can control them.{#ch26_2_026}"
            $ show_sprites("ルイズ_疑念")
            voice "ch26.2_l_012"
            l "Is that magic?{#ch26_2_027}"
            $ show_sprites("サイト_笑い")
            voice "ch26.2_s_016"
            s "It's not exactly like that…… But it's amazing, hypnosis is.{#ch26_2_028}"
            $ show_sprites("ルイズ_疑念")
            voice "ch26.2_l_013"
            l "Amazing……?{#ch26_2_029}"
            $ show_sprites("サイト_笑い")
            voice "ch26.2_s_017"
            s "Yeah. You can make them believe they're a cat.{#ch26_2_030}"
            voice "ch26.2_s_018"
            s "So, if I tell them to be a dog, they become a dog.{#ch26_2_031}"
            voice "ch26.2_s_019"
            s "……A dog, huh. That sounds interesting.{#ch26_2_032}"
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            $ show_sprites("ルイズ_怒り")
            voice "ch26.2_l_014"
            l "It's not interesting at all!{#ch26_2_033}"
            $ show_sprites("サイト_照れ")
            voice "ch26.2_s_020"
            s "Now, now, don't say that.{#ch26_2_034}"
            $ show_sprites("ルイズ_驚き")
            voice "ch26.2_l_015"
            l "……!{#ch26_2_035}"
            stop music fadeout 0.5
            jump ch26_2_0290_join
        "Show the secret thing{#ch26_2_e03}":
            th "No choice, I have to bring out the secret thing.{#ch26_2_t007}"
            $ show_sprites("サイト_笑い")
            voice "ch26.2_s_021"
            s "Come to think of it, the other day when I was doing laundry and looking at your things, I found this.{#ch26_2_036}"
            $ show_sprites("ルイズ_驚き")
            voice "ch26.2_l_016"
            l "Wh-what is it?{#ch26_2_037}"
            voice "ch26.2_l_017"
            l "A headband? With cat ears?{#ch26_2_038}"
            $ show_sprites("サイト_笑い")
            voice "ch26.2_s_022"
            s "Yeah. Put this on, and you said, didn't you?{#ch26_2_039}"
            voice "ch26.2_s_023"
            s "'Kyo kyo kyo, today you are the master's nyaaan!'{#ch26_2_040}"
            stop music fadeout 0.5
            play music "bgm28"
            $ show_sprites("ルイズ_照れ")
            voice "ch26.2_l_018"
            l "Th-that's a lie! I could never say such embarrassing things!{#ch26_2_041}"
            $ show_sprites("サイト_笑い")
            voice "ch26.2_s_024"
            s "No, you did say it.{#ch26_2_042}"
            $ show_sprites("ルイズ_困り")
            voice "ch26.2_l_019"
            l "U-uhh……!{#ch26_2_043}"
            stop music fadeout 0.5
    label ch26_2_0290_join:
    stop music fadeout 0.0
    play music "bgmb02"
    $ show_sprites("ルイズ_照れ")
    voice "ch26.2_l_020"
    l "I am Louise-Francoise Le Blanche de la Valiere, the third daughter of the Valiere family!{#ch26_2_044}"
    voice "ch26.2_l_021"
    l "There's no way!{#ch26_2_045}"
    $ show_sprites("サイト_驚き")
    voice "ch26.2_s_025"
    s "Huh?{#ch26_2_046}"
    $ show_sprites("ルイズ_怒り")
    voice "ch26.2_l_022"
    l "What's with that face!{#ch26_2_047}"
    $ show_sprites("サイト_悲しみ")
    voice "ch26.2_s_026"
    s "No, Louise…… your na…… just now, your name……{#ch26_2_048}"
    $ show_sprites("ルイズ_驚き")
    voice "ch26.2_l_023"
    l "Eh……? Ah……{#ch26_2_049}"
    $ show_sprites("サイト_笑い")
    voice "ch26.2_s_027"
    s "Did you remember it, your own name! Say it again!{#ch26_2_050}"
    $ show_sprites("ルイズ_笑い")
    voice "ch26.2_l_024"
    l "I am Louise-Francoise Le Blanche de la Valiere…… That's right, Louise, Louise!{#ch26_2_051}"
    $ show_sprites("サイト_笑い")
    voice "ch26.2_s_028"
    s "Yay! That's great, Louise!{#ch26_2_052}"
    th "And moreover, she's back to her bold personality. This is a great step forward!{#ch26_2_t008}"
    th "No, I don't want her to punish me right now or anything like that! Uh-huh.{#ch26_2_t009}"
    $ show_sprites("ルイズ_照れ")
    $ shake_fx()
    voice "ch26.2_l_025"
    l "Kyaa! Don't just suddenly hug me! It's embarrassing!{#ch26_2_053}"
    $ show_sprites("サイト_笑い")
    voice "ch26.2_s_029"
    s "Ah, sorry, I was so happy that I just did! Anyway, that's really good!{#ch26_2_054}"
    $ show_sprites("ルイズ_困り")
    voice "ch26.2_l_026"
    l "Um…… But, I still don't know about you, Saito……{#ch26_2_055}"
    $ show_sprites("サイト_笑い")
    voice "ch26.2_s_030"
    s "It's fine, even so! It's enough just to know that we can recover your memories now!{#ch26_2_056}"
    $ show_sprites("ルイズ_笑い")
    voice "ch26.2_l_027"
    l "Yeah……{#ch26_2_057}"
    voice "ch26.2_l_028"
    l "……Hey? But, why do you do that much for me?{#ch26_2_058}"
    $ show_sprites("サイト_照れ")
    voice "ch26.2_s_031"
    s "Ah, that is……{#ch26_2_059}"
    $ show_sprites("ルイズ_疑念")
    voice "ch26.2_l_029"
    l "That?{#ch26_2_060}"
    $ show_sprites("サイト_笑い")
    voice "ch26.2_s_032"
    s "I won't say now. I'll tell you when you remember everything.{#ch26_2_061}"
    $ show_sprites("ルイズ_怒り")
    voice "ch26.2_l_030"
    l "Eh? That's unfair, unfair, unfair!{#ch26_2_062}"
    $ show_sprites("サイト_笑い")
    voice "ch26.2_s_033"
    s "Hahaha. So, hurry up and remember everything. Okay?{#ch26_2_063}"
    $ show_sprites("ルイズ_笑い")
    voice "ch26.2_l_031"
    l "Yeah……{#ch26_2_064}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb21"
    $ fade_fx("flblack")
    $ show_sprites("リーヴル_基本服_平常_poseA_center")
    voice "ch26.2_riv_001"
    riv "I have fulfilled my role.{#ch26_2_065}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("ダンプリメ_基本服_笑い_poseA_center")
    voice "ch26.2_unk_001"
    unk "Now, now, good work. Thanks to you, I was saved a great deal.{#ch26_2_066}"
    $ show_sprites("リーヴル_沈黙")
    voice "ch26.2_riv_002"
    riv "‥‥‥‥。{#ch26_2_067}"
    $ show_sprites("ダンプリメ_驚き")
    voice "ch26.2_unk_002"
    unk "Oh? What's with that face? Could you be angry?{#ch26_2_068}"
    $ show_sprites("リーヴル_沈黙")
    voice "ch26.2_riv_003"
    riv "……I was born that way.{#ch26_2_069}"
    $ show_sprites("ダンプリメ_笑い")
    voice "ch26.2_unk_003"
    unk "Hahaha! An unhappy upbringing seems to show on one's face too.{#ch26_2_070}"
    $ show_sprites("リーヴル_沈黙")
    voice "ch26.2_riv_004"
    riv "‥‥‥‥。{#ch26_2_071}"
    $ show_sprites("ダンプリメ_平常")
    voice "ch26.2_unk_004"
    unk "Now, now, forgive me. To say such things about a girl's unhappy upbringing…… That's the height of rudeness.{#ch26_2_072}"
    voice "ch26.2_unk_005"
    unk "It's fine. You kept your promise. I'll keep mine too, so rest easy.{#ch26_2_073}"
    voice "ch26.2_unk_006"
    unk "Two thousand years. The day has finally come when I can fulfill my purpose.{#ch26_2_074}"
    $ show_sprites("リーヴル_沈黙")
    voice "ch26.2_riv_005"
    riv "‥‥‥‥。{#ch26_2_075}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    return
