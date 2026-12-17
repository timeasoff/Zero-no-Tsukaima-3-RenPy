# ============================================================
# Chapter 30, part 2 - script-ch30_2.rpy
# JA canon: chapter_30_scenes0322-0331.txt, scenes 0324+0325+0326.
# 124 talk() (all voiced) + 42 thoughts + 1 menu (3 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM/CG, title tags K=201..203.
# ============================================================

label ch30_2:

    call overlay_screen("title", "Siesta and Rivel{#ch30_2_title1}") from _call_overlay_screen_201
    th "Back in the room, I told everyone about my exchange with Rivel.{#ch30_2_t001}"
    $ fade_fx("控え室３ 昼", hide=True, new_music="bgmb27")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("k_基本服_poseA_悲しみ_left")
    $ show_sprites("s_基本服_poseA_悲しみ_right")
    voice "ch30.2_k_001"
    k "Rain… hmm.{#ch30_2_n001}"
    voice "ch30.2_k_002"
    k "Does that mean Louise is caught up in something so big\nthat Rivel had to use rain as a metaphor?{#ch30_2_n002}"
    voice "ch30.2_s_001"
    s "I don't know.{#ch30_2_n003}"
    $ show_sprites("k_poseB")
    voice "ch30.2_k_003"
    k "Right…\nIn any case, until Rivel actually talks,\nthere's nothing we can do.{#ch30_2_n004}"
    $ show_sprites("s_poseB")
    th "In the end, we haven't moved forward at all.{#ch30_2_t002}"
    th "Even now, at this very moment, Louise is suffering…{#ch30_2_t003}"
    $ show_sprites("s_怒り")
    th "Ah! What should I do! I don't know!{#ch30_2_t004}"
    th "After coming all this way, I have to just sit and wait?!{#ch30_2_t005}"
    $ show_sprites("k hide")
    $ show_sprites("t_基本服_poseB_悲しみ_left")
    th "……{#ch30_2_t006}"
    $ show_sprites("s_poseA_悲しみ")
    th "Oops, Tabitha grabbed my sleeve again…{#ch30_2_t007}"
    $ show_sprites("s_平常")
    voice "ch30.2_s_002"
    s "You're telling me not to rush. I know.{#ch30_2_n005}"
    $ show_sprites("t_平常")
    voice "ch30.2_t_001"
    t "…No.\nI want you to come to town with me.{#ch30_2_n006}"
    $ show_sprites("s_呆れ")
    voice "ch30.2_s_003"
    s "Huh?\nTown?{#ch30_2_n007}"
    $ show_sprites("t_poseA")
    voice "ch30.2_t_002"
    t "I have an errand.{#ch30_2_n008}"
    $ show_sprites("s_poseB")
    voice "ch30.2_s_004"
    s "B-But…{#ch30_2_n009}"
    voice "ch30.2_t_003"
    t "Nothing will happen right away.{#ch30_2_n010}"
    $ show_sprites("s hide")
    $ show_sprites("k_出_poseA_right")
    voice "ch30.2_k_004"
    k "Tabitha, how do you know that?{#ch30_2_n011}"
    $ show_sprites("t_poseA")
    voice "ch30.2_t_004"
    t "'No book can be found.'{#ch30_2_n012}"
    $ show_sprites("k hide")
    $ show_sprites("s_出_poseA_悲しみ_right")
    voice "ch30.2_s_005"
    s "Could that be Rivel's way of telling us something in code?\nLike 'nothing will happen right now'?{#ch30_2_n013}"
    voice "ch30.2_t_005"
    t "Yes.{#ch30_2_n014}"
    $ show_sprites("s_poseB")
    th "Hmm, can I trust that? The rain story and all —\nshe was certainly speaking suggestively…{#ch30_2_t008}"
    voice "ch30.2_t_006"
    t "Nothing happens if we stay here.\nWe're better off doing something else.{#ch30_2_n015}"
    $ show_sprites("s_poseA")
    voice "ch30.2_s_006"
    s "So you want me to come with you?{#ch30_2_n016}"
    voice "ch30.2_t_007"
    t "…Yes.{#ch30_2_n017}"
    $ show_sprites("s_平常")
    voice "ch30.2_s_007"
    s "Ugh…\nWell, if you have an errand, I'll come.{#ch30_2_n018}"
    $ show_sprites("t hide")
    $ show_sprites("si_基本服_poseA_怒り_left")
    voice "ch30.2_si_001"
    si "W-Wait! I want to come too…{#ch30_2_n019}"
    $ show_sprites("s hide")
    $ show_sprites("k_出_poseB_笑い右")
    voice "ch30.2_k_005"
    k "Oh, right.\nI have an errand too.\nDarling, I'm borrowing Siesta.{#ch30_2_n020}"
    $ show_sprites("si_poseB")
    voice "ch30.2_si_002"
    si "N-No! I want to be with Saito…!{#ch30_2_n021}"
    $ show_sprites("k_poseA")
    voice "ch30.2_k_006"
    k "You're the academy's maid, aren't you?\nThen you have to serve me too.{#ch30_2_n022}"
    $ show_sprites("si_poseA")
    voice "ch30.2_si_003"
    si "Th-That's true, but!\nBut then that means… just the two of us!{#ch30_2_n023}"
    $ show_sprites("k_平常")
    voice "ch30.2_k_007"
    k "Come on, let's go.\nIrukukuu, come too.{#ch30_2_n024}"
    $ show_sprites("si hide")
    voice "ch30.2_il_001"
    il "Eh, why?\nIrukukuu goes with big sister.{#ch30_2_n025}"
    voice "ch30.2_k_008"
    k "I'll feed you something delicious.{#ch30_2_n026}"
    voice "ch30.2_il_002"
    il "Does that mean… meat?{#ch30_2_n027}"
    $ show_sprites("k_笑い")
    voice "ch30.2_k_009"
    k "Yes!\nAll the meat you can eat!{#ch30_2_n028}"
    voice "ch30.2_il_003"
    il "Then I'm definitely going!\nBig sister, see you later. Kyui kyui!{#ch30_2_n029}"
    $ show_sprites("k_平常")
    voice "ch30.2_k_010"
    k "So… you two can take your time together.{#ch30_2_n030}"
    $ show_sprites("s_出_怒り_poseB_left")
    th "'Just the two of us' — why put that kind of pressure on me?!{#ch30_2_t009}"
    voice "ch30.2_k_011"
    k "Well, darling, Tabitha, do your best.{#ch30_2_n031}"
    voice "ch30.2_il_004"
    il "We're off! Kyui kyui!{#ch30_2_n032}"
    $ show_sprites("t_出_poseB_left")
    $ show_sprites("s_出_poseB_笑い_right")
    voice "ch30.2_s_008"
    s "Wonder what Tabitha's thinking? Ahaha…{#ch30_2_n033}"
    $ show_sprites("t_照れ")
    voice "ch30.2_t_008"
    t "…I don't know.{#ch30_2_n034}"
    voice "ch30.2_s_009"
    s "……{#ch30_2_n035}"
    $ show_sprites("s_出_poseA_center_悲しみ")
    th "Hmm? Did she look a little embarrassed?…\nWell, I'm imagining it.{#ch30_2_t010}"

    call overlay_screen("title", "Siesta and Rivel{#ch30_2_title2}") from _call_overlay_screen_202
    $ fade_fx("街 昼", hide=True, new_music="bgm29")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("t_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_呆れ_poseB_right")
    th "We've come to town. Now that I think about it,\nbeing alone with Tabitha is unusual.{#ch30_2_t011}"
    th "It's because I'm not used to it. Walking beside\nTabitha feels somehow uncomfortable.{#ch30_2_t012}"
    th "……{#ch30_2_t013}"
    $ show_sprites("s_怒り")
    th "Ugh. Did she notice I felt uncomfortable?{#ch30_2_t014}"
    $ show_sprites("s_悲しみ")
    th "No way she can tell that much.{#ch30_2_t015}"
    $ show_sprites("s_poseA")
    th "But… When Tabitha looks at me, I feel like\nshe sees right through me.{#ch30_2_t016}"
    th "……{#ch30_2_t017}"
    $ show_sprites("s_悲しみ")
    th "Ugh, she's still watching.{#ch30_2_t018}"
    $ show_sprites("s_平常_poseB")
    voice "ch30.2_s_010"
    s "Um, Tabitha.\nWhat's your errand in town?{#ch30_2_n036}"
    $ show_sprites("t_poseB")
    voice "ch30.2_t_009"
    t "I got word that the book I ordered has arrived.{#ch30_2_n037}"
    $ show_sprites("s_poseA")
    voice "ch30.2_s_011"
    s "The book you ordered?\nSo you came to pick it up at the shop?{#ch30_2_n038}"
    voice "ch30.2_t_010"
    t "Yes.\nThat bookstore there.{#ch30_2_n039}"
    th "There was a shop where Tabitha pointed.\nI see — it looks like it has lots of books.{#ch30_2_t019}"
    voice "ch30.2_s_012"
    s "Then let's go.{#ch30_2_n040}"
    $ fade_fx("裏街道 昼", hide=True, new_music="bgm29")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("t_出_平常_poseA_left")
    $ show_sprites("s_出_poseA_呆れ_right")
    voice "ch30.2_s_013"
    s "Hmm?\nThere's nobody in the shop…{#ch30_2_n041}"
    $ show_sprites("s_怒り")
    voice "ch30.2_s_014"
    s "Excuse me!\nIs anybody there?{#ch30_2_n042}"
    $ show_sprites("s_呆れ_poseB")
    voice "ch30.2_s_015"
    s "Huh?\nNobody's here?{#ch30_2_n043}"
    voice "ch30.2_t_011"
    t "There's a note on the desk.{#ch30_2_n044}"
    th "There's something written, but I can't read it…{#ch30_2_t020}"
    $ show_sprites("t_poseB")
    voice "ch30.2_t_012"
    t "'Back in the evening.'{#ch30_2_n045}"
    $ show_sprites("s_悲しみ")
    voice "ch30.2_s_016"
    s "Evening?{#ch30_2_n046}"
    $ show_sprites("t_poseA")
    voice "ch30.2_t_013"
    t "Yes.\nIt means the owner won't be back until evening.{#ch30_2_n047}"
    $ show_sprites("s_poseA")
    voice "ch30.2_s_017"
    s "I know that, but…{#ch30_2_n048}"
    voice "ch30.2_s_018"
    s "So he's out?\nWe came all this way for nothing…{#ch30_2_n049}"
    voice "ch30.2_s_019"
    s "Should we just leave the money and take the book?\nYou know which one you ordered, right?{#ch30_2_n050}"
    $ show_sprites("t_呆れ")
    voice "ch30.2_t_014"
    t "That's not right.\nTo get something precious, waiting is also needed.{#ch30_2_n051}"
    $ show_sprites("s_poseB")
    voice "ch30.2_s_020"
    s "Sorry.{#ch30_2_n052}"
    $ show_sprites("t_平常")
    voice "ch30.2_t_015"
    t "I understand how you feel.\nBut — 'truth is the daughter of time'…{#ch30_2_n053}"
    $ show_sprites("s_poseA_呆れ")
    voice "ch30.2_s_021"
    s "Daughter of time?\nI have no idea what that means…{#ch30_2_n054}"
    voice "ch30.2_t_016"
    t "Some things become clear, or are resolved,\nwith time.{#ch30_2_n055}"
    $ show_sprites("s_平常")
    voice "ch30.2_s_022"
    s "That's like 'more haste, less speed'.\nIt's a proverb from my home.{#ch30_2_n056}"
    voice "ch30.2_t_017"
    t "Forcing things won't get a good result.{#ch30_2_n057}"
    $ show_sprites("s_呆れ")
    voice "ch30.2_s_023"
    s "……{#ch30_2_n058}"
    $ show_sprites("s_悲しみ")
    voice "ch30.2_s_024"
    s "Maybe it's 'haste makes waste'?\nWell, I understand the logic, but…{#ch30_2_n059}"
    voice "ch30.2_t_018"
    t "Same.{#ch30_2_n060}"
    $ show_sprites("s_poseB")
    voice "ch30.2_s_025"
    s "Eh?{#ch30_2_n061}"
    voice "ch30.2_t_019"
    t "I only understand it in theory.\nI'm not convinced.\nBut I choose to think that way.{#ch30_2_n062}"
    $ show_sprites("s_poseA")
    voice "ch30.2_s_026"
    s "…I see…{#ch30_2_n063}"
    th "Even Tabitha is thinking about Louise, isn't she?{#ch30_2_t021}"
    th "And yet I'm the only one panicking…\nI'm failing as Louise's familiar.{#ch30_2_t022}"
    $ show_sprites("s_平常")
    voice "ch30.2_s_027"
    s "All right.\nYou're right, Tabitha.\nI'll learn to be patient too.{#ch30_2_n064}"
    voice "ch30.2_t_020"
    t "…That's good.{#ch30_2_n065}"
    th "……{#ch30_2_t023}"
    voice "ch30.2_s_028"
    s "Um…\nSorry for whining like that\nbefore.{#ch30_2_n066}"
    $ show_sprites("t_poseB")
    voice "ch30.2_t_021"
    t "It's fine.{#ch30_2_n067}"
    voice "ch30.2_t_022"
    t "Talking to someone often helps\nand sorts things out.{#ch30_2_n068}"
    $ show_sprites("s_poseB")
    voice "ch30.2_s_029"
    s "…I see.\nAs long as you forgive me, Tabitha.{#ch30_2_n069}"
    voice "ch30.2_s_030"
    s "So… what now?\nWait until evening?\nOr we could go back for a while.{#ch30_2_n070}"
    voice "ch30.2_t_023"
    t "…A walk.{#ch30_2_n071}"
    $ show_sprites("s_poseA")
    voice "ch30.2_s_031"
    s "That's true too.\nWe're already in town.\nSo where to?{#ch30_2_n072}"
    $ choice_result = None
    menu:
        "Go with Tabitha{#ch30_2_e01}":
            $ choice_result = "c1"
        "Have her come with me{#ch30_2_e02}":
            $ choice_result = "c2"
        "Split up for now{#ch30_2_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch30.2_s_032"
        s "I'll go wherever you want, Tabitha.{#ch30_2_n073}"
        $ show_sprites("t_平常_poseA")
        voice "ch30.2_t_024"
        t "Nowhere in particular.{#ch30_2_n074}"
        $ show_sprites("s_怒り")
        th "No way, Tabitha. Are you seriously going for a walk?!{#ch30_2_t024}"
        jump sel_join_325_ch30_2
    elif choice_result == "c2":
        th "Tabitha doesn't seem to want to go anywhere\nin particular. Should I take the lead?{#ch30_2_t025}"
        voice "ch30.2_s_033"
        s "I'd like you to come with me, is that okay?{#ch30_2_n075}"
        $ show_sprites("t_poseA")
        voice "ch30.2_t_025"
        t "…Mm.{#ch30_2_n076}"
        jump sel_join_325_ch30_2
    else:
        voice "ch30.2_s_034"
        s "Shall we split up for a while?\nWe'll meet here when the time comes.{#ch30_2_n077}"
        $ show_sprites("t_poseA_呆れ")
        voice "ch30.2_t_026"
        t "Split up?{#ch30_2_n078}"
        voice "ch30.2_s_035"
        s "Yeah.{#ch30_2_n079}"
        $ show_sprites("t_平常")
        voice "ch30.2_t_027"
        t "Then I'll stay with you.{#ch30_2_n080}"
        $ show_sprites("s_平常")
        voice "ch30.2_s_036"
        s "I-I see.{#ch30_2_n081}"
        th "I still can't tell what she's thinking.{#ch30_2_t026}"
        jump sel_join_325_ch30_2

