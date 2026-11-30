# RENPY_GAME/game/chapters/9/script-ch9_4.rpy
# Part 9_4: canonical JA source chapter_09_scenes0098-0111.txt lines 1314-1706
# (scenes 0108-0111, 90 voices). Final part of chapter 9 -> jump ch10.
# EN base written from JA. JA/RU pairs live in tl/. Overlay K=108..111.
# PROVISIONAL by AGENTS 6: sprite tags from source SET tokens (tagname +
# true flags except 出/消去/左/右/中/中央/tagname/nosync), symbolic BGM/SE
# names, no invented tK. Menu branches follow *sel1_1/*sel1_2/*sel1_3 and
# *sel_join of events_full; the 【移動】 return labels stay in part 9_1. S11:
# ch9_move_* wrappers play scenes 108-111 by call; the played scene is skipped
# on the main line, so no voice is heard twice.

label ch9_4:
# S11: scene 0108 (ダンスホール) starts here (first voice ch9.4_h_001). Also the
# 【移動】 side-trip target from part 9_1; the main line skips it when already played.
label scene108_ch9_4:
    if ch9_move_state == "done0":
        jump scene109_ch9_4
    call overlay_screen("title", "The Girl I Met at the Ball{#ch9_4_s01}") from _call_overlay_screen_108
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgm08")
    $ show_sprites("サイト 平常 ポーズＢ 貴族服")
    th "Louise… There's no one in the ballroom… The ball must be over already.{#ch9_4_t001}"
    voice "ch9.4_h_001"
    h "Familiar.{#ch9_4_n001}"
    voice "ch9.4_s_001"
    s "Hm?{#ch9_4_n002}"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ 基本服 ポーズＢ 悲しみ")
    $ show_sprites("サイト")
    $ update_sympathy(10, char_key="henrietta")
    voice "ch9.4_s_002"
    s "Princess…{#ch9_4_n003}"
    voice "ch9.4_h_002"
    h "I… I'm so frustrated.{#ch9_4_n004}"
    $ show_sprites("サイト 呆れ")
    th "W-what's with the sudden outburst?{#ch9_4_t002}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch9.4_s_003"
    s "What's wrong?{#ch9_4_n005}"
    voice "ch9.4_h_003"
    h "I knew you'd done all sorts of things besides saving me…{#ch9_4_n006}"
    voice "ch9.4_h_004"
    h "In this book's world, you once became a champion in the arena, didn't you?{#ch9_4_n007}"
    voice "ch9.4_s_004"
    s "Ah…{#ch9_4_n008}"
    $ choice_result = None
    menu:
        "Where did you hear that?{#ch9_4_c01}":
            $ choice_result = "c1"
        "It's no big deal.{#ch9_4_c02}":
            $ choice_result = "c2"
        "It was a fixed match.{#ch9_4_c03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch9.4_s_005"
        s "Where did you hear that?{#ch9_4_n009}"
        $ show_sprites("アンリエッタ 平常")
        voice "ch9.4_h_005"
        h "Just now, at the ball.{#ch9_4_n010}"
        $ show_sprites("サイト 呆れ")
        voice "ch9.4_s_006"
        s "Could you forget about that? It's not exactly something to be proud of…{#ch9_4_n011}"
        $ show_sprites("アンリエッタ 平常 ポーズＡ")
        voice "ch9.4_h_006"
        h "Is that so?{#ch9_4_n012}"
        jump sel_join_0108_ch9_4
    elif choice_result == "c2":
        $ show_sprites("サイト 笑い")
        voice "ch9.4_s_007"
        s "It's no big deal.{#ch9_4_n013}"
        $ show_sprites("アンリエッタ 笑い")
        $ update_sympathy(10, char_key="henrietta")
        $ tndl(-80)
        voice "ch9.4_h_007"
        h "I'm sure you'd become a champion with ease, Saito-san.{#ch9_4_n014}"
        jump sel_join_0108_ch9_4
    else:
        $ show_sprites("サイト 平常")
        voice "ch9.4_s_008"
        s "That was… a fixed match.{#ch9_4_n015}"
        $ show_sprites("アンリエッタ 悲しみ")
        $ update_sympathy(-10, char_key="henrietta")
        $ tndl(80)
        voice "ch9.4_h_008"
        h "Oh… is that so.{#ch9_4_n016}"
        $ show_sprites("アンリエッタ ポーズＡ 悲しみ")

