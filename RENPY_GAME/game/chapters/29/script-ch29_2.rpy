# ============================================================
# Chapter 29, part 2 - script-ch29_2.rpy
# JA canon: chapter_29_scenes0312-0321.txt, scenes 0316+0317+0318.
# 119 talk() (all voiced) + 13 thoughts + 2 menus (6 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM, title tags K=190..192.
# ============================================================

label ch29_2:

    call overlay_screen("title", "Siesta and Rivel{#ch29_2_title1}") from _call_overlay_screen_190
    $ fade_fx("図書館２Ｆ 夜", hide=True, new_music="bgmb19")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("h_基本服_poseA_呆れ_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch29.2_h_001"
    h "Familiar, could you stop a moment?{#ch29_2_n001}"
    voice "ch29.2_s_001"
    s "What's wrong?\nYour Highness.{#ch29_2_n002}"
    $ show_sprites("h_怒り")
    voice "ch29.2_h_002"
    h "Whoever is there —\nwe can't talk while you're hiding.\nWon't you come out?{#ch29_2_n003}"
    $ show_sprites("s_悲しみ")
    voice "ch29.2_s_002"
    s "Eh?{#ch29_2_n004}"
    $ show_sprites("d_基本服_poseA_center_笑い")
    voice "ch29.2_d_001"
    d "As expected of Her Majesty.\nYour magic is first-class, isn't it?{#ch29_2_n005}"
    $ show_sprites("d_出_left")
    $ show_sprites("s_出_怒り_right")
    voice "ch29.2_s_003"
    s "Dampleme!{#ch29_2_n006}"
    $ show_sprites("d_平常")
    voice "ch29.2_d_002"
    d "My, my — you remembered my name.\nI'm honored…{#ch29_2_n007}"
    voice "ch29.2_d_003"
    d "You've never met me before, Your Majesty.\nI'm Dampleme.\nI hope we'll get along…{#ch29_2_n008}"
    voice "ch29.2_d_004"
    d "And you, Saito.\nI live here.\nAsking for my reason for being is rather rude.{#ch29_2_n009}"
    $ show_sprites("d_笑い")
    voice "ch29.2_d_005"
    d "No — I am the true resident here.\nThe curator and staff are merely things\nthat pass in front of me.{#ch29_2_n010}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_poseB_right")
    voice "ch29.2_h_003"
    h "Who exactly are you?{#ch29_2_n011}"
    $ show_sprites("d_平常")
    voice "ch29.2_d_006"
    d "First, won't you hear me out?{#ch29_2_n012}"
    $ show_sprites("h hide")
    $ show_sprites("s_出_poseA_悲しみ_right")
    voice "ch29.2_s_004"
    s "A story?{#ch29_2_n013}"
    voice "ch29.2_d_007"
    d "Long ago, among the books in this library,\nthere was one long exposed to human magic\nthat gained a will of its own.{#ch29_2_n014}"
    voice "ch29.2_s_005"
    s "A book with a will?{#ch29_2_n015}"
    voice "ch29.2_d_008"
    d "That was about… two thousand years ago,\nwhen he noticed his own will.{#ch29_2_n016}"
    $ show_sprites("d_出_平常_center")
    voice "ch29.2_d_009"
    d "First the touch of a hand.\nThen the gaze of the person reading\nand I began to feel them.{#ch29_2_n017}"
    voice "ch29.2_d_010"
    d "Touched by magic, the will grew rapidly\nand I came to understand human speech.{#ch29_2_n018}"
    $ show_sprites("d_笑い")
    voice "ch29.2_d_011"
    d "And only then could I finally\nunderstand the contents written inside me.{#ch29_2_n019}"
    $ show_sprites("d_悲しみ")
    voice "ch29.2_d_012"
    d "Until then, I couldn't understand\nwhy people picked me up and kept looking\nover every part of me.{#ch29_2_n020}"
    voice "ch29.2_df_001"
    df "Looks like you evolved a bit differently\nfrom beings like me, made by magic.{#ch29_2_n021}"
    $ show_sprites("d_平常")
    voice "ch29.2_d_013"
    d "Intelligence swords are fairly common\nin this world, after all.{#ch29_2_n022}"
    voice "ch29.2_d_014"
    d "But in the end, it's the same.\nWe take in human will and magic\nand that's how our existence is formed.{#ch29_2_n023}"
    voice "ch29.2_s_006"
    s "So, that existence…{#ch29_2_n024}"
    $ show_sprites("d_笑い")
    voice "ch29.2_d_015"
    d "Bingo…\nThat existence is me.{#ch29_2_n025}"
    $ show_sprites("d_出_left")
    $ show_sprites("h_出_poseA_怒り_right")
    voice "ch29.2_h_004"
    h "So it was you who stole my friend's heart?{#ch29_2_n026}"
    $ show_sprites("d_平常")
    voice "ch29.2_d_016"
    d "Yes, that's right.{#ch29_2_n027}"
    $ show_sprites("h_怒り_poseB")
    voice "ch29.2_h_005"
    h "Then return Louise's heart at once.{#ch29_2_n028}"
    voice "ch29.2_d_017"
    d "Don't worry, I'll return it soon.\nBut first, I have a request for Her Majesty.{#ch29_2_n029}"
    $ show_sprites("h_poseA_呆れ")
    voice "ch29.2_h_006"
    h "Something for me?{#ch29_2_n030}"
    voice "ch29.2_d_018"
    d "Yes.\nThere's something only you can do.{#ch29_2_n031}"
    $ show_sprites("h hide")
    $ show_sprites("s_出_呆れ_poseB_right")
    voice "ch29.2_s_007"
    s "Since when do books make requests?\nWhat are you plotting?{#ch29_2_n032}"
    $ show_sprites("d_呆れ")
    voice "ch29.2_d_019"
    d "We have our own circumstances.\nCould you… look around a little?{#ch29_2_n033}"
    $ show_sprites("d_悲しみ")
    voice "ch29.2_d_020"
    d "This place holds many unfinished books\nand works the authors weren't satisfied with.{#ch29_2_n034}"
    voice "ch29.2_d_021"
    d "But the authors are dead and can't rewrite them.\nIt's quite a painful state, you know.{#ch29_2_n035}"
    voice "ch29.2_d_022"
    d "We can only be completed through human hands.{#ch29_2_n036}"
    voice "ch29.2_d_023"
    d "Naturally, we can't continue or rewrite\nourselves.{#ch29_2_n037}"
    $ show_sprites("s_poseA_悲しみ")
    voice "ch29.2_s_008"
    s "That's why you relied on Louise's power this time.{#ch29_2_n038}"
    $ show_sprites("d_平常")
    voice "ch29.2_d_024"
    d "Exactly — you understand.\nBut someone with power as great as Louise's\ndoesn't come along every day.{#ch29_2_n039}"
    voice "ch29.2_d_025"
    d "Two thousand years, and finally one person.\nThat's hardly efficient.{#ch29_2_n040}"
    voice "ch29.2_d_026"
    d "So I thought — let's change the method.{#ch29_2_n041}"
    $ show_sprites("s_呆れ")
    voice "ch29.2_s_009"
    s "Change the method?\nCan you do that?{#ch29_2_n042}"
    voice "ch29.2_d_027"
    d "Oh, I can.\nSwap reality and the book.{#ch29_2_n043}"
    voice "ch29.2_d_028"
    d "Then books leave human hands, and we\ncan complete ourselves freely.{#ch29_2_n044}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_right")
    voice "ch29.2_h_007"
    h "That's why you won't return Louise's power, is it?{#ch29_2_n045}"
    voice "ch29.2_d_029"
    d "Bingo!{#ch29_2_n046}"
    $ show_sprites("h hide")
    $ show_sprites("s_出_怒り_戦闘用_right")
    voice "ch29.2_s_010"
    s "Derf!{#ch29_2_n047}"
    voice "ch29.2_df_002"
    df "Right here, partner.\nI'm ready anytime!{#ch29_2_n048}"
    voice "ch29.2_s_011"
    s "Give Louise back, you bastard!{#ch29_2_n049}"
    $ show_sprites("d_笑い")
    voice "ch29.2_d_030"
    d "It wouldn't be wise to point a sword at me.\nBooks must be treasured.\nYou might break something precious, you know?{#ch29_2_n050}"
    $ show_sprites("s_呆れ")
    voice "ch29.2_s_012"
    s "What was that?{#ch29_2_n051}"
    $ show_sprites("d_平常")
    voice "ch29.2_d_031"
    d "You just said Louise's heart hasn't returned yet, didn't you?{#ch29_2_n052}"
    voice "ch29.2_d_032"
    d "What would you do if I told you\nI have Louise's heart right now?{#ch29_2_n053}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_怒り_poseB_right")
    voice "ch29.2_h_008"
    h "Familiar, you must not hurt him.\nIt would be the same as swinging\nyour sword at Louise!{#ch29_2_n054}"
    $ show_sprites("h hide")
    $ show_sprites("s_出_poseA_怒り_right")
    voice "ch29.2_s_013"
    s "Damn!{#ch29_2_n055}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_呆れ_right")
    voice "ch29.2_h_009"
    h "So what is your demand?{#ch29_2_n056}"
    voice "ch29.2_d_033"
    d "I said so, didn't I?\nUnless Louise's heart is complete,\nI can't replace the whole world.{#ch29_2_n057}"
    voice "ch29.2_d_034"
    d "Swapping it without asking leaves a bad taste, doesn't it?\nSo I want permission.\nA human's permission.{#ch29_2_n058}"
    $ show_sprites("h hide")
    $ show_sprites("s_出_right")
    voice "ch29.2_s_014"
    s "You've got some nerve…{#ch29_2_n059}"
    $ show_sprites("d_悲しみ")
    voice "ch29.2_d_035"
    d "Once I've replaced the whole world,\nI'll give Louise's heart back.\nI'm kind enough for that, aren't I?{#ch29_2_n060}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_poseA_right")
    voice "ch29.2_h_010"
    h "You said your name is Dampleme.\nDid you really think I'd agree\nto such a demand?{#ch29_2_n061}"
    $ show_sprites("h_怒り_poseB")
    voice "ch29.2_h_011"
    h "Even if you use my friend Louise as a shield,\nI cannot forgive such mockery.\nGet back!{#ch29_2_n062}"
    $ show_sprites("d_笑い")
    voice "ch29.2_d_036"
    d "Heh.{#ch29_2_n063}"
    voice "ch29.2_h_012"
    h "What are you laughing at?{#ch29_2_n064}"
    $ show_sprites("d_平常")
    voice "ch29.2_d_037"
    d "I was wondering if you really meant that.{#ch29_2_n065}"
    $ show_sprites("h_poseA")
    voice "ch29.2_h_013"
    h "What?!{#ch29_2_n066}"
    $ show_sprites("d_笑い")
    voice "ch29.2_d_038"
    d "Hehe…\nI'll give you time to think.\nI'll be waiting here tomorrow.{#ch29_2_n067}"
    $ show_sprites("h_出_悲しみ_left")
    $ show_sprites("s_出_right")
    voice "ch29.2_h_014"
    h "He vanished…{#ch29_2_n068}"
    voice "ch29.2_df_003"
    df "No trace of him, partner.\nLooks like that 'book with a will' story was true.{#ch29_2_n069}"
    voice "ch29.2_s_015"
    s "Damn.\nHe just says what he wants and leaves.{#ch29_2_n070}"
    $ show_sprites("s_呆れ_poseB")
    th "In exchange for the world?\nAnd unless I agree, Louise won't come back —\nis that what you mean?{#ch29_2_t001}"
    th "That's…{#ch29_2_t002}"
    $ choice_result = None
    menu:
        "Believe him{#ch29_2_e01}":
            $ choice_result = "c1"
        "Don't believe him{#ch29_2_e02}":
            $ choice_result = "c2"
        "No need to think{#ch29_2_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        th "It's probably true.\nIf it were nothingness, I'd have dealt with it somehow…{#ch29_2_t003}"
        th "Louise will be surprised.\nThe girl who was called 'zero' is now\nworth a whole world.{#ch29_2_t004}"
        jump sel_join_316_main_ch29_2
    elif choice_result == "c2":
        th "There's no way I can believe that.\nSwapping a book with reality —\nsurely that's just fantasy…{#ch29_2_t005}"
        th "But this is a fantasy, and it's the power\nof nothingness… Maybe I have to believe.{#ch29_2_t006}"
        jump sel_join_316_main_ch29_2
    else:
        th "No need to think.\nIf Dampleme has the rest of Louise's heart\nright now…{#ch29_2_t007}"
        th "In the end, our fate is in Dampleme's hands…{#ch29_2_t008}"
        jump sel_join_316_main_ch29_2

label sel_join_316_main_ch29_2:
    $ show_sprites("s_poseB")
    th "What should I do…?{#ch29_2_t009}"
    $ show_sprites("h_怒り")
    voice "ch29.2_h_015"
    h "Familiar.{#ch29_2_n071}"
    $ show_sprites("s_poseA_悲しみ")
    voice "ch29.2_s_016"
    s "Yes?{#ch29_2_n072}"
    $ show_sprites("h_poseB_悲しみ")
    voice "ch29.2_h_016"
    h "Could you keep tonight's events\njust between you and me?{#ch29_2_n073}"
    $ show_sprites("s_poseB")
    voice "ch29.2_s_017"
    s "Eh?\nBut we should tell the others…{#ch29_2_n074}"
    voice "ch29.2_h_017"
    h "Raising a fuss now will only cause\nmore confusion.\nCould you wait a little?{#ch29_2_n075}"
    $ show_sprites("s_poseA")
    voice "ch29.2_s_018"
    s "Understood.{#ch29_2_n076}"

    # scene 0317 is empty in the source (no talk events).

    call overlay_screen("title", "Siesta and Rivel{#ch29_2_title2}") from _call_overlay_screen_191
    $ fade_fx("図書館２Ｆ 夜", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("si_基本服_平常_poseA_center")
    th "Huh, that's Siesta over there…{#ch29_2_t010}"
    th "Where did Teffa go?{#ch29_2_t011}"
    $ show_sprites("si_出_left")
    $ show_sprites("h_基本服_平常_poseA_right")
    voice "ch29.2_h_018"
    h "Did you find anything?{#ch29_2_n077}"
    voice "ch29.2_si_001"
    si "No, Your Majesty.\nNothing unusual here.{#ch29_2_n078}"
    voice "ch29.2_h_019"
    h "No news is good news.{#ch29_2_n079}"
    voice "ch29.2_si_002"
    si "Yes!{#ch29_2_n080}"
    $ show_sprites("h hide")
    $ show_sprites("s_基本服_poseA_呆れ_right")
    voice "ch29.2_s_019"
    s "Siesta.\nWeren't you with Tiffania?{#ch29_2_n081}"
    voice "ch29.2_si_003"
    si "No, we are.\nIt's just that this room is big,\nso we've drifted apart.{#ch29_2_n082}"
    $ show_sprites("s_平常")
    voice "ch29.2_s_020"
    s "I see…\nThen let's go over there too, Your Highness.{#ch29_2_n083}"
    $ show_sprites("si hide")
    $ show_sprites("h_出_left")
    voice "ch29.2_h_020"
    h "Understood.{#ch29_2_n084}"
    $ show_sprites("h hide")
    $ show_sprites("si_出_怒り_poseB_left")
    voice "ch29.2_si_004"
    si "Ah, please wait a moment!{#ch29_2_n085}"
    $ show_sprites("s_呆れ")
    voice "ch29.2_s_021"
    s "What's wrong, Siesta?{#ch29_2_n086}"
    $ show_sprites("si_怒り")
    voice "ch29.2_si_005"
    si "Saito…{#ch29_2_n087}"
    $ show_sprites("s_poseB_悲しみ")
    voice "ch29.2_s_022"
    s "W-What is it?\nWhat's wrong?\nWhy are you looking at me like that?{#ch29_2_n088}"
    $ show_sprites("si_poseA")
    voice "ch29.2_si_006"
    si "I'm not angry at all.{#ch29_2_n089}"
    $ show_sprites("s_poseA")
    voice "ch29.2_s_023"
    s "No… your eyes aren't smiling at all…{#ch29_2_n090}"
    $ show_sprites("si_悲しみ")
    voice "ch29.2_si_007"
    si "I…\nI'm so worried about Her Majesty\nthat I can't calm down.{#ch29_2_n091}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_poseB_right")
    voice "ch29.2_h_021"
    h "There's no need to worry.\nSaito is protecting me.{#ch29_2_n092}"
    $ show_sprites("si_怒り")
    voice "ch29.2_si_008"
    si "And Saito takes advantage of that kindness!{#ch29_2_n093}"
    $ show_sprites("h hide")
    $ show_sprites("s_出_怒り_right")
    voice "ch29.2_s_024"
    s "How can you state that so certainly!?\nWhy?{#ch29_2_n094}"
    $ show_sprites("si_笑い")
    voice "ch29.2_si_009"
    si "Oh — 'I tripped' and then\ntouched me in odd places.{#ch29_2_n095}"
    $ show_sprites("s_悲しみ")
    voice "ch29.2_s_025"
    s "I didn't! I didn't!{#ch29_2_n096}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_笑い_right")
    voice "ch29.2_h_022"
    h "If that's the case,\nI don't mind at all?{#ch29_2_n097}"
    $ show_sprites("si_怒り")
    voice "ch29.2_si_010"
    si "Putting your ear to Her Majesty's…\nher, her chest when she collapsed.{#ch29_2_n098}"
    th "That might be a little enviable…{#ch29_2_t012}"
    $ show_sprites("si_悲しみ")
    voice "ch29.2_si_011"
    si "'We got lost, and I don't know which way to go,\nI'm so worried' — saying that to Her Majesty…{#ch29_2_n099}"
    $ show_sprites("si_poseB_笑い")
    voice "ch29.2_si_012"
    si "'You'll be safe in my chest!\nSee, you can hear my heartbeat!'\n— saying that, and, ah!{#ch29_2_n100}"
    $ show_sprites("si_怒り")
    voice "ch29.2_si_013"
    si "That's indecent!\nFar too indecent!!{#ch29_2_n101}"
    $ choice_result = None
    menu:
        "I didn't do any of that{#ch29_2_e04}":
            $ choice_result = "c1"
        "I haven't — not yet!{#ch29_2_e05}":
            $ choice_result = "c2"
        "I hadn't thought of that approach{#ch29_2_e06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("h hide")
        $ show_sprites("s_出_怒り_right")
        voice "ch29.2_s_026"
        s "And I would never do such a thing!{#ch29_2_n102}"
        $ show_sprites("si_疑念")
        voice "ch29.2_si_014"
        si "Is that so?{#ch29_2_n103}"
        voice "ch29.2_s_027"
        s "It is!{#ch29_2_n104}"
        jump sel_join_318_main_ch29_2
    elif choice_result == "c2":
        $ show_sprites("h hide")
        $ show_sprites("s_出_怒り_right")
        voice "ch29.2_s_028"
        s "I haven't done any of that — not yet!{#ch29_2_n105}"
        $ show_sprites("si_poseA_怒り")
        voice "ch29.2_si_015"
        si "Not yet?\nYou just said 'not yet', didn't you?{#ch29_2_n106}"
        $ show_sprites("s_poseB_悲しみ")
        voice "ch29.2_s_029"
        s "Oops!?\nIt was such a dreamy story\nI got carried away!{#ch29_2_n107}"
        $ show_sprites("s hide")
        $ show_sprites("h_出_照れ_poseB_right")
        voice "ch29.2_h_023"
        h "Well…\nFamiliar… if you insist so…{#ch29_2_n108}"
        $ show_sprites("si_疑念")
        voice "ch29.2_si_016"
        si "We are before Her Majesty.\nLet us pretend we didn't hear that.\nBut…{#ch29_2_n109}"
        $ show_sprites("h hide")
        $ show_sprites("s_出_poseA_right")
        voice "ch29.2_s_030"
        s "But?{#ch29_2_n110}"
        jump sel_join_318_main_ch29_2
    else:
        $ show_sprites("h hide")
        $ show_sprites("s_出_悲しみ_right")
        th "I see…\nSo I was in such a delicious situation…{#ch29_2_t013}"
        $ show_sprites("si_poseA_呆れ")
        voice "ch29.2_si_017"
        si "Saito?{#ch29_2_n111}"
        $ show_sprites("s_poseA_呆れ")
        voice "ch29.2_s_031"
        s "Gulp!{#ch29_2_n112}"
        $ show_sprites("si_疑念")
        voice "ch29.2_si_018"
        si "Were you just having naughty thoughts?{#ch29_2_n113}"
        $ show_sprites("s_poseB_笑い")
        voice "ch29.2_s_032"
        s "No.\nAbsolutely not.\nYes, absolutely.{#ch29_2_n114}"
        $ show_sprites("si_呆れ")
        voice "ch29.2_si_019"
        si "Then it's fine…{#ch29_2_n115}"
        jump sel_join_318_main_ch29_2

