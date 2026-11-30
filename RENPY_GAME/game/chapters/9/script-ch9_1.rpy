# RENPY_GAME/game/chapters/9/script-ch9_1.rpy
# Part 9_1: canonical JA source chapter_09_scenes0098-0111.txt lines 1-578
# (scenes 0098-0103 up to `→ next scene 104`; 94 voices).
# EN base written from JA. JA/RU pairs live in tl/. Overlay K=99..103.
# PROVISIONAL by AGENTS 6: symbolic sprite tags from SET events (tagname +
# true flags except 出/消去/左/右/中/中央); symbolic BGM/SE names, no invented tK.
# script-ch9_2.rpy is a STUB to be replaced by part 9_2 (source lines 579+).

label ch9:

    call overlay_screen("title", "The Girl I Met at the Ball{ch9_1_s01}") from _call_overlay_screen_99
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgmb07")
    $ show_sprites("サイト 平常 ポーズＢ 貴族服")
    stop sound
    play sound seb37
    voice "ch9_s_001"
    s "…All right. No problems here either.{ch9_1_n001}"
    $ show_sprites("サイト ポーズＡ")
    th "Still, there are an awful lot of guests today. Then again, it's only the same old nobles who always come—nothing suspicious. The job that greeted us when we came into this book's world was guarding this mansion. I was confused at first, but after a week of the same work, you naturally get used to it.{ch9_1_t001}"
    $ show_sprites("サイト 呆れ")
    th "No real trouble so far today. Sure, the best thing about guard duty is when nothing happens…{ch9_1_t002}"
    $ show_sprites("サイト 平常")
    th "Where's the trigger that'll finish this book…?{ch9_1_t003}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch9_s_002"
    s "Well, let's check the next spot… Hmm? What's that…?{ch9_1_n002}"
    th "The one strutting over there looking so important is… Guiche.{ch9_1_t004}"
    $ show_sprites("サイト 平常")
    th "Guiche was the one who said a noble doing guard duty was absurd… but now he's somehow managing the job.{ch9_1_t005}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ 平常 ポーズＡ 貴族服")
    $ show_sprites("サイト")
    voice "ch9_g_001"
    g "Saito, anything unusual?{ch9_1_n003}"
    $ show_sprites("サイト 平常")
    voice "ch9_s_003"
    s "No problems. Peaceful as can be.{ch9_1_n004}"
    voice "ch9_g_002"
    g "Is that so…{ch9_1_n005}"
    voice "ch9_s_004"
    s "Yeah.{ch9_1_n006}"
    $ show_sprites("ギーシュ 呆れ")
    voice "ch9_g_003"
    g "……{ch9_1_n007}"
    th "Hm? Guiche is looking at me with a serious face.{ch9_1_t006}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch9_s_005"
    s "What's wrong? Something happen over there?{ch9_1_n008}"
    $ show_sprites("ギーシュ 呆れ")
    voice "ch9_g_004"
    g "I've been meaning to have a proper talk with you… How long are we supposed to stay on guard duty?{ch9_1_n009}"
    $ show_sprites("サイト 呆れ")
    voice "ch9_s_006"
    s "Mmm.{ch9_1_n010}"
    th "I mean, he's got a point, but if I go poking around and mess up this story, it'll defeat the whole purpose. A week with nothing happening—no wonder he's wound up.{ch9_1_t007}"
    $ show_sprites("サイト 疑念")
    th "I get it, really, but I wish he'd hang on a little longer.{ch9_1_t008}"
    $ show_sprites("サイト 平常")
    voice "ch9_s_007"
    s "Just a little more patience, I tell you. Bear with it.{ch9_1_n011}"
    $ show_sprites("ギーシュ ポーズＢ 悲しみ")
    voice "ch9_g_005"
    g "A little more has already turned into a whole week. I'm at my limit, too.{ch9_1_n012}"
    $ show_sprites("サイト 疑念")
    voice "ch9_s_008"
    s "Yeah, yeah.{ch9_1_n013}"
    th "I think guarding is a noble duty—protecting Her Majesty and all—but…{ch9_1_t009}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch9_s_009"
    s "And the Royal Guard herself graces us with her presence—does that mean something's going on, then?{ch9_1_n014}"
    $ show_sprites("ギーシュ 呆れ")
    voice "ch9_g_006"
    g "Mm…{ch9_1_n015}"
    th "The Royal Guard doesn't do routine patrols. Today must be special.{ch9_1_t010}"
    voice "ch9_g_007"
    g "Watch how you speak…{ch9_1_n016}"
    $ show_sprites("ギーシュ 平常 ポーズＡ")
    voice "ch9_g_008"
    g "Never mind. There's no use saying more to an uneducated commoner.{ch9_1_n017}"
    voice "ch9_g_009"
    g "Naturally, Her Majesty will be attending the ball. What else would it be?{ch9_1_n018}"
    $ show_sprites("サイト 呆れ")
    voice "ch9_s_010"
    s "The ball…?{ch9_1_n019}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch9_s_011"
    s "Ah, of course, of course. No wonder there were so many guests.{ch9_1_n020}"
    $ show_sprites("ギーシュ 呆れ")
    voice "ch9_g_010"
    g "W-wait, you haven't heard about today's ball?{ch9_1_n021}"
    voice "ch9_s_012"
    s "Hmm… Now that you mention it, the captain might have said something.{ch9_1_n022}"
    $ show_sprites("ギーシュ 呆れ ポーズＢ")
    voice "ch9_g_011"
    g "Sigh…{ch9_1_n023}"
    voice "ch9_g_012"
    g "'Might have'? Is that really an acceptable answer?{ch9_1_n024}"
    $ show_sprites("ギーシュ ポーズＡ")
    voice "ch9_g_013"
    g "Honestly… commoners and their irresponsibility.{ch9_1_n025}"
    $ show_sprites("サイト 疑念")
    voice "ch9_s_013"
    s "Sorry about that. But I do my job properly, I'll have you know.{ch9_1_n026}"
    th "Even if nothing happens, I walk my legs off on patrol every day. He's got no right to complain. Besides, a ball is just a nobleman's pastime—why should I care about every little detail?{ch9_1_t011}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "The Girl I Met at the Ball{ch9_1_s02}") from _call_overlay_screen_100
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgm27")
    $ show_sprites("ギーシュ ポーズＡ 呆れ 貴族服")
    $ show_sprites("サイト ポーズＡ 貴族服 疑念")
    voice "ch9_g_014"
    g "Saito, that attitude of yours is bad. It's going to cause trouble later. You should change it.{ch9_1_n027}"
    voice "ch9_s_014"
    s "Aw, yeah, yeah.{ch9_1_n028}"
    $ show_sprites("ギーシュ 怒り")
    voice "ch9_g_015"
    g "I'm saying this for your own good. Listen properly.{ch9_1_n029}"
    voice "ch9_unk_001"
    unk "Familiar. Guiche.{ch9_1_n030}"
    $ show_sprites("ギーシュ 平常")
    voice "ch9_g_016"
    g "Y-Your Majesty!? What an unexpected pleasure!{ch9_1_n031}"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ 基本服 ポーズＡ 笑い")
    voice "ch9_h_001"
    h "Oh, Guiche, you don't have to be so formal.{ch9_1_n032}"
    voice "ch9_g_017"
    g "Y-yes.{ch9_1_n033}"
    $ show_sprites(None)
    $ show_sprites("サイト 平常")
    voice "ch9_s_015"
    s "Hi there, Princess.{ch9_1_n034}"
    th "That's right. The princess is a princess in this world, too.{ch9_1_t012}"
    $ show_sprites("アンリエッタ 平常 ポーズＡ")
    $ update_sympathy(10, char_key="henrietta")
    voice "ch9_h_002"
    h "You don't need to be so formal either, Familiar.{ch9_1_n035}"
    voice "ch9_s_016"
    s "Y-yes…{ch9_1_n036}"
    $ show_sprites("アンリエッタ ポーズＢ")
    voice "ch9_h_003"
    h "Well, I have a favor to ask… Familiar, about tonight's ball—would you attend?{ch9_1_n037}"
    $ show_sprites("サイト 呆れ")
    voice "ch9_s_017"
    s "…Huh?{ch9_1_n038}"
    voice "ch9_h_004"
    h "There's someone who very much wants to meet the hero of the recent war.{ch9_1_n039}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ 貴族服")
    $ update_sympathy(5, char_key="cattleya")
    voice "ch9_c_001"
    c "That's right, Saito.{ch9_1_n040}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ ポーズＢ")
    voice "ch9_g_018"
    g "Oh. Miss Cattleya.{ch9_1_n041}"
    $ show_sprites("カトレア 笑い")
    voice "ch9_c_002"
    c "In this book's story, you saved Her Majesty's life. You haven't forgotten that, have you?{ch9_1_n042}"
    $ show_sprites(None)
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch9_s_018"
    s "Y-yes… That's right.{ch9_1_n043}"
    th "Right—in this book there was a major war a few years ago, and I'm supposed to have risked my life to save the princess.{ch9_1_t013}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch9_s_019"
    s "But, sorry. I'm really grateful for the invitation, but…{ch9_1_n044}"
    $ show_sprites("サイト 呆れ")
    th "I went to one of the nobles' parties once, and that was enough. The princess and her sister don't mind treating commoners as equals—but they're in the minority.{ch9_1_t014}"
    $ show_sprites("サイト 呆れ")
    th "I can't stand the way nobles look at commoners—like they're not even people.{ch9_1_t015}"
    $ show_sprites("サイト 悲しみ")
    th "In the end, it doesn't matter much whether it's inside the book or out here in reality.{ch9_1_t016}"
    $ show_sprites("サイト 平常")
    voice "ch9_s_020"
    s "I have work to do, too…{ch9_1_n045}"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ 悲しみ")
    voice "ch9_h_005"
    h "I see. We wouldn't want to interfere with your work.{ch9_1_n046}"
    $ show_sprites(None)
    $ show_sprites("カトレア 悲しみ")
    voice "ch9_c_003"
    c "Oh, what a shame. Today's the first time my sister will present herself at court and attend the ball.{ch9_1_n047}"
    voice "ch9_c_004"
    c "I was hoping to introduce you to her…{ch9_1_n048}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch9_s_021"
    s "You mean Louise?{ch9_1_n049}"
    $ show_sprites("カトレア 笑い")
    voice "ch9_c_005"
    c "Yes, Louise. She might just be the key to ending this story, you know?{ch9_1_n050}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch9_s_022"
    s "You may be right… But let me think about it a little.{ch9_1_n051}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "The Girl I Met at the Ball{ch9_1_s03}") from _call_overlay_screen_101
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgmb07")
    $ show_sprites("ギーシュ 平常 ポーズＡ 貴族服")
    $ show_sprites("サイト 平常 ポーズＡ 貴族服")
    voice "ch9_g_019"
    g "Well, I'll be going now. You keep up the patrol properly.{ch9_1_n052}"
    voice "ch9_s_023"
    s "Sure, leave it to me.{ch9_1_n053}"
    $ show_sprites(None)
    $ show_sprites("サイト 呆れ ポーズＢ")
    th "Phew… finally free. I can see where Guiche is coming from… but I still don't get it.{ch9_1_t017}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    th "But whatever. Now it's back to the usual work… hmm?{ch9_1_t018}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    voice "ch9_unk_002"
    unk "……{ch9_1_n054}"
    th "…That's Louise!{ch9_1_t019}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ 平常 ポーズＡ")
    $ show_sprites("サイト ポーズＡ 怒り")
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ fade_fx("stage")
    voice "ch9_s_024"
    s "Guiche, wait a second!{ch9_1_n055}"
    $ show_sprites("ギーシュ ポーズＢ 悲しみ")
    voice "ch9_g_020"
    g "W-what are you doing? Hey, don't yank me like that!{ch9_1_n056}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch9_s_025"
    s "Could you watch this spot a little longer for me?{ch9_1_n057}"
    $ show_sprites("ギーシュ ポーズＡ 呆れ")
    voice "ch9_g_021"
    g "Hm? I see—Louise, was it…?{ch9_1_n058}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch9_s_026"
    s "I'm going to go see Louise!{ch9_1_n059}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ 怒り ポーズＢ")
    voice "ch9_g_022"
    g "Saito! Wait!{ch9_1_n060}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    th "… … …{ch9_1_t020}"
    $ fade_fx("flblack")
    play music bgm04
    $ show_sprites("サイト 平常 ポーズＡ")
    th "Pinkish-blond hair and skin so fair it's almost transparent… It's Louise!{ch9_1_t021}"
    $ show_sprites("サイト ポーズＡ 笑い")
    th "Man, this is bad. Seeing her so lively again after so long has my heart pounding nonstop.{ch9_1_t022}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch9_s_027"
    s "Hey! Louise, wait up!{ch9_1_n061}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    $ show_sprites("サイト")
    voice "ch9_l_001"
    l "……{ch9_1_n062}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    th "Whoa…! She's staring right at me…{ch9_1_t023}"
    $ show_sprites("サイト ポーズＡ 疑念")
    th "No—wait, she's glaring at me. But even that makes me happy.{ch9_1_t024}"
    voice "ch9_l_002"
    l "…And you are?{ch9_1_n063}"
    $ choice_result = None
    menu:
        "Nice to meet you. I'm Saito.{ch9_1_c01}":
            $ choice_result = "c1"
        "Nice to meet you. Saito—the nobleman.{ch9_1_c02}":
            $ choice_result = "c2"
        "Nice to meet you. Saito—the commoner.{ch9_1_c03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト ポーズＢ 笑い")
        voice "ch9_s_028"
        s "Nice to meet you. I'm Saito.{ch9_1_n064}"
        $ show_sprites("ルイズ 呆れ ポーズＢ")
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        voice "ch9_l_003"
        l "…Saito?{ch9_1_n065}"
        th "Hm? She looks surprised.{ch9_1_t025}"
        jump sel_join_ch9_1
    elif choice_result == "c2":
        $ show_sprites("サイト ポーズＢ 笑い")
        voice "ch9_s_029"
        s "Nice to meet you. Saito—the nobleman.{ch9_1_n066}"
        voice "ch9_l_004"
        l "……{ch9_1_n067}"
        $ show_sprites("サイト 平常 ポーズＡ")
        voice "ch9_s_030"
        s "U-um…{ch9_1_n068}"
        $ show_sprites("ルイズ 呆れ ポーズＢ")
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        voice "ch9_l_005"
        l "You're kidding… right?{ch9_1_n069}"
        $ show_sprites("サイト ポーズＡ 疑念")
        th "How did she see through me?{ch9_1_t026}"
        jump sel_join_ch9_1
    else:
        $ show_sprites("サイト ポーズＢ 笑い")
        voice "ch9_s_031"
        s "Nice to meet you. Saito—the commoner.{ch9_1_n070}"
        voice "ch9_l_006"
        l "A commoner…{ch9_1_n071}"