label sel_join_0108_ch9_4:
    voice "ch9.4_h_009"
    h "And yet…{#ch9_4_n017}"
    $ show_sprites("アンリエッタ 平常 ポーズＡ")
    voice "ch9.4_h_010"
    h "I prided myself on knowing you best, but… I still have a long way to go. I need to try harder.{#ch9_4_n018}"
    $ show_sprites("サイト 呆れ")
    voice "ch9.4_s_009"
    s "Try harder?{#ch9_4_n019}"
    $ show_sprites("アンリエッタ 笑い")
    voice "ch9.4_h_011"
    h "Could you spare me some time from now on? Tell me all sorts of things.{#ch9_4_n020}"
    $ show_sprites("サイト 平常")
    voice "ch9.4_s_010"
    s "I'm sorry. I'm a little busy…{#ch9_4_n021}"
    $ show_sprites("アンリエッタ 平常 ポーズＢ")
    voice "ch9.4_h_012"
    h "Then, tomorrow. Is that all right?{#ch9_4_n022}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch9.4_s_011"
    s "Y-yes. Well, I'll be going.{#ch9_4_n023}"
    $ show_sprites(None)
    $ show_sprites("サイト 疑念")
    th "Why does she want to know so much about me? And it's all stuff from inside the book, isn't it?{#ch9_4_t003}"
    th "The princess might be mixing up reality with the book…{#ch9_4_t004}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
# ---- SCENE 0109 ----
# S11: scene 0109 (休憩室) starts here (first voice ch9.4_si_001).
label scene109_ch9_4:
    # Scene 0108 end: side trip returns before scene 0109.
    if ch9_move_state == 0:
        return
    # Main line: skip scene 0109 if it was already played as a side trip.
    if ch9_move_state == "done1":
        jump scene110_ch9_4
    call overlay_screen("title", "The Girl I Met at the Ball{#ch9_4_s02}") from _call_overlay_screen_109
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgm05")
    $ show_sprites("サイト 平常 ポーズＢ 貴族服")
    th "No Louise here either…{#ch9_4_t005}"
    voice "ch9.4_si_001"
    si "Saito-san!{#ch9_4_n024}"
    $ show_sprites("サイト 怒り")
    voice "ch9.4_s_012"
    s "W-who is that!?{#ch9_4_n025}"
    stop sound
    play sound seb15
    $ show_sprites("サイト 呆れ")
    voice "ch9.4_s_013"
    s "Whoa!{#ch9_4_n026}"
    voice "ch9.4_s_014"
    s "S-Siesta!{#ch9_4_n027}"
    $ show_sprites(None)
    $ show_sprites("シエスタ ポーズＢ 笑い 貴族服")
    $ show_sprites("サイト")
    $ update_sympathy(10, char_key="siesta")
    voice "ch9.4_si_002"
    si "I was wondering where you'd gone.{#ch9_4_n028}"
    $ show_sprites("サイト 照れ")
    th "O-o-oh!? M-my chest… it's pressing against me!!{#ch9_4_t006}"
    $ choice_result = None
    menu:
        "Why are you hugging me!?{#ch9_4_c04}":
            $ choice_result = "c1"
        "Quit joking around!{#ch9_4_c05}":
            $ choice_result = "c2"
        "Hug me some more!{#ch9_4_c06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch9.4_s_015"
        s "W-why are you hugging me!?{#ch9_4_n029}"
        $ show_sprites("シエスタ 平常 ポーズＡ")
        voice "ch9.4_si_003"
        si "Ah, sorry. That was out of the blue, wasn't it?{#ch9_4_n030}"
        jump sel_join_0109_ch9_4
    elif choice_result == "c2":
        $ show_sprites("サイト 怒り")
        voice "ch9.4_s_016"
        s "Quit joking around!{#ch9_4_n031}"
        $ show_sprites("シエスタ ポーズＡ 悲しみ")
        $ update_sympathy(-10, char_key="siesta")
        $ tndl(80)
        voice "ch9.4_si_004"
        si "…I-I'm sorry.{#ch9_4_n032}"
        $ show_sprites("サイト 呆れ")
        voice "ch9.4_s_017"
        s "Ah, no, you don't have to be so apologetic…{#ch9_4_n033}"
        jump sel_join_0109_ch9_4
    else:
        $ show_sprites("サイト 照れ ポーズＡ")
        voice "ch9.4_s_018"
        s "Ah, hug me some more…{#ch9_4_n034}"
        th "What is this? That soft, squishy feeling against my chest… I've felt it before.{#ch9_4_t007}"
        $ show_sprites("シエスタ 照れ ポーズＢ")
        $ update_sympathy(10, char_key="siesta")
        $ tndl(-80)
        voice "ch9.4_si_005"
        si "Honestly, Saito-san.{#ch9_4_n035}"
        $ show_sprites("サイト 平常 ポーズＡ")

