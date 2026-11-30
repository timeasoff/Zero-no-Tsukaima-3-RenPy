# RENPY_GAME/game/chapters/9/script-ch9_2.rpy
# Part 9_2: canonical JA source chapter_09_scenes0098-0111.txt lines 579-967
# (scenes 0104-0106 up to `→ next scene 106` = goto *sel_join; 95 voices).
# EN base written from JA. JA/RU pairs live in tl/. Overlay K=104..106.
# PROVISIONAL by AGENTS 6: sprite tags from source SET tokens (tagname +
# true flags except 出/消去/左/右/中/中央/tagname/nosync), symbolic BGM/SE
# names, no invented tK. Branch 2/3 and *sel_join continuation → part 9_3.

label ch9_2:

# ---- SCENE 0104 ----
    call overlay_screen("title", "The Girl I Met at the Ball{ch9_2_s01}") from _call_overlay_screen_104
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgm15")
    $ show_sprites("ルイズ 呆れ ポーズＢ 貴族服")
    $ show_sprites("サイト ポーズＡ 笑い 貴族服")
    voice "ch9.2_l_001"
    l "'My beloved'…? What are you thinking…?{ch9_2_n001}"
    $ show_sprites("サイト 呆れ")
    th "She thinks I'm creepy!? I have to talk my way out of this!{ch9_2_t001}"
    $ show_sprites("サイト 笑い")
    voice "ch9.2_s_001"
    s "Um… I wanted to see you so badly it just slipped out. Ha, ha ha…{ch9_2_n002}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch9.2_l_002"
    l "I see… Now that we've met, that's enough. Excuse me.{ch9_2_n003}"
    $ show_sprites(None)
    $ show_sprites("サイト 疑念")
    th "C-crap, did I put her in a bad mood!?{ch9_2_t002}"
    $ show_sprites("サイト 平常")
    voice "ch9.2_s_002"
    s "W-wait! You don't have to run off, do you?{ch9_2_n004}"
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites("サイト")
    voice "ch9.2_l_003"
    l "I'm not running away. I simply have no business with you.{ch9_2_n005}"
    th "No point in splitting hairs now. I'm going to lay my heart on the line!{ch9_2_t003}"
    $ show_sprites("サイト 怒り")
    voice "ch9.2_s_003"
    s "I have business with you!{ch9_2_n006}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch9.2_l_004"
    l "…Business?{ch9_2_n007}"
    $ show_sprites("サイト 平常")
    voice "ch9.2_s_004"
    s "I want you to tell me your name properly!{ch9_2_n008}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch9.2_l_005"
    l "You called me 'Louise' just now. You know my name, don't you?{ch9_2_n009}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch9.2_l_006"
    l "I don't think I need to introduce myself, though…{ch9_2_n010}"
    $ show_sprites("サイト 怒り")
    voice "ch9.2_s_005"
    s "That's not what I mean!{ch9_2_n011}"
    $ show_sprites("サイト 平常")
    voice "ch9.2_s_006"
    s "We introduce ourselves to each other, and only then do we become acquainted.{ch9_2_n012}"
    $ show_sprites("サイト 笑い")
    voice "ch9.2_s_007"
    s "That's the same for nobles and commoners alike, isn't it?{ch9_2_n013}"
    voice "ch9.2_l_007"
    l "……{ch9_2_n014}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch9.2_l_008"
    l "…I'm Louise.{ch9_2_n015}"
    $ show_sprites("サイト 平常")
    th "Thank goodness. If she'd gone home like that, I don't think I'd have recovered.{ch9_2_t004}"
    $ show_sprites("サイト 笑い")
    voice "ch9.2_s_008"
    s "Once more, then: I'm Saito. Nice to meet you.{ch9_2_n016}"
    voice "ch9.2_l_009"
    l "……{ch9_2_n017}"
    th "Huh? She's staring at my outstretched hand and not moving at all.{ch9_2_t005}"
    $ show_sprites("サイト 平常")
    voice "ch9.2_s_009"
    s "Louise? What's wrong?{ch9_2_n018}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch9.2_l_010"
    l "Saito… why are you Saito?{ch9_2_n019}"
    voice "ch9.2_s_010"
    s "…?{ch9_2_n020}"
    $ show_sprites("サイト 呆れ")
    voice "ch9.2_s_011"
    s "What do you mean by that…?{ch9_2_n021}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch9.2_l_011"
    l "If you don't understand… then never mind.{ch9_2_n022}"
    $ show_sprites("サイト 平常")
    voice "ch9.2_s_012"
    s "H-hey. Don't shut me down like that all of a sudden. Let's talk some more so you can understand.{ch9_2_n023}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch9.2_l_012"
    l "There's nothing to talk about.{ch9_2_n024}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch9.2_s_013"
    s "Why would you say that…? I have so much to talk to you about.{ch9_2_n025}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch9.2_l_013"
    l "Why?{ch9_2_n026}"
    $ show_sprites("サイト 平常")
    voice "ch9.2_s_014"
    s "Because I…{ch9_2_n027}"
    th "Just say it already!{ch9_2_t006}"
    $ show_sprites("サイト 照れ ポーズＡ")
    voice "ch9.2_s_015"
    s "Because I like you, Louise!{ch9_2_n028}"
    $ show_sprites("ルイズ 照れ")
    voice "ch9.2_l_014"
    l "Eh…?{ch9_2_n029}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch9.2_l_015"
    l "Saito…?{ch9_2_n030}"
    $ show_sprites("サイト 笑い")
    voice "ch9.2_s_016"
    s "Y-yeah, I've been smitten with you for a long time…{ch9_2_n031}"
    $ show_sprites("サイト 照れ")
    voice "ch9.2_s_017"
    s "When I look at your face, my heart pounds so hard it's embarrassing!{ch9_2_n032}"
    voice "ch9.2_l_016"
    l "……{ch9_2_n033}"
    voice "ch9.2_s_018"
    s "This is the first time I've ever felt this way. So please, hear me out…{ch9_2_n034}"
    $ show_sprites("ルイズ 平常")
    voice "ch9.2_l_017"
    l "I'm glad. Thank you.{ch9_2_n035}"
    $ show_sprites("サイト 笑い")
    voice "ch9.2_s_019"
    s "Louise…{ch9_2_n036}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch9.2_l_018"
    l "But… I'm sorry.{ch9_2_n037}"
    $ show_sprites("サイト 呆れ")
    voice "ch9.2_s_020"
    s "Eh?{ch9_2_n038}"
    voice "ch9.2_l_019"
    l "…Goodbye.{ch9_2_n039}"
    $ show_sprites(None)
    $ show_sprites("サイト 悲しみ")
    voice "ch9.2_s_021"
    s "L-Louise! Don't go!{ch9_2_n040}"
    th "Did she just turn me down? But she said she was glad…{ch9_2_t007}"
    th "What does that mean…?{ch9_2_t008}"
    $ show_sprites("サイト 平常")
    th "Anyway, I can't let it end like this. I have to hear her out!{ch9_2_t009}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ 平常 ポーズＡ 貴族服")
    $ show_sprites("サイト")
    voice "ch9.2_g_001"
    g "Wait, Saito.{ch9_2_n041}"
    th "Guiche, when did he get here!? Or rather, how long has he been standing there?{ch9_2_t010}"
    $ show_sprites("サイト 怒り")
    voice "ch9.2_s_022"
    s "Don't stop me. Just leave me alone already.{ch9_2_n042}"
    voice "ch9.2_g_002"
    g "I'm not trying to stop you. If you're going, do it with resolve. That's all I came to say.{ch9_2_n043}"
    $ show_sprites("ギーシュ 呆れ")
    voice "ch9.2_g_003"
    g "The Louise in this book isn't the real Louise.{ch9_2_n044}"
    $ show_sprites("ギーシュ 平常")
    voice "ch9.2_g_004"
    g "It's you who'll get hurt. Do you understand that?{ch9_2_n045}"
    $ show_sprites("サイト 呆れ")
    voice "ch9.2_s_023"
    s "I'm ready. No matter what she says, I'll get my feelings across to her!{ch9_2_n046}"
    $ show_sprites("ギーシュ 呆れ")
    voice "ch9.2_g_005"
    g "That's fine for you, but what about Miss Louise?{ch9_2_n047}"
    $ show_sprites("サイト 怒り")
    voice "ch9.2_s_024"
    s "You're talking nonsense… Sorry, but Louise is getting away, so I'm going.{ch9_2_n048}"
    $ show_sprites("ギーシュ 怒り")
    voice "ch9.2_g_006"
    g "Miss Louise won't leave right away. Calm down and listen to me.{ch9_2_n049}"
    $ show_sprites("サイト 呆れ")
    voice "ch9.2_s_025"
    s "……{ch9_2_n050}"
    th "Guiche has the most serious look I've ever seen.{ch9_2_t011}"
    th "Fine. I'll hear him out, at least…{ch9_2_t012}"
    $ show_sprites("サイト 平常")
    voice "ch9.2_s_026"
    s "All right. So…?{ch9_2_n051}"
    $ show_sprites("ギーシュ 平常")
    voice "ch9.2_g_007"
    g "I had a long talk with Miss Cattleya just now.{ch9_2_n052}"
    voice "ch9.2_g_008"
    g "Apparently Miss Louise heard all about your heroic deeds from that Miss Cattleya.{ch9_2_n053}"
    voice "ch9.2_g_009"
    g "And so… it seems she was admiring you.{ch9_2_n054}"
    $ show_sprites("サイト 笑い")
    voice "ch9.2_s_027"
    s "R-really? Then…!{ch9_2_n055}"
    voice "ch9.2_g_010"
    g "I'm not done yet.{ch9_2_n056}"
    $ show_sprites("ギーシュ 呆れ")
    voice "ch9.2_g_011"
    g "She's a noble. What's more, a duke's daughter.{ch9_2_n057}"
    voice "ch9.2_g_012"
    g "That attitude of hers… she isn't looking at you like a curiosity. She's fallen for you for real.{ch9_2_n058}"
    $ show_sprites("ギーシュ 悲しみ")
    voice "ch9.2_g_013"
    g "An odd taste, to be sure…{ch9_2_n059}"
    $ show_sprites("ギーシュ 呆れ")
    voice "ch9.2_g_014"
    g "In any case, that's exactly why she's seriously worried about the difference in your ranks.{ch9_2_n060}"
    $ show_sprites("サイト 怒り")
    voice "ch9.2_s_028"
    s "I'll show her we can overcome a difference in rank!{ch9_2_n061}"
    $ show_sprites("ギーシュ 悲しみ")
    voice "ch9.2_g_015"
    g "Easier said than done.{ch9_2_n062}"
    $ show_sprites("ギーシュ 平常")
    voice "ch9.2_g_016"
    g "As I said before, think about Miss Louise.{ch9_2_n063}"
    voice "ch9.2_g_017"
    g "If you two were to be together, she'd be the one taking the abuse.{ch9_2_n064}"
    voice "ch9.2_g_018"
    g "'Shameless girl, falling in love with a commoner' — that sort of thing.{ch9_2_n065}"
    $ show_sprites("ギーシュ 怒り")
    voice "ch9.2_g_019"
    g "Could you bear to see Miss Louise treated like that?{ch9_2_n066}"
    $ show_sprites("サイト 悲しみ")
    voice "ch9.2_s_029"
    s "……{ch9_2_n067}"
    th "So that's what Guiche was trying to say…{ch9_2_t013}"
    th "Even if it's inside a book, my actions might hurt Louise… is that it…?{ch9_2_t014}"
    th "I was only thinking of helping Louise, so I never even considered it.{ch9_2_t015}"
    $ show_sprites("ギーシュ 平常")
    voice "ch9.2_g_020"
    g "What will you do?{ch9_2_n068}"
    th "Come to think of it…{ch9_2_t016}"
    th "So Guiche was watching out for me, at least a little…{ch9_2_t017}"
    $ show_sprites("サイト 平常")
    voice "ch9.2_s_030"
    s "Guiche, it's a waste leaving you a noble.{ch9_2_n069}"
    $ show_sprites("ギーシュ 呆れ")
    voice "ch9.2_g_021"
    g "What's that supposed to mean? But, heh, I'll take it as a compliment.{ch9_2_n070}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
