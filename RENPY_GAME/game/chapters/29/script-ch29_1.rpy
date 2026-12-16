# ============================================================
# Chapter 29, part 1 - script-ch29_1.rpy
# JA canon: chapter_29_scenes0312-0321.txt, scenes 0312+0313+0314+0315.
# 128 talk() (all voiced) + 13 thoughts + 1 menu (3 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM/CG, title tags K=186..189.
# ============================================================

label ch29_1:

    call overlay_screen("title", "Siesta and Rivel{#ch29_1_title1}") from _call_overlay_screen_186
    $ dissolve_fx("ev03B", type="cg")  # PROVISIONAL symbolic CG
    th "Today the princess came in person to check on Louise.{#ch29_1_t001}"
    th "Louise, who hasn't got her memory back,\nis almost pitifully humble…{#ch29_1_t002}"
    voice "ch29_h_001"
    h "Louise, how are you feeling?{#ch29_1_n001}"
    voice "ch29_s_001"
    s "Your Highness…{#ch29_1_n002}"
    voice "ch29_l_001"
    l "Y-Your Majesty…!\nWhat are you doing here!{#ch29_1_n003}"
    voice "ch29_h_002"
    h "Ah, you needn't get up, Louise.\nI heard you remembered your name,\nso I came to see how you were.{#ch29_1_n004}"
    voice "ch29_l_002"
    l "Why did Her Majesty come\nall the way to see me?{#ch29_1_n005}"
    voice "ch29_h_003"
    h "Because you are my friend, of course.\nIt's only natural to worry about a friend, isn't it?{#ch29_1_n006}"
    $ dissolve_fx("ev03C", type="cg")  # PROVISIONAL symbolic CG
    voice "ch29_l_003"
    l "A friend… That's too much honor.\nAnd yet I can't remember a thing…{#ch29_1_n007}"
    voice "ch29_l_004"
    l "My heart feels so happy.\nBut I don't know why I feel happy.{#ch29_1_n008}"
    voice "ch29_h_004"
    h "That's all right, Louise.\nDon't push yourself now.\nYou can take your time remembering.{#ch29_1_n009}"
    voice "ch29_l_005"
    l "U… sob…{#ch29_1_n010}"
    voice "ch29_s_002"
    s "Louise, you should rest soon.{#ch29_1_n011}"
    voice "ch29_l_006"
    l "But…\nHer Majesty is here…{#ch29_1_n012}"
    voice "ch29_h_005"
    h "Then it's an order from me.\nLouise, please rest easy.{#ch29_1_n013}"
    voice "ch29_l_007"
    l "I understand, Your Majesty…{#ch29_1_n014}"
    $ dissolve_fx("ev00C", type="cg")  # PROVISIONAL symbolic CG
    voice "ch29_h_006"
    h "Yes, do rest properly.\nLet's talk again when you feel better.{#ch29_1_n015}"
    voice "ch29_l_008"
    l "Yes…{#ch29_1_n016}"
    $ dissolve_fx("ev00B", type="cg")  # PROVISIONAL symbolic CG
    th "When Louise relaxed, she quietly closed her eyes.\nShe must have been anxious all this time…{#ch29_1_t003}"
    $ fade_fx("控え室２ 夜", hide=True, new_music="bgmb03")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("h_基本服_poseA_悲しみ_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch29_h_007"
    h "Familiar.\nI was unable to protect Louise\nand only ended up hurting her.{#ch29_1_n017}"
    voice "ch29_s_003"
    s "If we're talking about lack of power,\nI'm the familiar — the responsibility is mine.\nYou shouldn't blame yourself, Your Highness.{#ch29_1_n018}"
    $ show_sprites("h_poseB")
    voice "ch29_h_008"
    h "Ah, I'm sorry.\nI didn't mean it that way,\nbut…{#ch29_1_n019}"
    voice "ch29_s_004"
    s "I understand.\nBut right now, all we can do is\nwhat we can do — nothing more.{#ch29_1_n020}"
    $ show_sprites("h_平常")
    voice "ch29_h_009"
    h "You're right.\nLet's do what we can.{#ch29_1_n021}"
    voice "ch29_h_010"
    h "Then, at once.\nLet's ask Rivel about the situation.\nFamiliar, won't you come with me?{#ch29_1_n022}"
    voice "ch29_s_005"
    s "Understood.{#ch29_1_n023}"
    $ show_sprites("h_poseA")
    voice "ch29_h_011"
    h "You're Siesta, aren't you?{#ch29_1_n024}"
    $ show_sprites("s hide")
    $ show_sprites("si_基本服_poseA_怒り_right")
    voice "ch29_si_001"
    si "Y-Yes!?{#ch29_1_n025}"
    $ show_sprites("h_poseB")
    voice "ch29_h_012"
    h "Please take good care of Louise.{#ch29_1_n026}"
    $ show_sprites("si_poseB")
    voice "ch29_si_002"
    si "Y-Yes, of course!{#ch29_1_n027}"
    voice "ch29_h_013"
    h "But don't push yourself, either.\nI'd hate for you to collapse too.{#ch29_1_n028}"
    $ show_sprites("si_平常_poseA")
    voice "ch29_si_003"
    si "Yes, thank you.{#ch29_1_n029}"

    call overlay_screen("title", "Siesta and Rivel{#ch29_1_title2}") from _call_overlay_screen_187
    $ fade_fx("図書館内部 夜", hide=True, new_music="bgmb18")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("s_基本服_平常_poseA_left")
    $ show_sprites("h_基本服_平常_poseA_right")
    th "We've come to Rivel's room.{#ch29_1_t004}"
    voice "ch29_h_014"
    h "Miss Rivel.\nMay I trouble you for a moment?{#ch29_1_n030}"
    voice "ch29_riv_001"
    riv "That voice is Her Majesty's.\nI understand — I'll open at once.{#ch29_1_n031}"
    $ show_sprites("s hide")
    $ show_sprites("riv_基本服_平常_poseA_left")
    voice "ch29_riv_002"
    riv "I didn't expect you to come here today…{#ch29_1_n032}"
    voice "ch29_h_015"
    h "No, I simply heard Louise remembered her name\nand came to see how she was without thinking.{#ch29_1_n033}"
    voice "ch29_riv_003"
    riv "So, what brings you here?{#ch29_1_n034}"
    $ show_sprites("h_poseB")
    voice "ch29_h_016"
    h "I want you to tell me the future schedule.\nIf possible, I'd like to return Louise\nto herself as soon as we can…{#ch29_1_n035}"
    $ show_sprites("riv_poseB")
    voice "ch29_riv_004"
    riv "I will need time before the next book.{#ch29_1_n036}"
    $ show_sprites("h_悲しみ")
    voice "ch29_h_017"
    h "Time…?{#ch29_1_n037}"
    voice "ch29_riv_005"
    riv "Yes.\nFinding the remaining 'old books'\ntakes time.{#ch29_1_n038}"
    $ show_sprites("h_poseA")
    voice "ch29_h_018"
    h "But until now…{#ch29_1_n039}"
    $ show_sprites("riv_悲しみ")
    voice "ch29_riv_006"
    riv "There are fewer of them now, and\ntraces of the 'old books' have grown\nconsiderably weaker.{#ch29_1_n040}"
    $ show_sprites("riv_poseA_呆れ")
    voice "ch29_riv_007"
    riv "What's more, our opponent is ancient magic.\nThat means we can't afford carelessness…{#ch29_1_n041}"
    $ show_sprites("h_poseB")
    voice "ch29_h_019"
    h "How frustrating.\nLouise will be back any moment now.{#ch29_1_n042}"
    $ show_sprites("h_poseA")
    voice "ch29_h_020"
    h "Miss Rivel.\nCouldn't we do it sooner?{#ch29_1_n043}"
    $ show_sprites("riv_悲しみ")
    voice "ch29_riv_008"
    riv "It is possible to hurry.\nHowever, the danger increases.{#ch29_1_n044}"
    voice "ch29_h_021"
    h "I do not fear danger.\nWhat wouldn't I sacrifice for a friend?{#ch29_1_n045}"
    $ show_sprites("riv_怒り_poseB")
    voice "ch29_riv_009"
    riv "Then as a queen even more than as a woman,\nyou cannot expose yourself to danger.{#ch29_1_n046}"
    voice "ch29_riv_010"
    riv "Please be patient.\nA queen does not belong only to herself.{#ch29_1_n047}"
    $ show_sprites("h_平常")
    voice "ch29_h_022"
    h "I understand.\nI spoke too harshly — forgive me.{#ch29_1_n048}"
    $ show_sprites("riv_poseA_悲しみ")
    voice "ch29_riv_011"
    riv "No.\nI understand your feelings… quite well.{#ch29_1_n049}"
    $ show_sprites("h_poseB")
    voice "ch29_h_023"
    h "I've taken your time when you're busy.\nI'll be going now.{#ch29_1_n050}"
    voice "ch29_riv_012"
    riv "Not at all…{#ch29_1_n051}"
    $ show_sprites("riv hide")
    $ show_sprites("s_出_怒り_left")
    voice "ch29_s_006"
    s "Your Highness.\nIs it really all right to leave it like this!?{#ch29_1_n052}"
    $ show_sprites("h_poseA")
    voice "ch29_h_024"
    h "Let's go, familiar.\nIt can't be helped.{#ch29_1_n053}"

    call overlay_screen("title", "Siesta and Rivel{#ch29_1_title3}") from _call_overlay_screen_188
    $ fade_fx("図書館外観 夜", hide=True, new_music="bgmb27")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("s_基本服_poseA_悲しみ_left")
    $ show_sprites("h_基本服_poseB_悲しみ_right")
    voice "ch29_h_025"
    h "Even so…\nEverything was going so smoothly until now,\nand now it's taking time…{#ch29_1_n054}"
    voice "ch29_h_026"
    h "What on earth is happening?{#ch29_1_n055}"
    voice "ch29_s_007"
    s "It's… Rivel, isn't it?{#ch29_1_n056}"
    $ show_sprites("s_怒り")
    voice "ch29_s_008"
    s "Whoa.\nTexte.\nWere you here?{#ch29_1_n057}"
    $ show_sprites("s hide")
    $ show_sprites("tex_基本服_poseA_呆れ_left")
    voice "ch29_tex_001"
    tex "I've been here the whole time.\nHer Majesty is right — even I can see\nthat Rivel has been acting strange lately.{#ch29_1_n058}"
    $ show_sprites("h_poseA")
    voice "ch29_h_027"
    h "Yes.{#ch29_1_n059}"
    $ show_sprites("h hide")
    $ show_sprites("s_出_悲しみ_right")
    voice "ch29_s_009"
    s "By the way, that thing about investigating.\nHow did it go?{#ch29_1_n060}"
    $ show_sprites("tex_悲しみ")
    voice "ch29_tex_002"
    tex "Sorry, Saito.\nThe master's room, which I could always\nenter freely, has been locked against me lately.{#ch29_1_n061}"
    $ show_sprites("s_poseB")
    voice "ch29_s_010"
    s "Locked out?{#ch29_1_n062}"
    voice "ch29_tex_003"
    tex "They let me in at mealtimes, sure,\nbut lately the door's been open all the time.{#ch29_1_n063}"
    $ show_sprites("s_poseA")
    voice "ch29_s_011"
    s "I see…\nSo in the end, we still don't know anything.{#ch29_1_n064}"
    voice "ch29_tex_004"
    tex "Ah…\nSorry, man.\nI'll try asking around a bit more.{#ch29_1_n065}"
    $ show_sprites("tex_平常")
    voice "ch29_tex_005"
    tex "Well, I'm off on my patrol again.\nYour Majesty, staying up late is bad for your looks.{#ch29_1_n066}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_平常_poseB_right")
    voice "ch29_h_028"
    h "Thank you for your concern.\nGood night, then.{#ch29_1_n067}"
    $ show_sprites("tex hide")
    $ show_sprites("s_出_呆れ_left")
    voice "ch29_s_012"
    s "It's strange, isn't it…\nYour Highness.{#ch29_1_n068}"
    voice "ch29_s_013"
    s "Not even his own familiar can enter her room…\nIt seems you're right, Your Highness —\nsomething has happened.{#ch29_1_n069}"
    $ show_sprites("h_poseA_呆れ")
    voice "ch29_h_029"
    h "Yes, isn't it…?{#ch29_1_n070}"
    th "Now, how do I get Rivel to talk…\nThat's the question.{#ch29_1_t005}"
    $ show_sprites("h_平常")
    voice "ch29_h_030"
    h "Familiar.{#ch29_1_n071}"
    $ show_sprites("s_怒り")
    voice "ch29_s_014"
    s "Y-Yes!{#ch29_1_n072}"
    voice "ch29_h_031"
    h "Won't you search inside the library tonight?{#ch29_1_n073}"
    $ show_sprites("s_poseB_悲しみ")
    voice "ch29_s_015"
    s "Search?{#ch29_1_n074}"
    voice "ch29_h_032"
    h "There are so many things I'm worried about.\nCould you do it for me?{#ch29_1_n075}"
    $ show_sprites("s_poseA")
    voice "ch29_s_016"
    s "Haa…\nAll right.{#ch29_1_n076}"

    call overlay_screen("title", "Siesta and Rivel{#ch29_1_title4}") from _call_overlay_screen_189
    $ fade_fx("控え室３ 夜", hide=True, new_music="bgm18")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("si_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_poseA_悲しみ_right")
    voice "ch29_si_004"
    si "How did it go, Saito?\nDid you find out about the next book?{#ch29_1_n077}"
    voice "ch29_s_017"
    s "Not at all.\nRivel told me it'll take\na little more time.{#ch29_1_n078}"
    $ show_sprites("si_悲しみ")
    voice "ch29_si_005"
    si "Is that so…{#ch29_1_n079}"
    $ show_sprites("s hide")
    $ show_sprites("h_基本服_poseA_悲しみ_right")
    voice "ch29_h_033"
    h "Yes…\nBut just between us —\nI have a bad feeling.{#ch29_1_n080}"
    $ show_sprites("si hide")
    $ show_sprites("tf_基本服_poseB_悲しみ_left")
    voice "ch29_tf_001"
    tf "A bad feeling?{#ch29_1_n081}"
    voice "ch29_h_034"
    h "Yes.\nI feel that something we don't know about\nis happening…{#ch29_1_n082}"
    voice "ch29_tf_002"
    tf "……{#ch29_1_n083}"
    $ show_sprites("tf hide")
    $ show_sprites("si_出_left")
    voice "ch29_si_006"
    si "……{#ch29_1_n084}"
    $ show_sprites("h hide")
    $ show_sprites("s_出_right")
    voice "ch29_s_018"
    s "So…\nI was thinking of doing a patrol\nwith the princess…{#ch29_1_n085}"
    $ show_sprites("si_疑念")
    voice "ch29_si_007"
    si "Saito.\nWho are you going patrol with?{#ch29_1_n086}"
    $ show_sprites("s_poseB")
    voice "ch29_s_019"
    s "Eh?{#ch29_1_n087}"
    $ show_sprites("si_笑い")
    voice "ch29_si_008"
    si "Who are you going patrol with?{#ch29_1_n088}"
    th "Siesta's eyes.\nThey're seriously scary…{#ch29_1_t006}"
    $ show_sprites("s_poseA_笑い")
    voice "ch29_s_020"
    s "I said I'd go around with the princess…{#ch29_1_n089}"
    $ show_sprites("si_平常")
    voice "ch29_si_009"
    si "That means the two of you, right?{#ch29_1_n090}"
    $ show_sprites("s_呆れ")
    voice "ch29_s_021"
    s "Y-Yes, but…{#ch29_1_n091}"
    $ show_sprites("si_笑い")
    voice "ch29_si_010"
    si "Saito.\nI prepared a lottery just in case\nsomething like this happened.{#ch29_1_n092}"
    voice "ch29_si_011"
    si "Fortunately, with Miss Tiffania, Her Majesty\nand you, that makes exactly four.{#ch29_1_n093}"
    $ show_sprites("si_平常")
    voice "ch29_si_012"
    si "No hard feelings.\nHow about deciding the pairs\nby drawing lots?{#ch29_1_n094}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_怒り_right")
    voice "ch29_h_035"
    h "Understood.\nNo hard feelings, was it?{#ch29_1_n095}"
    voice "ch29_si_013"
    si "Yes.{#ch29_1_n096}"
    $ show_sprites("h hide")
    $ show_sprites("tf_出_poseA_怒り_right")
    voice "ch29_tf_003"
    tf "I understand…{#ch29_1_n097}"
    th "What the— this tension!\nIf I make a sound, death itself\nseems to be waiting for me…{#ch29_1_t007}"
    voice "ch29_si_014"
    si "Now, Saito.\nPlease draw.{#ch29_1_n098}"
    $ show_sprites("tf hide")
    $ show_sprites("s_出_怒り_right")
    voice "ch29_s_022"
    s "E-Eep.{#ch29_1_n099}"
    $ show_sprites("si hide")
    $ show_sprites("h_出_笑い_left")
    voice "ch29_h_036"
    h "Familiar, what are you afraid of?\nIt's just a lottery.{#ch29_1_n100}"
    $ show_sprites("h hide")
    $ show_sprites("tf_出_poseB_笑い_left")
    voice "ch29_tf_004"
    tf "Indeed, Saito.\nCome on, draw.{#ch29_1_n101}"
    $ show_sprites("s_出_center_疑念")
    th "Those smiles of theirs are what scare me…{#ch29_1_t008}"
    $ show_sprites("s_平常")
    th "The lots are decided by the colors\non the ends of four threads, it seems.{#ch29_1_t009}"
    $ show_sprites("s_怒り")
    th "I'll choose!\nI'll show them I can choose!{#ch29_1_t010}"
    $ choice_result = None
    menu:
        "The first thread{#ch29_1_e01}":
            $ choice_result = "c1"
        "The second thread{#ch29_1_e02}":
            $ choice_result = "c2"
        "The third thread{#ch29_1_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch29_s_023"
        s "Hah!\nWhatever happens, happens!{#ch29_1_n102}"
        $ show_sprites("si_出_平常_left")
        $ show_sprites("s_出_right")
        voice "ch29_si_015"
        si "Oh, Saito is on the red team…{#ch29_1_n103}"
        jump sel_join_315_ch29_1
    elif choice_result == "c2":
        $ show_sprites("s_平常")
        voice "ch29_s_024"
        s "Let's see how this goes.{#ch29_1_n104}"
        $ show_sprites("si_出_平常_left")
        $ show_sprites("s_出_right")
        voice "ch29_si_016"
        si "Oh, Saito is on the red team…{#ch29_1_n105}"
        jump sel_join_315_ch29_1
    else:
        voice "ch29_s_025"
        s "I get the feeling this thread is\ncalling to me!{#ch29_1_n106}"
        $ show_sprites("si_出_平常_left")
        $ show_sprites("s_出_right")
        voice "ch29_si_017"
        si "Oh, Saito is on the red team…{#ch29_1_n107}"
        jump sel_join_315_ch29_1