label sel_join_325_ch30_2:
    th "Well then… where should we go…?{#ch30_2_t027}"

    # scene end: 【移動】 食堂→0328 / 市場→0329 / 街→0330 / 街道→0331.
    # moveinit/moveadd/move not ported; hub labels are defined in 30_3/30_4.
    $ sprite_choice([
        {"text": "The cafeteria", "target": "scene0328_ch30_3"},
        {"text": "The market", "target": "scene0329_ch30_4"},
        {"text": "The town square", "target": "scene0330_ch30_4"},
        {"text": "The highroad", "target": "scene0331_ch30_4"},
    ])


    call overlay_screen("title", "Siesta and Rivel{#ch30_2_title3}") from _call_overlay_screen_203
    $ fade_fx("裏街道 夕方", hide=True, new_music="bgm29")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("t_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    th "So, after wandering the town and killing time\nuntil evening, we returned to the bookstore.{#ch30_2_t028}"
    voice "ch30.2_s_037"
    s "Oh, looks like someone's here this time.{#ch30_2_n082}"
    voice "ch30.2_t_028"
    t "Wait here.{#ch30_2_n083}"
    voice "ch30.2_s_038"
    s "I'll come too.\nYou have a lot of packages, don't you?{#ch30_2_n084}"
    $ show_sprites("t_怒り")
    voice "ch30.2_t_029"
    t "No.{#ch30_2_n085}"
    $ show_sprites("s_呆れ")
    voice "ch30.2_s_039"
    s "Why?{#ch30_2_n086}"
    $ show_sprites("t_平常_poseB")
    voice "ch30.2_t_030"
    t "The books you read reflect your inner self.\nThat's why it's private.{#ch30_2_n087}"
    $ show_sprites("s_平常_poseB")
    voice "ch30.2_s_040"
    s "I see…{#ch30_2_n088}"
    th "True — what you read tells you about\na person's tastes and interests.{#ch30_2_t029}"
    th "Now that I think about it, what books does\nTabitha usually read?{#ch30_2_t030}"
    voice "ch30.2_t_031"
    t "I'll be back.{#ch30_2_n089}"
    $ show_sprites("s_poseA")
    voice "ch30.2_s_041"
    s "O-Oh…{#ch30_2_n090}"
    $ show_sprites("s_出_center")
    th "Tabitha went to pick up the book alone.{#ch30_2_t031}"
    $ dissolve_fx("ev70", type="cg")  # PROVISIONAL symbolic CG
    th "……{#ch30_2_t032}"
    voice "ch30.2_s_042"
    s "How did it go?{#ch30_2_n091}"
    $ dissolve_fx("ev74", type="cg")  # PROVISIONAL symbolic CG
    voice "ch30.2_t_032"
    t "I bought it.{#ch30_2_n092}"
    voice "ch30.2_s_043"
    s "Good for you.{#ch30_2_n093}"
    $ dissolve_fx("ev74A", type="cg")  # PROVISIONAL symbolic CG
    voice "ch30.2_t_033"
    t "Good.{#ch30_2_n094}"
    th "……{#ch30_2_t033}"
    th "Somehow, Tabitha looks really happy.{#ch30_2_t034}"
    $ dissolve_fx("ev06", type="cg")  # PROVISIONAL symbolic CG
    th "I put my hand on her head and patted her.{#ch30_2_t035}"
    th "……{#ch30_2_t036}"
    th "Hmm? Has Tabitha's expression softened?{#ch30_2_t037}"
    voice "ch30.2_s_044"
    s "I'm glad you got the book.{#ch30_2_n095}"
    voice "ch30.2_t_034"
    t "…Good.{#ch30_2_n096}"
    voice "ch30.2_s_045"
    s "I see.{#ch30_2_n097}"
    voice "ch30.2_t_035"
    t "I'm happy.{#ch30_2_n098}"
    voice "ch30.2_s_046"
    s "It was the book you wanted, right?{#ch30_2_n099}"
    voice "ch30.2_t_036"
    t "That's part of it, but also the hand on my head.{#ch30_2_n100}"
    $ dissolve_fx("ev70", type="cg")  # PROVISIONAL symbolic CG
    voice "ch30.2_s_047"
    s "Ah, sorry.\nI couldn't help it…{#ch30_2_n101}"
    voice "ch30.2_t_037"
    t "No.\nI was happy.{#ch30_2_n102}"
    voice "ch30.2_s_048"
    s "Eh?{#ch30_2_n103}"
    voice "ch30.2_t_038"
    t "It's nothing…{#ch30_2_n104}"
    voice "ch30.2_s_049"
    s "Really?{#ch30_2_n105}"
    th "Tabitha looks expressionless, but if you look\nclosely, her expression changes subtly.{#ch30_2_t038}"
    th "I don't fully understand what those changes mean,\nbut sometimes she looks worried about me…{#ch30_2_t039}"
    th "I'm worried about Louise, but I shouldn't make\nsomeone else worry about it.{#ch30_2_t040}"
    th "From now on, I need to act cheerful\nso she won't worry…{#ch30_2_t041}"
    voice "ch30.2_s_050"
    s "Speaking of which, Tabitha —\nis that book special to you?{#ch30_2_n106}"
    voice "ch30.2_t_039"
    t "Why do you think that?{#ch30_2_n107}"
    voice "ch30.2_s_051"
    s "Well, normally, if it were a textbook,\nyou'd have it delivered to the academy.\nThat's what nobles do, isn't it?{#ch30_2_n108}"
    voice "ch30.2_s_052"
    s "But going to the shop to pick it up yourself…\nI thought it must mean something special\nto you.{#ch30_2_n109}"
    voice "ch30.2_t_040"
    t "This book is unique.\nThere's no other like it.{#ch30_2_n110}"
    voice "ch30.2_s_053"
    s "Unique?\nFamous, or rare?{#ch30_2_n111}"
    voice "ch30.2_t_041"
    t "I had it long ago.{#ch30_2_n112}"
    voice "ch30.2_s_054"
    s "Long ago…{#ch30_2_n113}"
    voice "ch30.2_s_055"
    s "A book from your childhood,\nsomething to remember?{#ch30_2_n114}"
    th "……{#ch30_2_t042}"
    voice "ch30.2_s_056"
    s "Don't you have it at home?{#ch30_2_n115}"
    voice "ch30.2_t_042"
    t "I can't read it anymore.{#ch30_2_n116}"
    voice "ch30.2_s_057"
    s "Did you lose it?{#ch30_2_n117}"
    voice "ch30.2_t_043"
    t "Something like that.{#ch30_2_n118}"
    voice "ch30.2_s_058"
    s "A book of memories…\nI'd like to see what it is.{#ch30_2_n119}"
    voice "ch30.2_t_044"
    t "Not here.{#ch30_2_n120}"
    voice "ch30.2_s_059"
    s "Ah, we're on the street…\nRight.\nCan I see it later?{#ch30_2_n121}"
    voice "ch30.2_t_045"
    t "Mm.{#ch30_2_n122}"
    voice "ch30.2_s_060"
    s "Well, let's head back, Tabitha.\nEveryone's waiting, right?{#ch30_2_n123}"
    voice "ch30.2_t_046"
    t "Mm.{#ch30_2_n124}"

    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    jump ch30_3


# PROVISIONAL E7 stub - removed when part 30_3 is ported.
label ch30_3:
    return
