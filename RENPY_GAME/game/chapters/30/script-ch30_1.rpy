# ============================================================
# Chapter 30, part 1 - script-ch30_1.rpy
# JA canon: chapter_30_scenes0322-0331.txt, scenes 0322+0323.
# 120 talk() (all voiced) + 33 thoughts + 1 menu (3 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM, title tags K=199..200.
# ============================================================

label ch30_1:

    call overlay_screen("title", "Siesta and Rivel{#ch30_1_title1}") from _call_overlay_screen_199
    $ fade_fx("控え室３ 昼", hide=True, new_music="bgmb02")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("k_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_poseA_悲しみ_right")
    th "A few days had passed since Louise remembered her name.\nWe were waiting for Rivel to finish preparing\nto enter the book.{#ch30_1_t001}"
    voice "ch30_k_001"
    k "It's fine, darling.\nNow that Louise remembers her name,\nit's only a little longer.{#ch30_1_n001}"
    $ show_sprites("t_基本服_poseA_悲しみ_left")
    th "……{#ch30_1_t002}"
    voice "ch30_il_001"
    il "Your hard work is paying off. Kyui kyui!{#ch30_1_n002}"
    voice "ch30_il_002"
    il "To make her remember sooner,\nlet's try shock therapy! A big bite on the head!{#ch30_1_n003}"
    $ show_sprites("t_平常")
    voice "ch30_t_001"
    t "No.{#ch30_1_n004}"
    voice "ch30_il_003"
    il "Eh~?{#ch30_1_n005}"
    $ show_sprites("s_出_center_poseB")
    voice "ch30_s_001"
    s "…Yeah.\nIt's just a little longer…{#ch30_1_n006}"
    th "But the real question is whether she'll\ntruly return to normal.{#ch30_1_t003}"
    th "'Almost succeeding' and 'succeeding' are\ncompletely different things.{#ch30_1_t004}"
    th "Our goal is to cure Louise completely.{#ch30_1_t005}"
    th "Even if she's improved a little, we can't\nlet our guard down.{#ch30_1_t006}"
    th "Carelessness is the enemy. We must be careful.{#ch30_1_t007}"
    $ show_sprites("k_出_left")
    $ show_sprites("si_基本服_平常_poseA_right")
    voice "ch30_si_001"
    si "At this rate, a few more trips into the book\nshould cure her completely!{#ch30_1_n007}"
    voice "ch30_k_002"
    k "Looking back, it went pretty smoothly.\nThat's what happens when I help, isn't it?{#ch30_1_n008}"
    $ show_sprites("si hide")
    $ show_sprites("s_出_poseA_right")
    voice "ch30_s_002"
    s "Everyone, don't let your guard down just because it's the last one.\nThe 'almost there' part is the most dangerous.{#ch30_1_n009}"
    $ show_sprites("k_poseB")
    voice "ch30_k_003"
    k "It's fine, darling.\nThe people of Zerbst are famous\nfor finishing strong.{#ch30_1_n010}"
    voice "ch30_s_003"
    s "Anyway, don't assume this will be like before.\nThis next book might be the hardest one —\nlet's treat it seriously.{#ch30_1_n011}"
    $ show_sprites("k hide")
    $ show_sprites("df_基本服_平常_poseA_left")
    voice "ch30_df_001"
    df "Well, that's a cautious remark coming from you, partner.{#ch30_1_n012}"
    $ show_sprites("s_poseB")
    voice "ch30_s_004"
    s "I have to be careful.\nLouise's memory is on the line.{#ch30_1_n013}"
    voice "ch30_df_002"
    df "Well, yeah.\nMess up here and all our hard work\nwould be for nothing.{#ch30_1_n014}"
    voice "ch30_df_003"
    df "Let's get that girl's memory back soon.\nThe way she is now might be harder on her.{#ch30_1_n015}"
    $ show_sprites("s_poseA")
    voice "ch30_s_005"
    s "I know that without being told…{#ch30_1_n016}"
    th "Remembering only fragments but not the details\nis harder than remembering nothing…{#ch30_1_t008}"
    th "I want her to get her memory back completely, soon.{#ch30_1_t009}"
    voice "ch30_s_006"
    s "Still, what is Rivel doing?{#ch30_1_n017}"
    $ show_sprites("df hide")
    $ show_sprites("si_出_poseB_悲しみ_left")
    voice "ch30_si_002"
    si "You're right.\nSince then, we haven't heard a word\nthat preparations are ready…{#ch30_1_n018}"
    $ show_sprites("si_poseA")
    voice "ch30_si_003"
    si "Before, she'd finish preparations every night,\nbut now — nothing.{#ch30_1_n019}"
    th "Siesta is right. What's happening?{#ch30_1_t010}"
    $ show_sprites("si hide")
    $ show_sprites("t_出_poseB_left")
    th "……{#ch30_1_t011}"
    $ show_sprites("s_poseB")
    voice "ch30_s_007"
    s "Hmm?{#ch30_1_n020}"
    th "She grabbed my sleeve… what is it?{#ch30_1_t012}"
    voice "ch30_t_002"
    t "Don't rush.{#ch30_1_n021}"
    $ show_sprites("s_怒り")
    th "Ugh…{#ch30_1_t013}"
    $ show_sprites("s_悲しみ")
    th "Did she read my mind? Was I that obvious?{#ch30_1_t014}"
    voice "ch30_s_008"
    s "……{#ch30_1_n022}"
    $ show_sprites("s_平常")
    th "Well, yes… I am rushing, aren't I?{#ch30_1_t015}"
    $ show_sprites("s_poseA")
    voice "ch30_s_009"
    s "Thank you.\nTabitha.{#ch30_1_n023}"
    $ show_sprites("t_poseA")
    voice "ch30_t_003"
    t "Don't worry about it.{#ch30_1_n024}"
    th "It's strange. When Tabitha holds my sleeve,\nI feel calm.{#ch30_1_t016}"
    $ show_sprites("s_笑い")
    th "I want her to keep holding me so I don't\nrush and fail… But, well.{#ch30_1_t017}"
    $ show_sprites("s_平常_poseB")
    voice "ch30_s_010"
    s "Tabitha, let's do our best on the next book too.{#ch30_1_n025}"
    voice "ch30_t_004"
    t "Mm.{#ch30_1_n026}"
    $ show_sprites("riv_基本服_平常_poseA_center")
    voice "ch30_riv_001"
    riv "Sorry to keep you waiting.{#ch30_1_n027}"
    $ show_sprites("k_出_poseA_呆れ_left")
    $ show_sprites("s_出_poseA_呆れ_right")
    voice "ch30_k_004"
    k "I'm tired of waiting.{#ch30_1_n028}"
    voice "ch30_s_011"
    s "So, which book should we choose?{#ch30_1_n029}"
    $ show_sprites("k hide")
    $ show_sprites("riv_出_left")
    voice "ch30_riv_002"
    riv "There are none.{#ch30_1_n030}"
    $ show_sprites("s_poseB")
    voice "ch30_s_012"
    s "Huh?\nWhat do you mean?{#ch30_1_n031}"
    voice "ch30_riv_003"
    riv "There is no book to choose.{#ch30_1_n032}"
    $ show_sprites("s_怒り")
    voice "ch30_s_013"
    s "What are you saying!?\nThat never happened before!{#ch30_1_n033}"
    $ show_sprites("riv_poseB_悲しみ")
    voice "ch30_riv_004"
    riv "Right now, I can't sense any book.\nPerhaps we've already tried every\nbook there is.{#ch30_1_n034}"
    $ show_sprites("s_poseA")
    voice "ch30_s_014"
    s "Y-You're kidding.\nSo Louise will stay like this forever?{#ch30_1_n035}"
    voice "ch30_riv_005"
    riv "Saito, please calm down.\nIt's only that I can't sense them right now.\nA closer search may find one.{#ch30_1_n036}"
    $ show_sprites("s_poseB")
    voice "ch30_s_015"
    s "W-Wait a moment!{#ch30_1_n037}"
    $ choice_result = None
    menu:
        "Why's it taking so long?{#ch30_1_e01}":
            $ choice_result = "c1"
        "How long will it take?{#ch30_1_e02}":
            $ choice_result = "c2"
        "What are you up to?{#ch30_1_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch30_s_016"
        s "Why is it taking time?\nIt never did before.{#ch30_1_n038}"
        $ show_sprites("riv_poseB_悲しみ")
        voice "ch30_riv_006"
        riv "That's… I don't know either.\nI need to investigate more.{#ch30_1_n039}"
        $ show_sprites("s_poseA")
        voice "ch30_s_017"
        s "So how are you going to investigate!\nExplain it to me.{#ch30_1_n040}"
        $ show_sprites("riv_poseA_呆れ")
        voice "ch30_riv_007"
        riv "Even if I explain, I don't think you'd understand.{#ch30_1_n041}"
        $ show_sprites("s hide")
        $ show_sprites("k_出_poseA_呆れ_right")
        voice "ch30_k_005"
        k "That's not fair.\nCan't you put it in words I can understand?{#ch30_1_n042}"
        $ show_sprites("riv_poseB_悲しみ")
        voice "ch30_riv_008"
        riv "……{#ch30_1_n043}"
        $ show_sprites("k hide")
        $ show_sprites("s_出_怒り_poseB_right")
        voice "ch30_s_018"
        s "Now you're silent again!{#ch30_1_n044}"
        $ show_sprites("riv hide")
        $ show_sprites("t_出_left")
        th "……{#ch30_1_t018}"
        th "…Tabitha is watching.{#ch30_1_t019}"
        $ show_sprites("s_呆れ")
        th "No good. This is exactly when I need\nto stay calm, right?{#ch30_1_t020}"
        jump sel_join_322_ch30_1
    elif choice_result == "c2":
        $ show_sprites("s_poseA_呆れ")
        voice "ch30_s_019"
        s "How long will it take?{#ch30_1_n045}"
        $ show_sprites("riv_poseB_悲しみ")
        voice "ch30_riv_009"
        riv "I intend to prepare as quickly as possible.\nBut…{#ch30_1_n046}"
        voice "ch30_s_020"
        s "As quickly as possible?{#ch30_1_n047}"
        voice "ch30_riv_010"
        riv "As much as I can.{#ch30_1_n048}"
        $ show_sprites("s_poseB")
        voice "ch30_s_021"
        s "Why?\nThere were so many before.{#ch30_1_n049}"
        $ show_sprites("riv_poseA_呆れ")
        voice "ch30_riv_011"
        riv "I don't know myself.\nWe're dealing with a two-thousand-year-old book, you know?{#ch30_1_n050}"
        $ show_sprites("s_怒り")
        voice "ch30_s_022"
        s "Then what am I supposed to do?{#ch30_1_n051}"
        $ show_sprites("riv_poseB_悲しみ")
        voice "ch30_riv_012"
        riv "……{#ch30_1_n052}"
        $ show_sprites("s_poseA_呆れ")
        voice "ch30_s_023"
        s "Silent again… Give me a break…{#ch30_1_n053}"
        jump sel_join_322_ch30_1
    else:
        $ show_sprites("s_poseA_呆れ")
        voice "ch30_s_024"
        s "What are you plotting?{#ch30_1_n054}"
        $ show_sprites("riv_poseB_悲しみ")
        voice "ch30_riv_013"
        riv "Plotting, indeed…{#ch30_1_n055}"
        voice "ch30_s_025"
        s "With that attitude, of course I'd suspect you.{#ch30_1_n056}"
        voice "ch30_riv_014"
        riv "……{#ch30_1_n057}"
        $ show_sprites("riv_poseA_呆れ")
        voice "ch30_riv_015"
        riv "If suspecting me makes you feel better,\nI can't stop you.{#ch30_1_n058}"
        $ show_sprites("s_怒り_poseB")
        voice "ch30_s_026"
        s "H-Hey.{#ch30_1_n059}"
        $ show_sprites("riv hide")
        $ show_sprites("k_出_poseA_呆れ_left")
        voice "ch30_k_006"
        k "You lose, darling.\nCalm down a little.{#ch30_1_n060}"
        $ show_sprites("s_poseA")
        voice "ch30_s_027"
        s "Kirche!\nAm I the one in the wrong!?{#ch30_1_n061}"
        voice "ch30_k_007"
        k "I didn't say you were wrong.\nI just said shouting at Rivel won't get us anywhere,\nright?{#ch30_1_n062}"
        $ show_sprites("k hide")
        $ show_sprites("riv_出_left")
        voice "ch30_riv_016"
        riv "……{#ch30_1_n063}"
        voice "ch30_s_028"
        s "……{#ch30_1_n064}"
        jump sel_join_322_ch30_1

