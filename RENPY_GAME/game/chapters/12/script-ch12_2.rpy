# RENPY_GAME/game/chapters/12/script-ch12_2.rpy
# Part 12_2: canonical JA source chapter_12_scenes0138-0151.txt lines 579-921
# (scenes 0143-0145, 93 voices). EN base from JA; JA/RU pairs live in tl/.
# Overlay K=143..145. End of part: jump ch12_3 (stub explicitly marked, part 12_3 not ported).
# PROVISIONAL: sprite tags from source [SPRITE] flags; symbolic BGM/BG/CG names; no invented tK.

label ch12_2:

label scene0143_ch12_2:
    call overlay_screen("flblack", "The Moon's Blood and the Castle{#ch12_2_s001}") from _call_overlay_screen_143
    $ fade_fx("flblack", new_music="bgmb22")
    $ show_sprites("ルイズ スーツ 平常 ポーズＡ")
    $ show_sprites("サイト スーツ ポーズＡ 悲しみ")
    voice "ch12.2_s_001"
    s "C-Could it be… you're…{#ch12_2_n001}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch12.2_l_001"
    l "Hm? What about me?{#ch12_2_n002}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch12.2_s_002"
    s "You're…{#ch12_2_n003}"
    $ choice_result = None
    menu:
        "Vampire?{#ch12_2_c001}":
            $ choice_result = "c1"
        "You're cute.{#ch12_2_c002}":
            $ choice_result = "c2"
        "Flat…{#ch12_2_c003}":
            $ choice_result = "c3"

    if choice_result == "c1":
        $ show_sprites("サイト ポーズＡ 悲しみ")
        voice "ch12.2_s_003"
        s "Kyu…{#ch12_2_n004}"
        $ show_sprites("サイト 呆れ")
        th "Wait, but… if I ask that and she actually says it's true, what am I supposed to do!?{#ch12_2_t001}"
        th "But I can't just leave it unclear…{#ch12_2_t002}"
        $ show_sprites("サイト 怒り ポーズＢ")
        th "No… I have to ask!{#ch12_2_t003}"
        jump sel_join_0143_ch12_2
    if choice_result == "c2":
        $ show_sprites("サイト 照れ ポーズＢ")
        voice "ch12.2_s_004"
        s "You're… really… cute.{#ch12_2_n005}"
        $ show_sprites("ルイズ 照れ ポーズＢ")
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        voice "ch12.2_l_002"
        l "Huh!?{#ch12_2_n006}"
        voice "ch12.2_l_003"
        l "W-W-What are you saying, all of a sudden…!{#ch12_2_n007}"
        $ show_sprites("サイト 平常 ポーズＡ")
        voice "ch12.2_s_005"
        s "It's… just the truth.{#ch12_2_n008}"
        $ show_sprites("ルイズ ポーズＢ")
        voice "ch12.2_l_004"
        l "N-No, what are you saying, Saito!{#ch12_2_n009}"
        $ show_sprites("サイト ポーズＡ 呆れ")
        voice "ch12.2_s_006"
        s "Wait, did I introduce myself?{#ch12_2_n010}"
        $ show_sprites("ルイズ ポーズＡ 呆れ")
        voice "ch12.2_l_005"
        l "Huh?{#ch12_2_n011}"
        $ show_sprites("サイト 怒り ポーズＢ")
        th "N-No, that's not what matters now…!{#ch12_2_t004}"
        jump sel_join_0143_ch12_2
    else:
        $ show_sprites("サイト ポーズＢ 悲しみ")
        voice "ch12.2_s_007"
        s "…there isn't, is there.{#ch12_2_n012}"
        $ show_sprites("サイト ポーズＡ")
        voice "ch12.2_s_008"
        s "No… in this case, maybe the question is whether there is…{#ch12_2_n013}"
        $ show_sprites("ルイズ ポーズＡ 呆れ")
        voice "ch12.2_l_006"
        l "What are you talking about?{#ch12_2_n014}"
        $ show_sprites("サイト 呆れ ポーズＢ")
        voice "ch12.2_s_009"
        s "If I were to compare… hills and plains… Tefa is the strongest mountain range.{#ch12_2_n015}"
        voice "ch12.2_s_010"
        s "Kirche, too, is a beguiling range of hills hard to cross. Even this sister is gently sloped, but quite hilly…{#ch12_2_n016}"
        $ show_sprites("サイト ポーズＡ 悲しみ")
        voice "ch12.2_s_011"
        s "And compared to that… plains… a vast plain… a wilderness where the wind howls with nothing to stop it…{#ch12_2_n017}"
        $ show_sprites("ルイズ 疑念")
        voice "ch12.2_l_007"
        l "…{#ch12_2_n018}"
        $ show_sprites("ルイズ 怒り ポーズＢ")
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        voice "ch12.2_l_008"
        l "I don't know what you mean, but it's kind of… making me really angry! I don't care!{#ch12_2_n019}"
        $ show_sprites("サイト 怒り ポーズＢ")
        voice "ch12.2_s_012"
        s "Ah, wait, sorry! That's not it, what I want to ask is!{#ch12_2_n020}"