label sel_join_ch9_1:
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch9_l_007"
    l "……{ch9_1_n072}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch9_s_032"
    s "W-wait, don't go. Just a little longer—let's talk…!{ch9_1_n073}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ ポーズＡ 怒り")
    $ show_sprites("サイト")
    voice "ch9_g_023"
    g "Stop right there.{ch9_1_n074}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch9_s_033"
    s "Ah! Louise is getting away!{ch9_1_n075}"
    voice "ch9_g_024"
    g "You're still on duty, aren't you? Keep patrolling.{ch9_1_n076}"
    $ show_sprites("ギーシュ 平常 ポーズＢ")
    voice "ch9_g_025"
    g "If you wanted to see her, it would have been better to say you were going to the ball earlier.{ch9_1_n077}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch9_s_034"
    s "Ugh…{ch9_1_n078}"
    th "That's a low blow. And it's a perfectly reasonable argument—unusually so for Guiche…{ch9_1_t027}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch9_s_035"
    s "All right, fine.{ch9_1_n079}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "The Girl I Met at the Ball{ch9_1_s04}") from _call_overlay_screen_102
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgm17")
    th "After parting with Guiche, I figured I'd start looking for Louise again…{ch9_1_t028}"
    $ show_sprites("ギーシュ 平常 ポーズＡ 貴族服")
    $ show_sprites("サイト 呆れ ポーズＢ 貴族服")
    voice "ch9_s_036"
    s "Guiche, why are you following me?{ch9_1_n080}"
    $ show_sprites("ギーシュ ポーズＢ")
    voice "ch9_g_026"
    g "I'm just doing my rounds of the palace. Don't mind me.{ch9_1_n081}"
    $ show_sprites("サイト ポーズＡ 疑念")
    voice "ch9_s_037"
    s "Then go the other way—we'll cover more ground that way.{ch9_1_n082}"
    voice "ch9_g_027"
    g "You should go the other way.{ch9_1_n083}"
    $ show_sprites("サイト 呆れ")
    voice "ch9_s_038"
    s "Wha…!{ch9_1_n084}"
    $ show_sprites("サイト ポーズＡ 疑念")
    th "He doesn't seem to have any intention of leaving. Does he think I'm slacking off and needs to keep an eye on me?{ch9_1_t029}"
    $ fade_fx("flblack")
    th "… … …{ch9_1_t030}"
    $ fade_fx("flblack")
    $ show_sprites("ギーシュ 平常 ポーズＡ 貴族服")
    $ show_sprites("サイト 平常 ポーズＢ 貴族服")
    voice "ch9_s_039"
    s "No problems here either.{ch9_1_n085}"
    $ show_sprites("サイト 笑い")
    voice "ch9_s_040"
    s "All right, patrol's over.{ch9_1_n086}"
    $ show_sprites("ギーシュ 呆れ")
    voice "ch9_g_028"
    g "Hm?{ch9_1_n087}"
    $ show_sprites("サイト 平常")
    voice "ch9_s_041"
    s "Which means I'm off duty. Don't follow me!{ch9_1_n088}"
    stop sound
    play sound seb36
    $ show_sprites(None)
    $ show_sprites("ギーシュ 怒り")
    voice "ch9_g_029"
    g "Saito! Wait!{ch9_1_n089}"
    $ fade_fx("flblack")
    $ show_sprites("サイト 平常 ポーズＢ 貴族服")
    th "Like I'd wait. I've got to find Louise, fast. Now… where should I go?{ch9_1_t031}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    # S11: the map is a side trip to one of scenes 108-111 (part 9_4). The chosen
    # scene is played by call and then skipped on the continuation main line,
    # so it is heard exactly once per playthrough.
    $ ch9_move_state = None
    $ sprite_choice([
        {"char": "saito", "text": "Ballroom{ch9_1_m01}", "target": "dance_hall_ch9_1"},
        {"char": "saito", "text": "Lounge{ch9_1_m02}", "target": "lounge_a_ch9_1"},
        {"char": "saito", "text": "Lounge{ch9_1_m03}", "target": "lounge_b_ch9_1"},
        {"char": "saito", "text": "Corridor{ch9_1_m04}", "target": "corridor_ch9_1"}
    ])
    call overlay_screen("title", "The Girl I Met at the Ball{ch9_1_s05}") from _call_overlay_screen_103
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgmb07")
    $ show_sprites("サイト ポーズＡ 呆れ 貴族服")
    voice "ch9_s_042"
    s "Ugh…{ch9_1_n090}"
    th "…No sign of her. Has Louise already gone home?{ch9_1_t032}"
    $ show_sprites("サイト 悲しみ")
    voice "ch9_s_043"
    s "Sigh…{ch9_1_n091}"
    $ show_sprites("サイト 呆れ")
    th "My sister said she'd be at the ball… but she's the stubborn type, so she might not show up at all. What should I do? Wait for the next chance? I really have fallen for Louise, haven't I? After seeing her so lively again, I'm not sure I can stop myself.{ch9_1_t033}"
    $ show_sprites("サイト 悲しみ")
    voice "ch9_s_044"
    s "Oh, Louise… my beloved Louise, where did you go…?{ch9_1_n092}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 呆れ ポーズＢ 貴族服")
    voice "ch9_l_008"
    l "Ah, it's you! What are you saying in a place like this!?{ch9_1_n093}"
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites("サイト 平常")
    voice "ch9_s_045"
    s "—!?{ch9_1_n094}"
    $ show_sprites("サイト 笑い")
    th "L-Louise! Louise!! I finally found you!!{ch9_1_t034}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump ch9_2

    return

