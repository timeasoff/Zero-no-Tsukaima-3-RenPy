# ============================================================
# Chapter 30, part 3 - script-ch30_3.rpy
# JA canon: chapter_30_scenes0322-0331.txt, scenes 0327+0328.
# 97 talk() (all voiced) + 30 thoughts + 1 menu (3 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM/CG, title tags K=205..206.
# ============================================================

label ch30_3:

    call overlay_screen("title", "To Be Continued...{#ch30_3_title1}") from _call_overlay_screen_205
    $ fade_fx("控え室３ 夕方", hide=True, new_music="bgmb17")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("t_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch30.3_s_001"
    s "I'm home.{#ch30_3_n001}"
    $ show_sprites("t hide")
    $ show_sprites("k_基本服_poseA_笑い_left")
    voice "ch30.3_k_001"
    k "Oh, darling, Tabitha. Welcome back. So, did you have fun?{#ch30_3_n002}"
    $ show_sprites("s_悲しみ")
    voice "ch30.3_s_002"
    s "Huh? Kirche and the others got back first. What were you doing?{#ch30_3_n003}"
    $ show_sprites("k_poseB")
    voice "ch30.3_k_002"
    k "We had a fair bit of fun, I'll say.{#ch30_3_n004}"
    $ show_sprites("k_悲しみ")
    voice "ch30.3_k_003"
    k "Though, well, the shop's pantry ended up in a dreadful state…{#ch30_3_n005}"
    $ show_sprites("s hide")
    voice "ch30.3_il_001"
    il "Very satisfied, indeed!{#ch30_3_n006}"
    $ show_sprites("k hide")
    $ show_sprites("si_基本服_呆れ_poseB_left")
    voice "ch30.3_si_001"
    si "It was incredible… Even if you say she can eat all she wants, that was…{#ch30_3_n007}"
    th "What on earth happened there…?{#ch30_3_t001}"
    voice "ch30.3_il_002"
    il "Full of energy, full of strength, indeed!{#ch30_3_n008}"
    voice "ch30.3_il_003"
    il "No matter who comes, full power, full throttle — I'll burn and eat them all! Kyui kyui!{#ch30_3_n009}"
    $ show_sprites("si hide")
    $ show_sprites("t_出_怒り_poseB_left")
    voice "ch30.3_t_001"
    t "Don't eat it.{#ch30_3_n010}"
    th "Are YOU the one who should be tsukkoming?{#ch30_3_t002}"
    $ show_sprites("s_出_平常_poseA_right")
    voice "ch30.3_s_003"
    s "S-So, Kirche. Was there anything unusual?{#ch30_3_n011}"
    $ show_sprites("t hide")
    $ show_sprites("k_出_平常_poseA_left")
    voice "ch30.3_k_004"
    k "Just as Tabitha predicted, nothing happened. It was quiet.{#ch30_3_n012}"
    voice "ch30.3_s_004"
    s "Then I guess I should go ask Rivel about the situation again…{#ch30_3_n013}"
    $ show_sprites("k_呆れ")
    voice "ch30.3_k_005"
    k "She's not here now. She went outside.{#ch30_3_n014}"
    $ show_sprites("s_呆れ")
    voice "ch30.3_s_005"
    s "Huh? Really?{#ch30_3_n015}"
    voice "ch30.3_k_006"
    k "Yes.{#ch30_3_n016}"
    $ show_sprites("k_悲しみ")
    voice "ch30.3_k_007"
    k "I happened to see her as she was leaving, so I asked her too. She said she needs at least three days for this 'preparation'.{#ch30_3_n017}"
    $ show_sprites("s_悲しみ")
    voice "ch30.3_s_006"
    s "It takes that long before we can enter the next book…?{#ch30_3_n018}"
    th "……{#ch30_3_t003}"
    $ show_sprites("s_平常_poseB")
    th "Oops, I mustn't let her see me panic. Tabitha will worry.{#ch30_3_t004}"
    $ show_sprites("s_poseA")
    voice "ch30.3_s_007"
    s "Well, can't be helped then. Let's stay quiet and prepare for three days from now. H-Hahaha…{#ch30_3_n019}"
    $ show_sprites("k_平常_poseB")
    voice "ch30.3_k_008"
    k "True. Well, brooding won't help, so let's just wait quietly, shall we?{#ch30_3_n020}"
    $ show_sprites("k_poseA")
    voice "ch30.3_k_009"
    k "…Now, that aside.{#ch30_3_n021}"
    $ show_sprites("s_呆れ")
    voice "ch30.3_s_008"
    s "Hmm?{#ch30_3_n022}"
    $ show_sprites("k_poseB_笑い")
    voice "ch30.3_k_010"
    k "Fufufufufufu.{#ch30_3_n023}"
    $ show_sprites("k hide")
    voice "ch30.3_il_004"
    il "Fufufufufu, indeed.{#ch30_3_n024}"
    $ show_sprites("s_poseA")
    voice "ch30.3_s_009"
    s "H-Hey…? What's with that naughty laugh!?{#ch30_3_n025}"
    $ show_sprites("k_出_poseA_left")
    voice "ch30.3_k_011"
    k "Now, what could it be? Fufufu.{#ch30_3_n026}"
    $ show_sprites("k hide")
    voice "ch30.3_il_005"
    il "What could it be, indeed. Fu-fu-fu-fu, yes.{#ch30_3_n027}"
    $ show_sprites("si_出_poseA_怒り_left")
    voice "ch30.3_si_002"
    si "S-Saito-san!{#ch30_3_n028}"
    $ show_sprites("s_怒り_poseB")
    voice "ch30.3_s_010"
    s "Whoa!?{#ch30_3_n029}"
    $ show_sprites("si_悲しみ")
    voice "ch30.3_si_003"
    si "I was worried, you know?{#ch30_3_n030}"
    $ show_sprites("s_平常")
    voice "ch30.3_s_011"
    s "No, I just walked around town. There was no danger, right? And Tabitha was with me…{#ch30_3_n031}"
    $ show_sprites("si_怒り_poseB")
    voice "ch30.3_si_004"
    si "It's Miss Tabitha I was worried about!{#ch30_3_n032}"
    $ show_sprites("s_poseA_怒り")
    voice "ch30.3_s_012"
    s "What were you worried about!?{#ch30_3_n033}"
    $ show_sprites("si_疑念")
    voice "ch30.3_si_005"
    si "Did you do nothing at all?{#ch30_3_n034}"
    $ show_sprites("s_poseB")
    voice "ch30.3_s_013"
    s "I did nothing!{#ch30_3_n035}"
    $ show_sprites("si hide")
    $ show_sprites("t_出_平常_poseA_left")
    voice "ch30.3_t_002"
    t "Nothing happened.{#ch30_3_n036}"
    $ show_sprites("s_平常_poseA")
    voice "ch30.3_s_014"
    s "Tabitha…{#ch30_3_n037}"
    $ show_sprites("t hide")
    $ show_sprites("si_出_poseA_悲しみ_left")
    voice "ch30.3_si_006"
    si "I-If Miss Tabitha says so, then I suppose it's true… but…{#ch30_3_n038}"
    $ show_sprites("s hide")
    $ show_sprites("k_出_照れ_poseA_right")
    voice "ch30.3_k_012"
    k "Oh, darling, there's a hickey on your neck.{#ch30_3_n039}"
    $ show_sprites("si_怒り")
    voice "ch30.3_si_007"
    si "W-What did you do! Miss Tabitha!{#ch30_3_n040}"
    $ show_sprites("k hide")
    $ show_sprites("t_出_呆れ_poseB_right")
    voice "ch30.3_t_003"
    t "Don't be misled by rumors.{#ch30_3_n041}"
    $ show_sprites("t hide")
    $ show_sprites("k_出_poseA_笑い_right")
    voice "ch30.3_k_013"
    k "It's a joke, a joke. There's no hickey. Calm down.{#ch30_3_n042}"
    $ show_sprites("si_悲しみ")
    voice "ch30.3_si_008"
    si "Miss Zerbst, Miss Tabitha, I'm s-sorry. I was terribly rude…{#ch30_3_n043}"
    $ show_sprites("k_平常")
    voice "ch30.3_k_014"
    k "Don't worry about it. I was the one being bad.{#ch30_3_n044}"
    voice "ch30.3_k_015"
    k "But really, you're starting to react just like someone else. It makes teasing you worthwhile.{#ch30_3_n045}"
    voice "ch30.3_si_009"
    si "I'm sorry. I lost my composure…{#ch30_3_n046}"
    th "Maybe Kirche was stressed from not being able to tease Louise?{#ch30_3_t005}"
    voice "ch30.3_k_016"
    k "Oh, right, I remembered. A letter arrived for Tabitha. Someone from the academy came and asked me to give it to her.{#ch30_3_n047}"
    $ show_sprites("si hide")
    $ show_sprites("t_出_poseA_悲しみ_left")
    voice "ch30.3_t_004"
    t "…A letter?{#ch30_3_n048}"
    voice "ch30.3_k_017"
    k "Yes. Here, this.{#ch30_3_n049}"
    $ show_sprites("t_poseB")
    voice "ch30.3_t_005"
    t "……{#ch30_3_n050}"
    th "She took the letter looking puzzled. Apparently, she has no idea what it is.{#ch30_3_t006}"
    th "And there's no address written on the outside either.{#ch30_3_t007}"
    $ dissolve_fx("ev72", type="cg")  # PROVISIONAL symbolic CG
    th "……{#ch30_3_t008}"
    voice "ch30.3_t_006"
    t "…!{#ch30_3_n051}"
    voice "ch30.3_s_015"
    s "W-What's wrong?{#ch30_3_n052}"
    $ dissolve_fx("ev72a", type="cg")  # PROVISIONAL symbolic CG
    th "……{#ch30_3_t009}"
    $ dissolve_fx("ev72", type="cg")  # PROVISIONAL symbolic CG
    voice "ch30.3_k_018"
    k "Tabitha?{#ch30_3_n053}"
    $ dissolve_fx("ev72b", type="cg")  # PROVISIONAL symbolic CG
    voice "ch30.3_t_007"
    t "It's nothing. I'm going outside.{#ch30_3_n054}"
    $ fade_fx("控え室３ 夕方", hide=True, new_music="bgmb17")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("k_出_poseB_悲しみ_left")
    $ show_sprites("s_出_poseA_悲しみ_right")
    th "She left before I could ask. Or rather, she fled before being asked.{#ch30_3_t010}"
    $ show_sprites("k hide")
    $ show_sprites("si_出_poseB_悲しみ_left")
    voice "ch30.3_si_010"
    si "What happened to Miss Tabitha?{#ch30_3_n055}"
    voice "ch30.3_s_016"
    s "Kirche, did you see the sender?{#ch30_3_n056}"
    $ show_sprites("si hide")
    $ show_sprites("k_出_poseA_left")
    voice "ch30.3_k_019"
    k "No. It wasn't written on the letter.{#ch30_3_n057}"
    $ show_sprites("s_poseB")
    voice "ch30.3_s_017"
    s "I-I see…{#ch30_3_n058}"
    voice "ch30.3_k_020"
    k "But I did see the crest stamped on the wax seal outside.{#ch30_3_n059}"
    $ show_sprites("k_poseB")
    voice "ch30.3_k_021"
    k "I think it was a noble's crest, but I'd never seen it before.{#ch30_3_n060}"
    voice "ch30.3_s_018"
    s "Tabitha being so surprised…{#ch30_3_n061}"
    voice "ch30.3_k_022"
    k "I was surprised too.{#ch30_3_n062}"
    $ show_sprites("s_poseA")
    voice "ch30.3_s_019"
    s "Kirche.{#ch30_3_n063}"
    $ show_sprites("k_poseA")
    voice "ch30.3_k_023"
    k "What?{#ch30_3_n064}"
    $ show_sprites("s_poseB")
    voice "ch30.3_s_020"
    s "No… it's nothing.{#ch30_3_n065}"
    voice "ch30.3_k_024"
    k "Curious?{#ch30_3_n066}"
    $ show_sprites("s_呆れ")
    voice "ch30.3_s_021"
    s "N-No, I just…{#ch30_3_n067}"
    $ show_sprites("k_呆れ")
    voice "ch30.3_k_025"
    k "But that look… It is a little concerning. She hardly ever reacts like that.{#ch30_3_n068}"
    voice "ch30.3_k_026"
    k "Was it from someone truly extraordinary, or was something extraordinary written in it?{#ch30_3_n069}"
    $ show_sprites("s_悲しみ")
    voice "ch30.3_s_022"
    s "Mm…{#ch30_3_n070}"
    th "When she puts it that way, of course I'm curious!{#ch30_3_t011}"
    th "I should be worrying about Louise, but I'm worried about Tabitha too…{#ch30_3_t012}"
    th "Three more days, huh…{#ch30_3_t013}"

    # Main flow ends here: scene 0327 finishes with the coffee break
    # (coffee() -> interlude file); scene 0328 below is a sprite_choice
    # side scene (hub in ch30_2).
    return  # E7: end of chapter 30


# Hub target from scene 0325 sprite_choice; must end with return.
label scene0328_ch30_3:

    call overlay_screen("title", "To Be Continued...{#ch30_3_title2}") from _call_overlay_screen_206
    $ dissolve_fx("ev71d", type="cg")  # PROVISIONAL symbolic CG
    th "I came to the cafeteria because I was a little hungry, but…{#ch30_3_t014}"
    th "……{#ch30_3_t015}"
    voice "ch30.3_t_008"
    t "Munch munch.{#ch30_3_n071}"
    th "……{#ch30_3_t016}"
    voice "ch30.3_t_009"
    t "Munch munch munch munch munch munch munch munch munch…{#ch30_3_n072}"
    th "Next to Tabitha were empty huge plates! Hi fu mi… over ten plates!?{#ch30_3_t017}"
    th "Tabitha said she'd pay, so I can just watch, but is her stomach connected to the universe?{#ch30_3_t018}"
    th "Well, I don't even know if this world has a universe…{#ch30_3_t019}"
    voice "ch30.3_t_010"
    t "Munch munch munch munch munch munch munch munch munch…{#ch30_3_n073}"
    voice "ch30.3_s_023"
    s "Tabitha. H-How much are you going to eat?{#ch30_3_n074}"
    $ dissolve_fx("ev71", type="cg")  # PROVISIONAL symbolic CG
    voice "ch30.3_t_011"
    t "Munch munch…{#ch30_3_n075}"
    th "Hmm? She stopped eating.{#ch30_3_t020}"
    th "……{#ch30_3_t021}"
    voice "ch30.3_t_012"
    t "…Eat?{#ch30_3_n076}"
    voice "ch30.3_s_024"
    s "No, I wasn't rushing you to eat!{#ch30_3_n077}"
    th "……{#ch30_3_t022}"
    voice "ch30.3_s_025"
    s "……{#ch30_3_n078}"
    voice "ch30.3_t_013"
    t "Do you dislike big eaters?{#ch30_3_n079}"
    th "Could she be bothered by me being put off?{#ch30_3_t023}"
    voice "ch30.3_t_014"
    t "Dislike?{#ch30_3_n080}"
    th "This is bad. I need to say something to lighten the mood…{#ch30_3_t024}"
    $ choice_result = None
    menu:
        "Big eaters are great{#ch30_3_e01}":
            $ choice_result = "c1"
        "You eat that much and stay thin{#ch30_3_e02}":
            $ choice_result = "c2"
        "Eating that much makes you look playful{#ch30_3_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch30.3_s_026"
        s "I'd rather she be a big eater.{#ch30_3_n081}"
        voice "ch30.3_t_015"
        t "A big eater…{#ch30_3_n082}"
        th "Huh? Wait, did that not come off as support?{#ch30_3_t025}"
        jump sel_join_328_ch30_3
    elif choice_result == "c2":
        voice "ch30.3_s_027"
        s "You can eat that much and still not gain weight, huh.{#ch30_3_n083}"
        voice "ch30.3_t_016"
        t "I'm burning it off.{#ch30_3_n084}"
        th "So she's constantly burning off that many calories? How much is that!?{#ch30_3_t026}"
        jump sel_join_328_ch30_3
    else:
        voice "ch30.3_s_028"
        s "Eating that much makes you look mischievous.{#ch30_3_n085}"
        voice "ch30.3_t_017"
        t "Mischievous?{#ch30_3_n086}"
        voice "ch30.3_s_029"
        s "Mischievous is fine. I want you to grow up strong.{#ch30_3_n087}"
        voice "ch30.3_t_018"
        t "Strong? Grow?{#ch30_3_n088}"
        th "Oops. I said it without thinking.{#ch30_3_t027}"
        jump sel_join_328_ch30_3

label sel_join_328_ch30_3:
    voice "ch30.3_s_030"
    s "A-Anyway… I like lively girls. Loving food is proof of being lively, right?{#ch30_3_n089}"
    $ dissolve_fx("ev71b", type="cg")  # PROVISIONAL symbolic CG
    voice "ch30.3_t_019"
    t "Likes lively girls…{#ch30_3_n090}"
    voice "ch30.3_s_031"
    s "H-Here, don't worry, keep eating. Here, I'll give you the hazelnut sprig on my plate.{#ch30_3_n091}"
    $ dissolve_fx("ev71a", type="cg")  # PROVISIONAL symbolic CG
    voice "ch30.3_t_020"
    t "…I'll take it.{#ch30_3_n092}"
    th "……{#ch30_3_t028}"
    voice "ch30.3_t_021"
    t "Munch, munch, crunch, crunch.{#ch30_3_n093}"
    th "Well, she's enjoying it, so I guess it's fine.{#ch30_3_t029}"
    voice "ch30.3_s_032"
    s "Will you eat this too?{#ch30_3_n094}"
    $ dissolve_fx("ev71c", type="cg")  # PROVISIONAL symbolic CG
    voice "ch30.3_t_022"
    t "Nom, munch, munch.{#ch30_3_n095}"
    voice "ch30.3_s_033"
    s "Oh, I'll give you this too.{#ch30_3_n096}"
    voice "ch30.3_t_023"
    t "Chomp chomp chomp.{#ch30_3_n097}"
    th "But when is she going to stop eating?{#ch30_3_t030}"

    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)

    return  # sprite_choice target returns to the hub