label sel_join_0143_ch12_2:
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch12.2_s_013"
    s "Louise, you're…{#ch12_2_n021}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch12.2_l_009"
    l "…me?{#ch12_2_n022}"
    voice "ch12.2_s_014"
    s "The vampire that lives in this castle… is it you?{#ch12_2_n023}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch12.2_l_010"
    l "…{#ch12_2_n024}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch12.2_s_015"
    s "So… which is it?{#ch12_2_n025}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch12.2_l_011"
    l "Haha… you want to know?{#ch12_2_n026}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch12.2_s_016"
    s "Yeah, I want to know.{#ch12_2_n027}"
    $ show_sprites("ルイズ 平常")
    voice "ch12.2_l_012"
    l "What are you going to do if you know?{#ch12_2_n028}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch12.2_s_017"
    s "If you're a vampire, sorry, but I'll have to kill you.{#ch12_2_n029}"
    $ show_sprites("ルイズ ポーズＡ 笑い")
    voice "ch12.2_l_013"
    l "Hehe. …Can you really kill me?{#ch12_2_n030}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch12.2_s_018"
    s "What did you say?{#ch12_2_n031}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch12.2_l_014"
    l "Welcome.{#ch12_2_n032}"
    $ show_sprites(None)
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch12.2_s_019"
    s "Huh… hey! Wait!{#ch12_2_n033}"
    voice "ch12.2_l_015"
    l "If you don't follow, I'll leave you behind.{#ch12_2_n034}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch12.2_s_020"
    s "Wait, hey, wait, Louise…!{#ch12_2_n035}"
    stop music fadeout 2.0
    $ fade_fx("flblack")
label scene0144_ch12_2:
    call overlay_screen("flblack", "The Moon's Blood and the Castle{#ch12_2_s002}") from _call_overlay_screen_144
    $ fade_fx("flblack", new_music="bgmb26")
    $ show_sprites("サイト スーツ 呆れ ポーズＢ")
    voice "ch12.2_s_021"
    s "Huh, what's this place… Did it have a place like this?{#ch12_2_n036}"
    $ show_sprites(None)
    $ show_sprites("ルイズ スーツ ポーズＢ 笑い")
    voice "ch12.2_l_016"
    l "It's my favorite place.{#ch12_2_n037}"
    voice "ch12.2_s_022"
    s "Ah…{#ch12_2_n038}"
    th "The sight of Louise standing in the center of the hall…{#ch12_2_t005}"
    th "For a moment, in the moonlight, her outline seemed to glow softly and beautifully…!{#ch12_2_t006}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 笑い")
    $ show_sprites("サイト")
    voice "ch12.2_l_017"
    l "Haha… hey, what do you think?{#ch12_2_n039}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch12.2_s_023"
    s "Huh…?{#ch12_2_n040}"
    th "She extends her hand toward me… what… what is this?{#ch12_2_t007}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch12.2_l_018"
    l "Won't you dance?{#ch12_2_n041}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch12.2_s_024"
    s "Dance… you mean, dancing?{#ch12_2_n042}"
    $ show_sprites("ルイズ ポーズＡ 笑い")
    voice "ch12.2_l_019"
    l "Of course. What else would it be?{#ch12_2_n043}"
    $ show_sprites("サイト 呆れ")
    voice "ch12.2_s_025"
    s "But I… want to see whether you're a vampire or not…{#ch12_2_n044}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch12.2_l_020"
    l "Hehe. That too, I'll tell you if you dance for me.{#ch12_2_n045}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch12.2_s_026"
    s "…{#ch12_2_n046}"
    th "I stare at Louise's hand, offered out… then my gaze shifts to her face{#ch12_2_t008}"
    th "Her face in the moonlight is so cute… My heart races. My face grows hot{#ch12_2_t009}"
    $ show_sprites("サイト 照れ")
    voice "ch12.2_s_027"
    s "S-…sure…{#ch12_2_n047}"
    th "Of course, I still want to find out whether she's a vampire{#ch12_2_t010}"
    th "But… more than that— I just wanted to take her hand{#ch12_2_t011}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch12.2_s_028"
    s "Shall we dance…?{#ch12_2_n048}"
    $ show_sprites("ルイズ ポーズＡ 笑い")
    voice "ch12.2_l_021"
    l "Yeah!{#ch12_2_n049}"
    th "I take her small hand— but rather than that soft feeling…{#ch12_2_t012}"
    th "…Louise's happy smile steals my heart…{#ch12_2_t013}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