# S11: 【移動】 destinations (scenes 108-111) live in part 9_4. Each sprite_choice
# target sets the state, calls a wrapper that plays the real scene, and returns.
# The wrapper marks the scene done ("doneN"); scene starts in 9_4 skip the
# already-played scene on the main line, so no voice is heard twice.
label dance_hall_ch9_1:
    # 【移動】ダンスホール → scene 108 (scene108_ch9_4, first voice ch9.4_h_001)
    $ ch9_move_state = 0
    call ch9_move_00 from _call_ch9_1_move_00
    return

label lounge_a_ch9_1:
    # 【移動】休憩室 → scene 109 (scene109_ch9_4, first voice ch9.4_si_001)
    $ ch9_move_state = 1
    call ch9_move_01 from _call_ch9_1_move_01
    return

label lounge_b_ch9_1:
    # 【移動】休憩室 → scene 110 (scene110_ch9_4, first voice ch9.4_s_024)
    $ ch9_move_state = 2
    call ch9_move_02 from _call_ch9_1_move_02
    return

label corridor_ch9_1:
    # 【移動】廊下 → scene 111 (scene111_ch9_4, first voice ch9.4_g_001)
    $ ch9_move_state = 3
    call ch9_move_03 from _call_ch9_1_move_03
    return

label ch9_move_00:
    call scene108_ch9_4 from _call_ch9_1_move_00_scene
    $ ch9_move_state = "done0"
    return

label ch9_move_01:
    call scene109_ch9_4 from _call_ch9_1_move_01_scene
    $ ch9_move_state = "done1"
    return

label ch9_move_02:
    call scene110_ch9_4 from _call_ch9_1_move_02_scene
    $ ch9_move_state = "done2"
    return

label ch9_move_03:
    call scene111_ch9_4 from _call_ch9_1_move_03_scene
    $ ch9_move_state = "done3"
    return

