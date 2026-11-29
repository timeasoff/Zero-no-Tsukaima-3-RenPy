# RENPY_GAME/game/chapters/4/script-ch4_4.rpy
# Part 4_4: canonical JA source chapter_04_scenes0034-0045.txt lines 1609-2052
# inclusive (scenes 0042-0045). 107 voiced lines + 3 thoughts + 1 unvoiced line.
# EN base written from JA; JA/RU pairs live in tl/. Event arguments:
# events_full chapter_04_scenes0034-0045.txt (scenes 0042-0045, events 5327-6804).
# Etalon retrofit (fx -> sprites -> voice) done with JA symbolic names;
# id-to-asset unproven -> PROVISIONAL (see WORKFLOW/reports/ch4/etalon.md).
# Chapter end -> jump ch5. New overlay K=43,44,45,46.

label ch4_4:

    # End of scene 0041 (JA 1608): scenes 0042-0045 play in order.
    # S6: the scene picked in 4_3's 【移動】 already played there — skip it here.
    if ch4_move_chosen != 0:
        call ch4_4_s42 from _call_ch4_4_s42
    if ch4_move_chosen != 1:
        call ch4_4_s43 from _call_ch4_4_s43
    if ch4_move_chosen != 2:
        call ch4_4_s44 from _call_ch4_4_s44
    if ch4_move_chosen != 3:
        call ch4_4_s45 from _call_ch4_4_s45
    jump ch5
    return

label ch4_4_map_00:
    # Target of 4_3 【移動】 M00 (BK2A_M00.KS, events_full 3459) — scene 0042.
    call ch4_4_s42 from _call_ch4_4_scene_00
    return

label ch4_4_map_01:
    # Target of 4_3 【移動】 M01 (BK2A_M01.KS, events_full 3460) — scene 0043.
    call ch4_4_s43 from _call_ch4_4_scene_01
    return

label ch4_4_map_02:
    # Target of 4_3 【移動】 M02 (BK2A_M02.KS, events_full 3461) — scene 0044.
    call ch4_4_s44 from _call_ch4_4_scene_02
    return

label ch4_4_map_03:
    # Target of 4_3 【移動】 M03 (BK2A_M03.KS, events_full 3462) — scene 0045.
    call ch4_4_s45 from _call_ch4_4_scene_03
    return


# ---- ---- SCENE 0042 ---- (JA line 1609; events_full 5320) ----
# JA 1610-1622: title("『三姉妹物語』"), blackbase, ev/stage hide, bgm04, sprites —
# no proven asset id -> ported (PROVISIONAL).