label sel_join_315_ch29_1:
    $ show_sprites("si_悲しみ")
    voice "ch29_si_018"
    si "I'm…\non the blue team…{#ch29_1_n108}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_poseA_悲しみ_right")
    voice "ch29_tf_005"
    tf "Me too…\nBlue team…{#ch29_1_n109}"
    $ show_sprites("h_出_poseB_笑い_left")
    $ show_sprites("s_出_平常_right")
    voice "ch29_h_037"
    h "Which means…\nOh, I'm on the red team.{#ch29_1_n110}"
    $ show_sprites("h_poseA")
    voice "ch29_h_038"
    h "Well, it seems I'm the one who gets to\nwalk with my familiar.{#ch29_1_n111}"
    $ show_sprites("s_笑い")
    voice "ch29_s_026"
    s "Hahaha…\nNice to walk with you, Your Highness.{#ch29_1_n112}"
    $ show_sprites("si_出_center_疑念")
    voice "ch29_si_019"
    si "Is this really all right…\nReally all right…?{#ch29_1_n113}"
    voice "ch29_si_020"
    si "Alone together…\nAlone in the library at night…{#ch29_1_n114}"
    th "Right now, behind Siesta —\na flame aura…?!{#ch29_1_t011}"
    $ show_sprites("si_平常")
    voice "ch29_si_021"
    si "Saito.{#ch29_1_n115}"
    $ show_sprites("si_出_left")
    $ show_sprites("s_出_悲しみ_right")
    voice "ch29_s_027"
    s "E-Eh, what is it…?{#ch29_1_n116}"
    $ show_sprites("si_怒り_poseB")
    voice "ch29_si_022"
    si "No, you may not!{#ch29_1_n117}"
    $ show_sprites("s_呆れ")
    voice "ch29_s_028"
    s "I mean… what is…?{#ch29_1_n118}"
    $ show_sprites("si hide")
    $ show_sprites("tf_出_平常_poseB_left")
    voice "ch29_tf_006"
    tf "I trust you, Saito.{#ch29_1_n119}"
    $ show_sprites("s_poseB")
    voice "ch29_s_029"
    s "Y-Yes…{#ch29_1_n120}"
    $ show_sprites("tf hide")
    $ show_sprites("h_出_笑い_left")
    voice "ch29_h_039"
    h "Hehe.\nIt's fine.\nMy familiar is a gentleman.{#ch29_1_n121}"
    $ show_sprites("s_poseA_笑い")
    voice "ch29_s_030"
    s "T-That's right.\nAhahahaha…{#ch29_1_n122}"
    voice "ch29_h_040"
    h "And no hard feelings.\nThat's right?{#ch29_1_n123}"
    $ show_sprites("si_出_poseA_怒り_left")
    $ show_sprites("tf_出_poseA_怒り_right")
    voice "ch29_si_023"
    si "……{#ch29_1_n124}"
    voice "ch29_tf_007"
    tf "……{#ch29_1_n125}"
    th "Mom. I'm under so much pressure right now.{#ch29_1_t012}"
    $ show_sprites("h_出_center")
    voice "ch29_h_041"
    h "Then everyone, let's do our best on patrol.\nThe two of you, do be careful.{#ch29_1_n126}"
    $ show_sprites("si_出_怒り_left")
    $ show_sprites("tf_出_怒り_right")
    voice "ch29_si_024"
    si "Yes.{#ch29_1_n127}"
    voice "ch29_tf_008"
    tf "Understood.{#ch29_1_n128}"
    th "Girls are impossible to understand.{#ch29_1_t013}"

    # scene end: 【移動】 図書館２Ｆ→0318 / 図書館１Ｆ→0319 / 図書館２Ｆ→0320 / 控え室→0321.
    # moveinit/moveadd/move not ported; hub labels are defined in parts 29_2/29_3.
    $ sprite_choice([
        {"text": "Library, 2nd floor", "target": "scene0318_ch29_2"},
        {"text": "Library, 1st floor", "target": "scene0319_ch29_3"},
        {"text": "Library, 2nd floor (other)", "target": "scene0320_ch29_3"},
        {"text": "The changing room", "target": "scene0321_ch29_3"},
    ])

    # printed chapter order continues in part 29_2.
    jump ch29_2


# PROVISIONAL E7 stub - removed when part 29_2 is ported.
label ch29_2:
    return
