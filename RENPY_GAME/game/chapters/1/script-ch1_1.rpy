# RENPY_GAME/game/chapters/1/script-ch1_1.rpy
# Part 1_1: canonical JA source chapter_01_scenes0000-0011.txt lines 1-633
# EN base written from JA; JA/RU translations live in tl/{japanese,russian}.
# Unported events (BGM/SE/CG/sprites/layers): no proven id-to-asset mapping
# (see WORKFLOW/reports/ch1/1.md, PROVISIONAL in log.md).

label ch1:

    call overlay_screen("title", "Survival Island") from _call_overlay_screen_1
    voice "ch1_unk_001"
    unk "Sai…"
    th "Ugh… Uu…"
    voice "ch1_unk_002"
    unk "Saito."
    th "I… What on earth…"
    voice "ch1_unk_003"
    unk "Saito!!"
    play sound "seb14"
    voice "ch1_s_001"
    s "Ah!"
    stop music fadeout 1.0
    play music bgmb04  # PROVISIONAL: JA BGM bgmb04, no numeric K
    $ show_sprites("ルイズ 水着 呆れ ポーズＢ")
    voice "ch1_l_001"
    l "Honestly, how long are you going to sleep?"
    $ show_sprites(("ルイズ", "サイト 水着 ポーズＡ 呆れ"))
    voice "ch1_s_002"
    s "Ah… Huh?"
    th "Why am I in a place like this… or rather, where is this?"
    $ show_sprites("キュルケ 水着 ポーズＡ 呆れ")
    voice "ch1_k_001"
    k "What? Still half-asleep?"
    $ update_sympathy(10, char_key="tiffania")
    $ show_sprites("ティファニア 平常 水着 ポーズＡ")
    voice "ch1_tf_001"
    tf "Saito-san, are you all right?"
    $ show_sprites("モンモランシー 水着 ポーズＡ 疑念")
    voice "ch1_m_001"
    m "Well, you've got some nerve, napping at this hour."
    $ update_sympathy(5, char_key="cattleya")
    $ show_sprites("カトレア 平常 水着 ポーズＡ")
    voice "ch1_c_001"
    c "Now, now, a lot has happened, and Saito-san must be tired."
    $ show_sprites("サイト 平常")
    voice "ch1_s_003"
    s "Er… Ah, huh? Eh?"
    $ show_sprites("ルイズ 水着 ポーズＡ 疑念")
    voice "ch1_l_002"
    l "Saito… Are you still half-asleep?"
    voice "ch1_s_004"
    s "Wait a second! Why is everyone in swimsuits?!"
    th "My eyes… I don't know where to look…"
    th "On top of everything, Kirche, Tiffania, and Sis are doing something outrageous…"
    th "At a time like this, I should calm down by looking at Montmorency or Louise…"
    $ show_sprites("サイト 照れ")
    $ show_sprites(("キュルケ 平常 水着 ポーズＡ", "ティファニア 平常 水着 ポーズＢ"))
    $ show_sprites(("ルイズ 平常 水着 ポーズＢ", "モンモランシー 平常 水着 ポーズＡ", "ルイズ ポーズＡ 怒り"))
    voice "ch1_l_003"
    l "Saaaitooo… What were you thinking just now?"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch1_s_005"
    s "Eep!"
    $ show_sprites("モンモランシー 水着 ポーズＡ 疑念")
    voice "ch1_m_002"
    m "Oh, Louise. What a coincidence. I was getting a really unpleasant feeling myself…"
    $ show_sprites("サイト ポーズＢ")
    voice "ch1_s_006"
    s "Eeek!!!"
    $ show_sprites("ルイズ 水着 ポーズＢ 笑い")
    voice "ch1_l_004"
    l "It's all right. I probably won't be angry, so tell me honestly."
    $ show_sprites("モンモランシー 平常 水着 ポーズＡ")
    voice "ch1_m_003"
    m "Yes. If you confess honestly, I'll probably laugh and forgive you."
    $ show_sprites("サイト 平常")
    voice "ch1_s_007"
    s "I—I just can't take that at face value!"
    $ show_sprites("ティファニア 平常 水着 ポーズＡ")
    voice "ch1_tf_002"
    tf "U-um… The quarrel…"
    $ show_sprites(("ティファニア", "カトレア 平常 水着 ポーズＢ"))
    voice "ch1_c_002"
    c "True. A quarrel produces nothing."
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1_l_005"
    l "But…"
    $ show_sprites("モンモランシー 水着 ポーズＡ 怒り")
    voice "ch1_m_004"
    m "If this keeps up, my dignity is at stake!"
    $ show_sprites("キュルケ 平常 水着 ポーズＡ")
    voice "ch1_k_002"
    k "Hmph. Taking your inferiority complex out on Saito is shameful."
    $ show_sprites(("ルイズ 水着 呆れ ポーズＢ", "モンモランシー 水着 ポーズＡ 呆れ"))
    voice "ch1_l_006"
    l "Ugh…"
    voice "ch1_m_005"
    m "Guh…"
    th "Whoa… Straight from the front — that's Kirche for you."
    $ show_sprites("カトレア 平常 水着 ポーズＡ")
    voice "ch1_c_003"
    c "More than that, we have to decide what to do from now on."
    $ show_sprites(("カトレア", "サイト 標準 水着 ポーズＡ"))
    voice "ch1_s_008"
    s "…From now on?"
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1_l_007"
    l "Saito… Are you really all right?"
    $ show_sprites("サイト 呆れ")
    voice "ch1_s_009"
    s "Huh?"
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch1_l_008"
    l "Do you remember properly that the ship was wrecked?"
    $ show_sprites("サイト 悲しみ")
    voice "ch1_s_010"
    s "Shipwreck…"
    $ show_sprites("ルイズ 平常 水着 ポーズＢ")
    voice "ch1_l_009"
    l "Listen, I'm only wearing this because I have to. It's not to please you!"
    jump ch1_1_s1