# ---- SCENE 0105 ----
    call overlay_screen("title", "The Girl I Met at the Ball{ch9_2_s02}") from _call_overlay_screen_105
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgma09")
    th "I love Louise. That's why I want the Louise in this book to be happy too…{ch9_2_t018}"
    th "But my love might backfire, and Louise could end up suffering…{ch9_2_t019}"
    th "Would it be better for me to give up seeing her?{ch9_2_t020}"
    th "Sigh… Love across ranks is hard.{ch9_2_t021}"
    th "At least, that's how this book's world works…{ch9_2_t022}"
    th "Even so, I thought I could overcome anything for Louise… but…{ch9_2_t023}"
    th "But those very feelings are hurting Louise even more…{ch9_2_t024}"
    th "That's what Guiche made me realize…{ch9_2_t025}"
    th "What on earth am I supposed to do…?{ch9_2_t026}"
    s "……{ch9_2_n071}"
    th "No, that's not it.{ch9_2_t027}"
    th "I'm Louise's familiar. If anyone hurts her, I'll protect her with everything I've got.{ch9_2_t028}"
    th "That's it! Yes! That's my resolve!{ch9_2_t029}"
    $ fade_fx("flblack")
    $ show_sprites("ギーシュ 平常 ポーズＡ 貴族服")
    $ show_sprites("サイト 平常 ポーズＡ 貴族服")
    voice "ch9.2_s_031"
    s "Guiche!{ch9_2_n072}"
    voice "ch9.2_g_022"
    g "Hmm? Have you made up your mind?{ch9_2_n073}"
    $ show_sprites("サイト 平常")
    voice "ch9.2_s_032"
    s "Yeah, I have.{ch9_2_n074}"
    voice "ch9.2_s_033"
    s "I heard what you said… And even so, no matter what happens, I'm going to make the Louise in this book happy too!!{ch9_2_n075}"
    $ show_sprites("ギーシュ 笑い")
    voice "ch9.2_g_023"
    g "Heh, I see…{ch9_2_n076}"
    $ show_sprites("ギーシュ 平常")
    voice "ch9.2_g_024"
    g "That's just like you. Go on. Miss Louise should be waiting for you.{ch9_2_n077}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch9.2_s_034"
    s "Right, I'm off!{ch9_2_n078}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
