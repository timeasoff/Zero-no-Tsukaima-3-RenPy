# RENPY_GAME/game/chapters/6/script-ch6_1.rpy
# Part 6_1: canonical JA source chapter_06_scenes0058-0069.txt lines 1-530
# (scenes 0058-0062, 96 voices). EN base written from JA; JA/RU pairs live in tl/.
# Exact arguments: events_full chapter_06_scenes0058-0069.txt (events 1-1783).
# PROVISIONAL by AGENTS §6: symbolic sprite tags from SET events (tagname + true
# flags, except 出/消去/左/右/中/中央); symbolic BGM/SE names, no invented tK;
# id-to-asset mapping unproven (image_id_map.csv filenames empty).
# Overlay K=59..63. script-ch6_2.rpy is a STUB to be replaced by part 6_2.

label ch6:

    $ tndl(None)

    # JA line 7 / events_full 8: title card (scene 0058)
    call overlay_screen("title", "Say Hello to the Student Council President!{#ch6_1_s58}") from _call_overlay_screen_59
    # JA 28-34 / events_full 43-53: fade from black, BGM bgma12 (symbol, PROVISIONAL)
    $ fade_fx("flblack", new_music="bgma12")

    th "Mm…{#ch6_1_t01}"
    th "Where am I…{#ch6_1_t02}"
    $ show_sprites(("サイト 学生服 平常 ポーズＡ",))
    th "Ah, it's a classroom. An empty one after school.{#ch6_1_t03}"
    th "Right—class was over, everyone had gone home, and I'd just been sitting there in a daze.{#ch6_1_t04}"
    $ show_sprites(("サイト ポーズＢ 笑い",))
    th "Ah, this is nice… A classroom at dusk… Sunlight spilling into a room with nobody in it…{#ch6_1_t05}"
    $ show_sprites(("サイト 平常 ポーズＡ",))
    th "For some reason, the world inside this book was a Japanese school, just like the real thing. And it was right before the school festival…{#ch6_1_t06}"
    th "Outside the window, students were buzzing about, busy preparing for the festival.{#ch6_1_t07}"
    $ show_sprites(("サイト 学生服 ポーズＢ",))
    th "The festival, huh… Soon enough my own class had better get serious too.{#ch6_1_t08}"
    th "That's right—I'm on my class's festival committee, though you'd never guess.{#ch6_1_t09}"
    # JA 57-58 / events_full 149-150: PA announcement (voice 21119 = Tiffania's track)
    stop sound
    play sound seb39
    voice "ch6_pa_001"
    pa "All classes: festival committee members, report to the student council room immediately. I repeat—festival committee members, report to the student council room immediately.{#ch6_1_n01}"
    $ show_sprites(("サイト 学生服 ポーズＡ 笑い",))
    th "Oh—that was Tiffania's voice. She's really settled into this world.{#ch6_1_t10}"
    $ show_sprites(("サイト 学生服 呆れ ポーズＢ",))
    voice "ch6_s_001"
    s "But this means we have to go to the student council room, doesn't it? I never heard anything about a committee meeting today, though—{#ch6_1_n02}"
    # JA 70-79: scene 0058 end
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")

    # JA 81 / events_full 211: title card (scene 0059)
    call overlay_screen("title", "Say Hello to the Student Council President!{#ch6_1_s59}") from _call_overlay_screen_60
    $ fade_fx("flblack", new_music="bgmb06")
    $ show_sprites(("サイト 学生服 呆れ ポーズＢ",))
    voice "ch6_s_002"
    s "The student council room, huh…{#ch6_1_n03}"
    $ show_sprites(None)
    $ show_sprites(("サイト 平常",))
    $ show_sprites(("サイト 平常", "ティファニア 学生服 ポーズＢ 笑い"))
    # JA 98 / events_full 251-253: f.like_tef+=10
    $ update_sympathy(10, char_key="tiffania")
    voice "ch6_tf_001"
    tf "Saito-san!!{#ch6_1_n04}"
    $ show_sprites(("サイト 平常",))
    $ show_sprites(("サイト 平常", "タバサ 学生服 平常 ポーズＡ"))
    # JA 102 / events_full 265-267: f.like_tav+=10
    $ update_sympathy(10, char_key="tabitha")
    t "…{#ch6_1_n05}"
    $ show_sprites(("サイト 平常",))
    $ show_sprites(("サイト 平常", "シルフィード 学生服 平常 ポーズＢ"))
    # JA 106 / events_full 279-281: f.like_syl+=10
    $ update_sympathy(10, char_key="sylphid")
    voice "ch6_il_001"
    il "Good work, Irukukuu!{#ch6_1_n06}"
    $ show_sprites(("サイト 平常",))
    $ show_sprites(("サイト 平常", "ギーシュ 学生服 ポーズＢ 悲しみ"))
    voice "ch6_g_001"
    g "I thought I'd get to stay here surrounded by all these lovely girls… What a letdown.{#ch6_1_n07}"
    $ show_sprites(("サイト 疑念", "ギーシュ 学生服 ポーズＢ 悲しみ"))
    voice "ch6_s_003"
    s "Sorry about that—I'm such a pain, aren't I? And if we ever get out of this book, I'm telling Montmorency what you said.{#ch6_1_n08}"
    $ show_sprites(("サイト 疑念", "ギーシュ 学生服 ポーズＡ 呆れ"))
    voice "ch6_g_002"
    g "N-no, I mean, we're inside a book… It's just, you know, information gathering.{#ch6_1_n09}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "ギーシュ 学生服 ポーズＡ 呆れ"))
    th "Everyone who went into the book happened to be on the festival committee… That's a little too convenient.{#ch6_1_t11}"
    $ show_sprites(("サイト 平常", "ギーシュ 学生服 ポーズＡ 呆れ"))
    voice "ch6_s_004"
    s "So, everyone saw the announcement?{#ch6_1_n10}"
    $ show_sprites(("サイト 平常",))
    $ show_sprites(("サイト 平常", "ティファニア 学生服 平常 ポーズＡ"))
    voice "ch6_tf_002"
    tf "No. All the student council president told us was to gather the committee members today…{#ch6_1_n11}"
    $ show_sprites(("サイト 平常", "ティファニア 学生服 ポーズＢ"))
    voice "ch6_tf_003"
    tf "It's not even a committee day, so I wonder what this is about…{#ch6_1_n12}"
    $ show_sprites(("サイト 呆れ ポーズＢ", "ティファニア 学生服 ポーズＢ"))
    voice "ch6_s_005"
    s "We won't know until we go and see.{#ch6_1_n13}"
    $ show_sprites(("サイト 平常 ポーズＢ", "ティファニア 学生服 ポーズＢ"))
    voice "ch6_s_006"
    s "With her, she might've suddenly come up with something strange. Tabitha, any idea?{#ch6_1_n14}"
    $ show_sprites(("サイト 平常 ポーズＢ",))
    $ show_sprites(("サイト 平常 ポーズＢ", "タバサ 学生服 平常 ポーズＡ"))
    voice "ch6_t_001"
    t "No.{#ch6_1_n15}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "タバサ 学生服 平常 ポーズＡ"))
    voice "ch6_s_007"
    s "Yeah, I thought so…{#ch6_1_n16}"
    $ show_sprites(("サイト ポーズＢ 疑念", "タバサ 学生服 平常 ポーズＡ"))
    th "That's right. The president would be capable of it.{#ch6_1_t12}"
    voice "ch6_s_008"
    s "My guess is—{#ch6_1_n17}"

    # JA 148-150 / events_full 432-435: 【選択肢】
    $ choice_result = None
    menu:
        "Maybe she's going to set off fireworks?{#ch6_1_c01}":
            $ choice_result = "fireworks"
        "Maybe she's offering a prize?{#ch6_1_c02}":
            $ choice_result = "prize"
        "Maybe she just wanted to call us?{#ch6_1_c03}":
            $ choice_result = "call"

    if choice_result == "fireworks":
        $ show_sprites(("サイト ポーズＡ 笑い", "タバサ 学生服 平常 ポーズＡ"))
        voice "ch6_s_009"
        s "Maybe she plans to set off fireworks. Something huge, with a great big boom!{#ch6_1_n18}"
        $ show_sprites(("サイト ポーズＡ 笑い", "タバサ ポーズＢ"))
        # JA 155-156 / events_full 449-453: f.like_tav-=10, ツンデレパラメータ 80
        $ update_sympathy(-10, char_key="tabitha")
        $ tndl(80)
        voice "ch6_t_002"
        t "There's no budget for that.{#ch6_1_n19}"
        $ show_sprites(("サイト 呆れ ポーズＢ", "タバサ ポーズＢ"))
        voice "ch6_s_010"
        s "Right… of course there isn't.{#ch6_1_n20}"
        th "The real ones are expensive, after all…{#ch6_1_t13}"
    elif choice_result == "prize":
        $ show_sprites(("サイト ポーズＢ 笑い", "タバサ ポーズＢ"))
        voice "ch6_s_011"
        s "Maybe she'll offer a prize to liven up the classes.{#ch6_1_n21}"
        # JA 164-165 / events_full 492-496: f.like_tav+=10, ツンデレパラメータ -80
        $ update_sympathy(10, char_key="tabitha")
        $ tndl(-80)
        voice "ch6_t_003"
        t "Not bad.{#ch6_1_n22}"
        $ show_sprites(("サイト 平常 ポーズＡ", "タバサ ポーズＢ"))
        voice "ch6_s_012"
        s "Right?{#ch6_1_n23}"
        $ show_sprites(("サイト 平常 ポーズＡ", "タバサ ポーズＢ"))
        voice "ch6_t_004"
        t "But she won't. Not with her personality.{#ch6_1_n24}"
        $ show_sprites(("サイト 呆れ ポーズＢ", "タバサ ポーズＢ"))
        voice "ch6_s_013"
        s "Hm…{#ch6_1_n25}"
    elif choice_result == "call":
        $ show_sprites(("サイト ポーズＢ 笑い", "タバサ ポーズＢ"))
        voice "ch6_s_014"
        s "Maybe she just wanted to call us.{#ch6_1_n26}"
        $ show_sprites(("サイト 平常 ポーズＡ", "タバサ ポーズＢ"))
        voice "ch6_s_015"
        s "Like, 'I'm the president, I'm important,' that sort of thing.{#ch6_1_n27}"
        voice "ch6_t_005"
        t "She wouldn't do that.{#ch6_1_n28}"
        voice "ch6_s_016"
        s "Hahaha, well, I suppose not.{#ch6_1_n29}"
        $ show_sprites(("サイト ポーズＢ 疑念", "タバサ ポーズＢ"))
        voice "ch6_t_006"
        t "…Probably.{#ch6_1_n30}"
        voice "ch6_s_017"
        s "Probably? Come on now.{#ch6_1_n31}"
        $ show_sprites(("サイト ポーズＡ 呆れ", "タバサ ポーズＢ"))
        voice "ch6_t_007"
        t "Either way, we can make an educated guess.{#ch6_1_n32}"
        voice "ch6_s_018"
        s "Huh?{#ch6_1_n33}"
        $ show_sprites(("サイト ポーズＡ 呆れ", "タバサ ポーズＡ"))
        voice "ch6_t_008"
        t "The situation so far, the faces gathered here, and what the president is like.{#ch6_1_n34}"
        voice "ch6_t_009"
        t "Put those together and you can more or less guess.{#ch6_1_n35}"
        $ show_sprites(("サイト 怒り ポーズＢ", "タバサ ポーズＡ"))
        voice "ch6_s_019"
        s "What do you mean, more or less?!{#ch6_1_n36}"
        voice "ch6_t_010"
        t "It's not worth spelling out. You'll see as soon as we get there.{#ch6_1_n37}"
        $ show_sprites(("サイト 平常 ポーズＡ", "タバサ ポーズＡ"))
        voice "ch6_s_020"
        s "Well, I suppose so.{#ch6_1_n38}"

    # JA 200-211 / events_full 590-688: *sel_join, scene 0059 end
    th "And so we went together and knocked on the student council room door…{#ch6_1_t14}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")

    # JA 213 / events_full 690: title card (scene 0060)
    call overlay_screen("title", "Say Hello to the Student Council President!{#ch6_1_s60}") from _call_overlay_screen_61
    $ fade_fx("flblack", new_music="bgma12")
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ",))
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "サイト 学生服 平常 ポーズＢ"))
    voice "ch6_s_021"
    s "Hi there!{#ch6_1_n39}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ", "サイト 学生服 平常 ポーズＢ"))
    voice "ch6_l_001"
    l "Sorry to call you all here.{#ch6_1_n40}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ", "サイト 学生服 ポーズＡ"))
    voice "ch6_s_022"
    s "Not at all, President.{#ch6_1_n41}"
    th "That's right. In this book, Louise is the student council president.{#ch6_1_t15}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ",))
    $ show_sprites(("ルイズ 学生服 ポーズＡ", "シルフィード 学生服 平常 ポーズＢ"))
    voice "ch6_il_002"
    il "What does the student council president want with us? She's so serious and rigid—frankly, I can't stand her. Kyuikyu!{#ch6_1_n42}"
    $ show_sprites(("ルイズ ポーズＡ 疑念", "シルフィード 学生服 平常 ポーズＢ"))
    voice "ch6_l_002"
    l "…I heard that.{#ch6_1_n43}"
    $ show_sprites(("ルイズ ポーズＡ 疑念",))
    $ show_sprites(("ルイズ ポーズＡ 疑念", "タバサ 学生服 平常 ポーズＢ"))
    voice "ch6_t_011"
    t "Irukukuu, you shouldn't say things like that out loud.{#ch6_1_n44}"
    $ show_sprites(("ルイズ ポーズＡ 疑念",))
    $ show_sprites(("ルイズ ポーズＡ 疑念", "シルフィード 学生服 ポーズＡ 笑い"))
    voice "ch6_il_003"
    il "Understood!{#ch6_1_n45}"
    $ show_sprites(("ルイズ ポーズＡ 怒り", "シルフィード 学生服 ポーズＡ 笑い"))
    voice "ch6_l_003"
    l "Hold on, you!{#ch6_1_n46}"
    $ show_sprites(("ルイズ ポーズＡ 怒り",))
    $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト 学生服 平常 ポーズＢ"))
    voice "ch6_s_023"
    s "Come on, come on. Let's get on with it.{#ch6_1_n47}"
    # JA 260 / events_full 819: first CG after sprites -> fade
    $ fade_fx("ev35", type="cg")
    voice "ch6_l_004"
    l "Fine. I didn't gather you here for anything else.{#ch6_1_n48}"
    voice "ch6_l_005"
    l "I believe every class has been working hard toward the coming festival.{#ch6_1_n49}"
    voice "ch6_l_006"
    l "And yet the preparations don't seem to be going very well.{#ch6_1_n50}"
    voice "ch6_l_007"
    l "A school festival is, after all, a grand event that stays in your memories as one of the brightest moments of your school life—{#ch6_1_n51}"
    th "Here we go again. Once she starts scolding, it takes forever…{#ch6_1_t16}"
    th "Everyone else is doing that awkward 'oh dear' face, too.{#ch6_1_t16b}"
    th "This world's Louise isn't bad for being so serious—but because she scolds so much, the other students keep their distance.{#ch6_1_t16c}"
    th "And yet she somehow became student council president… Well, I suppose that's the story.{#ch6_1_t16d}"
    voice "ch6_l_008"
    l "So I must ask all of the committee members to redouble their efforts.{#ch6_1_n52}"
    th "Redouble their efforts… What exactly am I supposed to do?{#ch6_1_t17}"
    voice "ch6_l_009"
    l "Are you listening!?{#ch6_1_n53}"
    voice "ch6_s_024"
    s "Yes, ma'am!{#ch6_1_n54}"
    voice "ch6_l_010"
    l "If things stay as they are, I'll have no choice but to issue a notice from the student council soon.{#ch6_1_n55}"
    voice "ch6_l_011"
    l "Before that happens, I want every one of you to try as hard as you can.{#ch6_1_n56}"
    voice "ch6_s_025"
    s "Sigh…{#ch6_1_n57}"
    voice "ch6_l_012"
    l "What's with that lackluster reply!?{#ch6_1_n58}"
    voice "ch6_s_026"
    s "Yes! I'll give it my very best, ma'am!{#ch6_1_n59}"
    th "What was that? 'Give it my very best'? There had to be a better way to say it…{#ch6_1_t18}"
    voice "ch6_l_013"
    l "…….{#ch6_1_n60}"
    voice "ch6_s_027"
    s "What?{#ch6_1_n61}"
    voice "ch6_l_014"
    l "It's nothing!{#ch6_1_n62}"
    # JA 296-305: scene 0060 end
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")

    # JA 307 / events_full 1052: title card (scene 0061)
    call overlay_screen("title", "Say Hello to the Student Council President!{#ch6_1_s61}") from _call_overlay_screen_62
    $ fade_fx("flblack", new_music="bgmb06")
    $ show_sprites(("サイト 学生服 呆れ ポーズＢ",))
    $ show_sprites(("サイト 学生服 呆れ ポーズＢ", "ギーシュ 学生服 ポーズＡ 怒り"))
    voice "ch6_s_028"
    s "Sigh…{#ch6_1_n63}"
    voice "ch6_g_003"
    g "Honestly, what was that tone of voice? It made it sound as if we haven't done a thing!{#ch6_1_n64}"
    $ show_sprites(("サイト 平常 ポーズＡ", "ギーシュ 学生服 ポーズＡ 怒り"))
    voice "ch6_s_029"
    s "Come on, now.{#ch6_1_n65}"
    th "I understand Guiche's irritation. The truth is, the students in this book barely have any motivation at all.{#ch6_1_t19}"
    $ show_sprites(("サイト 呆れ ポーズＢ", "ギーシュ 学生服 ポーズＡ 怒り"))
    th "You'd think they'd praise us for dragging ourselves all the way here…{#ch6_1_t20}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 学生服 ポーズＢ 笑い",))
    $ show_sprites(("シルフィード 学生服 ポーズＢ 笑い", "ティファニア 学生服 平常 ポーズＢ"))
    voice "ch6_il_004"
    il "Irukukuu is doing her best! Full of energy!{#ch6_1_n66}"
    $ show_sprites(("シルフィード 悲しみ", "ティファニア 学生服 平常 ポーズＢ"))
    voice "ch6_il_005"
    il "But being talked to like that just takes the wind out of you. Kyuu.{#ch6_1_n67}"
    $ show_sprites(("シルフィード 悲しみ", "ティファニア 学生服 ポーズＡ"))
    voice "ch6_tf_004"
    tf "Well… Louise is only trying to get everyone fired up, you know…{#ch6_1_n68}"
    $ show_sprites(("ティファニア 学生服 ポーズＡ",))
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ", "ティファニア 学生服 ポーズＡ"))
    voice "ch6_t_012"
    t "Wasted effort.{#ch6_1_n69}"
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ",))
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch6_s_030"
    s "You really don't pull your punches, do you…{#ch6_1_n70}"
    $ show_sprites(("タバサ 平常 ポーズＡ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch6_t_013"
    t "It's the truth, so I can't help it.{#ch6_1_n71}"
    $ show_sprites(("タバサ 平常 ポーズＡ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6_s_031"
    s "Well, I suppose that's true too…{#ch6_1_n72}"
    $ show_sprites(("サイト 学生服 平常 ポーズＡ",))
    $ show_sprites(("サイト 学生服 平常 ポーズＡ", "ティファニア 学生服 平常 ポーズＡ"))
    voice "ch6_tf_005"
    tf "Well then… I'll be heading back to my class…{#ch6_1_n73}"
    $ show_sprites(("サイト 学生服 平常 ポーズＡ",))
    $ show_sprites(("タバサ 学生服 平常 ポーズＡ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6_t_014"
    t "Me too.{#ch6_1_n74}"
    $ show_sprites(("タバサ 学生服 平常 ポーズＡ",))
    $ show_sprites(("タバサ 学生服 平常 ポーズＡ", "シルフィード 学生服 ポーズＡ 呆れ"))
    voice "ch6_il_006"
    il "Irukukuu really doesn't feel like it…{#ch6_1_n75}"
    $ show_sprites(("タバサ 学生服 ポーズＢ", "シルフィード 学生服 ポーズＡ 呆れ"))
    voice "ch6_t_015"
    t "Too bad. Get a grip.{#ch6_1_n76}"
    $ show_sprites(("タバサ 学生服 ポーズＢ", "シルフィード 学生服 平常 ポーズＢ"))
    voice "ch6_il_007"
    il "Yes, ma'am. Kyuu.{#ch6_1_n77}"
    $ show_sprites(None)
    $ show_sprites(("サイト 学生服 平常 ポーズＡ",))
    $ show_sprites(("サイト 学生服 平常 ポーズＡ", "ギーシュ 学生服 ポーズＢ 悲しみ"))
    voice "ch6_g_004"
    g "Phew… It's a heavy heart, but I suppose there's no choice. It's a noble's duty, after all.{#ch6_1_n78}"
    $ show_sprites(("サイト 学生服 呆れ ポーズＢ", "ギーシュ 学生服 ポーズＢ 悲しみ"))
    voice "ch6_s_032"
    s "We're inside a book—there's no noble or commoner here.{#ch6_1_n79}"
    $ show_sprites(("サイト 学生服 呆れ ポーズＢ", "ギーシュ 学生服 呆れ ポーズＢ"))
    voice "ch6_g_005"
    g "Someone as spiritually noble as myself is a noble in any world. I doubt a commoner like you would understand.{#ch6_1_n80}"
    $ show_sprites(None)
    $ show_sprites(("サイト 疑念",))
    th "Like I'd put up with that.{#ch6_1_t21}"
    $ show_sprites(("サイト 平常 ポーズＢ",))
    th "Well… everyone went back to their own classes, but…{#ch6_1_t22}"
    th "Now what? My class hasn't even started in earnest—everyone's gone home.{#ch6_1_t23}"
    th "Maybe I should take a look at how the other classes are doing, for future reference.{#ch6_1_t24}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")

    # JA 405-408 / events_full 1373-1378: 【移動】 -> sprite_choice
    $ sprite_choice([
        {"char": "saito", "text": "Classroom{#ch6_1_m00}", "target": "classroom_ch6_1"},
        {"char": "saito", "text": "Hallway{#ch6_1_m01}", "target": "hallway_ch6_1"},
        {"char": "saito", "text": "Gymnasium{#ch6_1_m02}", "target": "gym_ch6_1"},
        {"char": "saito", "text": "Hallway (2){#ch6_1_m03}", "target": "hallway2_ch6_1"},
    ])

    # JA 410 / events_full 1380: title card (scene 0062)
    call overlay_screen("title", "Say Hello to the Student Council President!{#ch6_1_s62}") from _call_overlay_screen_63
    $ fade_fx("flblack", new_music="bgmb06")
    $ show_sprites(("サイト 学生服 平常 ポーズＢ",))
    voice "ch6_s_033"
    s "Well, I've seen what there was to see.{#ch6_1_n81}"
    $ show_sprites(("サイト 学生服 ポーズＡ",))
    voice "ch6_s_034"
    s "Now, what should I do? Go home, or…{#ch6_1_n82}"
    $ show_sprites(("サイト 悲しみ",))
    th "…I do wonder about Louise. She kept looking at me like she wanted to say something… Maybe I'll just go check on her.{#ch6_1_t25}"
    # JA 431: BGM stop=500
    stop music fadeout 0.5
    $ fade_fx("flblack")
    # JA 439-441 / events_full 1453-1460: null speaker, three dots
    "…{#ch6_1_narr01}"
    $ fade_fx("flblack")
    $ show_sprites(("サイト 学生服 平常 ポーズＢ",))
    th "…So I came to the student council room.{#ch6_1_t27}"
    # JA 451-452 / events_full 1488-1489: BGM bgma17 (symbol, PROVISIONAL)
    play music bgma17
    voice "ch6_l_015"
    l "I tell you, it's not fair!{#ch6_1_n83}"
    $ show_sprites(("サイト 学生服 呆れ ポーズＢ",))
    th "Oh—what's all this!?{#ch6_1_t28}"
    voice "ch6_l_016"
    l "Not even half done—how!? Why does this keep happening!? It's ridiculous!{#ch6_1_n84}"
    $ show_sprites(("サイト ポーズＡ",))
    th "She seems to be talking on her phone.{#ch6_1_t29}"
    voice "ch6_l_017"
    l "No, but… it's the school festival, so you have to! And what do you mean, it's a pain?{#ch6_1_n85}"
    voice "ch6_l_018"
    l "Why not? Why can't you? A preview night would be fine, wouldn't it?{#ch6_1_n86}"
    $ show_sprites(("サイト 学生服 ポーズＡ 悲しみ",))
    th "This sounds like a complicated conversation. What should I do?{#ch6_1_t30}"

    # JA 470-472 / events_full 1561-1564: 【選択肢】
    $ choice_result = None
    menu:
        "Knock.{#ch6_1_c04}":
            $ choice_result = "knock"
        "Slip in without a word.{#ch6_1_c05}":
            $ choice_result = "slip"
        "Wait.{#ch6_1_c06}":
            $ choice_result = "wait"

    if choice_result == "knock":
        $ show_sprites(("サイト 平常 ポーズＢ",))
        th "Well, obviously I knock.{#ch6_1_t31}"
        stop sound
        play sound seb11
        voice "ch6_l_019"
        l "!?{#ch6_1_n87}"
        # JA 478-479 / events_full 1585-1589: f.like_riz+=10, ツンデレパラメータ 80
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        voice "ch6_l_020"
        l "Sorry—it sounds like someone's here. I'll call you back… yes. See you later.{#ch6_1_n88}"
        voice "ch6_l_021"
        l "Come in!{#ch6_1_n89}"
    elif choice_result == "slip":
        th "Quietly… I open the door and slip inside—{#ch6_1_t32}"
        $ fade_fx("flblack")
        $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ",))
        voice "ch6_s_035"
        s "Whoa!?{#ch6_1_n90}"
        th "There was Louise, right in front of me.{#ch6_1_t32b}"
    elif choice_result == "wait":
        $ show_sprites(("サイト 平常 ポーズＡ",))
        th "I could wait until she's finished…{#ch6_1_t33}"
        voice "ch6_l_022"
        l "The preview night is just one part of the festival—it's still a school event!{#ch6_1_n91}"
        voice "ch6_l_023"
        l "If we let 'it's a pain, so I won't' slide, where do you think that would lead!{#ch6_1_n92}"
        voice "ch6_l_024"
        l "Quitting? That's not even an option, is it!?{#ch6_1_n93}"
        voice "ch6_l_025"
        l "That's enough! Do whatever you like! …Ah… gah…!{#ch6_1_n94}"
        $ show_sprites(("サイト 呆れ ポーズＢ",))
        th "Well… it looks like the call is over, at least.{#ch6_1_t34}"
        th "But this is a really bad atmosphere…{#ch6_1_t34b}"
        voice "ch6_l_026"
        l "…You there. What are you lurking at the door for?{#ch6_1_n95}"
        # JA 515-516 / events_full 1736-1740: f.like_riz-=10, ツンデレパラメータ -80
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        $ show_sprites(("サイト 学生服 怒り ポーズＢ",))
        voice "ch6_s_036"
        s "Y-yes, ma'am!?{#ch6_1_n96}"
        voice "ch6_l_027"
        l "You have business here, don't you? Then get in here already!{#ch6_1_n97}"

    # JA 521-530: scene 0062 end / next scene 63
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump ch6_2
    return

# JA 405-408: 【移動】 destinations are separate scenes (BK3A_M00..M03) outside
# the 6_1 boundary; their dialogue is not in this part. The label exists so the
# sprite_choice call returns; assets/content are PROVISIONAL (report §PROVISIONAL).
label classroom_ch6_1:
    # 【移動】教室 → scene 66 (BK3A_M00.ks)
    return

label hallway_ch6_1:
    # 【移動】廊下 → scene 67 (BK3A_M01.ks)
    return

label gym_ch6_1:
    # 【移動】体育館 → scene ? (BK3A_M02.ks)
    return

label hallway2_ch6_1:
    # 【移動】廊下 → scene ? (BK3A_M03.ks)
    return