label ch1_1_s1:

    call overlay_screen("title", "Survival Island") from _call_overlay_screen_2
    th "I remember! When I entered this book, I suddenly ended up on a sea voyage…"
    stop music fadeout 1.0
    $ fade_fx("BGA30A", type="cg", new_music="bgma09")  # PROVISIONAL: JA BGM bgma09, no numeric K
    voice "ch1_s_011"
    s "Ah, Louise!"
    $ show_sprites("ルイズ 呆れ ポーズＢ 貴族服")
    voice "ch1_l_010"
    l "…What? You. Why do you know my name?"
    $ show_sprites(("ルイズ", "サイト 平常 ポーズＡ 貴族服"))
    voice "ch1_s_012"
    s "Ah, no, well… I'm Saito. You're boarding this ship, right?"
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    voice "ch1_l_011"
    l "Yes, that's right, but…"
    voice "ch1_s_013"
    s "Actually, me too. It's quite a long voyage, and if we're on the same ship, I thought we should get along."
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1_l_012"
    l "So that's why you called out to me."
    $ show_sprites("サイト ポーズＡ 笑い 貴族服")
    voice "ch1_s_014"
    s "W-well… I guess… so."
    $ show_sprites("ルイズ ポーズＡ 笑い")
    voice "ch1_l_013"
    l "Hm, well, fine. I'm Louise. Nice to meet you."
    $ show_sprites("サイト 平常 ポーズＡ 貴族服")
    voice "ch1_s_015"
    s "Likewise. Let's get along from now on too."
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch1_l_014"
    l "Well, just try not to be an eyesore, won't you?"
    s "…"
    th "Well, that's how our meeting went. Of course, the Louise in this book didn't remember me at all…"
    th "And just when I thought we were setting sail…"
    $ dissolve_fx("BGA30A", type="cg")
    $ show_sprites("キュルケ ポーズＢ 笑い 貴族服")
    voice "ch1_k_003"
    k "I knew it, darling was on this ship too. Even inside a book, let's make lots of passionate memories."
    th "Met Kirche."
    $ show_sprites("ティファニア ポーズＢ 貴族服 悲しみ")
    voice "ch1_tf_003"
    tf "Ah, Saito-san. I finally found you. I thought I'd never see you again."
    th "Met Tiffania."
    $ show_sprites("カトレア ポーズＢ 貴族服 悲しみ")
    voice "ch1_c_004"
    c "Saito-san, I'm glad we finally met. By the way, I've started feeling unwell — what should I do?"
    th "Looking after Sis Cattleya."
    $ show_sprites("モンモランシー 怒り ポーズＢ 貴族服")
    voice "ch1_m_006"
    m "Honestly! You should have decided on a meeting place at least after entering the book!"
    voice "ch1_m_007"
    m "I was nearly left behind in that town, you know?"
    th "Got scolded by Montmorency."
    th "Well, while we were enjoying the voyage, a sudden great storm wrecked the ship."
    th "Before I knew it, I, Louise, Kirche, Tiffania, Sis and Montmorency had washed up on this desert island."
    th "Ugh… When I think about it, this is quite an outrageous situation, isn't it?"
    th "Probably, to finish the book, I have to get through this island life safely… most likely."
    jump ch1_1_s2