# ---- SCENE 0106 ----
    call overlay_screen("title", "The Girl I Met at the Ball{ch9_2_s03}") from _call_overlay_screen_106
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgmb26")
    $ show_sprites("サイト 呆れ ポーズＢ 貴族服")
    th "Where on earth did she go…?{ch9_2_t030}"
    $ show_sprites("サイト ポーズＡ")
    th "Guiche said she hadn't gone home yet, but…{ch9_2_t031}"
    $ show_sprites("サイト 平常")
    th "Louise… there she is!{ch9_2_t032}"
    voice "ch9.2_s_035"
    s "Louise…{ch9_2_n079}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    $ show_sprites("サイト")
    voice "ch9.2_l_020"
    l "Ah, Saito…{ch9_2_n080}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch9.2_l_021"
    l "…I'm going home now.{ch9_2_n081}"
    voice "ch9.2_s_036"
    s "W-wait! Don't run away! I want you to hear me out!{ch9_2_n082}"
    voice "ch9.2_l_022"
    l "……{ch9_2_n083}"
    $ show_sprites("サイト 怒り")
    voice "ch9.2_s_037"
    s "Louise!{ch9_2_n084}"
    $ show_sprites("ルイズ 平常")
    voice "ch9.2_l_023"
    l "No. I can't listen.{ch9_2_n085}"
    th "Why is she being so stubborn?{ch9_2_t033}"
    $ show_sprites("サイト 悲しみ")
    voice "ch9.2_s_038"
    s "…Why?{ch9_2_n086}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch9.2_l_024"
    l "……{ch9_2_n087}"
    $ show_sprites("サイト 平常")
    voice "ch9.2_s_039"
    s "Louise, please listen to me. If you don't, I won't know where to put these feelings of mine!{ch9_2_n088}"
    voice "ch9.2_l_025"
    l "……{ch9_2_n089}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch9.2_l_026"
    l "A-about talking…{ch9_2_n090}"
    voice "ch9.2_l_027"
    l "If I listen, you'll steal my heart…{ch9_2_n091}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch9.2_l_028"
    l "That's why… I can't listen to you.{ch9_2_n092}"
    $ show_sprites("サイト 呆れ")
    voice "ch9.2_s_040"
    s "Steal your heart…?{ch9_2_n093}"
    $ show_sprites("サイト 平常")
    th "That's the same as saying she likes me, isn't it…?{ch9_2_t034}"
    th "And even so, she says she doesn't want to talk…{ch9_2_t035}"
    $ show_sprites("サイト 呆れ")
    th "What should I do…?{ch9_2_t036}"
    th "Either way, I can't just let Louise walk away.{ch9_2_t037}"
    th "I need to buy some time…{ch9_2_t038}"
    $ show_sprites("サイト 平常")
    voice "ch9.2_s_041"
    s "If you won't listen to me, then you tell me something, Louise.{ch9_2_n094}"
    $ choice_result = None
    menu:
        "Do you like me?{ch9_2_c01}":
            $ choice_result = "c1"
        "Do you hate me?{ch9_2_c02}":
            $ choice_result = "c2"
        "Is there someone else you like?{ch9_2_c03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト 平常 ポーズＡ")
        voice "ch9.2_s_042"
        s "Do you like me?{ch9_2_n095}"
        $ show_sprites("ルイズ 照れ")
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        voice "ch9.2_l_029"
        l "…T-that's…{ch9_2_n096}"
        jump sel_join_ch9_2
    elif choice_result == "c2":
        jump sel_join_ch9_2
    else:
        jump sel_join_ch9_2

    jump ch9_3

    return

# *sel_join (source line 967 → scene 106) continues in part 9_3.
label sel_join_ch9_2:
    $ fade_fx("flblack")
    jump ch9_3

    return