label scene0145_ch12_2:
    call overlay_screen("flblack", "The Moon's Blood and the Castle{#ch12_2_s003}") from _call_overlay_screen_145
    $ fade_fx("flblack", new_music="bgmb20")
    $ fade_fx("ev43", type="cg")
    th "And so, we kept dancing{#ch12_2_t014}"
    voice "ch12.2_l_022"
    l "Haha, hehe!{#ch12_2_n050}"
    th "Holding hands, in the middle of the ruined hall, round and round, round and round…{#ch12_2_t015}"
    voice "ch12.2_l_023"
    l "You're not bad at this.{#ch12_2_n051}"
    voice "ch12.2_s_029"
    s "I've had my foot stepped on and gotten really angry before!{#ch12_2_n052}"
    th "back then, by you…{#ch12_2_t016}"
    th "But it's strange… when I dance like this with Louise, music comes into my ears—{#ch12_2_t017}"
    th "this empty hall, too, starts to seem like a lively ballroom…{#ch12_2_t018}"
    voice "ch12.2_l_024"
    l "Haha, you, you're doing well. I don't usually like men all that much, but…{#ch12_2_n053}"
    voice "ch12.2_l_025"
    l "Your hand, it's warm.{#ch12_2_n054}"
    voice "ch12.2_s_030"
    s "Louise is… a little cold, maybe.{#ch12_2_n055}"
    th "Could Louise really be…? No no, wait, calm down… her hand is just cold, I can't jump to that conclusion{#ch12_2_t019}"
    voice "ch12.2_l_026"
    l "…Does it bother you that my hand is cold?{#ch12_2_n056}"
    voice "ch12.2_s_031"
    s "H-How do you know!?{#ch12_2_n057}"
    voice "ch12.2_l_027"
    l "It shows on your face. Clearly.{#ch12_2_n058}"
    voice "ch12.2_l_028"
    l "And… a girl with hands this cold, you figured she might be a vampire, right?{#ch12_2_n059}"
    voice "ch12.2_s_032"
    s "…!{#ch12_2_n060}"
    th "Louise, keeping her happy smile, spins once under my arm…{#ch12_2_t020}"
    th "my momentarily frozen heart loosens in an instant, filled with a happy feeling…{#ch12_2_t021}"
    th "Louise is so cute… I have a feeling I want to keep dancing like this, forever and ever{#ch12_2_t022}"
    voice "ch12.2_l_029"
    l "Hey, Saito. Do you mind if I ask you something?{#ch12_2_n061}"
    voice "ch12.2_s_033"
    s "What is it?{#ch12_2_n062}"
    voice "ch12.2_l_030"
    l "Why do you want to kill a vampire?{#ch12_2_n063}"
    voice "ch12.2_l_031"
    l "Unless someone was attacked, but… to come looking for one yourself…{#ch12_2_n064}"
    s "…{#ch12_2_n065}"
    th "Saying it's just because that's how it is set up… isn't romantic… maybe it's made up…{#ch12_2_t023}"
    voice "ch12.2_s_034"
    s "It's an old story, same as the ones about this castle.{#ch12_2_n066}"
    voice "ch12.2_s_035"
    s "Once, there was a country. That country was destroyed by a vampire.{#ch12_2_n067}"
    voice "ch12.2_l_032"
    l "Well… by just one person?{#ch12_2_n068}"
    voice "ch12.2_s_036"
    s "The one who ruled it was a queen, but that queen had her blood sucked by a vampire and got taken in.{#ch12_2_n069}"
    voice "ch12.2_s_037"
    s "The country fell into chaos, rebellions broke out, and finally it perished…{#ch12_2_n070}"
    voice "ch12.2_s_038"
    s "But in that country there were knights who joined forces to try to save the queen.{#ch12_2_n071}"
    voice "ch12.2_s_039"
    s "And having failed to save it, the country perished, so they decided the vampire would be their lifelong enemy.{#ch12_2_n072}"
    voice "ch12.2_s_040"
    s "So, serving no country at all, they traveled the lands hunting vampires, becoming hunters…{#ch12_2_n073}"
    voice "ch12.2_s_041"
    s "That's who our ancestors were.{#ch12_2_n074}"
    voice "ch12.2_s_042"
    s "So, that's how it is… the vampire itself is first and foremost an enemy to hate.{#ch12_2_n075}"
    voice "ch12.2_s_043"
    s "Finding the vampire that attacked the queen and taking revenge is our top priority.{#ch12_2_n076}"
    voice "ch12.2_l_033"
    l "Hmm… I see.{#ch12_2_n077}"
    voice "ch12.2_l_034"
    l "You don't even know the story yourselves, yet you keep inheriting your ancestors' will… that must be hard.{#ch12_2_n078}"
    voice "ch12.2_l_035"
    l "Is that alright?{#ch12_2_n079}"
    voice "ch12.2_s_044"
    s "Being told it's alright… but we've always done it this way, can't change our way of life now.{#ch12_2_n080}"
    voice "ch12.2_l_036"
    l "I see…{#ch12_2_n081}"
    th "Louise stops dancing with a sudden halt{#ch12_2_t024}"
    $ show_sprites("ルイズ スーツ ポーズＢ 悲しみ")
    $ show_sprites("サイト スーツ ポーズＢ 悲しみ")
    voice "ch12.2_s_045"
    s "…What's wrong?{#ch12_2_n082}"
    voice "ch12.2_l_037"
    l "So, um, you plan to keep hunting vampires until your ancestors' revenge is fulfilled, right?{#ch12_2_n083}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch12.2_s_046"
    s "Yeah. That's who we are.{#ch12_2_n084}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch12.2_l_038"
    l "Once revenge is done, what after that?{#ch12_2_n085}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch12.2_s_047"
    s "After that… I'll think once it's done.{#ch12_2_n086}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch12.2_l_039"
    l "I see… then, by any means, you just have to accomplish the revenge, don't you.{#ch12_2_n087}"
    $ show_sprites("サイト 平常")
    voice "ch12.2_s_048"
    s "That's how it is.{#ch12_2_n088}"
    $ show_sprites("ルイズ 笑い")
    voice "ch12.2_l_040"
    l "Haha… this is getting interesting.{#ch12_2_n089}"
    $ show_sprites("サイト 呆れ")
    voice "ch12.2_s_049"
    s "Louise…?{#ch12_2_n090}"
    $ show_sprites("ルイズ ポーズＡ 笑い")
    voice "ch12.2_l_041"
    l "Then, as promised.{#ch12_2_n091}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch12.2_s_050"
    s "Promise?{#ch12_2_n092}"
    voice "ch12.2_l_042"
    l "You heard me just now. I said, if you dance, I'll tell you.{#ch12_2_n093}"
    voice "ch12.2_l_043"
    l "…That's right. Just as you thought. I'm a vampire.{#ch12_2_n094}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

    jump ch12_3
    return