label ch4_4_s42:

    call overlay_screen("title", "Tale of the Three Sisters{#ch4_4_s42}") from _call_overlay_screen_43
    # JA 1623: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgm04")  # PROVISIONAL: JA BGM bgm04, no numeric K
    $ show_sprites("サイト タキシード 平常 ポーズＡ")
    voice "ch4.s_090"
    s "Someone's here. Is that… Louise?{#ch4_4_001}"
    # JA 1628; events_full 5363: f.like_riz+=10 (clamped).
    $ update_sympathy(10, char_key="louise")
    # JA 1629: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト")
    $ show_sprites(("サイト", "ルイズ ポーズＡ 呆れ 魔法少女"))
    voice "ch4.l_076"
    l "Who's there!? …Oh, it's just Saito.{#ch4_4_002}"
    # JA 1632: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト ポーズＢ", "ルイズ ポーズＡ 呆れ 魔法少女"))
    voice "ch4.s_091"
    s "Did you find it over here?{#ch4_4_003}"
    # JA 1634: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト ポーズＢ", "ルイズ 平常"))
    voice "ch4.l_077"
    l "No. I haven't found it yet.{#ch4_4_004}"
    # JA 1637: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ 平常"))
    voice "ch4.s_092"
    s "I see. We haven't found it here either.{#ch4_4_005}"
    # JA 1640: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ 呆れ ポーズＢ"))
    voice "ch4.l_078"
    l "Honestly, I wonder where they hid it.{#ch4_4_006}"
    # JA 1642: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 呆れ ポーズＢ"))
    voice "ch4.s_093"
    s "…Say, Louise. Can I ask you something?{#ch4_4_007}"
    # JA 1645: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 平常 ポーズＡ"))
    voice "ch4.l_079"
    l "What? Why so formal all of a sudden?{#ch4_4_008}"
    # JA 1647: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    voice "ch4.s_094"
    s "What are you going to do with the stolen sapphire?{#ch4_4_009}"

    # JA 1648-1650; events_full 5445-5447 seladd + 5448 select.
    $ choice_result = None
    menu:
        "Return it to someone?{#ch4_4_c01}":
            $ choice_result = "a"
        "Add it to a collection?{#ch4_4_c02}":
            $ choice_result = "b"
        "Sell it off?{#ch4_4_c03}":
            $ choice_result = "c"
    if choice_result == "a":
        # JA 1651; branch *sel1_1 (events 5449-5498).
        # JA 1651: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        voice "ch4.s_095"
        s "Are you going to give it back to someone?{#ch4_4_010}"
        # JA 1653; events_full 5459: f.like_riz+=10 (clamped).
        $ update_sympathy(10, char_key="louise")
        # JA 1654: 【好感度】tundere +80 — tsundere parameter not implemented (OPEN).
        # JA 1655: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ tndl(80)  # JA ツンデレパラメータ
        $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 呆れ"))
        voice "ch4.l_080"
        l "Huh? Did I ever explain it to Saito?{#ch4_4_011}"
        # JA 1658: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 呆れ"))
        voice "ch4.s_096"
        s "Nope. You never told me, so I'm asking.{#ch4_4_012}"
        # JA 1661: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 平常 ポーズＢ"))
        voice "ch4.l_081"
        l "…Huh. You've actually given it some thought.{#ch4_4_013}"
    elif choice_result == "b":
        # JA 1663-1669; branch *sel1_2 (events 5499-5522).
        # JA 1665: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト ポーズＢ 笑い", "ルイズ 平常 ポーズＢ"))
        voice "ch4.s_097"
        s "Are you starting a gem collection or something?{#ch4_4_014}"
        # JA 1667: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト ポーズＢ 笑い", "ルイズ 平常 ポーズＢ"))
        voice "ch4.l_082"
        l "Yeah, I'd love to collect it… but unfortunately, that's not it.{#ch4_4_015}"
    else:
        # JA 1670-1680; branch *sel1_3 (events 5523-5562).
        # JA 1672: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト ポーズＢ 笑い", "ルイズ 平常 ポーズＢ"))
        voice "ch4.s_098"
        s "Are you going to sell it off somewhere for a lot? At a black-market auction, maybe?{#ch4_4_016}"
        # JA 1675; events_full 5536: f.like_riz-=10 (clamped).
        $ update_sympathy(-10, char_key="louise")
        # JA 1676: 【好感度】tundere -80 — tsundere parameter not implemented (OPEN).
        # JA 1677: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ tndl(-80)  # JA ツンデレパラメータ
        $ show_sprites(("サイト ポーズＢ 笑い", "ルイズ ポーズＡ 呆れ"))
        voice "ch4.l_083"
        l "Why on earth would I have to do that? We have more money than we need.{#ch4_4_017}"
        # JA 1680: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ ポーズＡ 呆れ"))
        voice "ch4.s_099"
        s "Oh. So that's not it either.{#ch4_4_018}"

    # JA 1681; *sel_join (events 5563+).
    # JA 1682: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ 平常 ポーズＢ"))
    voice "ch4.l_084"
    l "Actually, that sapphire is stolen property.{#ch4_4_019}"
    # JA 1684: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 呆れ ポーズＢ", "ルイズ 平常 ポーズＢ"))
    voice "ch4.s_100"
    s "Stolen… You mean someone stole it from someone?{#ch4_4_020}"
    # JA 1686: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 呆れ ポーズＢ", "ルイズ 平常 ポーズＡ"))
    voice "ch4.l_085"
    l "Yes. We came to take it back on its owner's behalf.{#ch4_4_021}"
    # JA 1690: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 平常 ポーズＡ"))
    voice "ch4.s_101"
    s "I see. So you're a noble thief, Louise.{#ch4_4_022}"
    # JA 1693: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ ポーズＡ 悲しみ"))
    voice "ch4.l_086"
    l "I know stealing is wrong. But I can't just leave someone who's grieving.{#ch4_4_023}"
    # JA 1697: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト ポーズＡ 笑い", "ルイズ ポーズＡ 悲しみ"))
    voice "ch4.s_102"
    s "Right. Let's give it our all, Louise.{#ch4_4_024}"
    # JA 1700: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト ポーズＡ 笑い", "ルイズ 照れ ポーズＢ"))
    voice "ch4.l_087"
    l "Eep! What came over you? Of course I'll do my best.{#ch4_4_025}"
    # JA 1704: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 照れ ポーズＢ"))
    voice "ch4.s_103"
    s "Ah, right. Then I'll go check the next room.{#ch4_4_026}"
    # JA 1707: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 平常 ポーズＡ"))
    voice "ch4.l_088"
    l "Yes, please. I'll keep searching this room a little longer.{#ch4_4_027}"
    # JA 1710: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ 平常 ポーズＡ"))
    voice "ch4.s_104"
    s "Got it. See you later, then!{#ch4_4_028}"
    # JA 1712-1720: se, bgm stop, blackbase, ev hide — ported (PROVISIONAL).

    return  # scene done; caller continues