label sel_join_0109_ch9_4:
    voice "ch9.4_s_019"
    s "You surprised me. It was Siesta, huh.{#ch9_4_n036}"
    $ show_sprites("シエスタ 平常 ポーズＡ")
    voice "ch9.4_si_006"
    si "How do I look? In this noble's dress?{#ch9_4_n037}"
    $ show_sprites("サイト 笑い")
    voice "ch9.4_s_020"
    s "Ah, yeah, it suits you.{#ch9_4_n038}"
    $ show_sprites("シエスタ ポーズＡ 笑い")
    voice "ch9.4_si_007"
    si "Thank you. Hee-hee, it's so much fun I forget I'm inside a book.{#ch9_4_n039}"
    $ show_sprites("サイト 平常")
    voice "ch9.4_s_021"
    s "What role are you playing?{#ch9_4_n040}"
    $ show_sprites("シエスタ 平常")
    voice "ch9.4_si_008"
    si "Yes. My role seems to be one of the nobles invited to the ball…{#ch9_4_n041}"
    voice "ch9.4_si_009"
    si "Her Majesty is still Her Majesty, and Miss Vallière is a noble too…{#ch9_4_n042}"
    $ show_sprites("シエスタ ポーズＢ 笑い")
    voice "ch9.4_si_010"
    si "It's surprisingly similar to the real world, isn't it?{#ch9_4_n043}"
    $ show_sprites("サイト 平常")
    voice "ch9.4_s_022"
    s "Y-yeah.{#ch9_4_n044}"
    $ show_sprites("シエスタ 平常 ポーズＡ")
    voice "ch9.4_si_011"
    si "Ah, but I shouldn't be doing this, should I? I'll go back to my role.{#ch9_4_n045}"
    $ show_sprites("サイト 平常")
    voice "ch9.4_s_023"
    s "O-okay…{#ch9_4_n046}"
    $ show_sprites(None)
    $ show_sprites("サイト")
    th "Siesta's outfit was quite a sight, wasn't it… No, no, focus. I have to find Louise…{#ch9_4_t008}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
