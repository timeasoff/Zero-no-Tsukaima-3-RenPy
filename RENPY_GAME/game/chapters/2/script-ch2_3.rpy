# RENPY_GAME/game/chapters/2/script-ch2_3.rpy
# Part 2_3: canonical JA source chapter_02_scenes0012-0021.txt lines 1229-1717
# (scenes 0017-0019 + choice branches, 135 voices). EN base from JA; JA/RU in tl/.
# Scene 0019 = moveItem destination BK1B_M01 ("Beach -> scene 19" from 2_1);
# label ch2_3_s3. BGM/SE/CG/sprites/layers: no proven id-to-asset mapping -> PROVISIONAL.
# Choice targets and sympathy deltas are taken verbatim from events_full 4243-6034.

label ch2_3:

    call overlay_screen("title", "The Town Where We Met{#ch2_3_s17}") from _call_overlay_screen_18
    $ fade_fx("flblack")
    stop music fadeout 1.0
    $ fade_fx("flblack", new_music="bgmb02")  # PROVISIONAL: JA 1238 [BGM play=bgmb02], no numeric K
    $ show_sprites(("ルイズ 水着 ポーズＡ 悲しみ", "サイト 水着 ポーズＡ 怒り"))
    voice "ch2.l_001"
    l "…A… ahh…"
    $ show_sprites(("ルイズ 水着 ポーズＡ 悲しみ", "サイト 水着 平常"))
    voice "ch2.s_108"
    s "…Huh?{#ch2_3_001}"
    $ show_sprites(("ルイズ 水着 怒り ポーズＢ", "サイト 水着 平常"))
    th "Louise… Her voice just now…"
    voice "ch2.l_002"
    l "What did you do! You idiot!!!"
    $ show_sprites(("ルイズ 水着 怒り ポーズＢ", "サイト 水着 呆れ ポーズＢ"))
    voice "ch2.s_109"
    s "Huh?!?!"
    $ show_sprites(("ルイズ 水着 悲しみ", "サイト 水着 呆れ ポーズＢ"))
    voice "ch2.l_003"
    l "If I hadn't had that, I… I…"
    $ show_sprites(("ルイズ 水着 悲しみ", "シエスタ 平常 水着 ポーズＢ"))
    voice "ch2.si_062"
    si "M-Miss Vallière…?"
    $ show_sprites(("ルイズ 水着 悲しみ", "ギーシュ 平常 水着 ポーズＢ"))
    voice "ch2.g_022"
    g "Is this… could a miracle have happened?"
    $ show_sprites(("ルイズ 水着 ポーズＡ", "ギーシュ 平常 水着 ポーズＢ"))
    voice "ch2.l_004"
    l "Oh… so far away… I can't go back for it now, can I…"
    $ show_sprites(("ルイズ 水着 ポーズＡ", "シエスタ 平常 水着 ポーズＢ"))
    voice "ch2.si_063"
    si "U-Um…"
    $ show_sprites(("ルイズ 水着 怒り", "シエスタ 平常 水着 ポーズＢ"))
    voice "ch2.l_005"
    l "You people! What do you think you're doing?! Even if it was harassment, don't you think you went too far?!"
    $ show_sprites(("ルイズ 水着 悲しみ", "シエスタ 平常 水着 ポーズＢ"))
    voice "ch2.l_006"
    l "I was supposed to drink that myself…"
    $ show_sprites(("ルイズ 水着 悲しみ", "サイト 水着 ポーズＢ 悲しみ"))
    voice "ch2.s_110"
    s "I-I mean, that's not the point…"
    $ show_sprites(("ルイズ 水着 怒り ポーズＢ", "サイト 水着 ポーズＢ 悲しみ"))
    voice "ch2.l_007"
    l "What?!!!"
    $ show_sprites(("ルイズ 水着 怒り ポーズＢ", "タバサ 平常 水着 ポーズＢ"))
    voice "ch2.t_024"
    t "…A voice."
    $ show_sprites(("ルイズ 水着 平常", "タバサ 平常 水着 ポーズＢ"))
    voice "ch2.l_008"
    l "Voice?"
    $ show_sprites(("ルイズ 水着 平常", "タバサ 水着 ポーズＡ"))
    voice "ch2.t_025"
    t "Voice… It's coming out."
    $ show_sprites(("ルイズ 水着 ポーズＡ 呆れ", "タバサ 水着 ポーズＡ"))
    voice "ch2.l_009"
    l "…Huh?{#ch2_3_002}"
    $ show_sprites(("ルイズ 水着 ポーズＡ 呆れ", "サイト 平常 水着 ポーズＡ"))
    voice "ch2.s_111"
    s "I mean, Louise's voice…"
    $ show_sprites(("ルイズ 水着 ポーズＢ 悲しみ", "サイト 平常 水着 ポーズＡ"))
    voice "ch2.l_010"
    l "……{#ch2_3_003}"
    $ show_sprites(("ルイズ 水着 ポーズＢ 笑い", "サイト 平常 水着 ポーズＡ"))
    voice "ch2.l_011"
    l "…AAAAAHH!!!"
    $ show_sprites(("ルイズ 水着 ポーズＢ 笑い", "エレオノール 平常 水着 ポーズＡ"))
    voice "ch2.e_026"
    e "You hadn't noticed, had you…"
    $ show_sprites(("ルイズ 水着 ポーズＡ", "エレオノール 平常 水着 ポーズＡ"))
    voice "ch2.l_012"
    l "I did it… I can talk… My voice is back!"
    $ show_sprites(("ルイズ 水着 ポーズＡ", "シエスタ 平常 水着 ポーズＢ"))
    voice "ch2.si_064"
    si "Um… That's good, isn't it?"
    $ show_sprites(("サイト 水着 ポーズＡ 疑念", "シエスタ 平常 水着 ポーズＢ"))
    voice "ch2.s_112"
    s "…Why the questioning tone?"
    $ show_sprites(("サイト 水着 ポーズＡ 疑念", "シエスタ 水着 ポーズＡ 悲しみ"))
    voice "ch2.si_065"
    si "Because… I don't know what's what anymore…"
    $ show_sprites(("ルイズ 水着 ポーズＡ 怒り", "シエスタ 水着 ポーズＡ 悲しみ"))
    voice "ch2.l_013"
    l "In any case! Now that I know my voice is back, I can't just sit here!"
    voice "ch2.l_014"
    l "As soon as possible! I have to report to the prince!"
    $ show_sprites(("ルイズ 水着 ポーズＡ 怒り", "ギーシュ 水着 呆れ ポーズＢ"))
    voice "ch2.g_023"
    g "A-a report?"
    $ show_sprites(("ルイズ 水着 怒り ポーズＢ", "ギーシュ 水着 呆れ ポーズＢ"))
    voice "ch2.l_015"
    l "I'll drive out that hateful girl, and this time I'll win the prince for myself! Just you waiiiit!!!"
    play sound seb05
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch2.s_113"
    s "Ah!? W-wait!!!"
    $ show_sprites(("シエスタ 平常 水着 ポーズＡ", "サイト 平常 水着 ポーズＡ"))
    voice "ch2.si_066"
    si "…She's gone, hasn't she."
    $ show_sprites(("シエスタ 平常 水着 ポーズＡ", "サイト 水着 呆れ ポーズＢ"))
    voice "ch2.s_114"
    s "……{#ch2_3_004}"
    $ show_sprites(("シエスタ 平常 水着 ポーズＡ", "ギーシュ 水着 ポーズＡ 悲しみ"))
    voice "ch2.g_024"
    g "Well… In any case, Louise was a mermaid… is that what it means?"
    $ show_sprites(("エレオノール 水着 呆れ ポーズＢ", "ギーシュ 水着 ポーズＡ 悲しみ"))
    voice "ch2.e_027"
    e "…Isn't that right?"
    $ show_sprites(("エレオノール 水着 呆れ ポーズＢ", "タバサ 平常 水着 ポーズＡ"))
    voice "ch2.t_026"
    t "…The prince."
    $ show_sprites(("サイト 平常 水着 ポーズＢ", "タバサ 平常 水着 ポーズＡ"))
    voice "ch2.s_115"
    s "Hmm? Tabitha, are you dreaming of that too?"
    $ show_sprites(("サイト 平常 水着 ポーズＢ", "タバサ 水着 ポーズＢ"))
    voice "ch2.t_027"
    t "I'm not interested in that."
    voice "ch2.t_028"
    t "It's just…"
    $ show_sprites(("エレオノール 水着 ポーズＢ 悲しみ", "タバサ 水着 ポーズＢ"))
    voice "ch2.e_028"
    e "Whether this will all work out nicely… hmm."
    voice "ch2.t_029"
    t "Yeah."
    $ show_sprites(("ギーシュ 水着 ポーズＡ 悲しみ", "タバサ 水着 ポーズＢ"))
    voice "ch2.g_025"
    g "…What do you mean?"
    $ show_sprites(("ギーシュ 水着 ポーズＡ 悲しみ", "タバサ 水着 ポーズＡ 悲しみ"))
    voice "ch2.t_030"
    t "Without a doubt, there'll be trouble."
    $ show_sprites(("エレオノール 水着 ポーズＢ 悲しみ", "タバサ 水着 ポーズＡ 悲しみ"))
    voice "ch2.e_029"
    e "A mermaid princess getting her voice back is abnormal to begin with, and she'll have a hard time from now on, I'm sure."
    $ show_sprites(("エレオノール 水着 ポーズＢ 悲しみ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_116"
    s "Louise…{#ch2_3_005}"
    $ show_sprites(("エレオノール 水着 平常 ポーズＡ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.e_030"
    e "Well, the most we can do is cheer her on from a distance…"
    $ show_sprites(("シエスタ 水着 ポーズＢ 悲しみ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.si_067"
    si "……{#ch2_3_006}"
    $ show_sprites(("シエスタ 水着 平常 ポーズＡ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.si_068"
    si "…She'll be all right, won't she?"
    $ show_sprites(("シエスタ 水着 平常 ポーズＡ", "サイト 水着 ポーズＢ"))
    voice "ch2.s_117"
    s "Huh?{#ch2_3_007}"
    voice "ch2.si_069"
    si "She has the courage to drink poison for the prince's sake, after all."
    $ show_sprites(("シエスタ 水着 ポーズＢ", "サイト 水着 ポーズＢ"))
    voice "ch2.si_070"
    si "I'm sure she'll manage somehow, just as she is."
    $ show_sprites(("シエスタ 水着 ポーズＢ", "ギーシュ 平常 水着 ポーズＡ"))
    voice "ch2.g_026"
    g "…True.{#ch2_3_008}"
    $ show_sprites(("タバサ 平常 水着 ポーズＡ", "ギーシュ 平常 水着 ポーズＡ"))
    voice "ch2.t_031"
    t "There's a point to that."
    $ show_sprites(("タバサ 平常 水着 ポーズＡ", "エレオノール 平常 水着 ポーズＢ"))
    voice "ch2.e_031"
    e "Well, if that's how it is, then it's fine."
    $ show_sprites(("サイト 水着 ポーズＡ 呆れ", "エレオノール 平常 水着 ポーズＢ"))
    voice "ch2.s_118"
    s "Is it really all right… like this?"
    $ show_sprites(("サイト 水着 ポーズＡ 呆れ", "シエスタ 水着 ポーズＡ 笑い"))
    voice "ch2.si_071"
    si "It's fine, just like this."
    $ show_sprites(("サイト 水着 ポーズＡ 呆れ", "ギーシュ 平常 水着 ポーズＡ"))
    voice "ch2.g_027"
    g "Well, for Saito, having her taken by another man must feel complicated, I suppose?"
    $ show_sprites(("サイト 水着 怒り", "ギーシュ 平常 水着 ポーズＡ"))
    voice "ch2.s_119"
    s "Shut up. As long as I can finish the book, I don't care about anything else."
    voice "ch2.t_032"
    t "Putting on a brave face."
    voice "ch2.s_120"
    s "Damn!"
    $ fade_fx("flblack")
    stop music fadeout 2.0
    $ show_sprites("サイト 平常 水着 ポーズＢ")
    th "After that, we were all gathered by Louise again and ended up going through a lot to get her together with the prince…"
    th "But that's a story for later."

label ch2_3_s2:

    call overlay_screen("title", "The Town Where We Met{#ch2_3_s18}") from _call_overlay_screen_19
    $ fade_fx("flblack", new_music="bgm07")  # PROVISIONAL: JA 1435 [BGM play=bgm07], no numeric K
    voice "ch2.s_121"
    s "Mm… Bottle, bottle…"
    $ show_sprites("サイト 水着 呆れ")
    th "I guess it's not that easy to find after all. Probably buried in the sand, I bet."
    voice "ch2.s_122"
    s "…Hmm?"
    $ show_sprites(("タバサ 平常 水着 ポーズＢ", "サイト 平常 水着 ポーズＢ"))
    th "The one crouching over there… is Tabitha, right?"
    th "And… what's that… a castle?"
    voice "ch2.s_123"
    s "Tabitha."
    # 【好感度】tav + (JA 1455): f.like_tav+=10, clamp <=255 (events_full 5020-5022)
    $ update_sympathy(10, char_key="tabitha")
    $ show_sprites(("タバサ 水着 ポーズＡ", "サイト 平常 水着 ポーズＢ"))
    voice "ch2.t_033"
    t "…Hmm?{#ch2_3_009}"
    voice "ch2.s_124"
    s "Tabitha-san, what on earth are you doing?"
    $ show_sprites(("タバサ 水着 照れ ポーズＡ", "サイト 水着 疑念"))
    th "Well, it's pretty obvious, but still."
    t "……{#ch2_3_010}"
    voice "ch2.t_034"
    t "I was searching the beach and… I just…"
    $ show_sprites(("タバサ 水着 照れ ポーズＡ", "サイト 水着 ポーズＡ 呆れ"))
    voice "ch2.s_125"
    s "No, well… it's not… a bad thing, I guess."
    $ show_sprites(("タバサ 水着 悲しみ", "サイト 水着 ポーズＡ 呆れ"))
    th "It's true that our time is limited."
    voice "ch2.t_035"
    t "……{#ch2_3_011}"
    $ show_sprites(("タバサ 水着 悲しみ", "サイト 水着 平常"))
    voice "ch2.s_126"
    s "H-hey, don't take it so hard! I'm not blaming you or anything!"
    $ show_sprites(("タバサ 水着 ポーズＢ", "サイト 水着 平常"))
    voice "ch2.t_036"
    t "……{#ch2_3_012}"
    $ show_sprites(("タバサ 水着 ポーズＢ", "サイト 水着 笑い"))
    voice "ch2.s_127"
    s "Ah, that's it! It's important to let your childish side out once in a while, right!"
    $ show_sprites(("タバサ 水着 ポーズＢ", "サイト 水着 平常 ポーズＢ"))
    voice "ch2.s_128"
    s "You can only do this sort of thing at the beach, so… i-it's fine once in a while, isn't it!"
    $ show_sprites(("タバサ 水着 平常 ポーズＡ", "サイト 水着 疑念"))
    th "Why am I bending over backwards to cover for her like this?"
    voice "ch2.t_037"
    t "…Yeah."
    $ show_sprites(("タバサ 水着 笑い", "サイト 水着 疑念"))
    voice "ch2.t_038"
    t "…Thank you."
    $ show_sprites(("タバサ 水着 笑い", "サイト 水着 笑い"))
    voice "ch2.s_129"
    s "H-hahaha…"
    $ show_sprites(("タバサ 水着 笑い", "サイト 水着 ポーズＡ 呆れ"))
    voice "ch2.s_130"
    s "But… that's quite an enthusiastic castle."
    $ show_sprites(("タバサ 水着 平常 ポーズＢ", "サイト 水着 疑念"))
    th "Actually… building something this intricate with just your hands… that's seriously amazing."
    voice "ch2.t_039"
    t "I got a little too carried away."
    $ show_sprites(("タバサ 水着 平常 ポーズＢ", "サイト 水着 呆れ"))
    voice "ch2.s_131"
    s "I-I see…"
    $ choice_result = None
    menu:
        "But mine is better…":
            $ choice_result = "ch2_3_book"
        "Put that enthusiasm into searching…":
            $ choice_result = "ch2_3_effort"
        "That's going too far.":
            $ choice_result = "ch2_3_limit"
    if choice_result == "ch2_3_book":
        jump ch2_3_book
    if choice_result == "ch2_3_effort":
        jump ch2_3_effort
    if choice_result == "ch2_3_limit":
        jump ch2_3_limit
    jump ch2_3_book

label ch2_3_book:

    $ show_sprites(("タバサ 水着 平常 ポーズＢ", "サイト 水着 平常 ポーズＡ"))
    voice "ch2.s_132"
    s "But it's no match for my serious work."
    # 【好感度】tav + (JA 1505): f.like_tav+=10, clamp <=255 (events_full 5227-5229)
    $ update_sympathy(10, char_key="tabitha")
    # ツンデレパラメータ -80 (events_full)
    $ tndl(-80)
    $ show_sprites(("タバサ 水着 平常 ポーズＡ", "サイト 水着 平常 ポーズＡ"))
    voice "ch2.t_040"
    t "Is that so?"
    $ show_sprites(("タバサ 水着 平常 ポーズＡ", "サイト 水着 笑い"))
    voice "ch2.s_133"
    s "Yeah, when I'm serious, I'm pretty amazing."
    voice "ch2.t_041"
    t "…I'd like to see it."
    $ show_sprites(("タバサ 水着 平常 ポーズＡ", "サイト 水着 平常 ポーズＢ"))
    voice "ch2.s_134"
    s "I could show you… but we have other things to do now, don't we?"
    voice "ch2.t_042"
    t "Yeah.{#ch2_3_013}"
    voice "ch2.s_135"
    s "I'll show you next time, when we have time."
    $ show_sprites(("タバサ 水着 ポーズＢ", "サイト 水着 平常 ポーズＢ"))
    voice "ch2.t_043"
    t "It's a promise."
    $ show_sprites(("タバサ 水着 ポーズＢ", "サイト 水着 笑い"))
    voice "ch2.s_136"
    s "Yeah.{#ch2_3_014}"
    # events_full 5305: goto *sel_join
    jump ch2_3_join

label ch2_3_effort:

    $ show_sprites(("タバサ 水着 ポーズＢ", "サイト 水着 ポーズＡ 呆れ"))
    voice "ch2.s_137"
    s "Better to put that enthusiasm into searching…"
    t "……{#ch2_3_015}"
    $ show_sprites(("タバサ 水着 ポーズＡ 悲しみ", "サイト 水着 ポーズＡ 呆れ"))
    voice "ch2.s_138"
    s "Well, I got to see an unexpected side of Tabitha, so I feel like I came out ahead."
    t "……{#ch2_3_016}"
    $ show_sprites(("タバサ 水着 ポーズＡ 悲しみ", "サイト 水着 平常 ポーズＡ"))
    voice "ch2.s_139"
    s "Anyway, let's focus on searching for now."
    $ show_sprites(("タバサ 水着 平常", "サイト 水着 平常 ポーズＡ"))
    voice "ch2.t_044"
    t "Yeah.{#ch2_3_017}"
    # events_full 5361: goto *sel_join
    jump ch2_3_join

label ch2_3_limit:

    $ show_sprites(("タバサ 水着 平常", "サイト 水着 ポーズＡ 呆れ"))
    voice "ch2.s_140"
    s "But… even if you get carried away, there's a limit. Pay a little more attention…"
    # 【好感度】tav -? (JA 1539): f.like_tav-=10, clamp >=0 (events_full 5377-5379)
    $ update_sympathy(-10, char_key="tabitha")
    # ツンデレパラメータ 80 (events_full)
    $ tndl(80)
    # events_full 5381-5386: *sel1_3 falls through to *sel_join

label ch2_3_join:

    $ show_sprites(("タバサ 水着 悲しみ", "サイト 水着 ポーズＡ 呆れ"))
    voice "ch2.t_045"
    t "……{#ch2_3_018}"
    $ show_sprites(("タバサ 水着 悲しみ", "サイト 水着 ポーズＢ 悲しみ"))
    voice "ch2.s_141"
    s "Ah…{#ch2_3_019}"
    $ show_sprites(("タバサ 水着 悲しみ", "サイト 水着 平常 ポーズＡ"))
    th "Tabitha's really depressed!! I'll have to cheer her up later…"
    voice "ch2.s_142"
    s "Anyway, Louise is in trouble, so let's give it our all for now."
    $ show_sprites(("タバサ 水着 平常 ポーズＢ", "サイト 水着 平常 ポーズＡ"))
    voice "ch2.t_046"
    t "…Yeah.{#ch2_3_020}"
    voice "ch2.s_143"
    s "All right! Then let's do our best, again."
    $ show_sprites(("タバサ 水着 ポーズＢ", "サイト 水着 平常 ポーズＡ"))
    voice "ch2.t_047"
    t "Yeah, I'll do my best."
    # events_full 5471: MAPDEST move (page=BK1B_M01) -> scene 0019
    $ show_sprites(None)
    jump ch2_3_s3

label ch2_3_s3:

    call overlay_screen("title", "The Town Where We Met{#ch2_3_s19}") from _call_overlay_screen_20
    $ fade_fx("flblack")
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgm05")  # PROVISIONAL: JA 1573 [BGM play=bgm05], no numeric K
    $ show_sprites("サイト 平常 水着 ポーズＢ")
    voice "ch2.s_144"
    s "It's floating out at sea… No, of course not, huh."
    $ show_sprites("サイト 水着 平常 ポーズＡ")
    th "If it had been swept away by the waves, we'd never find it…"
    voice "ch2.s_145"
    s "…No, don't think negatively. I have to believe we'll find it if we look."
    $ show_sprites("サイト 水着 呆れ")
    voice "ch2.s_146"
    s "…Huh?{#ch2_3_021}"
    play sound seb02
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ show_sprites("サイト 水着 呆れ ポーズＢ")
    th "Now that I think about it… Where did Siesta go?"
    th "I saw the older sister head for town, and Louise and Tabitha were on the beach, right?"
    th "Guiche is… Well, never mind that. Where's Siesta…?"
    voice "ch2.s_147"
    s "Whoa!"
    $ show_sprites(("サイト 水着 呆れ ポーズＢ", "シエスタ 水着 ポーズＢ 笑い"))
    th "Cold! W-what was that all of a sudden?!"
    # 【好感度】sie + (JA 1608): f.like_sie+=10, clamp <=255 (events_full 5611-5613)
    $ update_sympathy(10, char_key="siesta")
    voice "ch2.si_072"
    si "Saito-san."
    $ show_sprites(("サイト 水着 ポーズＡ", "シエスタ 水着 ポーズＢ 笑い"))
    voice "ch2.s_148"
    s "Si… Siesta?"
    voice "ch2.si_073"
    si "What's wrong? You look troubled."
    $ show_sprites(("サイト 水着 疑念", "シエスタ 水着 ポーズＡ 悲しみ"))
    th "I'm soaked to the skin, you know…"
    voice "ch2.si_074"
    si "…Um, did I make you angry?"
    $ show_sprites(("サイト 水着 平常 ポーズＢ", "シエスタ 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_149"
    s "Huh? That's not it, but…"
    $ show_sprites(("サイト 水着 呆れ", "シエスタ 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_150"
    s "But splashing water on someone out of nowhere is a bit…"
    $ show_sprites(("サイト 水着 呆れ", "シエスタ 水着 ポーズＢ"))
    voice "ch2.si_075"
    si "…I-I'm sorry. You looked so down, I thought I'd cheer you up a little…"
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "シエスタ 水着 ポーズＢ"))
    voice "ch2.s_151"
    s "Siesta…{#ch2_3_022}"
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "シエスタ 水着 平常"))
    voice "ch2.si_076"
    si "But you're right, it was too sudden. I'm really sorry."
    voice "ch2.s_152"
    s "No, don't worry about it. If anything, I was the one worrying you…"
    $ show_sprites(("サイト 水着 悲しみ", "シエスタ 水着 ポーズＡ"))
    th "…Hah, maybe I was trying too hard."
    voice "ch2.si_077"
    si "Um… I think you shouldn't push yourself so hard."
    voice "ch2.si_078"
    si "I don't mean you should neglect the search. But since we're here, isn't it all right to enjoy it a little?"
    $ show_sprites(("サイト 水着 悲しみ", "シエスタ 水着 ポーズＢ"))
    voice "ch2.si_079"
    si "I think it's fine to search while enjoying yourself a little."
    $ show_sprites(("サイト 水着 平常", "シエスタ 水着 ポーズＢ"))
    voice "ch2.s_153"
    s "Siesta…{#ch2_3_023}"
    $ choice_result = None
    menu:
        "No, but…":
            $ choice_result = "ch2_3_no"
        "Maybe you're right.":
            $ choice_result = "ch2_3_maybe"
        "A little more seriously…":
            $ choice_result = "ch2_3_serious"
    if choice_result == "ch2_3_no":
        jump ch2_3_no
    if choice_result == "ch2_3_maybe":
        jump ch2_3_maybe
    if choice_result == "ch2_3_serious":
        jump ch2_3_serious
    jump ch2_3_no

label ch2_3_no:

    $ show_sprites(("サイト 水着 ポーズＢ 悲しみ", "シエスタ 水着 ポーズＢ"))
    voice "ch2.s_154"
    s "No, but… I still think I have to give it my all."
    $ show_sprites(("サイト 水着 平常", "シエスタ 水着 ポーズＢ"))
    voice "ch2.s_155"
    s "While we stand here, Louise is doing everything she can."
    $ show_sprites(("サイト 水着 平常", "シエスタ 水着 ポーズＡ 悲しみ"))
    voice "ch2.si_080"
    si "Saito-san…{#ch2_3_024}"
    # events_full 5813: goto *sel_join
    jump ch2_3_join2

label ch2_3_maybe:

    $ show_sprites(("サイト 水着 平常 ポーズＢ", "シエスタ 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_156"
    s "Maybe you're right… It's not good to take things too seriously. Maybe being a little more relaxed is better."
    # 【好感度】sie + (JA 1666): f.like_sie+=10, clamp <=255 (events_full 5829-5831)
    $ update_sympathy(10, char_key="siesta")
    # ツンデレパラメータ -80 (events_full)
    $ tndl(-80)
    $ show_sprites(("サイト 水着 平常 ポーズＢ", "シエスタ 水着 ポーズＡ 笑い"))
    voice "ch2.si_081"
    si "Yes! Just relax."
    # events_full 5844: goto *sel_join
    jump ch2_3_join2

label ch2_3_serious:

    $ show_sprites(("サイト 水着 呆れ ポーズＢ", "シエスタ 水着 ポーズＡ 笑い"))
    voice "ch2.s_157"
    s "Siesta… Let's be a little more serious about this."
    # 【好感度】sie -? (JA 1673): f.like_sie-=10, clamp >=0 (events_full 5856-5858)
    $ update_sympathy(-10, char_key="siesta")
    # ツンデレパラメータ 80 (events_full)
    $ tndl(80)
    # events_full 5860-5866: *sel1_3 falls through to *sel_join

label ch2_3_join2:

    $ show_sprites(("サイト 水着 呆れ ポーズＢ", "シエスタ 水着 ポーズＡ 呆れ"))
    voice "ch2.si_082"
    si "…Huh?{#ch2_3_025}"
    voice "ch2.s_158"
    s "Right now, the one suffering most is Louise. She's desperate because she lost something precious, and you want to enjoy the search? Isn't that insensitive?"
    $ show_sprites(("サイト 水着 呆れ ポーズＢ", "シエスタ 水着 悲しみ"))
    voice "ch2.si_083"
    si "……{#ch2_3_026}"
    voice "ch2.si_084"
    si "You may… be right."
    voice "ch2.s_159"
    s "…Sorry. I may have gone too far."
    $ show_sprites(("サイト 水着 呆れ ポーズＢ", "シエスタ 水着 平常 ポーズＢ"))
    voice "ch2.si_085"
    si "No, it's fine."
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "シエスタ 水着 平常 ポーズＢ"))
    voice "ch2.s_160"
    s "In any case, let's give it our all for now. Then we'll finish quickly and have fun. Otherwise, I'll feel weird about it."
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "シエスタ 水着 平常 ポーズＡ"))
    voice "ch2.si_086"
    si "Saito-san… You really are serious."
    voice "ch2.s_161"
    s "I-Is that so? I didn't mean to be."
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "シエスタ 水着 照れ"))
    voice "ch2.si_087"
    si "No, it's very cool."
    $ show_sprites(("サイト 水着 ポーズＢ", "シエスタ 水着 照れ"))
    voice "ch2.s_162"
    s "Huh?{#ch2_3_027}"
    $ show_sprites(("サイト 水着 ポーズＢ", "シエスタ 水着 平常 ポーズＢ"))
    voice "ch2.si_088"
    si "Ah! N-no, it's nothing! W-Well then, I'll go look for it too!"
    play sound seb36
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch2.s_163"
    s "Ah! Siesta!"
    voice "ch2.s_164"
    s "……{#ch2_3_028}"
    th "What was that all about?"
    # events_full 6034: MAPDEST move (page=BK1B_M02) -> scene 0020 / part 2_4
    $ show_sprites(None)
    jump ch2_4

# End of part 2_3.
