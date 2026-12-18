# ============================================================
# Chapter 31, part 2 - script-ch31_2.rpy
# JA canon: chapter_31_scenes0332-0341.txt, scenes 0336+0337+0338.
# 119 talk() (all voiced) + 21 thoughts + 2 menus (6 choices).
# Scene 0337 is an empty stub (0 voices) - ported as an empty pass.
# PROVISIONAL: sprite tags, symbolic BG/BGM/CG, title tags K=214..215.
# ============================================================

label ch31_2:

    call overlay_screen("title", "A Serious Consultation{#ch31_2_title1}") from _call_overlay_screen_214
    $ fade_fx("喫茶店控え室 昼", hide=True, new_music="bgmb12")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("tf_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch31.2_s_001"
    s "Hmm, I've heard from pretty much everyone now. Feeling a little calmer?{#ch31_2_n001}"
    voice "ch31.2_tf_001"
    tf "Yes. Thank you. I guess I was overthinking it.{#ch31_2_n002}"
    voice "ch31.2_s_002"
    s "Right? That's just how it is.{#ch31_2_n003}"
    $ show_sprites("tf_笑い")
    voice "ch31.2_tf_002"
    tf "Eh!{#ch31_2_n004}"
    $ show_sprites("s_poseB")
    th "Good, she finally smiled. That strange complex seems resolved.{#ch31_2_t001}"
    $ show_sprites("tf_平常")
    voice "ch31.2_tf_003"
    tf "But…{#ch31_2_n005}"
    $ show_sprites("s_poseA")
    voice "ch31.2_s_003"
    s "Huh?{#ch31_2_n006}"
    voice "ch31.2_tf_004"
    tf "Everything you heard today was from girls, wasn't it?{#ch31_2_n007}"
    voice "ch31.2_s_004"
    s "Well, yes.{#ch31_2_n008}"
    $ show_sprites("tf_悲しみ")
    voice "ch31.2_tf_005"
    tf "From a boy's point of view… am I strange?{#ch31_2_n009}"
    $ show_sprites("s_呆れ")
    voice "ch31.2_s_005"
    s "Hah? What are you saying, Tiffa?{#ch31_2_n010}"
    voice "ch31.2_tf_006"
    tf "S-So, from your point of view, Saito-san, is there anything odd… about my chest…?{#ch31_2_n011}"
    $ show_sprites("s_照れ")
    th "If she emphasizes her chest like that, I'm the one who'll go strange.{#ch31_2_t002}"
    $ show_sprites("s_poseB_笑い")
    voice "ch31.2_s_006"
    s "I-It's, you know, that. I think it's very revolutionary!{#ch31_2_n012}"
    $ show_sprites("tf_poseB_疑念")
    voice "ch31.2_tf_007"
    tf "Eh, I don't get it.{#ch31_2_n013}"
    $ show_sprites("s_poseA")
    voice "ch31.2_s_007"
    s "It's fine. I don't know what I'm saying either.{#ch31_2_n014}"
    $ show_sprites("tf_悲しみ")
    voice "ch31.2_tf_008"
    tf "Saito-san. I'm going to say something strange — don't mind it?{#ch31_2_n015}"
    $ show_sprites("s_平常")
    voice "ch31.2_s_008"
    s "Ah, well, that's fine, but what's the strange thing?{#ch31_2_n016}"
    $ show_sprites("tf_照れ_poseA")
    voice "ch31.2_tf_009"
    tf "Um… I want you to check something.{#ch31_2_n017}"
    $ show_sprites("s_疑念")
    voice "ch31.2_s_009"
    s "Check? Check what?{#ch31_2_n018}"
    voice "ch31.2_tf_010"
    tf "W-Whether my chest is real…{#ch31_2_n019}"
    $ show_sprites("s_怒り_poseB")
    voice "ch31.2_s_010"
    s "Pfft! H-How are you supposed to check that!?{#ch31_2_n020}"
    $ show_sprites("tf_怒り_poseB")
    voice "ch31.2_tf_011"
    tf "W-Well, maybe the best way is to touch it directly… That's what I thought.{#ch31_2_n021}"
    $ show_sprites("s_照れ")
    voice "ch31.2_s_011"
    s "Pffft.{#ch31_2_n022}"
    th "Is it okay? It's okay, isn't it?{#ch31_2_t003}"
    voice "ch31.2_s_012"
    s "B-But!{#ch31_2_n023}"
    $ show_sprites("tf_照れ")
    voice "ch31.2_tf_012"
    tf "It's fine! I've got my eyes closed… so in the meantime…{#ch31_2_n024}"
    voice "ch31.2_s_013"
    s "No, no, no, that's not the issue.{#ch31_2_n025}"
    voice "ch31.2_tf_013"
    tf "Please… touch me… confirm me…{#ch31_2_n026}"
    $ show_sprites("s_poseA_怒り")
    th "Is she looking up at me like that now!? Damn, this naughty half-elf!{#ch31_2_t004}"
    $ choice_result = None
    menu:
        "Check it again{#ch31_2_e01}":
            $ choice_result = "c1"
        "Refuse{#ch31_2_e02}":
            $ choice_result = "c2"
        "In the name of friendship power{#ch31_2_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("s_照れ")
        voice "ch31.2_s_014"
        s "H-Heh, I'll really touch it, okay? You're sure?{#ch31_2_n027}"
        voice "ch31.2_tf_014"
        tf "Yes… But… Ah, I feel like I'll die of embarrassment…!{#ch31_2_n028}"
        jump sel_join_336_ch31_2
    elif choice_result == "c2":
        $ show_sprites("s_悲しみ")
        voice "ch31.2_s_015"
        s "No, see, that's, well, you know, it's bad, in a lot of ways.{#ch31_2_n029}"
        $ show_sprites("tf_悲しみ")
        voice "ch31.2_tf_015"
        tf "Yes, I know it's strange to ask a friend such a thing.{#ch31_2_n030}"
        $ show_sprites("tf_照れ")
        voice "ch31.2_tf_016"
        tf "But you're the only one I have… So… touch it, Saito-san.{#ch31_2_n031}"
        $ show_sprites("s_照れ")
        th "She's relying on me! I'm being relied on perfectly! Or rather, I've got a great excuse?{#ch31_2_t005}"
        jump sel_join_336_ch31_2
    else:
        $ show_sprites("s_笑い")
        voice "ch31.2_s_016"
        s "All right! I'll show you the power of our friendship!{#ch31_2_n032}"
        $ show_sprites("tf_悲しみ")
        voice "ch31.2_tf_017"
        tf "Friendship power? I don't get it, but… please.{#ch31_2_n033}"
        jump sel_join_336_ch31_2

label sel_join_336_ch31_2:
    $ show_sprites("s_照れ_poseB")
    voice "ch31.2_s_017"
    s "S-So, here I go?{#ch31_2_n034}"
    $ show_sprites("tf_照れ")
    voice "ch31.2_tf_018"
    tf "…Yes.{#ch31_2_n035}"
    th "Before my eyes is a huge mountain range! Damn, this walking human mountain range!{#ch31_2_t006}"
    th "N-No, it's half elf!! A half-elf mountain range!! Fantasy!!{#ch31_2_t007}"
    $ show_sprites("tf_poseA_怒り")
    voice "ch31.2_tf_019"
    tf "Ah, wait a moment!{#ch31_2_n036}"
    $ show_sprites("s_怒り")
    voice "ch31.2_s_018"
    s "W-What!?{#ch31_2_n037}"
    $ show_sprites("tf_照れ")
    voice "ch31.2_tf_020"
    tf "U-Um, I'm embarrassed, so… I'd like you to close the curtain.{#ch31_2_n038}"
    $ show_sprites("s_poseA")
    voice "ch31.2_s_019"
    s "Seriously!?{#ch31_2_n039}"
    voice "ch31.2_tf_021"
    tf "It's embarrassing in the light…{#ch31_2_n040}"
    $ fade_fx("喫茶店控え室 夜", hide=True, new_music="bgmb12")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("s_出_照れ_poseB_right")
    $ show_sprites("tf_出_照れ_poseB_left")
    voice "ch31.2_s_020"
    s "I'll close it! I'll close as many as you want! I-Is this good?{#ch31_2_n041}"
    voice "ch31.2_tf_022"
    tf "Mm… then… please.{#ch31_2_n042}"
    voice "ch31.2_s_021"
    s "Leave it to me!{#ch31_2_n043}"
    $ dissolve_fx("ERROR", type="cg")  # PROVISIONAL symbolic CG
    voice "ch31.2_tf_023"
    tf "Hyu.{#ch31_2_n044}"
    th "What is this? This overwhelming power coming through my palm…{#ch31_2_t008}"
    th "As if it presided over all destruction, sacred and terrible…!{#ch31_2_t009}"
    th "No doubt! This… this chest is the ultimate weapon! The ultimate bust weapon!{#ch31_2_t010}"
    voice "ch31.2_tf_024"
    tf "S-So… how… is it? Nothing strange…? Why did you take your hand off…?{#ch31_2_n045}"
    voice "ch31.2_s_022"
    s "This is… dangerous… far too dangerous…! We've laid hands on something we must not touch!!{#ch31_2_n046}"
    voice "ch31.2_tf_025"
    tf "Eh!? Is there something wrong with my chest!? Is it fake after all!?{#ch31_2_n047}"
    voice "ch31.2_s_023"
    s "Ah, s-sorry. I was so shocked I let go. It's fine, this time I won't let go…{#ch31_2_n048}"
    voice "ch31.2_s_024"
    s "Indeed, this could even involve the destruction of the world.{#ch31_2_n049}"
    voice "ch31.2_s_025"
    s "Wait, this killing intent!?{#ch31_2_n050}"
    $ fade_fx("喫茶店控え室 夜", hide=True, new_music="bgmb12")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("l_基本服_怒り_poseB_left")
    $ show_sprites("s_出_poseA_怒り_right")
    voice "ch31.2_l_001"
    l "You don't need to worry about the world's destruction — you'll be destroyed first.{#ch31_2_n051}"
    voice "ch31.2_s_026"
    s "Louise!?{#ch31_2_n052}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_怒り_poseB_right")
    voice "ch31.2_tf_026"
    tf "Miss Valliere!?{#ch31_2_n053}"
    $ show_sprites("tf hide")
    $ show_sprites("s_出_poseB_right")
    voice "ch31.2_s_027"
    s "W-Wait, Louise! There's a very important reason for this!{#ch31_2_n054}"
    $ show_sprites("l_poseA_笑い")
    voice "ch31.2_l_002"
    l "Oh, really? I'll listen as your last words, then.{#ch31_2_n055}"
    $ show_sprites("s_悲しみ")
    voice "ch31.2_s_028"
    s "This is… Yes, that, um, you know, is it… Void!{#ch31_2_n056}"
    $ show_sprites("l_呆れ")
    voice "ch31.2_l_003"
    l "Huh?{#ch31_2_n057}"
    $ show_sprites("s_平常")
    voice "ch31.2_s_029"
    s "I mean, Tiffa's a void user too, right? I wondered if the secret might be in this chest!?{#ch31_2_n058}"
    $ show_sprites("l_怒り")
    voice "ch31.2_l_004"
    l "Don't keep asking me that!{#ch31_2_n059}"
    $ shake_fx(strength=2)
    $ show_sprites("s_悲しみ")
    voice "ch31.2_s_030"
    s "Guh!{#ch31_2_n060}"
    $ show_sprites("s_平常")
    th "This pain… Everything about it is familiar…! Hah!? This punishment is!?{#ch31_2_t011}"
    $ show_sprites("s_笑い")
    voice "ch31.2_s_031"
    s "Did your memory come back, Louise!?{#ch31_2_n061}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_笑い_right")
    voice "ch31.2_tf_027"
    tf "Really!?{#ch31_2_n062}"
    $ show_sprites("l_poseB")
    voice "ch31.2_l_005"
    l "Sorry, it hasn't! But… seeing you like that made me furious for some reason!{#ch31_2_n063}"
    $ show_sprites("tf hide")
    $ show_sprites("s_出_poseB_悲しみ_right")
    voice "ch31.2_s_032"
    s "…That's so unfair.{#ch31_2_n064}"
    voice "ch31.2_l_006"
    l "No questions! Turn to dust and vanish!{#ch31_2_n065}"
    voice "ch31.2_s_033"
    s "W-Wait a second, whoaaaa!{#ch31_2_n066}"
    $ dissolve_fx("EV75A", type="cg")  # PROVISIONAL symbolic CG
    $ shake_fx(strength=2)
    voice "ch31.2_tf_028"
    tf "Kyaa!? Saito-san!? Are you okay!?{#ch31_2_n067}"
    $ dissolve_fx("ev75", type="cg")  # PROVISIONAL symbolic CG
    th "Before I knew it, my hand was on the fallen Tiffa's chest… And this…{#ch31_2_t012}"
    th "This feeling… It's not just a chest anymore. It's the gateway to paradise…{#ch31_2_t013}"
    voice "ch31.2_s_034"
    s "Tiffa…{#ch31_2_n068}"
    voice "ch31.2_tf_029"
    tf "What?{#ch31_2_n069}"
    voice "ch31.2_s_035"
    s "Relax. Your chest is real…{#ch31_2_n070}"
    voice "ch31.2_tf_030"
    tf "Really!? Thank goodness…{#ch31_2_n071}"
    $ dissolve_fx("ev75a", type="cg")  # PROVISIONAL symbolic CG
    voice "ch31.2_s_036"
    s "Yes. My own hands are proof right now…{#ch31_2_n072}"
    voice "ch31.2_l_007"
    l "Saito! Get away from Tiffania. I'm about to give you the biggest punishment yet.{#ch31_2_n073}"
    voice "ch31.2_s_037"
    s "W-Wait, Louise. Don't rush!{#ch31_2_n074}"
    voice "ch31.2_l_008"
    l "No questions!{#ch31_2_n075}"
    $ fade_fx("空 昼", hide=True, new_music="bgmb12")  # symbolic BG/BGM PROVISIONAL
    $ shake_fx(strength=2)
    voice "ch31.2_s_038"
    s "Gyaa!{#ch31_2_n076}"
    voice "ch31.2_tf_031"
    tf "Good… Ufufu.{#ch31_2_n077}"
    th "This isn't good…{#ch31_2_t014}"

    # scene 0337: empty archive stub (0 talk, 0 thoughts).
    pass

    # Main flow ends here: scene 0336 finishes with coffee() -> next chapter
    # file; scene 0338 below is a sprite_choice side scene (hub in ch31_1).
    return  # E7: end of chapter 31