# ---- ---- SCENE 0043 ---- (JA line 1721; events_full 5696) ----
# JA 1722-1736: title, blackbase, ev/stage hide, bgmb10, seb37, sprites — not ported.

label ch4_4_s43:

    call overlay_screen("title", "Tale of the Three Sisters{#ch4_4_s43}") from _call_overlay_screen_44
    # JA 1737: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    stop music fadeout 2.0
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgmb10")  # PROVISIONAL: JA BGM bgmb10, no numeric K
    play sound seb37  # PROVISIONAL: JA SE seb37
    $ show_sprites(("サイト タキシード ポーズＡ 呆れ", "ルイズ 平常 ポーズＡ"))
    voice "ch4.s_105"
    s "Someone's coming this way. Should I hide for now?{#ch4_4_029}"
    # JA 1740: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト ポーズＢ", "ルイズ 平常 ポーズＡ"))
    voice "ch4.s_106"
    s "I can't make out their face in the shadows, but I can sort of tell by the clothes…{#ch4_4_030}"
    # JA 1743: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 照れ", "ルイズ 平常 ポーズＡ"))
    voice "ch4.s_107"
    s "Whoa, big breasts! And that narrow waist. Those long, slender legs are beautiful too!{#ch4_4_031}"
    # JA 1747: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ 平常 ポーズＡ"))
    voice "ch4.s_108"
    s "…Huh? Isn't she walking straight toward me?{#ch4_4_032}"
    # JA 1751: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 悲しみ", "ルイズ 平常 ポーズＡ"))
    voice "ch4.s_109"
    s "Don't tell me she spotted me hiding?{#ch4_4_033}"
    # JA 1755; events_full 5787: f.like_cat+=5 (clamped).
    $ update_sympathy(5, char_key="cattleya")
    # JA 1756: カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト")
    $ show_sprites(("サイト", "カトレア 平常 ポーズＡ 魔法少女"))
    voice "ch4.c_017"
    c "Oh my, Saito-san. What are you doing in a place like this?{#ch4_4_034}"
    # JA 1759: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常", "カトレア 平常 ポーズＡ 魔法少女"))
    voice "ch4.s_110"
    s "Oh, it's you, Sister. Sorry — I couldn't help staring.{#ch4_4_035}"
    # JA 1762: カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常", "カトレア 照れ ポーズＢ"))
    voice "ch4.c_018"
    c "Oh my… Could you please not stare so much?{#ch4_4_036}"

    # JA 1764-1766; events_full 5821-5823 seladd + 5824 select.
    $ choice_result = None
    menu:
        "Are you embarrassed?{#ch4_4_c04}":
            $ choice_result = "a"
        "Did you gain weight?{#ch4_4_c05}":
            $ choice_result = "b"
        "I want to see more.{#ch4_4_c06}":
            $ choice_result = "c"
    if choice_result == "a":
        # JA 1767-1779; branch *sel1_1 (events 5825-5873).
        # JA 1768: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト 平常 ポーズＢ", "カトレア 照れ ポーズＢ"))
        voice "ch4.s_111"
        s "That outfit — you're embarrassed by it, aren't you?{#ch4_4_037}"
        # JA 1771: カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト 平常 ポーズＢ", "カトレア ポーズＡ"))
        voice "ch4.c_019"
        c "Yes, I usually wear a dress, so…{#ch4_4_038}"
        # JA 1773: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト ポーズＢ 笑い", "カトレア ポーズＡ"))
        voice "ch4.s_112"
        s "But I can really see how good your figure is, and I like it, okay?{#ch4_4_039}"
        # JA 1776; events_full 5858: f.like_cat+=10 (clamped).
        $ update_sympathy(10, char_key="cattleya")
        # JA 1777: 【好感度】tundere -80 — tsundere parameter not implemented (OPEN).
        # JA 1778: カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ tndl(-80)  # JA ツンデレパラメータ
        $ show_sprites(("サイト ポーズＢ 笑い", "カトレア 笑い"))
        voice "ch4.c_020"
        c "Oh my, thank you.{#ch4_4_040}"
    elif choice_result == "b":
        # JA 1780-1793; branch *sel1_2 (events 5874-5924).
        # JA 1781: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト 呆れ ポーズＢ", "カトレア 笑い"))
        voice "ch4.s_113"
        s "You mind being looked at that much… Don't tell me you've gained weight?{#ch4_4_041}"
        # JA 1784; events_full 5887: f.like_cat-=10 (clamped).
        $ update_sympathy(-10, char_key="cattleya")
        # JA 1785: 【好感度】tundere +80 — tsundere parameter not implemented (OPEN).
        # JA 1786: カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ tndl(80)  # JA ツンデレパラメータ
        $ show_sprites(("サイト 呆れ ポーズＢ", "カトレア ポーズＡ 悲しみ"))
        voice "ch4.c_021"
        c "D-Do I look that way?{#ch4_4_042}"
        # JA 1788: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト 平常 ポーズＢ", "カトレア ポーズＡ 悲しみ"))
        voice "ch4.s_114"
        s "No, you have a great figure, Sister. You don't look fat at all.{#ch4_4_043}"
        # JA 1791: カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト 平常 ポーズＢ", "カトレア 平常"))
        voice "ch4.c_022"
        c "Is that so… Good.{#ch4_4_044}"
    else:
        # JA 1794-1802; branch *sel1_3 (events 5925-5958).
        # JA 1795: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト 平常 ポーズＢ", "カトレア 平常"))
        voice "ch4.s_115"
        s "An opportunity like this is rare, so I want to see more.{#ch4_4_045}"
        # JA 1798: カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト 平常 ポーズＢ", "カトレア ポーズＡ 呆れ"))
        voice "ch4.c_023"
        c "Really, Saito-san. Staring at a woman like that is against good manners, isn't it?{#ch4_4_046}"
        # JA 1802: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト ポーズＡ 悲しみ", "カトレア ポーズＡ 呆れ"))
        voice "ch4.s_116"
        s "Yes, I'm sorry…{#ch4_4_047}"

    # JA 1803; *sel_join (events 5959+).
    # JA 1804: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＡ", "カトレア ポーズＡ 呆れ"))
    voice "ch4.s_117"
    s "By the way, did you find the sapphire?{#ch4_4_048}"
    # JA 1807: カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＡ", "カトレア ポーズＡ 悲しみ"))
    voice "ch4.c_024"
    c "I haven't found it yet.{#ch4_4_049}"
    # JA 1809: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 呆れ ポーズＢ", "カトレア ポーズＡ 悲しみ"))
    voice "ch4.s_118"
    s "I see…{#ch4_4_050}"
    # JA 1811: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＡ", "カトレア ポーズＡ 悲しみ"))
    voice "ch4.s_119"
    s "It's Tabitha we're up against, so she wouldn't leave it somewhere easy to find.{#ch4_4_051}"
    # JA 1815: カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＡ", "カトレア 平常 ポーズＢ"))
    voice "ch4.c_025"
    c "I'll keep looking around here a little longer.{#ch4_4_052}"
    # JA 1818: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＢ", "カトレア 平常 ポーズＢ"))
    voice "ch4.s_120"
    s "Then I'll search over there.{#ch4_4_053}"
    # JA 1819-1827: se, bgm stop, blackbase, ev hide — ported (PROVISIONAL).

    return  # scene done; caller continues


