# RENPY_GAME/game/chapters/2/script-ch2_2.rpy
# Part 2_2: canonical JA source chapter_02_scenes0012-0021.txt lines 749-1228
# (scenes 0015-0016 + choice branches, 100 voices). EN base from JA; JA/RU in tl/.
# BGM/SE/CG/sprites/layers: no proven id-to-asset mapping -> PROVISIONAL, not guessed.
# Choice targets and sympathy deltas are taken verbatim from events_full 3920-4021.

label ch2_2:

    call overlay_screen("title", "The Town Where We Met{#ch2_2_s15}") from _call_overlay_screen_16
    $ fade_fx("flblack")
    stop music fadeout 1.0
    $ fade_fx("flblack", new_music="bgma02")  # PROVISIONAL: JA 758 [BGM play=bgma02], no numeric K
    voice "ch2.s_066"
    s "Whew… I can't believe we can't find it after searching this much."
    $ show_sprites("サイト 水着 呆れ ポーズＢ")
    th "Even with this many people splitting up, still nothing…"
    th "I guess a plain old bottle isn't that easy to find…"
    voice "ch2.s_067"
    s "…Maybe I should ask Louise where she lost it."
    voice "ch2.s_068"
    s "Without a few more clues, there's no way I can search the whole place…"
    $ show_sprites("サイト 水着 呆れ ポーズＢ")
    voice "ch2.s_069"
    s "…Huh?{#ch2_2_006}"
    $ show_sprites("サイト 水着 平常")
    th "Did something just glint out at sea…? The sun reflecting off the water?"
    th "Is something floating out there…?"
    voice "ch2.s_070"
    s "……{#ch2_2_009}"
    stop music fadeout 1.0
    $ fade_fx("ev28b", type="cg", new_music="bgma01")  # PROVISIONAL: JA 809 [BGM play=bgma01], no numeric K
    th "At this point, anything's worth a look. Might as well go check."
    th "　・　・　・{#ch2_2_011}"
    voice "ch2.s_071"
    s "……{#ch2_2_012}"
    voice "ch2.s_072"
    s "Umm…"
    th "This is… a bottle, right? And there's something inside, too…"
    voice "ch2.s_073"
    s "……{#ch2_2_015}"
    voice "ch2.s_074"
    s "Wait… Did I actually find it?"
    th "Odd. I don't feel the least bit accomplished…"
    th "Is it all right to find it so anticlimactically…?"
    voice "ch2.si_034"
    si "Saito-saaan!"
    voice "ch2.s_075"
    s "Ah, Siesta."
    $ dissolve_fx("ev28c", type="cg")
    voice "ch2.si_035"
    si "Saito-san, how's it going? Did you find the bottle?"
    voice "ch2.s_076"
    s "Ah… um…"
    voice "ch2.si_036"
    si "…I see. I didn't find it either."
    voice "ch2.s_077"
    s "Ah, no, that's not what I meant…"
    voice "ch2.si_037"
    si "Yes?{#ch2_2_025}"
    $ dissolve_fx("ev28b", type="cg")
    voice "ch2.s_078"
    s "It's this, see…"
    voice "ch2.si_038"
    si "…Um, is this perhaps…?"
    voice "ch2.s_079"
    s "…Probably."
    voice "ch2.si_039"
    si "……{#ch2_2_029}"
    s "……{#ch2_2_030}"
    $ dissolve_fx("ev28c", type="cg")
    voice "ch2.si_040"
    si "Saito-san, you're amazing! You really found it!"
    voice "ch2.s_080"
    s "I-I just got lucky. Pure luck…"
    voice "ch2.si_041"
    si "Where on earth did you find it!?"
    voice "ch2.s_081"
    s "It was floating out at sea."
    voice "ch2.si_042"
    si "In the sea… It's a good thing it didn't drift farther out."
    voice "ch2.s_082"
    s "Yeah, really."
    th "If I hadn't noticed, who knows where it would have drifted."
    voice "ch2.si_043"
    si "That's right! We have to tell the others right away!"
    voice "ch2.si_044"
    si "I'll go look for them!"
    voice "ch2.s_083"
    s "Ah! Wait a second!!"
    voice "ch2.si_045"
    si "Please stay right here, Saito-san, okay?"
    $ show_sprites("サイト 水着 疑念")
    voice "ch2.s_084"
    s "……{#ch2_2_042}"
    $ show_sprites(("ギーシュ 平常 水着 ポーズＡ", "エレオノール 平常 水着 ポーズＢ"))
    th "She's quick… Siesta's reflexes in a pinch are something else."
    th "　・　・　・{#ch2_2_044}"
    voice "ch2.g_010"
    g "What's this? I hear you found what we were looking for?"
    voice "ch2.e_016"
    e "Oh? So it really was there."
    $ dissolve_fx("ev28a", type="cg")
    voice "ch2.t_016"
    t "Nice work."
    voice "ch2.s_085"
    s "…You all got here fast."
    $ show_sprites(("ギーシュ 平常 水着 ポーズＢ", "サイト 平常 水着 ポーズＢ"))
    voice "ch2.g_011"
    g "Is that so? I didn't exactly mean to hurry."
    $ show_sprites(("タバサ 平常 水着 ポーズＢ", "サイト 平常 水着 ポーズＢ"))
    voice "ch2.t_017"
    t "Same here."
    s "……{#ch2_2_051}"
    $ show_sprites(("タバサ 平常 水着 ポーズＢ", "サイト 水着 平常"))
    th "So Siesta just told them faster than I did, that's all…"
    voice "ch2.s_086"
    s "…Huh? Come to think of it, where's Siesta?"
    $ show_sprites(("エレオノール 平常 水着 ポーズＡ", "サイト 水着 平常"))
    voice "ch2.e_017"
    e "And Louise isn't here either."
    $ show_sprites(("シエスタ 平常 水着 ポーズＢ", "サイト 水着 平常"))
    voice "ch2.si_046"
    si "Sorry I'm late!"
    $ show_sprites(("シエスタ 平常 水着 ポーズＢ", "タバサ 平常 水着 ポーズＢ"))
    voice "ch2.t_018"
    t "Welcome back."
    $ show_sprites(("シエスタ 平常 水着 ポーズＢ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_087"
    s "Good work… By the way, Louise still hasn't shown up."
    $ show_sprites(("シエスタ 水着 悲しみ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.si_047"
    si "I'm sorry. I couldn't find Miss Vallière anywhere…"
    $ show_sprites(("ギーシュ 水着 ポーズＡ 呆れ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.g_012"
    g "Oh…?"
    $ show_sprites(("ギーシュ 水着 ポーズＡ 呆れ", "エレオノール 平常 水着 ポーズＢ"))
    voice "ch2.e_018"
    e "Maybe she's looking for somewhere out of the public eye."
    $ show_sprites(("ギーシュ 水着 ポーズＡ 呆れ", "タバサ 平常 水着 ポーズＡ"))
    voice "ch2.t_019"
    t "She'll notice us eventually."
    $ show_sprites(("ギーシュ 水着 平常 ポーズＢ", "タバサ 平常 水着 ポーズＡ"))
    voice "ch2.g_013"
    g "Right. If she sees us all gathered together, she'll figure something's up and come over."
    $ show_sprites(("サイト 平常 水着 ポーズＢ", "タバサ 平常 水着 ポーズＡ"))
    voice "ch2.s_088"
    s "…That's true too."
    $ show_sprites(("サイト 平常 水着 ポーズＢ", "タバサ 水着 ポーズＢ"))
    voice "ch2.t_020"
    t "More importantly — the bottle?"
    $ dissolve_fx("ev28", type="cg")
    voice "ch2.s_089"
    s "Ah, right… This one."
    voice "ch2.e_019"
    e "It really does look like an ordinary bottle. There's liquid inside, but… if it's sealed, it can't be seawater."
    voice "ch2.g_014"
    g "Still, seeing how desperate she was, I can't help wondering what's inside."
    voice "ch2.s_090"
    s "Yeah… She wouldn't tell us even when I asked."
    voice "ch2.g_015"
    g "Why don't we just open it…?"
    $ show_sprites(("エレオノール 水着 ポーズＡ 怒り", "ギーシュ 水着 ポーズＡ 呆れ"))
    voice "ch2.e_020"
    e "…What was that?"
    $ show_sprites(("エレオノール 水着 ポーズＡ 怒り", "ギーシュ 水着 悲しみ"))
    voice "ch2.g_016"
    g "Eep! N-nothing, I said nothing…"
    $ show_sprites(("エレオノール 水着 怒り ポーズＢ", "ギーシュ 水着 悲しみ"))
    voice "ch2.e_021"
    e "Trying to meddle with something someone treasures… You clearly need a lesson."
    $ show_sprites(("エレオノール 水着 怒り ポーズＢ", "ギーシュ 水着 ポーズＡ 怒り"))
    voice "ch2.g_017"
    g "I-I'm sorry! It was just a silly impulse! Please! Please forgive me!!"
    $ show_sprites("シエスタ 水着 ポーズＢ 悲しみ")
    th "Guiche… You're pathetic."
    voice "ch2.si_048"
    si "……{#ch2_2_075}"
    $ show_sprites("シエスタ 水着 平常 ポーズＢ")
    voice "ch2.si_049"
    si "Um… I was just thinking."
    $ show_sprites(("シエスタ 水着 平常 ポーズＢ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_091"
    s "Hmm?{#ch2_2_077}"
    stop music fadeout 1.0
    $ show_sprites(("シエスタ 水着 悲しみ", "サイト 水着 ポーズＡ 悲しみ"))
    play music bgmb26  # PROVISIONAL: JA 1011 [BGM play=bgmb26], no numeric K; no fx at this point
    voice "ch2.si_050"
    si "What's inside… Could it be poison?"
    $ show_sprites(("シエスタ 水着 悲しみ", "サイト 水着 呆れ ポーズＢ"))
    voice "ch2.s_092"
    s "Hah! P-poison!?"
    $ show_sprites(("シエスタ 水着 平常", "サイト 水着 疑念"))
    th "Wh-where did that come from all of a sudden…?"
    voice "ch2.si_051"
    si "I believe we were talking about the mermaid princess earlier…"
    voice "ch2.si_052"
    si "In the story, the mermaid princess is urged by her companions to make the prince drink poison, isn't she?"
    $ show_sprites(("シエスタ 水着 ポーズＡ 悲しみ", "サイト 水着 疑念"))
    voice "ch2.si_053"
    si "But she can't bring herself to do it, and in the end she drinks it herself."
    $ show_sprites(("シエスタ 水着 平常", "サイト 水着 疑念"))
    voice "ch2.si_054"
    si "So… maybe what's in there really is poison…"
    $ show_sprites(("シエスタ 水着 平常", "サイト 水着 ポーズＡ 呆れ"))
    voice "ch2.s_093"
    s "Huh? Was that… how it went?"
    $ show_sprites(("シエスタ 水着 平常", "サイト 水着 平常"))
    voice "ch2.s_094"
    s "At the end, wasn't she told to stab the prince, couldn't do it, and stabbed herself instead?"
    $ show_sprites(("タバサ 平常 水着 ポーズＡ", "サイト 水着 平常"))
    voice "ch2.t_021"
    t "There are many versions of the mermaid princess legend. No one knows which is true."
    $ show_sprites(("タバサ 平常 水着 ポーズＡ", "サイト 水着 呆れ ポーズＢ"))
    voice "ch2.s_095"
    s "Is it… that kind of story?"
    $ show_sprites(("シエスタ 平常 水着 ポーズＢ", "サイト 水着 呆れ ポーズＢ"))
    voice "ch2.si_055"
    si "But there's a bottle right here, and there's suspicious liquid inside it."
    voice "ch2.si_056"
    si "You can't say that's not a possibility, can you?"
    $ show_sprites(("シエスタ 平常 水着 ポーズＢ", "サイト 水着 悲しみ"))
    voice "ch2.s_096"
    s "T-that's…{#ch2_2_091}"

    # events_full 3640: next(storage="BK1B_05.ks") — scene 0016 continues in this part
    $ show_sprites(None)
    jump ch2_2_s2

label ch2_2_s2:

    call overlay_screen("title", "The Town Where We Met{#ch2_2_s16}") from _call_overlay_screen_17
    l "……{#ch2_2_092}"
    $ fade_fx("flblack")
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgmb24")  # PROVISIONAL: JA 1064 [BGM play=bgmb24], no numeric K
    play sound seb37
    $ show_sprites(("ルイズ 平常 水着 ポーズＡ", "エレオノール 平常 水着 ポーズＡ"))
    voice "ch2.e_022"
    e "Oh, you're here. We found what you were looking for."
    l "…!!!{#ch2_2_094}"
    $ show_sprites(("ルイズ 水着 笑い", "ギーシュ 平常 水着 ポーズＡ"))
    voice "ch2.g_018"
    g "The bottle Saito's holding… Is that the one?"
    l "…! …!{#ch2_2_096}"
    $ show_sprites(("ルイズ 水着 ポーズＢ", "ギーシュ 水着 ポーズＢ"))
    voice "ch2.g_019"
    g "Looks like… I hit the mark."
    $ show_sprites(("ルイズ 水着 ポーズＢ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_097"
    s "……{#ch2_2_098}"
    $ show_sprites(("ルイズ 水着 ポーズＢ", "エレオノール 平常 水着 ポーズＢ"))
    voice "ch2.e_023"
    e "Now… what are you going to do?"
    l "……{#ch2_2_100}"
    $ show_sprites(("ルイズ 水着 ポーズＡ", "シエスタ 水着 ポーズＡ 悲しみ"))
    th "Louise is reaching out her hand… But what if…"
    voice "ch2.si_057"
    si "Saito-san…"
    t "……{#ch2_2_103}"
    l "……?"
    $ show_sprites(("ルイズ 水着 ポーズＡ", "サイト 水着 ポーズＡ 悲しみ"))
    th "If this really is poison… then I…"
    l "……???"
    voice "ch2.s_098"
    s "Louise…{#ch2_2_107}"
    $ show_sprites(("ルイズ 水着 ポーズＡ", "サイト 水着 ポーズＢ"))
    voice "ch2.s_099"
    s "This… What's inside… Could it really be… poison?"
    l "……{#ch2_2_109}"
    l "……{#ch2_2_110}"
    $ show_sprites(("ルイズ 水着 ポーズＢ", "シエスタ 水着 怒り ポーズＢ"))
    voice "ch2.si_058"
    si "N-no way!{#ch2_2_111}"
    $ show_sprites(("ルイズ 水着 ポーズＢ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_100"
    s "This isn't… a lie, is it?"
    l "……{#ch2_2_113}"
    $ show_sprites(("ルイズ 水着 ポーズＡ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_101"
    s "Then… with this poison… after all…"
    l "……{#ch2_2_115}"
    $ show_sprites(("ルイズ 水着 ポーズＡ", "サイト 水着 怒り"))
    th "What do I do? Can I really give Louise this bottle?"
    th "If I do…"
    voice "ch2.s_102"
    s "Guh!!!"

    # JA lines 1135-1137 / events_full 3920-3922: sel1_1, sel1_2, sel1_3
    $ choice_result = None
    menu:
        "I can't give it to her after all!":
            $ choice_result = "ch2_2_no"
        "If that's what Louise wants…":
            $ choice_result = "ch2_2_yes"
        "I'll drink it myself!!":
            $ choice_result = "ch2_2_drink"
    if choice_result == "ch2_2_no":
        jump ch2_2_no
    if choice_result == "ch2_2_yes":
        jump ch2_2_yes
    if choice_result == "ch2_2_drink":
        jump ch2_2_drink
    jump ch2_2_no

label ch2_2_no:

    $ show_sprites(("シエスタ 水着 ポーズＡ 呆れ", "サイト 水着 ポーズＡ 笑い"))
    th "No! I can't give it to her after all!"
    th "I know how this ends! I can't just stand by and watch…"
    # 【好感度】riz -? (JA 1144): f.like_riz-=10, clamp >=0 (events_full 3947-3949)
    $ update_sympathy(-10, char_key="louise")
    # ツンデレパラメータ -80 (events_full)
    $ tndl(-80)
    l "……{#ch2_2_121}"
    th "I can't do it!"
    # events_full 3971: goto *sel_join
    jump ch2_2_join

label ch2_2_yes:

    th "No, it isn't my call. Maybe this is what the book needs to reach its ending…"
    th "Besides, if Louise wants it, then I…"
    # 【好感度】riz + (JA 1156): f.like_riz+=10, clamp <=255 (events_full 3995-3997)
    $ update_sympathy(10, char_key="louise")
    # ツンデレパラメータ 80 (events_full)
    $ tndl(80)
    l "……{#ch2_2_125}"
    th "Guh!! I… I…"
    # events_full 4021: goto *sel_join
    jump ch2_2_join

label ch2_2_drink:

    th "That's it! I'll just drink it myself!"
    th "If there's nothing left inside, then even Louise…"
    voice "ch2.si_059"
    si "Um… Saito-san. You absolutely must not do that."
    $ show_sprites(("タバサ 水着 ポーズＡ 呆れ", "サイト 水着 ポーズＡ 笑い"))
    voice "ch2.t_022"
    t "He's lost sight of himself."
    $ show_sprites(("ギーシュ 水着 ポーズＡ 呆れ", "サイト 水着 ポーズＡ 笑い"))
    voice "ch2.g_020"
    g "Saito's got quite a one-track mind, hasn't he?"
    $ show_sprites(("エレオノール 水着 呆れ ポーズＢ", "サイト 水着 ポーズＡ 笑い"))
    voice "ch2.e_024"
    e "He's just an idiot."
    $ show_sprites(("エレオノール 水着 呆れ ポーズＢ", "サイト 水着 悲しみ"))
    voice "ch2.s_103"
    s "You're all so mean…"

label ch2_2_join:

    l "……{#ch2_2_134}"
    $ show_sprites(("ルイズ 平常 水着 ポーズＡ", "サイト 水着 悲しみ"))
    voice "ch2.s_104"
    s "…No."
    $ show_sprites(("シエスタ 水着 ポーズＡ 怒り", "サイト 水着 悲しみ"))
    voice "ch2.si_060"
    si "…Huh? Saito-san?"
    $ show_sprites(("シエスタ 水着 ポーズＡ 怒り", "サイト 水着 怒り ポーズＢ"))
    voice "ch2.s_105"
    s "This just won't do~~~!!!"
    $ show_sprites(("ルイズ 水着 ポーズＡ 怒り", "ギーシュ 水着 ポーズＡ 悲しみ"))
    th "I threw the bottle as hard as I could, straight at the horizon! It flew quite far…"
    l "…!!!{#ch2_2_139}"
    voice "ch2.g_021"
    g "S-Saito… What have you done?"
    $ show_sprites(("ルイズ 水着 ポーズＡ 怒り", "エレオノール 平常 水着 ポーズＢ"))
    voice "ch2.e_025"
    e "Huh, nice arm you've got there."
    $ show_sprites(("ルイズ 水着 ポーズＡ 怒り", "タバサ 平常 水着 ポーズＡ"))
    voice "ch2.t_023"
    t "All the way past the horizon."
    $ show_sprites(("シエスタ 水着 怒り ポーズＢ", "タバサ 平常 水着 ポーズＡ"))
    voice "ch2.si_061"
    si "How can you be so calm! Why did you throw the bottle, Saito-san?!"
    $ show_sprites(("シエスタ 水着 怒り ポーズＢ", "サイト 水着 ポーズＡ 怒り"))
    voice "ch2.s_106"
    s "No! Knowing it's poison, I can't hand it over!"
    voice "ch2.s_107"
    s "It's better off gone!!!"

    # events_full 4242: next(storage="BK1B_06.ks") — scene 0017 -> part 2_3
    $ show_sprites(None)
    jump ch2_3