label ch1_1_s2:

    call overlay_screen("title", "Survival Island") from _call_overlay_screen_3
    $ dissolve_fx("BGA30A", type="cg")
    stop music fadeout 1.0
    play music bgmb04  # PROVISIONAL: JA BGM bgmb04, no numeric K
    $ show_sprites("ルイズ 平常 水着 ポーズＢ")
    voice "ch1_l_015"
    l "In any case!"
    $ show_sprites(("ルイズ", "サイト 平常 水着 ポーズＡ"))
    voice "ch1_s_016"
    s "Hmm?"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch1_l_016"
    l "Until rescue comes, we have to live on this island."
    $ show_sprites("ティファニア 水着 ポーズＡ 悲しみ")
    voice "ch1_tf_004"
    tf "Rescue… Will it really come?"
    $ show_sprites("モンモランシー 平常 水着 ポーズＡ")
    voice "ch1_m_008"
    m "Worrying about it now won't help. Unless you believe they'll come soon, you'll fall apart."
    $ show_sprites("カトレア 平常 水着 ポーズＡ")
    voice "ch1_c_005"
    c "Yes, and we're not alone. If we all cooperate, we can get through anything."
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1_s_017"
    s "Yeah. Maybe I shouldn't take it too seriously."
    $ show_sprites("ティファニア 平常 水着 ポーズＢ")
    voice "ch1_tf_005"
    tf "Yes…"
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1_l_017"
    l "Hold on! I'm not finished talking yet."
    $ show_sprites("モンモランシー 水着 ポーズＢ 悲しみ")
    voice "ch1_m_009"
    m "…Talk?"
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1_l_018"
    l "Since we're living here, we have to set some rules."
    $ show_sprites("ティファニア 平常 水着 ポーズＡ")
    voice "ch1_tf_006"
    tf "Rules?"
    $ show_sprites("ルイズ 笑い")
    voice "ch1_l_019"
    l "Yes, well, more than rules — a division of roles."
    $ show_sprites("ルイズ 平常")
    voice "ch1_l_020"
    l "Shelter and food — we have to prepare all of it ourselves."
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1_l_021"
    l "If everyone acts as they please, we'll never manage to live."
    $ show_sprites("カトレア 平常 水着 ポーズＢ")
    voice "ch1_c_006"
    c "True… That's right."
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1_s_018"
    s "Well, it looks like all sorts of things from the ship washed up on the beach…"
    $ show_sprites("サイト ポーズＢ")
    voice "ch1_s_019"
    s "First, let's gather it all and see what we can use, shall we?"
    $ show_sprites("キュルケ 平常 水着 ポーズＢ")
    voice "ch1_k_004"
    k "True, having tools makes quite a difference. Let's decide on roles later."
    voice "ch1_k_005"
    k "What we can do depends on what we find."
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1_l_022"
    l "……"
    $ show_sprites(("ティファニア 平常 水着 ポーズＢ", "カトレア 平常 水着 ポーズＡ"))
    voice "ch1_tf_007"
    tf "I think that's for the best too."
    voice "ch1_c_007"
    c "Then let's split up and gather tools. There was a clearing deeper in the island — we can carry them there."
    $ show_sprites(("キュルケ 平常 水着 ポーズＡ", "サイト 平常 水着 ポーズＡ"))
    voice "ch1_k_006"
    k "Then it's settled. Darling, I'll leave the heavy and bulky things to you."
    $ show_sprites("サイト ポーズＢ")
    voice "ch1_s_020"
    s "Got it."
    $ show_sprites("モンモランシー 平常 水着 ポーズＡ")
    voice "ch1_m_010"
    m "Give it your all, boy."
    $ show_sprites("サイト 笑い")
    voice "ch1_s_021"
    s "Yeah, yeah."
    $ show_sprites("キュルケ 水着 ポーズＡ 笑い")
    voice "ch1_k_007"
    k "Okay, let's break up for now!"
    $ show_sprites(("ティファニア 平常 水着 ポーズＢ", "モンモランシー 水着 ポーズＡ 呆れ"))
    voice "ch1_tf_008"
    tf "I wish we had cooking utensils…"
    voice "ch1_m_011"
    m "My alchemy gear… I wonder if any of it washed ashore."
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1_l_023"
    l "…… Honestly… Kirche, of all people, taking charge…"
    $ show_sprites(("ルイズ", "カトレア 平常 水着 ポーズＡ"))
    voice "ch1_c_008"
    c "Louise, don't pout like that."
    $ show_sprites("ルイズ 水着 怒り ポーズＢ")
    voice "ch1_l_024"
    l "Hah! I'm not pouting or anything!"
    th "That reaction is the best proof, if you ask me."
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch1_l_025"
    l "Hmph! I'm going too! Saito, don't you dare slack off!"
    $ show_sprites("カトレア")
    voice "ch1_c_009"
    c "My, my."
    $ show_sprites(("カトレア", "サイト 水着 ポーズＡ 呆れ"))
    voice "ch1_s_022"
    s "Ah… She's really thrown a fit…"
    $ show_sprites("カトレア ポーズＢ 笑い")
    voice "ch1_c_010"
    c "The Louise in this book can't be honest about her feelings. But that's what makes her cute."
    $ show_sprites("カトレア 平常")
    voice "ch1_c_011"
    c "Now, Saito-san. Let's go too."
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1_s_023"
    s "Yes. Ah… Sis, you're frail, so please don't overdo it."
    $ show_sprites("カトレア 水着 ポーズＡ 笑い")
    voice "ch1_c_012"
    c "Heh, thank you."
    th "　・　・"
    stop music fadeout 1.0
    play music bgma12  # PROVISIONAL: JA BGM bgma12, no numeric K
    voice "ch1_s_024"
    s "All right! That's everything."
    $ show_sprites(("サイト 平常 水着 ポーズＡ", "ルイズ 平常 水着 ポーズＡ"))
    voice "ch1_l_026"
    l "Quite a lot of things turned up, didn't they?"
    $ show_sprites("ティファニア 平常 水着 ポーズＡ")
    voice "ch1_tf_009"
    tf "Pots, knives, plates, cups… We've got most of the cooking utensils we need."
    $ show_sprites("カトレア 水着 ポーズＢ 悲しみ")
    voice "ch1_c_013"
    c "But there's no food at all, is there?"
    $ show_sprites("キュルケ 水着 ポーズＢ 悲しみ")
    voice "ch1_k_008"
    k "Well, even if there had been, it would have gone bad while we were drifting, I suppose."
    $ show_sprites("サイト 水着 ポーズＡ 悲しみ")
    voice "ch1_s_025"
    s "Then food is the one thing we'll have to provide for ourselves, I guess."
    $ show_sprites("ルイズ 平常 水着 ポーズＢ")
    voice "ch1_l_027"
    l "That part can't be helped. But luckily, this island seems to have plenty of plants and animals…"
    $ show_sprites("ティファニア 平常 水着 ポーズＢ")
    voice "ch1_tf_010"
    tf "We'll just have to hunt and fish, I suppose. There are probably edible plants too."
    $ show_sprites("モンモランシー 水着 ポーズＡ 悲しみ")
    voice "ch1_m_012"
    m "Uuugh… My lab equipment…"
    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1_s_026"
    s "Give up on that. Actually, it's a good thing it's gone."
    th "You can't be sure what kind of test subject you'd become."
    $ show_sprites("サイト 疑念")
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1_l_028"
    l "Now… This time we're deciding roles. Kirche, all right?"
    $ show_sprites("キュルケ 平常 水着 ポーズＡ")
    voice "ch1_k_009"
    k "Yes, yes, do as you like."
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch1_l_029"
    l "First, before assigning tasks and roles, let's choose a leader!"
    $ show_sprites("キュルケ 呆れ ポーズＢ")
    voice "ch1_k_010"
    k "A leader?"
    $ show_sprites(("ティファニア 平常 水着 ポーズＡ", "カトレア 平常 水着 ポーズＡ"))
    voice "ch1_tf_011"
    tf "A leader?"
    voice "ch1_c_014"
    c "A leader?"
    $ show_sprites(("モンモランシー 平常 水着 ポーズＡ", "サイト 水着 ポーズＡ 呆れ"))
    voice "ch1_m_013"
    m "A leader?"
    voice "ch1_s_027"
    s "A leader?"
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    voice "ch1_l_030"
    l "What's so strange about that? We're living as a group, so we need someone to bring everyone together."
    $ show_sprites(("ルイズ 平常", "ティファニア 水着 呆れ ポーズＢ"))
    voice "ch1_tf_012"
    tf "Ugh… Is that really so?"
    $ show_sprites("モンモランシー 水着 ポーズＡ 呆れ")
    voice "ch1_m_014"
    m "We don't really need something so troublesome, do we?"
    $ show_sprites("カトレア 平常 水着 ポーズＡ")
    voice "ch1_c_015"
    c "I, for one, think it's fine to have one."
    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1_s_028"
    s "Leader… Hmm."
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1_l_031"
    l "Saito, are you against it?"
    $ show_sprites("サイト 水着 ポーズＢ")
    voice "ch1_s_029"
    s "Well, I wouldn't say I'm against it, but…"
    $ show_sprites("キュルケ 平常 水着 ポーズＡ")
    voice "ch1_k_011"
    k "I'm against it."
    $ show_sprites("サイト ポーズＡ")
    voice "ch1_s_030"
    s "Kirche…"
    $ show_sprites("ルイズ 水着 怒り ポーズＢ")
    voice "ch1_l_032"
    l "What, do you have a problem with what I said?"
    voice "ch1_k_012"
    k "That's not it. I think having a leader is fine in itself."
    $ show_sprites("キュルケ 呆れ ポーズＢ")
    voice "ch1_k_013"
    k "But… the way this is going, Louise, aren't you going to say you should be the leader?"
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    voice "ch1_l_033"
    l "Hah!! You object to me being the leader?"
    $ show_sprites("キュルケ ポーズＡ")
    voice "ch1_k_014"
    k "Honestly, yes."
    $ show_sprites("ルイズ 水着 ポーズＢ")
    voice "ch1_l_034"
    l "…So you're saying you'd make a better leader than me, is that it?"
    $ show_sprites("キュルケ 水着 呆れ")
    voice "ch1_k_015"
    k "Don't jump to conclusions. I'm not interested in being a leader anyway."
    $ show_sprites("キュルケ 平常 水着")
    voice "ch1_k_016"
    k "But if we're choosing a leader, we should hear everyone's opinion, don't you think?"
    $ show_sprites("キュルケ 呆れ ポーズＢ")
    voice "ch1_k_017"
    k "Do you think you can just call yourself leader and have everyone follow you?"
    $ show_sprites("ルイズ 水着 ポーズＡ 悲しみ")
    voice "ch1_l_035"
    l "T-that's…"
    voice "ch1_k_018"
    k "So here's my proposal."
    voice "ch1_k_019"
    k "For now, why don't we all live together for a few days, then vote to decide on a leader?"
    $ show_sprites("キュルケ 平常 ポーズＡ")
    voice "ch1_k_020"
    k "If we live together for a while, we'll naturally see who's suited for it, won't we?"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1_l_036"
    l "……"
    voice "ch1_k_021"
    k "Darling, you think so too, don't you?"
    $ show_sprites("サイト 水着 ポーズＡ 悲しみ")
    voice "ch1_s_031"
    s "Huh! M-me? I…"
    menu:
        "Wouldn't that be fine?":
            jump ch1_1_agree
        "That's a difficult one, isn't it.":
            jump ch1_2
        "Why not Louise?":
            jump ch1_2_louise

label ch1_1_agree:

    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch1_s_032"
    s "I think what Kirche said is fine."
    voice "ch1_s_033"
    s "It makes sense, and then no one can complain, right?"
    $ show_sprites("キュルケ 水着 ポーズＢ 笑い")
    voice "ch1_k_022"
    k "Heh, I thought darling would say that."
    $ show_sprites("カトレア 平常 水着 ポーズＢ")
    voice "ch1_c_016"
    c "I don't mind that. Though if you asked me to do it, I'd have to decline…"
    jump ch1_2_join