# ---- ---- SCENE 0044 ---- (JA line 1828; events_full 6043) ----
# JA 1829-1841: title, blackbase, ev/stage hide, bgmb11, sprites — not ported.

label ch4_4_s44:

    call overlay_screen("title", "Tale of the Three Sisters{#ch4_4_s44}") from _call_overlay_screen_45
    # JA 1842: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    stop music fadeout 2.0
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgmb11")  # PROVISIONAL: JA BGM bgmb11, no numeric K
    $ show_sprites(("サイト タキシード 平常 ポーズＡ", "カトレア 平常 ポーズＢ"))
    voice "ch4.s_121"
    s "Doesn't look like there's anything here…{#ch4_4_054}"
    # JA 1846; events_full 6084: f.like_ere+=5 (clamped).
    $ update_sympathy(5, char_key="eleonore")
    # JA 1847: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＡ 呆れ 魔法少女")
    $ show_sprites(("エレオノール ポーズＡ 呆れ 魔法少女", "サイト"))
    voice "ch4.e_027"
    e "Is that Saito over there?{#ch4_4_055}"
    # JA 1849: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール ポーズＡ 呆れ 魔法少女", "サイト 呆れ"))
    voice "ch4.s_122"
    s "Eh!? Oh, it's you, Sister.{#ch4_4_056}"
    # JA 1852: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 怒り ポーズＢ", "サイト 呆れ"))
    voice "ch4.e_028"
    e "'What' indeed! Honestly, Louise was brought up terribly.{#ch4_4_057}"
    # JA 1855: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 怒り ポーズＢ", "サイト ポーズＢ 悲しみ"))
    voice "ch4.s_123"
    s "I'm sorry…{#ch4_4_058}"
    # JA 1857: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 平常", "サイト ポーズＢ 悲しみ"))
    voice "ch4.e_029"
    e "From the look of things, the sapphire isn't here either.{#ch4_4_059}"
    # JA 1860: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 平常", "サイト 平常 ポーズＡ"))
    voice "ch4.s_124"
    s "Yeah, I can't find it.{#ch4_4_060}"
    # JA 1862: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール ポーズＡ 悲しみ", "サイト 平常 ポーズＡ"))
    voice "ch4.e_030"
    e "By the way, Saito, did you notice?{#ch4_4_061}"
    # JA 1864: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール ポーズＡ 悲しみ", "サイト ポーズＡ 呆れ"))
    voice "ch4.s_125"
    s "Huh? Notice what?{#ch4_4_062}"
    # JA 1867: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 平常 ポーズＡ", "サイト ポーズＡ 呆れ"))
    voice "ch4.e_031"
    e "She mentioned it, didn't she? The sensors.{#ch4_4_063}"
    # JA 1870: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 平常 ポーズＡ", "サイト 平常 ポーズＢ"))
    voice "ch4.s_126"
    s "Ah, right, she did. What about them?{#ch4_4_064}"
    # JA 1873: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 呆れ ポーズＢ", "サイト 平常 ポーズＢ"))
    voice "ch4.e_032"
    e "Not once have we tripped a sensor. And Louise and the others don't look like they did either.{#ch4_4_065}"
    # JA 1877: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 呆れ ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch4.s_127"
    s "True — no alarm went off, and we haven't run into any guards.{#ch4_4_066}"
    # JA 1880: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 平常 ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch4.e_033"
    e "Which means, I think the security system isn't running.{#ch4_4_067}"

    # JA 1882-1884; events_full 6222-6224 seladd + 6225 select.
    $ choice_result = None
    menu:
        "That's possible.{#ch4_4_c07}":
            $ choice_result = "a"
        "No way.{#ch4_4_c08}":
            $ choice_result = "b"
        "Why do you think that?{#ch4_4_c09}":
            $ choice_result = "c"
    if choice_result == "a":
        # JA 1885-1895; branch *sel1_1 (events 6226-6266).
        # JA 1886: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("エレオノール 平常 ポーズＢ", "サイト 平常 ポーズＡ"))
        voice "ch4.s_128"
        s "True — security this thin has to be deliberate.{#ch4_4_068}"
        # JA 1889; events_full 6239: f.like_ere+=10 (clamped).
        $ update_sympathy(10, char_key="eleonore")
        # JA 1890: 【好感度】tundere -80 — tsundere parameter not implemented (OPEN).
        # JA 1891: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ tndl(-80)  # JA ツンデレパラメータ
        $ show_sprites(("エレオノール ポーズＡ", "サイト 平常 ポーズＡ"))
        voice "ch4.e_034"
        e "Is this whole thing a trap, or is there another accomplice…?{#ch4_4_069}"
        # JA 1893: thought — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        th "Could Tabitha be helping me clear this book?{#ch4_4_t01}"
    elif choice_result == "b":
        # JA 1896-1907; branch *sel1_2 (events 6267-6308).
        # JA 1897: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("エレオノール ポーズＡ", "サイト 平常 ポーズＢ"))
        voice "ch4.s_129"
        s "That's overthinking it, isn't it? Couldn't it just be a coincidence?{#ch4_4_070}"
        # JA 1900; events_full 6280: f.like_ere-=10 (clamped).
        $ update_sympathy(-10, char_key="eleonore")
        # JA 1901: 【好感度】tundere +80 — tsundere parameter not implemented (OPEN).
        # JA 1902: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ tndl(80)  # JA ツンデレパラメータ
        $ show_sprites(("エレオノール 呆れ ポーズＢ", "サイト 平常 ポーズＢ"))
        voice "ch4.e_035"
        e "All four of us are splitting up, aren't we? That simply quadruples the chance of tripping a sensor. That's too convenient to be coincidence.{#ch4_4_071}"
        # JA 1906: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("エレオノール 呆れ ポーズＢ", "サイト 呆れ ポーズＢ"))
        voice "ch4.s_130"
        s "Ugh, that's true too…{#ch4_4_072}"
    else:
        # JA 1908-1918; branch *sel1_3 (events 6309-6351).
        # JA 1909: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("エレオノール 呆れ ポーズＢ", "サイト 平常 ポーズＡ"))
        voice "ch4.s_131"
        s "Why do you think that?{#ch4_4_073}"
        # JA 1911: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("エレオノール 呆れ ポーズＢ", "サイト 平常 ポーズＡ"))
        voice "ch4.e_036"
        e "We know nothing about the sensors.{#ch4_4_074}"
        # JA 1914: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("エレオノール ポーズＡ", "サイト 平常 ポーズＡ"))
        voice "ch4.e_037"
        e "And yet we haven't tripped a single one. In that case, the natural conclusion is that someone turned the sensors off, don't you think?{#ch4_4_075}"
        # JA 1918: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("エレオノール ポーズＡ", "サイト ポーズＡ 呆れ"))
        voice "ch4.s_132"
        s "You've got a point…{#ch4_4_076}"

    # JA 1919; *sel_join (events 6352+).
    # JA 1920: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 平常 ポーズＡ", "サイト ポーズＡ 呆れ"))
    voice "ch4.e_038"
    e "In any case, we won't get anywhere until we find the sapphire. Saito, go find it, quickly.{#ch4_4_077}"
    # JA 1924: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 平常 ポーズＡ", "サイト 呆れ ポーズＢ"))
    voice "ch4.s_133"
    s "Huh? Aren't you going to look too, Sister?{#ch4_4_078}"
    # JA 1926: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 怒り ポーズＢ", "サイト 呆れ ポーズＢ"))
    voice "ch4.e_039"
    e "You're Louise's familiar, and you dare tell me to do manual labor?{#ch4_4_079}"
    # JA 1929: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 怒り ポーズＢ", "サイト ポーズＢ 悲しみ"))
    voice "ch4.s_134"
    s "Ah, yes. Sorry…{#ch4_4_080}"
    # JA 1931: thought — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    th "Yep, she's definitely Louise's sister. She certainly drives people hard…{#ch4_4_t02}"
    # JA 1935: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 怒り ポーズＢ", "サイト ポーズＢ 疑念"))
    $ show_sprites(("エレオノール ポーズＡ 怒り", "サイト ポーズＢ 疑念"))
    voice "ch4.e_040"
    e "What are you standing there dazing off for? Go, quickly.{#ch4_4_081}"
    # JA 1938: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール ポーズＡ 怒り", "サイト 怒り ポーズＢ"))
    voice "ch4.s_135"
    s "Y-Yes, yes, I'm going!{#ch4_4_082}"
    # JA 1939-1947: se, bgm stop, blackbase, ev hide — ported (PROVISIONAL).

    return  # scene done; caller continues