label sel_join_322_ch30_1:
    $ show_sprites("riv_出_poseA_center_悲しみ")
    voice "ch30_riv_017"
    riv "So that's how it is…\nI'll take my leave.{#ch30_1_n065}"
    $ show_sprites("t_出_left")
    $ show_sprites("s_出_poseA_怒り_right")
    voice "ch30_s_029"
    s "W-Wait!{#ch30_1_n066}"
    $ show_sprites("t_poseB_悲しみ")
    th "……{#ch30_1_t021}"
    $ show_sprites("s_悲しみ")
    th "She grabbed my sleeve again. She wants me\nto calm down, I suppose…{#ch30_1_t022}"
    th "…And while that was happening, Rivel left…{#ch30_1_t023}"

    call overlay_screen("title", "Siesta and Rivel{#ch30_1_title2}") from _call_overlay_screen_200
    $ fade_fx("控え室３ 昼", hide=True, new_music="bgmb26")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("s_基本服_poseA_center_悲しみ")
    voice "ch30_s_030"
    s "What's going on…\nSure, we have to wait until Rivel is ready,\nbut still.{#ch30_1_n067}"
    voice "ch30_s_031"
    s "Not being able to find a book…\nWhat am I supposed to do?{#ch30_1_n068}"
    $ show_sprites("si_基本服_poseA_悲しみ_left")
    $ show_sprites("s_出_right")
    voice "ch30_si_004"
    si "From the way she sounded,\nit seemed she had no idea\nhow long preparation would take.{#ch30_1_n069}"
    voice "ch30_s_032"
    s "If we keep going like this, Louise will just keep suffering.{#ch30_1_n070}"
    $ show_sprites("si hide")
    $ show_sprites("k_基本服_poseB_悲しみ_left")
    voice "ch30_k_008"
    k "What does 'no book can be found' even mean?{#ch30_1_n071}"
    $ show_sprites("s_poseB")
    voice "ch30_s_033"
    s "I don't know.\nI never even asked how many books\nthere were to begin with.{#ch30_1_n072}"
    $ show_sprites("k hide")
    $ show_sprites("t_基本服_平常_poseA_left")
    voice "ch30_t_005"
    t "Thinking about it is useless.{#ch30_1_n073}"
    $ show_sprites("s_怒り")
    voice "ch30_s_034"
    s "Why?{#ch30_1_n074}"
    voice "ch30_t_006"
    t "Not enough information.\nToo many unknowns.{#ch30_1_n075}"
    $ show_sprites("t_poseB")
    voice "ch30_t_007"
    t "Without enough material to judge,\nI can't reach a conclusion.{#ch30_1_n076}"
    $ show_sprites("t hide")
    $ show_sprites("k_出_平常_poseA_left")
    voice "ch30_k_009"
    k "Well, yes.{#ch30_1_n077}"
    $ show_sprites("k_poseB_笑い")
    voice "ch30_k_010"
    k "If we were dealing with a man,\nI could ask with my body, but\nwith Rivel, that won't work either…{#ch30_1_n078}"
    $ show_sprites("s_poseA_呆れ")
    voice "ch30_s_035"
    s "Hey, now…{#ch30_1_n079}"
    $ show_sprites("s hide")
    $ show_sprites("si_基本服_平常_poseA_right")
    voice "ch30_si_005"
    si "I'll go talk to Miss Rivel again.{#ch30_1_n080}"
    $ show_sprites("k_平常_poseA")
    voice "ch30_k_011"
    k "Right, I'll go too.{#ch30_1_n081}"
    $ show_sprites("k hide")
    $ show_sprites("s_出_poseA_悲しみ_left")
    voice "ch30_s_036"
    s "Wait.\nI'll go alone this time.{#ch30_1_n082}"
    $ show_sprites("si_呆れ_poseB")
    voice "ch30_si_006"
    si "Eh?\nAlone?{#ch30_1_n083}"
    voice "ch30_s_037"
    s "Yeah.{#ch30_1_n084}"
    $ show_sprites("si hide")
    $ show_sprites("k_出_悲しみ_right")
    voice "ch30_k_012"
    k "Darling.\nDon't get angry like before.{#ch30_1_n085}"
    voice "ch30_k_013"
    k "Maybe there really just isn't a book\nto be found.{#ch30_1_n086}"
    $ show_sprites("s_平常")
    voice "ch30_s_038"
    s "Got it.\nI won't get angry.\nWell, let's go!{#ch30_1_n087}"
    $ show_sprites("s_poseB_悲しみ")
    th "…Hmm?{#ch30_1_t024}"
    $ show_sprites("k hide")
    $ show_sprites("t_出_poseB_悲しみ_right")
    th "Um…{#ch30_1_t025}"
    $ show_sprites("s_平常")
    voice "ch30_s_039"
    s "Ah… Tabitha.{#ch30_1_n088}"
    $ show_sprites("s_poseA_悲しみ")
    voice "ch30_s_040"
    s "So, since I'm going,\ncould you let go of my sleeve?{#ch30_1_n089}"
    th "……{#ch30_1_t026}"
    voice "ch30_s_041"
    s "I won't rush or be rough.\nI'll calm down and talk properly.{#ch30_1_n090}"
    $ show_sprites("t_poseA")
    voice "ch30_t_008"
    t "…I see.{#ch30_1_n091}"
    $ show_sprites("s_poseB")
    th "She let go of my hand. But, strangely,\nI feel a little lonely…{#ch30_1_t027}"
    $ show_sprites("s hide")
    $ show_sprites("k_出_平常_poseB_left")
    voice "ch30_k_014"
    k "If you're scared of ghosts,\nyou can hold onto my clothes.{#ch30_1_n092}"
    $ show_sprites("t_呆れ_poseB")
    th "……{#ch30_1_t028}"
    voice "ch30_k_015"
    k "Don't hold back.\nWe're past that, aren't we?{#ch30_1_n093}"
    $ show_sprites("t_poseA")
    voice "ch30_t_009"
    t "…No.{#ch30_1_n094}"
    $ show_sprites("k hide")
    voice "ch30_il_004"
    il "You could hold Irukukuu's sleeve too, you know.{#ch30_1_n095}"
    $ show_sprites("t_怒り")
    voice "ch30_t_010"
    t "……{#ch30_1_n096}"
    $ shake_fx(strength=1)
    voice "ch30_il_005"
    il "Ow! What did you do that for, big sister?!{#ch30_1_n097}"
    th "No mercy for Irukukuu, huh…{#ch30_1_t029}"
    th "Oops, Rivel is leaving. I need to chase her quickly.{#ch30_1_t030}"
    $ fade_fx("図書館内部 昼", hide=True, new_music="bgmb26")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("s_出_poseA_center_悲しみ")
    voice "ch30_s_042"
    s "…Um.{#ch30_1_n098}"
    th "Which way…?{#ch30_1_t031}"
    th "Ah… there she is!{#ch30_1_t032}"
    $ show_sprites("s_poseB")
    voice "ch30_s_043"
    s "Rivel, wait.{#ch30_1_n099}"
    $ show_sprites("riv_基本服_poseB_悲しみ_left")
    $ show_sprites("s_出_right")
    voice "ch30_riv_018"
    riv "Ah, Saito…{#ch30_1_n100}"
    $ show_sprites("s_poseA")
    voice "ch30_s_044"
    s "Something serious is happening, isn't it?\nEven I can tell that much.{#ch30_1_n101}"
    $ show_sprites("s_怒り")
    voice "ch30_s_045"
    s "What's really going on?\nTell me the truth!{#ch30_1_n102}"
    voice "ch30_riv_019"
    riv "……{#ch30_1_n103}"
    $ show_sprites("s_平常_poseB")
    voice "ch30_s_046"
    s "Then just tell me what you can.\nWon't you say something?{#ch30_1_n104}"
    $ show_sprites("riv_平常")
    voice "ch30_riv_020"
    riv "What I can tell you?\nLet me see…\nFor example, rain…{#ch30_1_n105}"
    $ show_sprites("s_呆れ")
    voice "ch30_s_047"
    s "Huh?\nRain?{#ch30_1_n106}"
    $ show_sprites("riv_poseA")
    voice "ch30_riv_021"
    riv "Yes.\nRain.{#ch30_1_n107}"
    voice "ch30_riv_022"
    riv "If you had to leave the house\nand it was raining, what would you do?{#ch30_1_n108}"
    $ show_sprites("s_poseA")
    voice "ch30_s_048"
    s "I'd take an umbrella, obviously.{#ch30_1_n109}"
    voice "ch30_riv_023"
    riv "That's exactly it.{#ch30_1_n110}"
    $ show_sprites("s_悲しみ")
    voice "ch30_s_049"
    s "I have no idea what you mean…{#ch30_1_n111}"
    $ show_sprites("riv_呆れ_poseB")
    voice "ch30_riv_024"
    riv "In other words…{#ch30_1_n112}"
    $ show_sprites("riv_平常_poseA")
    voice "ch30_riv_025"
    riv "When it rains, you change what you carry.\nBut you never think to change the weather —\nright?{#ch30_1_n113}"
    $ show_sprites("s_poseB")
    voice "ch30_s_050"
    s "The way you say it, it sounds like\nsomething terrible is going to happen.{#ch30_1_n114}"
    $ show_sprites("riv_悲しみ")
    voice "ch30_riv_026"
    riv "……{#ch30_1_n115}"
    $ show_sprites("s_poseA")
    voice "ch30_s_051"
    s "Is this 'terrible thing' something\nwe can handle?{#ch30_1_n116}"
    voice "ch30_riv_027"
    riv "……{#ch30_1_n117}"
    voice "ch30_s_052"
    s "Rivel, why won't you tell me anything?\nWe haven't known each other long, but\nwe've been through this together, haven't we?{#ch30_1_n118}"
    $ show_sprites("riv_poseB")
    voice "ch30_riv_028"
    riv "I can't say any more right now.{#ch30_1_n119}"
    $ show_sprites("s_呆れ_poseB")
    voice "ch30_s_053"
    s "……{#ch30_1_n120}"
    th "This is a problem. We're getting nowhere…{#ch30_1_t033}"

    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    jump ch30_2


# PROVISIONAL E7 stub - removed when part 30_2 is ported.
label ch30_2:
    return
