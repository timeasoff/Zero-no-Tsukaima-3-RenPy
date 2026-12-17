# ============================================================
# Chapter 32, part 1 - script-ch32_1.rpy
# JA canon: chapter_32_scenes0342-0352.txt, scenes 0342+0343+0344+0345.
# 115 talk() (all voiced) + 31 thoughts + 1 menu (3 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM/CG, title tags K=219..222.
# ============================================================

label ch32_1:

    call overlay_screen("title", "Cattleya's Trial{#ch32_1_title1}") from _call_overlay_screen_219
    $ fade_fx("空 昼", hide=True, new_music="bgmb10")  # symbolic BG/BGM PROVISIONAL
    th "Thanks to the princess's kindness, Louise was able to see a doctor.{#ch32_1_t001}"
    th "Since her condition has stabilized, everyone moved to the castle's waiting room.{#ch32_1_t002}"
    $ fade_fx("アンリエッタの部屋 昼", hide=True, new_music="bgmb10")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("e_基本服_poseA_怒り_left")
    $ show_sprites("c_基本服_poseA_悲しみ_right")
    voice "ch32_e_001"
    e "Even if she remembers, it's only her name.{#ch32_1_n001}"
    voice "ch32_c_001"
    c "I'm so worried… At least her body seems fine, which is a small mercy…{#ch32_1_n002}"
    $ show_sprites("e_poseB")
    voice "ch32_e_002"
    e "Of course! We can't have problems with her body too!{#ch32_1_n003}"
    $ show_sprites("c hide")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch32_s_001"
    s "Yes. Just knowing there's nothing wrong with her is a relief for now…{#ch32_1_n004}"
    $ show_sprites("e_呆れ")
    voice "ch32_e_003"
    e "Her forgetting about you is something I'd like to stay that way.{#ch32_1_n005}"
    $ show_sprites("s_悲しみ")
    voice "ch32_s_002"
    s "No way…!{#ch32_1_n006}"
    $ show_sprites("e hide")
    $ show_sprites("si_基本服_poseA_悲しみ_left")
    voice "ch32_si_001"
    si "But is she really going to be okay…?{#ch32_1_n007}"
    voice "ch32_si_002"
    si "And everyone else has gone back to the academy…{#ch32_1_n008}"
    $ show_sprites("s_平常")
    voice "ch32_s_003"
    s "Can't be helped. They're students; they can't stay here forever.{#ch32_1_n009}"
    voice "ch32_s_004"
    s "They said they'd come if we needed them.{#ch32_1_n010}"
    $ show_sprites("si hide")
    $ show_sprites("c_出_平常_poseB_left")
    voice "ch32_c_002"
    c "Everyone is so kind, isn't it?{#ch32_1_n011}"
    voice "ch32_s_005"
    s "Yes. Good friends.{#ch32_1_n012}"
    $ show_sprites("c_悲しみ")
    voice "ch32_c_003"
    c "I wish Louise would remember soon too…{#ch32_1_n013}"

    call overlay_screen("title", "Cattleya's Trial{#ch32_1_title2}") from _call_overlay_screen_220
    $ fade_fx("アンリエッタの部屋 昼", hide=True, new_music="bgmb11")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("e_基本服_poseA_怒り_left")
    $ show_sprites("s_基本服_poseA_悲しみ_right")
    voice "ch32_e_004"
    e "Now then, you.{#ch32_1_n014}"
    voice "ch32_s_006"
    s "Y-Yes!?{#ch32_1_n015}"
    $ dissolve_fx("ev04", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32_e_005"
    e "Did you thank Her Majesty for letting us use this room!?{#ch32_1_n016}"
    voice "ch32_s_007"
    s "Eh? Ah, yes, earlier, sort of…{#ch32_1_n017}"
    voice "ch32_e_006"
    e "'Sort of'!? That's why you untrained familiars are…{#ch32_1_n018}"
    th "Whoa… Looks like venting time has started.{#ch32_1_t003}"
    $ dissolve_fx("ev04A", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32_c_004"
    c "Big sister…{#ch32_1_n019}"
    $ dissolve_fx("ev04B", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32_e_007"
    e "You be quiet.{#ch32_1_n020}"
    voice "ch32_e_008"
    e "I have something to tell you about this whole matter.{#ch32_1_n021}"
    voice "ch32_s_008"
    s "Y-Yes, what is it?{#ch32_1_n022}"
    $ dissolve_fx("ev04", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32_e_009"
    e "That Louise ended up like this is, in part, Louise's own responsibility.{#ch32_1_n023}"
    $ dissolve_fx("ev04A", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32_c_005"
    c "Big sister, don't say that.{#ch32_1_n024}"
    $ dissolve_fx("ev04B", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32_e_010"
    e "No, that much is clear.{#ch32_1_n025}"
    voice "ch32_e_011"
    e "Her own carelessness. If she could use magic properly, this wouldn't have happened.{#ch32_1_n026}"
    $ dissolve_fx("ev04", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32_s_009"
    s "That's…{#ch32_1_n027}"
    th "The older sisters don't know about void magic… But I can't tell them…{#ch32_1_t004}"
    voice "ch32_e_012"
    e "But more than that!{#ch32_1_n028}"
    voice "ch32_s_010"
    s "More than that?{#ch32_1_n029}"
    voice "ch32_e_013"
    e "It's your responsibility as her familiar!{#ch32_1_n030}"
    voice "ch32_s_011"
    s "Wh-What!? What's that supposed to mean!?{#ch32_1_n031}"
    voice "ch32_e_014"
    e "Silence! A familiar's duty is to keep their master out of danger, isn't it!?{#ch32_1_n032}"
    voice "ch32_s_012"
    s "T-That's… true, but…{#ch32_1_n033}"
    voice "ch32_s_013"
    s "If Louise says she'll go alone or tells you not to come, there's no stopping her.{#ch32_1_n034}"
    voice "ch32_e_015"
    e "Did you say something?{#ch32_1_n035}"
    voice "ch32_s_014"
    s "N-No! Nothing!{#ch32_1_n036}"
    th "Scary… Too scary!{#ch32_1_t005}"
    th "This feels different from Louise's punishment mode — like standing on the edge of a cliff…{#ch32_1_t006}"
    voice "ch32_e_016"
    e "So… Since just waiting for Louise to recover is a waste of time…{#ch32_1_n037}"
    voice "ch32_s_015"
    s "…Gulp.{#ch32_1_n038}"
    voice "ch32_e_017"
    e "We'll conduct a test of your suitability as Louise's familiar.{#ch32_1_n039}"
    voice "ch32_s_016"
    s "An exam? A test!? Eh!?{#ch32_1_n040}"
    voice "ch32_s_017"
    s "Does a test mean I'll have to do something…?{#ch32_1_n041}"
    voice "ch32_e_018"
    e "Of course. Otherwise it wouldn't be a test.{#ch32_1_n042}"
    voice "ch32_s_018"
    s "If I pass…{#ch32_1_n043}"
    voice "ch32_e_019"
    e "Before that, let's discuss what happens if you fail.{#ch32_1_n044}"
    voice "ch32_e_020"
    e "You heard that Louise's memory is expected to return in a few days, didn't you?{#ch32_1_n045}"
    voice "ch32_s_019"
    s "Yes…{#ch32_1_n046}"
    voice "ch32_e_021"
    e "Until then is your test period.{#ch32_1_n047}"
    voice "ch32_s_020"
    s "Until Louise's memory returns…{#ch32_1_n048}"
    voice "ch32_e_022"
    e "Yes. And if you fail — if it's decided you're not fit to be a familiar.{#ch32_1_n049}"
    voice "ch32_s_021"
    s "And then…?{#ch32_1_n050}"
    voice "ch32_e_023"
    e "You'll be removed from Louise's side.{#ch32_1_n051}"
    voice "ch32_s_022"
    s "No way!{#ch32_1_n052}"
    voice "ch32_e_024"
    e "Naturally. Someone unfit to be a familiar has no place by Louise's side, does he!?{#ch32_1_n053}"
    voice "ch32_e_025"
    e "This is something Cattleya agreed to as well.{#ch32_1_n054}"
    th "So Cattleya too…{#ch32_1_t007}"
    voice "ch32_e_026"
    e "If you're confident as the Valliere family's familiar, you won't say you object, will you?{#ch32_1_n055}"
    th "……{#ch32_1_t008}"
    th "If I say I object, that'll probably count as failing right there…{#ch32_1_t009}"
    th "And, true… I let Louise out of my sight, so I suppose I'm partly to blame…{#ch32_1_t010}"
    th "Since this happened to Louise, it's only natural that people look harshly at me for failing to protect her.{#ch32_1_t011}"
    th "Honestly, I'm anxious myself.{#ch32_1_t012}"
    th "Whether someone like me, who can't do anything, should stay by Louise's side…{#ch32_1_t013}"
    th "In that case…{#ch32_1_t014}"
    th "……{#ch32_1_t015}"
    voice "ch32_e_027"
    e "Well? If you can't answer, that's a failing grade—{#ch32_1_n056}"
    voice "ch32_s_023"
    s "I'll do it.{#ch32_1_n057}"
    voice "ch32_si_003"
    si "Saito-san!?{#ch32_1_n058}"
    voice "ch32_s_024"
    s "I'll take that test. I'm Louise's familiar, after all. I'll pass easily and prove it.{#ch32_1_n059}"
    voice "ch32_e_028"
    e "Hmph, you're confident.{#ch32_1_n060}"
    voice "ch32_s_025"
    s "First, can you tell me what the test involves?{#ch32_1_n061}"
    $ dissolve_fx("ev04B", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32_e_029"
    e "First, watch how you speak!{#ch32_1_n062}"
    $ dissolve_fx("ev04A", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32_c_006"
    c "Big sister, calm down.{#ch32_1_n063}"
    $ dissolve_fx("ev04", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32_e_030"
    e "…Yes. I'm fine.{#ch32_1_n064}"
    voice "ch32_e_031"
    e "Now, about the test…{#ch32_1_n065}"

    call overlay_screen("title", "Cattleya's Trial{#ch32_1_title3}") from _call_overlay_screen_221
    $ fade_fx("空 昼", hide=True, new_music="bgmb10")  # symbolic BG/BGM PROVISIONAL
    th "The test seems to be solving tasks given by Louise's two older sisters.{#ch32_1_t016}"
    th "Now, what will I be made to do…?{#ch32_1_t017}"
    $ fade_fx("アンリエッタの部屋 昼", hide=True, new_music="bgmb10")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("c_基本服_平常_poseB_left")
    $ show_sprites("s_基本服_poseA_悲しみ_right")
    voice "ch32_c_007"
    c "Then, I'll go first.{#ch32_1_n066}"
    voice "ch32_s_026"
    s "G-Go easy on me…{#ch32_1_n067}"
    th "Cattleya wouldn't do anything so terrible…{#ch32_1_t018}"
    th "…I'd like to think so, but…{#ch32_1_t019}"
    $ show_sprites("s_怒り")
    th "I can't let my guard down! That strict Eleonore is right behind her!{#ch32_1_t020}"
    voice "ch32_c_008"
    c "Saito-san, are you prepared?{#ch32_1_n068}"
    $ show_sprites("s_poseB")
    voice "ch32_s_027"
    s "P-Prepared!?{#ch32_1_n069}"
    th "Does she intend to make me do something so dangerous!?{#ch32_1_t021}"
    $ show_sprites("c_poseA_笑い")
    voice "ch32_c_009"
    c "Uf… just kidding. Ufufu.{#ch32_1_n070}"
    $ show_sprites("s_poseA_呆れ")
    voice "ch32_s_028"
    s "J-Just a joke…?{#ch32_1_n071}"
    $ show_sprites("c_平常")
    voice "ch32_c_010"
    c "Surprised?{#ch32_1_n072}"
    $ show_sprites("s_悲しみ")
    voice "ch32_s_029"
    s "That wasn't a joke…{#ch32_1_n073}"
    $ show_sprites("c_poseB_笑い")
    voice "ch32_c_011"
    c "Oh my, sorry. But I do want you to be prepared.{#ch32_1_n074}"
    $ show_sprites("s_poseB")
    voice "ch32_s_030"
    s "!?{#ch32_1_n075}"
    $ show_sprites("c_平常")
    voice "ch32_c_012"
    c "The test is… accompanying me while I go shopping.{#ch32_1_n076}"
    voice "ch32_s_031"
    s "Shopping…?{#ch32_1_n077}"
    voice "ch32_c_013"
    c "Yes, shopping. There are various things I want to buy in town.{#ch32_1_n078}"
    $ show_sprites("c_poseA_悲しみ")
    voice "ch32_c_014"
    c "But I can't carry heavy things…{#ch32_1_n079}"
    voice "ch32_c_015"
    c "And I tire easily, so it'll be hard on you. That's why I said to be prepared.{#ch32_1_n080}"
    $ show_sprites("s_平常_poseA")
    voice "ch32_s_032"
    s "Ah, so that's it. Then leave it to me. I'll carry as much as you like, happily!{#ch32_1_n081}"
    th "And being with Cattleya, who raised Louise so ideally, is actually exciting…{#ch32_1_t022}"
    $ show_sprites("c hide")
    $ show_sprites("si_基本服_poseA_left_疑念")
    voice "ch32_si_004"
    si "Stare…{#ch32_1_n082}"
    $ show_sprites("s_怒り")
    th "S-Siesta's glare is fierce!! Did she see through my dirty thoughts? What a frightening maid!{#ch32_1_t023}"
    $ show_sprites("si_怒り_poseB")
    voice "ch32_si_005"
    si "Do your best, Saito-san!{#ch32_1_n083}"
    $ show_sprites("s_poseB_悲しみ")
    voice "ch32_s_033"
    s "Y-Yes…{#ch32_1_n084}"
    $ show_sprites("si hide")
    $ show_sprites("c_出_平常_left")
    voice "ch32_c_016"
    c "Then, shall we go?{#ch32_1_n085}"
    $ show_sprites("s_平常_poseA")
    voice "ch32_s_034"
    s "Ah, yes!{#ch32_1_n086}"

    call overlay_screen("title", "Cattleya's Trial{#ch32_1_title4}") from _call_overlay_screen_222
    $ fade_fx("市場 昼", hide=True, new_music="bgm29")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("c_基本服_poseB_笑い_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    th "Now we're out in town. Lots of people, and the noise is almost deafening…{#ch32_1_t024}"
    voice "ch32_c_017"
    c "Ah… It's lively, isn't it?{#ch32_1_n087}"
    voice "ch32_s_035"
    s "It's about the same as usual today, isn't it?{#ch32_1_n088}"
    $ show_sprites("c_poseA")
    voice "ch32_c_018"
    c "Is it? It's been a while since I've been to town, so it's actually fun.{#ch32_1_n089}"
    $ show_sprites("c_平常")
    voice "ch32_c_019"
    c "I'm usually inside the castle.{#ch32_1_n090}"
    $ show_sprites("s_悲しみ")
    th "Louise said Cattleya doesn't go out much because she's frail.{#ch32_1_t025}"
    th "I have to make a good impression here.{#ch32_1_t026}"
    th "She's the sister Louise loves dearly.{#ch32_1_t027}"
    $ show_sprites("s_平常_poseB")
    voice "ch32_s_036"
    s "I know this town well, so leave it to me.{#ch32_1_n091}"
    $ show_sprites("c_笑い")
    voice "ch32_c_020"
    c "Ufufu, I'll leave the escorting to you, Saito-san.{#ch32_1_n092}"
    th "Ah, Cattleya really is wonderful… N-No! Don't let your guard down, me!{#ch32_1_t028}"
    $ show_sprites("s_怒り")
    th "I mustn't forget this is a test.{#ch32_1_t029}"
    th "If I let that gentle smile fool me, I'll be in trouble…{#ch32_1_t030}"
    $ show_sprites("s_悲しみ")
    voice "ch32_s_037"
    s "Ah… um, Cattleya-san.{#ch32_1_n093}"
    $ show_sprites("c_平常_poseB")
    voice "ch32_c_021"
    c "Yes?{#ch32_1_n094}"
    $ show_sprites("s_poseA")
    voice "ch32_s_038"
    s "This is part of the test too, right? What on earth will I be made to do?{#ch32_1_n095}"
    $ choice_result = None
    menu:
        "Carry an absurdly heavy load{#ch32_1_e01}":
            $ choice_result = "c1"
        "Run left and right on errands{#ch32_1_e02}":
            $ choice_result = "c2"
        "A very embarrassing purchase{#ch32_1_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch32_s_039"
        s "Of course — a man's strength. Carrying so much luggage you can't hold it all…{#ch32_1_n096}"
        $ show_sprites("c_笑い")
        voice "ch32_c_022"
        c "Ufufu. That's rather nice, isn't it?{#ch32_1_n097}"
        $ show_sprites("c_平常")
        voice "ch32_c_023"
        c "Shall we train you like that so you can protect Louise?{#ch32_1_n098}"
        voice "ch32_s_040"
        s "T-That's…!{#ch32_1_n099}"
        jump sel_join_345_ch32_1
    elif choice_result == "c2":
        voice "ch32_s_041"
        s "Lots of shopping, dashing left and right looking for this and that — a test of speed and stamina.{#ch32_1_n100}"
        $ show_sprites("c_笑い")
        voice "ch32_c_024"
        c "Ufufu, watching Saito-san run might be fun too.{#ch32_1_n101}"
        voice "ch32_s_042"
        s "No way…{#ch32_1_n102}"
        jump sel_join_345_ch32_1
    else:
        voice "ch32_s_043"
        s "Mm, surely not…{#ch32_1_n103}"
        voice "ch32_s_044"
        s "Could this be some embarrassing 'shame play' where I'm made to buy something indecent…?{#ch32_1_n104}"
        $ show_sprites("c_呆れ")
        voice "ch32_c_025"
        c "Indecent…? Shame…? What do those words mean?{#ch32_1_n105}"
        $ show_sprites("s_怒り")
        voice "ch32_s_045"
        s "N-No, if you don't know, it's fine!{#ch32_1_n106}"
        $ show_sprites("s_呆れ")
        voice "ch32_s_046"
        s "Whoa! I'm a stupid dog, sorry, sorry, sorry!{#ch32_1_n107}"
        $ show_sprites("c_平常")
        voice "ch32_c_026"
        c "What's wrong, Saito-san? Apologizing out of the blue is troublesome.{#ch32_1_n108}"
        voice "ch32_s_047"
        s "Yes, sorry.{#ch32_1_n109}"
        th "Sorry. I'm a dog who immediately thinks dirty thoughts. Yes.{#ch32_1_t031}"
        jump sel_join_345_ch32_1

label sel_join_345_ch32_1:
    $ show_sprites("c_poseA_笑い")
    voice "ch32_c_027"
    c "Fufu. Well, don't worry about the test for now.{#ch32_1_n110}"
    $ show_sprites("s_poseA_悲しみ")
    voice "ch32_s_048"
    s "Sigh…{#ch32_1_n111}"
    $ show_sprites("c_平常")
    voice "ch32_c_028"
    c "Then, let's go.{#ch32_1_n112}"
    voice "ch32_s_049"
    s "Um… where to?{#ch32_1_n113}"
    voice "ch32_c_029"
    c "Since it's a rare opportunity, may I leave it to you?{#ch32_1_n114}"
    $ show_sprites("s_平常")
    voice "ch32_s_050"
    s "Whoa… big responsibility. All right. Then…{#ch32_1_n115}"

    # scene 0345 end: 【移動】 食堂→0349 / 市場→0350 / 街→0351 / 街道→0352.
    # moveinit/moveadd/move not ported; sprite_choice leads to those labels.
    $ sprite_choice([
        {"text": "The cafeteria (ch32)", "target": "scene0349_ch32_3"},
        {"text": "The market (ch32)", "target": "scene0350_ch32_3"},
        {"text": "The town square (ch32)", "target": "scene0351_ch32_3"},
        {"text": "The highroad (ch32)", "target": "scene0352_ch32_3"},
    ])


    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    jump ch32_2


# PROVISIONAL E7 stub - removed when part 32_2 is ported.
label ch32_2:
    return