# ---- ---- SCENE 0045 ---- (JA line 1948; events_full 6449) ----
# JA 1949-1961: title, blackbase, ev/stage hide, bgm07, sprites — not ported.

label ch4_4_s45:

    call overlay_screen("title", "Tale of the Three Sisters{#ch4_4_s45}") from _call_overlay_screen_46
    # JA 1962: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    stop music fadeout 2.0
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgm07")  # PROVISIONAL: JA BGM bgm07, no numeric K
    $ show_sprites(("エレオノール ポーズＡ 怒り", "サイト タキシード 呆れ ポーズＢ"))
    voice "ch4.s_136"
    s "An empty corridor is kind of creepy, isn't it…{#ch4_4_083}"
    # JA 1966; events_full 6491: f.like_tav+=10 (clamped).
    $ update_sympathy(10, char_key="tabitha")
    # JA 1967: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ ポーズＡ 疑念")
    voice "ch4.t_017"
    t "Stare…{#ch4_4_084}"
    # JA 1970: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト タキシード ポーズＡ 呆れ")
    voice "ch4.s_137"
    s "Huh? I can feel someone watching me.{#ch4_4_085}"
    # JA 1973: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ ポーズＡ 疑念")
    voice "ch4.t_018"
    t "Stare…{#ch4_4_086}"
    # JA 1977: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("タバサ")
    $ show_sprites(("タバサ", "サイト タキシード 呆れ ポーズＢ"))
    voice "ch4.s_138"
    s "Whoa, Tabitha!? What are you doing hiding behind that pillar?{#ch4_4_087}"
    # JA 1979: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    voice "ch4.t_019"
    t "I'm not here.{#ch4_4_088}"

    # JA 1980-1982; events_full 6551-6553 seladd + 6554 select.
    $ choice_result = None
    menu:
        "But I can see you.{#ch4_4_c10}":
            $ choice_result = "a"
        "You shouldn't answer, should you?{#ch4_4_c11}":
            $ choice_result = "b"
        "Let's just pretend that's the case.{#ch4_4_c12}":
            $ choice_result = "c"
    if choice_result == "a":
        # JA 1983-1997; branch *sel1_1 (events 6555-6615).
        # JA 1984: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ", "サイト タキシード 呆れ ポーズＢ"))
        voice "ch4.s_139"
        s "Even if you say that, I can still see you, Tabitha.{#ch4_4_089}"
        # JA 1987: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 呆れ ポーズＢ", "サイト タキシード 呆れ ポーズＢ"))
        voice "ch4.t_020"
        t "You can't.{#ch4_4_090}"
        # JA 1989: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 呆れ ポーズＢ", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4.s_140"
        s "…You want me to pretend I can't see you, is that it?{#ch4_4_091}"
        # JA 1992: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＢ", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4.t_021"
        t "Yes.{#ch4_4_092}"
        # JA 1994: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＢ", "サイト タキシード 平常 ポーズＢ"))
        voice "ch4.s_141"
        s "All right. Then I'll pretend I can't see you.{#ch4_4_093}"
        # JA 1996: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        t "…{#ch4_4_094}"
    elif choice_result == "b":
        # JA 1998-2014; branch *sel1_2 (events 6616-6677).
        # JA 1999: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＢ", "サイト タキシード ポーズＡ 呆れ"))
        voice "ch4.s_142"
        s "Even if you say that, you're answering me. If you're pretending not to be here, you shouldn't answer, should you?{#ch4_4_095}"
        # JA 2003; events_full 6631: f.like_tav-=10 (clamped).
        $ update_sympathy(-10, char_key="tabitha")
        # JA 2004: 【好感度】tundere +80 — tsundere parameter not implemented (OPEN).
        # JA 2005: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ tndl(80)  # JA ツンデレパラメータ
        $ show_sprites(("タバサ スーツ 怒り ポーズＢ", "サイト タキシード ポーズＡ 呆れ"))
        voice "ch4.t_022"
        t "Mm… Then I won't answer.{#ch4_4_096}"
        # JA 2008: thought — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        th "Ah, maybe I upset her…{#ch4_4_t03}"
        # JA 2010: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 怒り ポーズＢ", "サイト タキシード ポーズＡ 疑念"))
        $ show_sprites(("タバサ スーツ 怒り ポーズＢ", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4.s_143"
        s "My bad. I'll pretend I didn't hear that.{#ch4_4_097}"
        # JA 2013: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＡ", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4.t_023"
        t "…That's fine.{#ch4_4_098}"
    else:
        # JA 2015-2043; branch *sel1_3 + *sel_join (events 6678-6785).
        # JA 2016: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＡ", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4.s_144"
        s "Let's leave it at that. It's only a story, after all.{#ch4_4_099}"
        # JA 2019; events_full 6691: f.like_tav+=10 (clamped).
        $ update_sympathy(10, char_key="tabitha")
        # JA 2020: 【好感度】tundere -80 — tsundere parameter not implemented (OPEN).
        # JA 2021: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ tndl(-80)  # JA ツンデレパラメータ
        $ show_sprites(("タバサ スーツ ポーズＢ 笑い", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4.t_024"
        t "…Thank you.{#ch4_4_100}"
        # JA 2023: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ ポーズＢ 笑い", "サイト タキシード 平常 ポーズＢ"))
        voice "ch4.s_145"
        s "Then this is just me talking to myself. I wonder where the sapphire is…{#ch4_4_101}"
        # JA 2026: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＡ", "サイト タキシード 平常 ポーズＢ"))
        voice "ch4.t_025"
        t "I can't tell you.{#ch4_4_102}"
        # JA 2028: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＡ", "サイト タキシード 呆れ ポーズＢ"))
        voice "ch4.s_146"
        s "But the story won't end unless we find it…{#ch4_4_103}"
        # JA 2031: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＢ", "サイト タキシード 呆れ ポーズＢ"))
        voice "ch4.t_026"
        t "…The script says she's the one who finds it.{#ch4_4_104}"
        # JA 2033: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＢ", "サイト タキシード 平常 ポーズＢ"))
        voice "ch4.s_147"
        s "Ah, so that's how it is. Got it.{#ch4_4_105}"
        # JA 2036: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＢ", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4.s_148"
        s "But if I slack off, Louise will catch me and yell at me, so I'll at least pretend to look.{#ch4_4_106}"
        # JA 2040: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＡ", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4.t_027"
        t "…Do your best.{#ch4_4_107}"
        # JA 2042: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＡ", "サイト タキシード 平常 ポーズＢ"))
        voice "ch4.s_149"
        s "Right. Well, then.{#ch4_4_108}"

    # JA 2044-2052: se, bgm stop, blackbase, ev hide — ported (PROVISIONAL).
    return  # scene 0045 done; ch4_4 caller jumps to ch5