# ---- SCENE 0110 ----
# S11: scene 0110 (休憩室) starts here (first voice ch9.4_s_024).
label scene110_ch9_4:
    # Scene 0109 end: side trip returns before scene 0110.
    if ch9_move_state == 1:
        return
    # Main line: skip scene 0110 if it was already played as a side trip.
    if ch9_move_state == "done2":
        jump scene111_ch9_4
    call overlay_screen("title", "The Girl I Met at the Ball{#ch9_4_s03}") from _call_overlay_screen_110
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgmb10")
    $ show_sprites("カトレア 平常 ポーズＡ 貴族服")
    th "Ah, it's my sister.{#ch9_4_t009}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ 貴族服")
    $ show_sprites("サイト 平常 ポーズＢ 貴族服")
    voice "ch9.4_s_024"
    s "Um, excuse me…{#ch9_4_n047}"
    $ show_sprites("カトレア 笑い")
    $ update_sympathy(5, char_key="cattleya")
    voice "ch9.4_c_001"
    c "Oh, Saito-san. What's wrong?{#ch9_4_n048}"
    $ show_sprites("サイト 呆れ")
    voice "ch9.4_s_025"
    s "Well…{#ch9_4_n049}"
    th "I turned down the ball just now, and now I'm asking where Louise is. That's weird, isn't it?{#ch9_4_t010}"
    $ show_sprites("カトレア 平常")
    voice "ch9.4_c_002"
    c "What's wrong? You keep staring at my face.{#ch9_4_n050}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch9.4_s_026"
    s "Sorry. It's just a bit hard to talk about…{#ch9_4_n051}"
    $ show_sprites("カトレア ポーズＢ 笑い")
    voice "ch9.4_c_003"
    c "What is it? Hee-hee.{#ch9_4_n052}"
    $ show_sprites("サイト 平常")
    th "My sister with that lovely smile. I can't help staring…{#ch9_4_t011}"
    $ show_sprites("カトレア 照れ ポーズＡ")
    voice "ch9.4_c_004"
    c "What's wrong? Being stared at like that is a little embarrassing, you know…{#ch9_4_n053}"
    $ choice_result = None
    menu:
        "I'm sorry.{#ch9_4_c07}":
            $ choice_result = "c1"
        "May I stare at you some more?{#ch9_4_c08}":
            $ choice_result = "c2"
        "I was entranced.{#ch9_4_c09}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト 照れ")
        voice "ch9.4_s_027"
        s "I-I'm sorry.{#ch9_4_n054}"
        $ show_sprites("カトレア 笑い")
        voice "ch9.4_c_005"
        c "Hee-hee, there's no need to apologize.{#ch9_4_n055}"
        jump sel_join_0110_ch9_4
    elif choice_result == "c2":
        $ show_sprites("サイト 照れ")
        voice "ch9.4_s_028"
        s "May I stare at you some more?{#ch9_4_n056}"
        $ show_sprites("カトレア 照れ")
        $ update_sympathy(-10, char_key="cattleya")
        $ tndl(80)
        voice "ch9.4_c_006"
        c "My, Saito-san, you can be smooth-talking too.{#ch9_4_n057}"
        $ show_sprites("サイト 平常")
        voice "ch9.4_s_029"
        s "Huh? Oh… Was that smooth-talking? Sorry.{#ch9_4_n058}"
        $ show_sprites("カトレア 笑い")
        voice "ch9.4_c_007"
        c "Hee-hee, there's no need to apologize.{#ch9_4_n059}"
        jump sel_join_0110_ch9_4
    else:
        $ show_sprites("サイト 照れ")
        voice "ch9.4_s_030"
        s "I was entranced.{#ch9_4_n060}"
        $ show_sprites("カトレア 照れ")
        $ update_sympathy(10, char_key="cattleya")
        $ tndl(-80)
        voice "ch9.4_c_008"
        c "Oh my.{#ch9_4_n061}"
        voice "ch9.4_c_009"
        c "When you say it so earnestly, I get all flustered. Hee-hee.{#ch9_4_n062}"
        $ show_sprites("サイト 笑い")

label sel_join_0110_ch9_4:
    voice "ch9.4_s_031"
    s "Ah-ha-ha-ha…{#ch9_4_n063}"
    $ show_sprites("カトレア 平常")
    voice "ch9.4_c_010"
    c "So, did you need something?{#ch9_4_n064}"
    $ show_sprites("サイト 平常")
    voice "ch9.4_s_032"
    s "Ah, yes. I was wondering what had happened to Louise.{#ch9_4_n065}"
    voice "ch9.4_c_011"
    c "Oh, you saw her just now? Um… But where did she go?{#ch9_4_n066}"
    $ show_sprites("カトレア 笑い")
    voice "ch9.4_c_012"
    c "Shall I call someone to help look for her?{#ch9_4_n067}"
    $ show_sprites("サイト 平常")
    voice "ch9.4_s_033"
    s "Ah, no, that's not necessary. Besides, if I'm too careful, I might break the story…{#ch9_4_n068}"
    $ show_sprites("カトレア ポーズＢ")
    voice "ch9.4_c_013"
    c "I see. Do your best, then.{#ch9_4_n069}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch9.4_s_034"
    s "Yes. Well, I'll be going.{#ch9_4_n070}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
