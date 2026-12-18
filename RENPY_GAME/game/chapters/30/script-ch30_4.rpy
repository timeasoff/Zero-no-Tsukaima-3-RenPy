# ============================================================
# Chapter 30, part 4 - script-ch30_4.rpy (final part).
# JA canon: chapter_30_scenes0322-0331.txt, scenes 0329+0330+0331.
# 100 talk() (all voiced) + 39 thoughts + 3 menus (9 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM, title tags K=207..209.
# ============================================================

label ch30_4:

    # All content of this part is sprite_choice side scenes (scenes 0329-0331,
    # reached from the hub in ch30_2); the main flow ends in part 3.
    return


# Hub target from scene 0325 sprite_choice; must end with return.
label scene0329_ch30_4:

    call overlay_screen("title", "To Be Continued...{#ch30_4_title1}") from _call_overlay_screen_207
    $ fade_fx("繁華街 昼", hide=True, new_music="bgm07")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("t_基本服_平常_poseB_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch30.4_t_001"
    t "…Mm.{#ch30_4_n001}"
    th "Oh, Tabitha stopped.{#ch30_4_t001}"
    $ show_sprites("s_poseB")
    th "Among the stalls, there's a corner with a rather upscale feel…{#ch30_4_t002}"
    th "Accessories… No, they're gems.{#ch30_4_t003}"
    $ show_sprites("s_笑い")
    voice "ch30.4_s_001"
    s "Tabitha, you're interested in this sort of thing too?{#ch30_4_n002}"
    $ show_sprites("t_poseA")
    voice "ch30.4_t_002"
    t "Yes.{#ch30_4_n003}"
    voice "ch30.4_s_002"
    s "Huh.{#ch30_4_n004}"
    $ show_sprites("s_poseA")
    th "She's being a proper girl after all. Her father can rest easy!{#ch30_4_t004}"
    th "……{#ch30_4_t005}"
    $ show_sprites("s_平常")
    th "Tabitha was staring at a gem. I wonder? It looks a little dull to me…{#ch30_4_t006}"
    voice "ch30.4_s_003"
    s "Tabitha, is that one good? The one to the right is prettier, isn't it?{#ch30_4_n005}"
    voice "ch30.4_t_003"
    t "I'm not interested in gems as ornaments right now.{#ch30_4_n006}"
    $ show_sprites("s_呆れ")
    voice "ch30.4_s_004"
    s "…Huh?{#ch30_4_n007}"
    $ show_sprites("t_poseB")
    voice "ch30.4_t_004"
    t "What matters to me are gems used as catalysts for magic and potions.{#ch30_4_n008}"
    $ show_sprites("s_poseB")
    voice "ch30.4_s_005"
    s "So this one is also a… catalyst?{#ch30_4_n009}"
    $ show_sprites("t_poseA")
    voice "ch30.4_t_005"
    t "No. This gem records sound, and you can listen to it anytime.{#ch30_4_n010}"
    voice "ch30.4_s_006"
    s "Records sound? You mean like a recorder?{#ch30_4_n011}"
    $ show_sprites("t_悲しみ")
    voice "ch30.4_t_006"
    t "Re-co-rder?{#ch30_4_n012}"
    $ show_sprites("s_悲しみ")
    voice "ch30.4_s_007"
    s "Ah, no…{#ch30_4_n013}"
    $ show_sprites("s_poseA")
    th "So you can record onto gems? Amazing, that's fantasy for you.{#ch30_4_t007}"
    $ show_sprites("s_平常")
    voice "ch30.4_s_008"
    s "Is there anything else interesting?{#ch30_4_n014}"
    $ show_sprites("t_呆れ")
    voice "ch30.4_t_007"
    t "Interesting?{#ch30_4_n015}"
    $ show_sprites("t_poseB")
    voice "ch30.4_t_008"
    t "I don't know what you'd find interesting, so I can't choose.{#ch30_4_n016}"
    $ show_sprites("s_poseB_悲しみ")
    voice "ch30.4_s_009"
    s "Ah… true enough. Well…{#ch30_4_n017}"
    $ choice_result = None
    menu:
        "What about the yellow one?{#ch30_4_e01}":
            $ choice_result = "c1"
        "What about the red one?{#ch30_4_e02}":
            $ choice_result = "c2"
        "What about the pink one?{#ch30_4_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("s_平常_poseA")
        voice "ch30.4_s_010"
        s "How about this yellow one?{#ch30_4_n018}"
        $ show_sprites("t_平常_poseA")
        voice "ch30.4_t_009"
        t "Use it, and you'll become a yellowish personality.{#ch30_4_n019}"
        $ show_sprites("s_呆れ")
        voice "ch30.4_s_011"
        s "Y-Yellowish personality?{#ch30_4_n020}"
        voice "ch30.4_t_010"
        t "You'll come to like dishes made with a certain spice.{#ch30_4_n021}"
        th "Yellow? Spice? Surely not curry…?{#ch30_4_t008}"
        voice "ch30.4_t_011"
        t "Try it?{#ch30_4_n022}"
        $ show_sprites("s_poseB")
        voice "ch30.4_s_012"
        s "N-No, I'll pass…{#ch30_4_n023}"
        jump sel_join_329_ch30_4
    elif choice_result == "c2":
        $ show_sprites("s_平常_poseA")
        voice "ch30.4_s_013"
        s "What about this red one?{#ch30_4_n024}"
        $ show_sprites("t_平常_poseA")
        voice "ch30.4_t_012"
        t "It's spicy if you lick it.{#ch30_4_n025}"
        $ show_sprites("s_呆れ")
        voice "ch30.4_s_014"
        s "Spicy… That's not magic, is it?{#ch30_4_n026}"
        voice "ch30.4_t_013"
        t "This crimson one is a hundred times as spicy. It's dangerous as is. Want to try?{#ch30_4_n027}"
        $ show_sprites("s_悲しみ")
        voice "ch30.4_s_015"
        s "N-No, I'll pass…{#ch30_4_n028}"
        th "She casually recommends dangerous things.{#ch30_4_t009}"
        jump sel_join_329_ch30_4
    else:
        $ show_sprites("s_平常_poseA")
        voice "ch30.4_s_016"
        s "What about this pink one?{#ch30_4_n029}"
        $ show_sprites("t_平常_poseA")
        voice "ch30.4_t_014"
        t "Something incredibly pink will happen.{#ch30_4_n030}"
        $ show_sprites("s_呆れ")
        voice "ch30.4_s_017"
        s "Pink?{#ch30_4_n031}"
        voice "ch30.4_t_015"
        t "Yes. Pink.{#ch30_4_n032}"
        $ show_sprites("s_poseB")
        th "Pink…? Pink? Which part?{#ch30_4_t010}"
        voice "ch30.4_t_016"
        t "Try it?{#ch30_4_n033}"
        voice "ch30.4_s_018"
        s "N-No…{#ch30_4_n034}"
        $ show_sprites("s_poseA_怒り")
        th "Something's scary. Really scary!{#ch30_4_t011}"
        $ show_sprites("t_poseB")
        voice "ch30.4_t_017"
        t "This one is, in a sense, recommended.{#ch30_4_n035}"
        $ show_sprites("s_poseB")
        voice "ch30.4_s_019"
        s "In a sense!?{#ch30_4_n036}"
        voice "ch30.4_t_018"
        t "Some say you can see heaven.{#ch30_4_n037}"
        voice "ch30.4_s_020"
        s "Heaven!?{#ch30_4_n038}"
        $ show_sprites("t_poseA_怒り")
        voice "ch30.4_t_019"
        t "Try it!{#ch30_4_n039}"
        $ show_sprites("s_poseA")
        voice "ch30.4_s_021"
        s "That sounded oddly like an order!{#ch30_4_n040}"
        $ show_sprites("t_poseB_悲しみ")
        voice "ch30.4_t_020"
        t "Try it?{#ch30_4_n041}"
        $ show_sprites("s_poseB_悲しみ")
        voice "ch30.4_s_022"
        s "A-Anyway… I pass. I decline, I refuse!{#ch30_4_n042}"
        jump sel_join_329_ch30_4

label sel_join_329_ch30_4:
    $ show_sprites("t_poseA_悲しみ")
    voice "ch30.4_t_021"
    t "I see…{#ch30_4_n043}"
    $ show_sprites("s_平常_poseA")
    th "Gems having all sorts of effects is amazing…{#ch30_4_t012}"
    voice "ch30.4_s_023"
    s "Well, shall we go somewhere else?{#ch30_4_n044}"
    $ show_sprites("t_平常")
    voice "ch30.4_t_022"
    t "Mm.{#ch30_4_n045}"

    return  # sprite_choice target returns to the hub


# Hub target from scene 0325 sprite_choice; must end with return.
label scene0330_ch30_4:

    call overlay_screen("title", "To Be Continued...{#ch30_4_title2}") from _call_overlay_screen_208
    $ fade_fx("街 昼", hide=True, new_music="bgm07")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("t_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch30.4_s_024"
    s "What now? Shall we stop by a shop?{#ch30_4_n046}"
    voice "ch30.4_t_023"
    t "Just walking like this is fine.{#ch30_4_n047}"
    $ show_sprites("s_poseB")
    voice "ch30.4_s_025"
    s "…I see.{#ch30_4_n048}"
    th "We decided to just walk in silence…{#ch30_4_t013}"
    th "……{#ch30_4_t014}"
    $ show_sprites("s_poseA")
    th "Come to think of it, I've never walked like this with Louise…{#ch30_4_t015}"
    $ show_sprites("s_悲しみ")
    th "Ugh… Thinking about Louise makes me restless.{#ch30_4_t016}"
    th "Wondering if it's okay to relax like this…{#ch30_4_t017}"
    th "It's the quiet that's the problem.{#ch30_4_t018}"
    $ show_sprites("s_poseB")
    th "Being in the noise distracts me, and the panic eases a little…{#ch30_4_t019}"
    th "……{#ch30_4_t020}"
    $ show_sprites("s_poseA")
    th "Ah, Tabitha's grabbing my sleeve again…{#ch30_4_t021}"
    voice "ch30.4_ch_001"
    ch "Hey, hey, mister.{#ch30_4_n049}"
    $ show_sprites("s_呆れ")
    th "But it was some stranger of a kid.{#ch30_4_t022}"
    $ show_sprites("s_平常")
    voice "ch30.4_s_026"
    s "Me?{#ch30_4_n050}"
    voice "ch30.4_ch_002"
    ch "Yeah. Taking a girl around — is this a date?{#ch30_4_n051}"
    $ show_sprites("s_平常_poseB")
    voice "ch30.4_s_027"
    s "A-A date? Don't say such grown-up things!{#ch30_4_n052}"
    $ show_sprites("t_poseB")
    voice "ch30.4_t_024"
    t "A date…{#ch30_4_n053}"
    voice "ch30.4_ch_003"
    ch "So? Is it a date?{#ch30_4_n054}"
    $ show_sprites("t_照れ")
    th "……{#ch30_4_t023}"
    $ show_sprites("s_平常_poseA")
    th "Now, how should I answer?{#ch30_4_t024}"
    $ choice_result = None
    menu:
        "Yeah, we're on a date{#ch30_4_e04}":
            $ choice_result = "c1"
        "You're jealous, right?{#ch30_4_e05}":
            $ choice_result = "c2"
        "No. We're siblings{#ch30_4_e06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("s_平常_poseB")
        voice "ch30.4_s_028"
        s "Yeah, we're on a date. Got a problem?{#ch30_4_n055}"
        voice "ch30.4_ch_004"
        ch "W-Wow! A criminal! That's bad!{#ch30_4_n056}"
        voice "ch30.4_ch_005"
        ch "You're gonna do naughty things! Nyah!{#ch30_4_n057}"
        $ show_sprites("s_怒り")
        voice "ch30.4_s_029"
        s "D-Don't talk nonsense! Go away! Shoo! Shoo!{#ch30_4_n058}"
        jump sel_join_330_ch30_4
    elif choice_result == "c2":
        $ show_sprites("s_poseB_笑い")
        voice "ch30.4_s_030"
        s "You're jealous, aren't you?{#ch30_4_n059}"
        voice "ch30.4_ch_006"
        ch "Not at all! I like Bonkyu-bon better.{#ch30_4_n060}"
        $ show_sprites("t_poseA_悲しみ")
        voice "ch30.4_t_025"
        t "Bonkyu-bon…{#ch30_4_n061}"
        voice "ch30.4_ch_007"
        ch "I won't tell people what to like, but you shouldn't lead a child astray.{#ch30_4_n062}"
        $ show_sprites("s_怒り")
        voice "ch30.4_s_031"
        s "W-What are you saying!? Go away!{#ch30_4_n063}"
        jump sel_join_330_ch30_4
    else:
        voice "ch30.4_ch_008"
        ch "Liar. That person is a noble, isn't she?{#ch30_4_n064}"
        voice "ch30.4_ch_009"
        ch "You kidnapped her to do bad things, right? Want my help?{#ch30_4_n065}"
        $ show_sprites("s_怒り")
        voice "ch30.4_s_032"
        s "D-Don't say nonsense! Go away!{#ch30_4_n066}"
        jump sel_join_330_ch30_4

label sel_join_330_ch30_4:
    voice "ch30.4_ch_010"
    ch "Whoa, scary.{#ch30_4_n067}"
    $ show_sprites("s_poseA_呆れ")
    th "……{#ch30_4_t025}"
    $ show_sprites("s_笑い")
    voice "ch30.4_s_033"
    s "Really, give me a break. Hahaha…{#ch30_4_n068}"
    $ show_sprites("t_平常_poseB")
    th "He said his piece and left. What was his point?{#ch30_4_t026}"
    $ show_sprites("t_poseA")
    voice "ch30.4_t_026"
    t "Your wallet.{#ch30_4_n069}"
    $ show_sprites("s_poseA_怒り")
    voice "ch30.4_s_034"
    s "Huh? My wallet's gone! Did you get it back for me?{#ch30_4_n070}"
    $ show_sprites("t_怒り")
    voice "ch30.4_t_027"
    t "You're too careless.{#ch30_4_n071}"
    $ show_sprites("s_悲しみ")
    voice "ch30.4_s_035"
    s "S-Sorry…{#ch30_4_n072}"
    $ show_sprites("t_呆れ_poseB")
    voice "ch30.4_t_028"
    t "And you got flustered when he called it a date.{#ch30_4_n073}"
    $ show_sprites("s_poseB")
    voice "ch30.4_s_036"
    s "But you were flustered too, weren't you?{#ch30_4_n074}"
    $ show_sprites("t_照れ_poseA")
    voice "ch30.4_t_029"
    t "Was I?{#ch30_4_n075}"
    voice "ch30.4_s_037"
    s "You were flustered.{#ch30_4_n076}"
    $ show_sprites("t_怒り_poseB")
    voice "ch30.4_t_030"
    t "I was not flustered. You were.{#ch30_4_n077}"
    $ show_sprites("s_呆れ")
    voice "ch30.4_s_038"
    s "Sure, sure, have it your way.{#ch30_4_n078}"
    $ show_sprites("t_poseA_怒り")
    voice "ch30.4_t_031"
    t "I was not flustered. You were.{#ch30_4_n079}"
    $ show_sprites("s_poseA")
    voice "ch30.4_s_039"
    s "Yes, yes.{#ch30_4_n080}"

    return  # sprite_choice target returns to the hub


# Hub target from scene 0325 sprite_choice; must end with return.
label scene0331_ch30_4:

    call overlay_screen("title", "To Be Continued...{#ch30_4_title3}") from _call_overlay_screen_209
    $ fade_fx("街道 昼", hide=True, new_music="bgm07")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("t_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    th "Now that I think of it, here's my chance — maybe I should ask about Irukukuu?{#ch30_4_t027}"
    voice "ch30.4_s_040"
    s "Tabitha. Speaking of Irukukuu…{#ch30_4_n081}"
    $ show_sprites("s_poseB")
    voice "ch30.4_s_041"
    s "I've wondered for a while — she says she's your little sister, but…{#ch30_4_n082}"
    voice "ch30.4_s_042"
    s "No matter how you look at her, she's older than you and us…{#ch30_4_n083}"
    th "……{#ch30_4_t028}"
    voice "ch30.4_s_043"
    s "Just who is Irukukuu—{#ch30_4_n084}"
    $ show_sprites("t_poseB_疑念")
    voice "ch30.4_t_032"
    t "Aaaaaaaah.{#ch30_4_n085}"
    $ show_sprites("s_poseA_呆れ")
    voice "ch30.4_s_044"
    s "Huh? Why are you covering your ears?{#ch30_4_n086}"
    $ show_sprites("t_poseA")
    voice "ch30.4_t_033"
    t "Aaaaaaaah.{#ch30_4_n087}"
    $ show_sprites("s_疑念")
    th "Miss Tabitha. Is this… a signal that you can't hear anything?{#ch30_4_t029}"
    th "Is Irukukuu top secret, and asking makes men in black appear?{#ch30_4_t030}"
    $ choice_result = None
    menu:
        "Ask anyway{#ch30_4_e07}":
            $ choice_result = "c1"
        "Ask no matter what{#ch30_4_e08}":
            $ choice_result = "c2"
        "Don't ask{#ch30_4_e09}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("s_怒り")
        th "I'll ask anyway.{#ch30_4_t031}"
        voice "ch30.4_s_045"
        s "About Irukukuu!{#ch30_4_n088}"
        voice "ch30.4_t_034"
        t "Aaaaaaaah.{#ch30_4_n089}"
        voice "ch30.4_s_046"
        s "Who exactly is she…!{#ch30_4_n090}"
        voice "ch30.4_t_035"
        t "Aaaaaaaah.{#ch30_4_n091}"
        $ show_sprites("s_poseB_悲しみ")
        voice "ch30.4_s_047"
        s "Fine. I won't ask anymore.{#ch30_4_n092}"
        jump sel_join_331_ch30_4
    elif choice_result == "c2":
        $ show_sprites("s_怒り")
        th "…I'll find out no matter what.{#ch30_4_t032}"
        $ show_sprites("s_poseB_悲しみ")
        voice "ch30.4_s_048"
        s "……{#ch30_4_n093}"
        th "I'll pretend to give up and wait…{#ch30_4_t033}"
        th "And wait for the moment Tabitha takes her hands off her ears…{#ch30_4_t034}"
        $ show_sprites("s_怒り")
        th "She let go. Now's my chance!{#ch30_4_t035}"
        $ show_sprites("s_poseA")
        voice "ch30.4_s_049"
        s "Irukukuu is!{#ch30_4_n094}"
        voice "ch30.4_t_036"
        t "Aaaaaaaah.{#ch30_4_n095}"
        th "S-So fast! What makes Tabitha this worked up?{#ch30_4_t036}"
        $ show_sprites("s_poseB_悲しみ")
        voice "ch30.4_s_050"
        s "F-Fine, I won't ask anymore.{#ch30_4_n096}"
        jump sel_join_331_ch30_4
    else:
        $ show_sprites("s_poseB_悲しみ")
        voice "ch30.4_s_051"
        s "Fine. I won't ask.{#ch30_4_n097}"
        jump sel_join_331_ch30_4

label sel_join_331_ch30_4:
    $ show_sprites("t_平常_poseB")
    voice "ch30.4_t_037"
    t "…Is that so.{#ch30_4_n098}"
    $ show_sprites("s_呆れ")
    th "Huh. She could hear me after all.{#ch30_4_t037}"
    $ show_sprites("s_poseA")
    th "Well, I didn't want to know that badly anyway…{#ch30_4_t038}"
    th "But being shut out like that makes me want to know more — that's just human nature.{#ch30_4_t039}"
    $ show_sprites("t_疑念")
    voice "ch30.4_t_038"
    t "Aaaaaaaah.{#ch30_4_n099}"
    $ show_sprites("s_怒り")
    voice "ch30.4_s_052"
    s "Don't cover your ears just from my vibes.{#ch30_4_n100}"

    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    return