label sel_join_318_main_ch29_2:
    $ show_sprites("si_呆れ_poseB")
    voice "ch29.2_si_020"
    si "If you do something improper to Her Majesty…\nSaito.\nThen I'll have to judge you.{#ch29_2_n116}"
    $ show_sprites("s_poseA_怒り")
    voice "ch29.2_s_033"
    s "What do you mean, judge me!?\nWhat!?{#ch29_2_n117}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_平常_poseA_right")
    voice "ch29.2_h_024"
    h "Well, I'll leave it to you then.\nThough I'm sure it won't come to that.{#ch29_2_n118}"
    $ show_sprites("si hide")
    $ show_sprites("s_出_怒り_left")
    voice "ch29.2_s_034"
    s "I won't!\nI tell you, I won't!{#ch29_2_n119}"

    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    jump ch29_3


# PROVISIONAL E7 stub - removed when part 29_3 is ported.
label ch29_3:
    return


# Hub target from scene 0315 sprite_choice; must end with return.
label scene0318_ch29_2:

    call overlay_screen("title", "Siesta and Rivel{#ch29_2_title3}") from _call_overlay_screen_192
    $ fade_fx("図書館２Ｆ 夜", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("si_基本服_平常_poseA_center")
    th "Huh, that's Siesta over there…{#ch29_2_t010}"
    th "Where did Teffa go?{#ch29_2_t011}"
    $ show_sprites("si_出_left")
    $ show_sprites("h_基本服_平常_poseA_right")
    voice "ch29.2_h_018"
    h "Did you find anything?{#ch29_2_n120}"
    voice "ch29.2_si_001"
    si "No, Your Majesty.\nNothing unusual here.{#ch29_2_n121}"
    voice "ch29.2_h_019"
    h "No news is good news.{#ch29_2_n122}"
    voice "ch29.2_si_002"
    si "Yes!{#ch29_2_n123}"
    $ show_sprites("h hide")
    $ show_sprites("s_基本服_poseA_呆れ_right")
    voice "ch29.2_s_019"
    s "Siesta.\nWeren't you with Tiffania?{#ch29_2_n124}"
    voice "ch29.2_si_003"
    si "No, we are.\nIt's just that this room is big,\nso we've drifted apart.{#ch29_2_n125}"
    $ show_sprites("s_平常")
    voice "ch29.2_s_020"
    s "I see…\nThen let's go over there too, Your Highness.{#ch29_2_n126}"
    $ show_sprites("si hide")
    $ show_sprites("h_出_left")
    voice "ch29.2_h_020"
    h "Understood.{#ch29_2_n127}"
    $ show_sprites("h hide")
    $ show_sprites("si_出_怒り_poseB_left")
    voice "ch29.2_si_004"
    si "Ah, please wait a moment!{#ch29_2_n128}"
    $ show_sprites("s_呆れ")
    voice "ch29.2_s_021"
    s "What's wrong, Siesta?{#ch29_2_n129}"
    $ show_sprites("si_怒り")
    voice "ch29.2_si_005"
    si "Saito…{#ch29_2_n130}"
    $ show_sprites("s_poseB_悲しみ")
    voice "ch29.2_s_022"
    s "W-What is it?\nWhat's wrong?\nWhy are you looking at me like that?{#ch29_2_n131}"
    $ show_sprites("si_poseA")
    voice "ch29.2_si_006"
    si "I'm not angry at all.{#ch29_2_n132}"
    $ show_sprites("s_poseA")
    voice "ch29.2_s_023"
    s "No… your eyes aren't smiling at all…{#ch29_2_n133}"
    $ show_sprites("si_悲しみ")
    voice "ch29.2_si_007"
    si "I…\nI'm so worried about Her Majesty\nthat I can't calm down.{#ch29_2_n134}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_poseB_right")
    voice "ch29.2_h_021"
    h "There's no need to worry.\nSaito is protecting me.{#ch29_2_n135}"
    $ show_sprites("si_怒り")
    voice "ch29.2_si_008"
    si "And Saito takes advantage of that kindness!{#ch29_2_n136}"
    $ show_sprites("h hide")
    $ show_sprites("s_出_怒り_right")
    voice "ch29.2_s_024"
    s "How can you state that so certainly!?\nWhy?{#ch29_2_n137}"
    $ show_sprites("si_笑い")
    voice "ch29.2_si_009"
    si "Oh — 'I tripped' and then\ntouched me in odd places.{#ch29_2_n138}"
    $ show_sprites("s_悲しみ")
    voice "ch29.2_s_025"
    s "I didn't! I didn't!{#ch29_2_n139}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_笑い_right")
    voice "ch29.2_h_022"
    h "If that's the case,\nI don't mind at all?{#ch29_2_n140}"
    $ show_sprites("si_怒り")
    voice "ch29.2_si_010"
    si "Putting your ear to Her Majesty's…\nher, her chest when she collapsed.{#ch29_2_n141}"
    th "That might be a little enviable…{#ch29_2_t012}"
    $ show_sprites("si_悲しみ")
    voice "ch29.2_si_011"
    si "'We got lost, and I don't know which way to go,\nI'm so worried' — saying that to Her Majesty…{#ch29_2_n142}"
    $ show_sprites("si_poseB_笑い")
    voice "ch29.2_si_012"
    si "'You'll be safe in my chest!\nSee, you can hear my heartbeat!'\n— saying that, and, ah!{#ch29_2_n143}"
    $ show_sprites("si_怒り")
    voice "ch29.2_si_013"
    si "That's indecent!\nFar too indecent!!{#ch29_2_n144}"
    $ choice_result = None
    menu:
        "I didn't do any of that{#ch29_2_e04}":
            $ choice_result = "c1"
        "I haven't — not yet!{#ch29_2_e05}":
            $ choice_result = "c2"
        "I hadn't thought of that approach{#ch29_2_e06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("h hide")
        $ show_sprites("s_出_怒り_right")
        voice "ch29.2_s_026"
        s "And I would never do such a thing!{#ch29_2_n145}"
        $ show_sprites("si_疑念")
        voice "ch29.2_si_014"
        si "Is that so?{#ch29_2_n146}"
        voice "ch29.2_s_027"
        s "It is!{#ch29_2_n147}"
        jump sel_join_318_hub318_ch29_2
    elif choice_result == "c2":
        $ show_sprites("h hide")
        $ show_sprites("s_出_怒り_right")
        voice "ch29.2_s_028"
        s "I haven't done any of that — not yet!{#ch29_2_n148}"
        $ show_sprites("si_poseA_怒り")
        voice "ch29.2_si_015"
        si "Not yet?\nYou just said 'not yet', didn't you?{#ch29_2_n149}"
        $ show_sprites("s_poseB_悲しみ")
        voice "ch29.2_s_029"
        s "Oops!?\nIt was such a dreamy story\nI got carried away!{#ch29_2_n150}"
        $ show_sprites("s hide")
        $ show_sprites("h_出_照れ_poseB_right")
        voice "ch29.2_h_023"
        h "Well…\nFamiliar… if you insist so…{#ch29_2_n151}"
        $ show_sprites("si_疑念")
        voice "ch29.2_si_016"
        si "We are before Her Majesty.\nLet us pretend we didn't hear that.\nBut…{#ch29_2_n152}"
        $ show_sprites("h hide")
        $ show_sprites("s_出_poseA_right")
        voice "ch29.2_s_030"
        s "But?{#ch29_2_n153}"
        jump sel_join_318_hub318_ch29_2
    else:
        $ show_sprites("h hide")
        $ show_sprites("s_出_悲しみ_right")
        th "I see…\nSo I was in such a delicious situation…{#ch29_2_t013}"
        $ show_sprites("si_poseA_呆れ")
        voice "ch29.2_si_017"
        si "Saito?{#ch29_2_n154}"
        $ show_sprites("s_poseA_呆れ")
        voice "ch29.2_s_031"
        s "Gulp!{#ch29_2_n155}"
        $ show_sprites("si_疑念")
        voice "ch29.2_si_018"
        si "Were you just having naughty thoughts?{#ch29_2_n156}"
        $ show_sprites("s_poseB_笑い")
        voice "ch29.2_s_032"
        s "No.\nAbsolutely not.\nYes, absolutely.{#ch29_2_n157}"
        $ show_sprites("si_呆れ")
        voice "ch29.2_si_019"
        si "Then it's fine…{#ch29_2_n158}"
        jump sel_join_318_hub318_ch29_2

label sel_join_318_hub318_ch29_2:
    $ show_sprites("si_呆れ_poseB")
    voice "ch29.2_si_020"
    si "If you do something improper to Her Majesty…\nSaito.\nThen I'll have to judge you.{#ch29_2_n159}"
    $ show_sprites("s_poseA_怒り")
    voice "ch29.2_s_033"
    s "What do you mean, judge me!?\nWhat!?{#ch29_2_n160}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_平常_poseA_right")
    voice "ch29.2_h_024"
    h "Well, I'll leave it to you then.\nThough I'm sure it won't come to that.{#ch29_2_n161}"
    $ show_sprites("si hide")
    $ show_sprites("s_出_怒り_left")
    voice "ch29.2_s_034"
    s "I won't!\nI tell you, I won't!{#ch29_2_n162}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    return