# ---- SCENE 0111 ----
# S11: scene 0111 (廊下) starts here (first voice ch9.4_g_001).
label scene111_ch9_4:
    # Scene 0110 end: side trip returns before scene 0111.
    if ch9_move_state == 2:
        return
    # Main line: skip scene 0111 if it was already played as a side trip.
    if ch9_move_state == "done3":
        jump scene111_end_ch9_4
    call overlay_screen("title", "The Girl I Met at the Ball{#ch9_4_s04}") from _call_overlay_screen_111
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgm09")
    $ show_sprites("サイト 平常 ポーズＢ 貴族服")
    th "Where did Louise go…{#ch9_4_t012}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ 平常 ポーズＡ 貴族服")
    $ show_sprites("サイト 平常")
    voice "ch9.4_g_001"
    g "Saito, you're still looking for Louise, aren't you?{#ch9_4_n071}"
    voice "ch9.4_s_035"
    s "Guiche…{#ch9_4_n072}"
    th "…There's no need to hide it, I guess.{#ch9_4_t013}"
    voice "ch9.4_s_036"
    s "Yeah. You don't mind, do you?{#ch9_4_n073}"
    $ show_sprites("ギーシュ ポーズＢ")
    voice "ch9.4_g_002"
    g "I do mind. You'd better stay away from her.{#ch9_4_n074}"
    $ show_sprites("サイト 呆れ")
    voice "ch9.4_s_037"
    s "You're going to say a noble and a commoner can't be together, right? I know. So just leave me alone.{#ch9_4_n075}"
    $ show_sprites("ギーシュ ポーズＡ")
    voice "ch9.4_g_003"
    g "That's part of it, but… What can I say…{#ch9_4_n076}"
    $ show_sprites("サイト ポーズＢ")
    th "But the difference in rank is just something from the book, isn't it? Why does Guiche care?{#ch9_4_t014}"
    $ choice_result = None
    menu:
        "Are you just being mean?{#ch9_4_c10}":
            $ choice_result = "c1"
        "Could Guiche be the one who likes her?{#ch9_4_c11}":
            $ choice_result = "c2"
        "Do you have a fiancée or something?{#ch9_4_c12}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト 平常")
        voice "ch9.4_s_038"
        s "Are you just being mean?{#ch9_4_n077}"
        $ tndl(-60)
        voice "ch9.4_g_004"
        g "I can't say for sure, but…{#ch9_4_n078}"
        jump sel_join_0111_ch9_4
    elif choice_result == "c2":
        $ show_sprites("サイト 平常")
        voice "ch9.4_s_039"
        s "Could it be that you like her, Guiche?{#ch9_4_n079}"
        $ show_sprites("ギーシュ 悲しみ")
        voice "ch9.4_g_005"
        g "No, I'm not the least bit interested in that figure… I mean—{#ch9_4_n080}"
        jump sel_join_0111_ch9_4
    else:
        $ show_sprites("サイト ポーズＡ 怒り")
        voice "ch9.4_s_040"
        s "D-don't tell me you're already engaged!{#ch9_4_n081}"
        $ tndl(60)
        $ show_sprites("ギーシュ 悲しみ")
        voice "ch9.4_g_006"
        g "Guh!? W-wait, don't grab me by the collar!{#ch9_4_n082}"
        $ show_sprites("サイト 平常")
        voice "ch9.4_s_041"
        s "S-sorry. I got carried away.{#ch9_4_n083}"
        $ show_sprites("ギーシュ 呆れ")
        voice "ch9.4_g_007"
        g "Honestly…{#ch9_4_n084}"
        $ show_sprites("ギーシュ 呆れ")

label sel_join_0111_ch9_4:
    voice "ch9.4_g_008"
    g "In this book, Louise is the daughter of a duke—the highest rank among nobles. Even I, a noble, hesitate before that authority.{#ch9_4_n085}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch9.4_s_042"
    s "I see. But that's something from the book, isn't it?{#ch9_4_n086}"
    $ show_sprites("ギーシュ ポーズＢ")
    voice "ch9.4_g_009"
    g "And with no idea how many of them there are in the book, tearing down its order would be suicide. Don't you agree?{#ch9_4_n087}"
    $ show_sprites("サイト 悲しみ")
    voice "ch9.4_s_043"
    s "Y-yeah, you're right… Guiche is right.{#ch9_4_n088}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch9.4_s_044"
    s "But I fell in love at first sight. I can't stop now.{#ch9_4_n089}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ ポーズＡ 怒り")
    voice "ch9.4_g_010"
    g "W-wait a moment!{#ch9_4_n090}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")

# S11: scene 0111 end. Side trip returns to part 9_1; main line continues to ch10.
label scene111_end_ch9_4:
    if ch9_move_state == 3:
        return
    jump ch10

    return