# Hub target from scene 0335 sprite_choice; must end with return.
label scene0338_ch31_2:

    call overlay_screen("title", "A Serious Consultation{#ch31_2_title2}") from _call_overlay_screen_215
    $ fade_fx("控え室３ 昼", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("tf_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    th "So I came to the kitchen — I wonder if Siesta's here?{#ch31_2_t015}"
    $ show_sprites("tf hide")
    $ show_sprites("si_基本服_平常_poseA_left")
    voice "ch31.2_si_001"
    si "Ah, Saito-san! What happened?{#ch31_2_n078}"
    $ show_sprites("si_笑い")
    voice "ch31.2_si_002"
    si "I bet you got hungry and came for a sneak snack. That's not allowed.{#ch31_2_n079}"
    $ show_sprites("s_悲しみ")
    voice "ch31.2_s_039"
    s "Ah, no, that's not it. I need to ask Siesta something.{#ch31_2_n080}"
    $ show_sprites("si_平常_poseB")
    voice "ch31.2_si_003"
    si "Ask me? About what?{#ch31_2_n081}"
    $ show_sprites("s_平常_poseB")
    voice "ch31.2_s_040"
    s "Hmm, it's not about me.{#ch31_2_n082}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_poseB_right")
    voice "ch31.2_tf_032"
    tf "Hello, Siesta.{#ch31_2_n083}"
    $ show_sprites("si_poseA_呆れ")
    voice "ch31.2_si_004"
    si "Miss Tiffania!? You're the one with the question?{#ch31_2_n084}"
    $ show_sprites("tf_poseA_悲しみ")
    voice "ch31.2_tf_033"
    tf "Yes… Actually…{#ch31_2_n085}"
    $ fade_fx("控え室３ 昼", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("tf_基本服_poseA_呆れ_right")
    $ show_sprites("si_基本服_poseA_呆れ_left")
    voice "ch31.2_si_005"
    si "Your chest?{#ch31_2_n086}"
    voice "ch31.2_tf_034"
    tf "Yes, it's my chest…{#ch31_2_n087}"
    $ show_sprites("si_疑念")
    voice "ch31.2_si_006"
    si "Tch.{#ch31_2_n088}"
    $ show_sprites("tf_poseB_疑念")
    voice "ch31.2_tf_035"
    tf "Eh?{#ch31_2_n089}"
    $ show_sprites("si_平常")
    voice "ch31.2_si_007"
    si "Ah, no, it's nothing. Hmm, I don't think there's any problem at all?{#ch31_2_n090}"
    $ show_sprites("tf_poseA_笑い")
    voice "ch31.2_tf_036"
    tf "Really!?{#ch31_2_n091}"
    voice "ch31.2_si_008"
    si "Yes. It's just that your chest is a little — just a tiny little bit — large, isn't it?{#ch31_2_n092}"
    $ show_sprites("si_怒り_poseB")
    voice "ch31.2_si_009"
    si "T-That has nothing to do with a contest.{#ch31_2_n093}"
    $ show_sprites("tf hide")
    $ show_sprites("s_出_疑念_right")
    th "A contest?{#ch31_2_t016}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_悲しみ_right")
    voice "ch31.2_tf_037"
    tf "Siesta-san?{#ch31_2_n094}"
    $ show_sprites("si_笑い")
    voice "ch31.2_si_010"
    si "It's true that Saito likes large chests, but that's not all there is to a woman's charm, is it? Ohohohoho.{#ch31_2_n095}"
    $ show_sprites("tf hide")
    $ show_sprites("s_出_平常_right")
    th "This feels like the exact opposite of what I always tell Louise… Well, I suppose it's Siesta's way of encouraging her.{#ch31_2_t017}"
    $ show_sprites("si_poseA_怒り")
    voice "ch31.2_si_011"
    si "B-Besides, I'm still growing! Soon I'll be just as big as Miss Tiffania!{#ch31_2_n096}"
    $ show_sprites("s_呆れ")
    th "No, I think she's plenty big already… But if she got any bigger…?{#ch31_2_t018}"
    $ choice_result = None
    menu:
        "Decide to walk leaning forward{#ch31_2_e04}":
            $ choice_result = "c1"
        "It'd become a weapon{#ch31_2_e05}":
            $ choice_result = "c2"
        "Hard to sleep{#ch31_2_e06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("s_poseB")
        voice "ch31.2_s_041"
        s "But if they get any bigger, won't the weight make you lean forward?{#ch31_2_n097}"
        $ show_sprites("si_poseB")
        voice "ch31.2_si_012"
        si "I'd welcome it! My great-grandfather always said, 'Always lean forward in life!'{#ch31_2_n098}"
        $ show_sprites("s_poseA")
        voice "ch31.2_s_042"
        s "…What a positive great-grandfather.{#ch31_2_n099}"
        $ show_sprites("si_笑い")
        jump sel_join_338_ch31_2
    elif choice_result == "c2":
        $ show_sprites("s_poseB")
        voice "ch31.2_s_043"
        s "Any bigger and they'd become a weapon.{#ch31_2_n100}"
        $ show_sprites("si hide")
        $ show_sprites("tf_出_悲しみ_left")
        voice "ch31.2_tf_038"
        tf "Oof.{#ch31_2_n101}"
        $ show_sprites("s_poseA_悲しみ")
        voice "ch31.2_s_044"
        s "Eh? Ah, no, I didn't mean you, Tiffa.{#ch31_2_n102}"
        $ show_sprites("s_平常")
        voice "ch31.2_s_045"
        s "And Tiffa's chest looks really soft, right? That's not a weapon at all…!{#ch31_2_n103}"
        $ show_sprites("tf_照れ")
        voice "ch31.2_tf_039"
        tf "Hyu…{#ch31_2_n104}"
        $ show_sprites("s_怒り")
        th "Whoa, I keep digging my own grave!{#ch31_2_t019}"
        $ show_sprites("tf hide")
        $ show_sprites("si_出_笑い_left")
        jump sel_join_338_ch31_2
    else:
        $ show_sprites("s_poseB")
        voice "ch31.2_s_046"
        s "It must be hard to sleep. The weight might make it hard to breathe…{#ch31_2_n105}"
        $ show_sprites("si hide")
        $ show_sprites("tf_出_悲しみ_left")
        voice "ch31.2_tf_040"
        tf "…It is. When I lie on my back, I sometimes wake up short of breath…{#ch31_2_n106}"
        voice "ch31.2_s_047"
        s "Really…?{#ch31_2_n107}"
        $ show_sprites("tf hide")
        $ show_sprites("si_出_平常_left")
        voice "ch31.2_si_013"
        si "It's fine. Even if that happened to me, I'd be okay.{#ch31_2_n108}"
        $ show_sprites("s_poseA")
        voice "ch31.2_s_048"
        s "Why?{#ch31_2_n109}"
        $ show_sprites("si_照れ")
        voice "ch31.2_si_014"
        si "Because… when I sleep, I turn sideways and snuggle right up to Saito-san's arm.{#ch31_2_n110}"
        $ show_sprites("s_疑念")
        th "It's decided.{#ch31_2_t020}"
        $ show_sprites("si hide")
        $ show_sprites("tf_出_平常_poseB_left")
        voice "ch31.2_tf_041"
        tf "Ah, that might be nice… Maybe I'll do that too from now on…{#ch31_2_n111}"
        $ show_sprites("s_poseB")
        th "Is that decided too?{#ch31_2_t021}"
        $ show_sprites("tf hide")
        $ show_sprites("si_出_笑い_left")
        jump sel_join_338_ch31_2

label sel_join_338_ch31_2:
    voice "ch31.2_si_015"
    si "Anyway, there's no problem. Probably.{#ch31_2_n112}"
    $ show_sprites("s_poseA_呆れ")
    voice "ch31.2_s_049"
    s "Probably!?{#ch31_2_n113}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_平常_poseA_right")
    voice "ch31.2_tf_042"
    tf "Yes. Thank you, Siesta. I feel a little better now.{#ch31_2_n114}"
    $ show_sprites("tf hide")
    $ show_sprites("s_出_平常_right")
    voice "ch31.2_s_050"
    s "…I see. Well, we shouldn't get in the way of your work, so we'll move along.{#ch31_2_n115}"
    $ show_sprites("si_平常")
    voice "ch31.2_si_016"
    si "Yes. Ah, Saito-san?{#ch31_2_n116}"
    voice "ch31.2_s_051"
    s "Hmm?{#ch31_2_n117}"
    $ show_sprites("si_照れ_poseB")
    voice "ch31.2_si_017"
    si "Next time, listen to my troubles too. And I mean a lot — all night long.{#ch31_2_n118}"
    $ show_sprites("s_呆れ")
    voice "ch31.2_s_052"
    s "I'll think about it. Bye.{#ch31_2_n119}"

    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)

    return  # sprite_choice target returns to the hub
