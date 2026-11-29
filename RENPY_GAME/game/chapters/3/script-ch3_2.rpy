# RENPY_GAME/game/chapters/3/script-ch3_2.rpy
# Part 3_2: canonical JA source chapter_03_scenes0022-0033.txt lines 409-791
# (scenes 0023 continuation, 0024, 0025; 114 voices). EN base from JA; JA/RU in tl/.
# Sympathy deltas, choice targets and map targets: events_full chapter_03_scenes0022-0033.txt.
# BG/CG/sprites/BGM/SE/LAYER: no proven id-to-asset mapping -> PROVISIONAL, not ported
# (see WORKFLOW/reports/ch3/2.md). Title cards use new unique overlay K=25,26.

label ch3_2:

    # 3_1 left all three choice branches pointing here. JA lines 409-423 are
    # *sel1_3 (events 1599-1686); branches 1/2 already ended in 3_1 and must skip it.
    # choice_result is set by the 3_1 menu and routes branch 3 into its own lines.
    if choice_result == "ch3_1_escape":
        # JA 410: 【好感度】riz -? -> events_full 1608 f.like_riz-=10
        $ update_sympathy(-10, char_key="louise")
        # JA 411: 【好感度】tundere -80 (events 1612) — mechanics not implemented
        voice "ch3.2_s_060"
        s "Maybe we should have Louise try her best.{#ch3_2_001}"
        $ tndl(-80)
        voice "ch3.2_h_032"
        h "Eh?{#ch3_2_002}"
        voice "ch3.2_tf_024"
        tf "…What do you mean?{#ch3_2_003}"
        voice "ch3.2_s_061"
        s "No, there's nothing we can do about that thing. So we just have to have Louise try to escape on her own, don't we?{#ch3_2_004}"
        # JA 417: 【好感度】anl -? -> events_full 1643 f.like_anl-=10
        $ update_sympathy(-10, char_key="henrietta")
        voice "ch3.2_h_033"
        h "……{#ch3_2_005}"
        # JA 419: 【好感度】tef -? -> events_full 1655 f.like_tef-=10
        $ update_sympathy(-10, char_key="tiffania")
        voice "ch3.2_tf_025"
        tf "……{#ch3_2_006}"
        # JA 421: 【好感度】syl -? -> events_full 1667 f.like_syl-=10
        $ update_sympathy(-10, char_key="sylphid")
        voice "ch3.2_il_020"
        il "How pathetic…{#ch3_2_007}"
        voice "ch3.2_s_062"
        s "Ugh…{#ch3_2_008}"

    # *sel_join (events_full 1687): JA line 424 onward — shared by all three branches.
    $ fade_fx("ev29a", type="cg")
    voice "ch3.2_l_005"
    l "Hey! Stop whispering and get me out of here already!!{#ch3_2_009}"
    $ dissolve_fx("ev29", type="cg")
    voice "ch3.2_il_021"
    il "That's what she says, but what are we supposed to do?{#ch3_2_010}"
    voice "ch3.2_s_063"
    s "……{#ch3_2_011}"
    voice "ch3.2_tf_026"
    tf "Saito-san…{#ch3_2_012}"
    voice "ch3.2_s_064"
    s "…We can't go on like this. Let's turn back for now.{#ch3_2_013}"
    th "It's frustrating, but staying here won't let us do anything about the monkey.{#ch3_2_014}"
    voice "ch3.2_h_034"
    h "…Yes. Let's go back to the cave for now and come up with a plan.{#ch3_2_015}"
    voice "ch3.2_h_035"
    h "Standing by and watching won't improve the situation.{#ch3_2_016}"
    voice "ch3.2_tf_027"
    tf "Yes… I suppose so.{#ch3_2_017}"
    voice "ch3.2_il_022"
    il "Now you understand… Then we should act right away!{#ch3_2_018}"
    voice "ch3.2_s_065"
    s "Louise… I'm sorry!!!{#ch3_2_019}"
    $ dissolve_fx("ev29a", type="cg")
    voice "ch3.2_l_006"
    l "Ah! Hey! Where do you think you're going?!{#ch3_2_020}"
    voice "ch3.2_l_007"
    l "You're abandoning me?! Hey! Get back here!!! You stupid dog————!!!!{#ch3_2_021}"

    # JA 461: → next scene 24 (events_full 1854 next(BK1C_02.ks))
    jump ch3_2_s24

label ch3_2_s24:

    # JA 463: TITLE → new unique overlay K=25
    call overlay_screen("title", "The Solitary Island in the South Seas{#ch3_2_s24}") from _call_overlay_screen_25
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgmb09")
    $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
    voice "ch3.2_s_066"
    s "…Phew.{#ch3_2_022}"
    $ show_sprites(None)
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＡ",))
    voice "ch3.2_h_036"
    h "It seems they aren't going to follow us after all.{#ch3_2_023}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 平常 水着 ポーズＡ",))
    voice "ch3.2_tf_028"
    tf "I wonder if it means they're only interested in Louise and not us.{#ch3_2_024}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 水着 ポーズＡ 呆れ",))
    voice "ch3.2_il_023"
    il "But that's troublesome in its own way, isn't it?{#ch3_2_025}"
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＢ",))
    voice "ch3.2_h_037"
    h "Why?{#ch3_2_026}"
    $ show_sprites(("シルフィード 平常 ポーズＢ",))
    voice "ch3.2_il_024"
    il "If they chase us and leave Louise behind, we can rescue her in the meantime.{#ch3_2_027}"
    $ show_sprites(None)
    $ show_sprites(("サイト 水着 ポーズＡ 疑念",))
    voice "ch3.2_s_067"
    s "But if they come after us with Louise still in their grasp, that'd be the worst.{#ch3_2_028}"
    $ show_sprites(("シルフィード 悲しみ",))
    voice "ch3.2_il_025"
    il "Kyu…{#ch3_2_029}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 平常 水着 ポーズＡ",))
    voice "ch3.2_tf_029"
    tf "More importantly… what should we do?{#ch3_2_030}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＢ",))
    voice "ch3.2_h_038"
    h "Exactly. We have to think of a way to rescue Louise.{#ch3_2_031}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 水着 ポーズＡ 呆れ",))
    voice "ch3.2_il_026"
    il "I haven't the faintest idea what to do.{#ch3_2_032}"
    $ show_sprites(("アンリエッタ 悲しみ",))
    voice "ch3.2_h_039"
    h "Yes… I suppose.{#ch3_2_033}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 平常 水着 ポーズＡ",))
    voice "ch3.2_tf_030"
    tf "What about you, Saito-san? You saw it up close — did anything occur to you?{#ch3_2_034}"
    $ show_sprites(None)
    $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
    voice "ch3.2_s_068"
    s "Yeah… I suppose.{#ch3_2_035}"
    $ show_sprites(("アンリエッタ 平常",))
    voice "ch3.2_h_040"
    h "If you have any good ideas, please do tell us.{#ch3_2_036}"
    th "Well… for example…{#ch3_2_037}"

    # JA 523-525: 【選択肢】×3 (events_full 2049-2051 seladd/2052 select)
    $ choice_result = None
    menu:
        "Sneak in under cover of night{#ch3_2_c01}":
            $ choice_result = "ch3_2_night"
        "Try luring it with food{#ch3_2_c02}":
            $ choice_result = "ch3_2_food"
        "Drive it off with fire{#ch3_2_c03}":
            $ choice_result = "ch3_2_fire"
    if choice_result == "ch3_2_night":
        # *sel1_1 (events 2053-2134)
        $ show_sprites(("サイト 平常 水着 ポーズＢ",))
        voice "ch3.2_s_069"
        s "We could wait for night and slip into the dark to rescue Louise.{#ch3_2_038}"
        # JA 531: 【好感度】syl -? -> events_full 2067 f.like_syl-=10
        $ update_sympathy(-10, char_key="sylphid")
        $ show_sprites(None)
        $ show_sprites(("シルフィード 水着 ポーズＡ 呆れ",))
        voice "ch3.2_il_027"
        il "It'd be impossible to make our way that far through a jungle with no light.{#ch3_2_039}"
        $ show_sprites(("サイト 平常 水着 ポーズＡ",))
        voice "ch3.2_s_070"
        s "I see…{#ch3_2_040}"
        # JA 538: 【好感度】tef -? -> events_full 2092 f.like_tef-=10
        $ update_sympathy(-10, char_key="tiffania")
        $ show_sprites(None)
        $ show_sprites(("ティファニア 水着 ポーズＡ 悲しみ",))
        voice "ch3.2_tf_031"
        tf "Besides, I don't think walking through the jungle at night when you can barely see is a good idea. You might not notice a poisonous snake, either…{#ch3_2_041}"
        # JA 544: 【好感度】anl -? -> events_full 2110 f.like_anl-=10
        $ update_sympathy(-10, char_key="henrietta")
        # JA 545: 【好感度】tundere 80 (events 2114) — mechanics not implemented
        $ show_sprites(None)
        $ show_sprites(("アンリエッタ 平常 水着 ポーズＡ",))
        $ tndl(80)
        voice "ch3.2_h_041"
        h "And besides, leaving Louise alone until nightfall…{#ch3_2_042}"
        $ show_sprites(("サイト 悲しみ",))
        voice "ch3.2_s_071"
        s "I-I'm sorry… I didn't think this through.{#ch3_2_043}"
        # JA 550: → next scene 24 (events 2135 goto *sel_join)
        jump ch3_2_s24_join
    elif choice_result == "ch3_2_food":
        # *sel1_2 (events 2136-2277)
        $ show_sprites(("アンリエッタ 水着 ポーズＡ 悲しみ",))
        $ show_sprites(("サイト 平常 水着 ポーズＢ",))
        voice "ch3.2_s_072"
        s "How about luring it with food?{#ch3_2_044}"
        # JA 553: 【好感度】anl + -> events_full 2146 f.like_anl+=10
        $ update_sympathy(10, char_key="henrietta")
        voice "ch3.2_h_042"
        h "I see… That may not be a bad idea.{#ch3_2_045}"
        $ show_sprites(("サイト 平常 水着 ポーズＡ",))
        voice "ch3.2_s_073"
        s "It's got Louise, but it hasn't done anything to her so far. I don't think it means to eat her.{#ch3_2_046}"
        $ show_sprites(("サイト 平常 水着 ポーズＢ",))
        voice "ch3.2_s_074"
        s "Then maybe we can distract it with food?{#ch3_2_047}"
        # JA 563: 【好感度】tef + -> events_full 2182 f.like_tef+=10
        $ update_sympathy(10, char_key="tiffania")
        $ show_sprites(None)
        $ show_sprites(("ティファニア 水着 ポーズＡ 笑い",))
        voice "ch3.2_tf_032"
        tf "Mm, that might be a good idea.{#ch3_2_048}"
        # JA 567: 【好感度】syl + -> events_full 2196 f.like_syl+=10
        $ update_sympathy(10, char_key="sylphid")
        # JA 568: 【好感度】tundere -80 (events 2200) — mechanics not implemented
        $ show_sprites(None)
        $ show_sprites(("シルフィード 水着 ポーズＢ 笑い",))
        $ tndl(-80)
        voice "ch3.2_il_028"
        il "Saito! You're on a roll!{#ch3_2_049}"
        $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
        voice "ch3.2_s_075"
        s "But… we don't know what it likes to eat, so that's risky.{#ch3_2_050}"
        $ show_sprites(None)
        $ show_sprites(("アンリエッタ 平常 水着 ポーズＡ",))
        voice "ch3.2_h_043"
        h "And what does that mean?{#ch3_2_051}"
        voice "ch3.2_s_076"
        s "If we just hand it random food, it might become more wary instead…{#ch3_2_052}"
        $ show_sprites(None)
        $ show_sprites(("シルフィード 水着 ポーズＡ 悲しみ",))
        voice "ch3.2_il_029"
        il "Kyu…{#ch3_2_053}"
        voice "ch3.2_s_077"
        s "And gathering food will take time, too…{#ch3_2_054}"
        $ show_sprites(None)
        $ show_sprites(("ティファニア 平常 水着 ポーズＡ",))
        voice "ch3.2_tf_033"
        tf "It's a shame, but let's put that aside for now.{#ch3_2_055}"
        # JA 590: → next scene 24 (events 2278 goto *sel_join)
        jump ch3_2_s24_join
    else:
        # *sel1_3 (events 2279-2368): no sympathy events in this branch
        $ show_sprites(None)
        $ show_sprites(("アンリエッタ 水着 ポーズＡ 悲しみ",))
        $ show_sprites(("サイト 平常 水着 ポーズＢ",))
        voice "ch3.2_s_078"
        s "What about driving it off with fire? Animals usually hate fire, don't they?{#ch3_2_056}"
        $ show_sprites(None)
        $ show_sprites(("ティファニア 水着 ポーズＡ 悲しみ",))
        voice "ch3.2_tf_034"
        tf "That's certainly true, but…{#ch3_2_057}"
        voice "ch3.2_s_079"
        s "But?{#ch3_2_058}"
        $ show_sprites(None)
        $ show_sprites(("アンリエッタ 水着 ポーズＢ 悲しみ",))
        voice "ch3.2_h_044"
        h "Isn't using fire in the jungle dangerous?{#ch3_2_059}"
        voice "ch3.2_h_045"
        h "If it spread to the trees or grass…{#ch3_2_060}"
        $ show_sprites(None)
        $ show_sprites(("シルフィード 水着 ポーズＡ 悲しみ",))
        voice "ch3.2_il_030"
        il "It'd start a fire, wouldn't it?{#ch3_2_061}"
        $ show_sprites(("サイト 水着 ポーズＡ 悲しみ",))
        voice "ch3.2_s_080"
        s "True — if it panicked at the sight of fire, Louise could get hurt…{#ch3_2_062}"
        $ show_sprites(None)
        $ show_sprites(("ティファニア 水着 ポーズＡ 悲しみ",))
        voice "ch3.2_tf_035"
        tf "Eh…{#ch3_2_063}"
        $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
        voice "ch3.2_s_081"
        s "So fire's out, huh…{#ch3_2_064}"

label ch3_2_s24_join:

    # *sel_join (events_full 2369): JA line 616 onward.
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 水着 ポーズＡ 悲しみ",))
    $ show_sprites(("サイト ポーズＢ 悲しみ",))
    voice "ch3.2_s_082"
    s "…Nothing's clicking, is it.{#ch3_2_065}"
    voice "ch3.2_h_046"
    h "Yes…{#ch3_2_066}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 水着 ポーズＡ 怒り",))
    voice "ch3.2_il_031"
    il "I'm sure the problem is that we're cooped up in a place like this!{#ch3_2_067}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 平常 水着 ポーズＡ",))
    voice "ch3.2_tf_036"
    tf "Eh?{#ch3_2_068}"
    voice "ch3.2_il_032"
    il "Somewhere this dark and damp is depressing!{#ch3_2_069}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＢ",))
    voice "ch3.2_h_047"
    h "Indeed, that may be true.{#ch3_2_070}"
    $ show_sprites(None)
    $ show_sprites(("サイト 水着 ポーズＡ 笑い",))
    voice "ch3.2_s_083"
    s "All right! Why don't we act freely for a while?{#ch3_2_071}"
    voice "ch3.2_s_084"
    s "If we walk around outside, we might think of something, or find something useful, don't you think?{#ch3_2_072}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 水着 ポーズＢ 笑い",))
    voice "ch3.2_il_033"
    il "That's right! Saito, that's a good idea!{#ch3_2_073}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 水着 ポーズＡ 笑い",))
    voice "ch3.2_h_048"
    h "Yes… that might work as well.{#ch3_2_074}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 平常 水着 ポーズＡ",))
    voice "ch3.2_tf_037"
    tf "Mm…{#ch3_2_075}"
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3.2_s_085"
    s "All right! Let's split up for a while, then!{#ch3_2_076}"
    voice "ch3.2_s_086"
    s "If anyone thinks of something, do whatever you can, got it?{#ch3_2_077}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＡ",))
    voice "ch3.2_h_049"
    h "Yes.{#ch3_2_078}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 平常 水着 ポーズＡ",))
    voice "ch3.2_tf_038"
    tf "Understood.{#ch3_2_079}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 水着 ポーズＡ 笑い",))
    voice "ch3.2_il_034"
    il "Roger! Kyu!{#ch3_2_080}"
    $ show_sprites(("サイト ポーズＢ 笑い",))
    voice "ch3.2_s_087"
    s "We shouldn't take too long, so let's meet at that plaza. All right, dismissed!{#ch3_2_081}"

    # JA 666-674: fade-out FX not ported (no proven asset id).
    # JA 675-678: 【移動】×4 — events_full 2571-2576 moveinit/moveadd:
    #   BK1C_M00.ks ジャングル (pose TCG01_1B1) -> scene 30
    #   BK1C_M01.ks ジャングル (pose TCG07_1B1) -> scene 31
    #   BK1C_M02.ks 海岸    (pose TCG31_1B1) -> scene 32
    #   BK1C_M03.ks 洞窟    (pose TCG34_1B1) -> scene 33
    # S7: moveinit(back="BGC05A", storage="BK1C_03") makes the map a side trip.
    # sprite_choice() calls the chosen target; the target plays that scene via a
    # wrapper and returns, then the basic line resumes at scene 25.
    $ ch3_move_chosen = None
    $ sprite_choice([
        {"char": "saito", "text": "Jungle{#ch3_2_c04}", "target": "ch3_2_map_00"},
        {"char": "louise", "text": "Jungle{#ch3_2_c05}", "target": "ch3_2_map_01"},
        {"char": "tiffania", "text": "Beach{#ch3_2_c06}", "target": "ch3_2_map_02"},
        {"char": "henrietta", "text": "Cave{#ch3_2_c07}", "target": "ch3_2_map_03"},
    ])
    jump ch3_2_s25

label ch3_2_map_00:

    # BK1C_M00.ks / scene 30: played by call, then return to scene 25.
    # S7: no `jump` inside the target — renpy.call(target) needs a reachable return.
    $ ch3_move_chosen = 0
    call ch3_move_00 from _call_ch3_move_00
    return

label ch3_2_map_01:

    # BK1C_M01.ks / scene 31 (incl. its tail in 3_5).
    $ ch3_move_chosen = 1
    call ch3_move_01 from _call_ch3_move_01
    return

label ch3_2_map_02:

    # BK1C_M02.ks / scene 32.
    $ ch3_move_chosen = 2
    call ch3_move_02 from _call_ch3_move_02
    return

label ch3_2_map_03:

    # BK1C_M03.ks / scene 33.
    $ ch3_move_chosen = 3
    call ch3_move_03 from _call_ch3_move_03
    return

label ch3_move_00:

    # Scene 30 side trip: the scene returns at its join label (3_4_m00_join).
    call ch3_4_m00 from _call_ch3_move_00_scene
    return

label ch3_move_01:

    # Scene 31 side trip: ch3_4_m01 falls through to the 3_5 tail and returns
    # at trap_join_ch3_5.
    call ch3_4_m01 from _call_ch3_move_01_scene
    return

label ch3_move_02:

    # Scene 32 side trip: returns at beach_join_ch3_5.
    call beach_ch3_5 from _call_ch3_move_02_scene
    return

label ch3_move_03:

    # Scene 33 side trip: returns at cave_join_ch3_5.
    call cave_ch3_5 from _call_ch3_move_03_scene
    return

label ch3_2_s25:

    # JA 680: TITLE → new unique overlay K=26
    call overlay_screen("title", "The Solitary Island in the South Seas{#ch3_2_s25}") from _call_overlay_screen_26
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgmb04")
    $ show_sprites(("サイト 水着 呆れ ポーズＢ",))
    $ show_sprites(("シルフィード 水着 ポーズＢ 悲しみ",))
    voice "ch3.2_s_088"
    s "In the end, I couldn't come up with anything…{#ch3_2_082}"
    voice "ch3.2_il_035"
    il "I'm sorry.{#ch3_2_083}"
    $ show_sprites(("サイト ポーズＡ",))
    voice "ch3.2_s_089"
    s "Hmm, we need to approach this differently somehow.{#ch3_2_084}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＢ",))
    voice "ch3.2_h_050"
    h "A different approach?{#ch3_2_085}"
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3.2_s_090"
    s "Yeah, I thought there might be other ways besides fighting. For example… persuasion!{#ch3_2_086}"
    $ show_sprites(("アンリエッタ 悲しみ",))
    voice "ch3.2_h_051"
    h "Persuasion…{#ch3_2_087}"
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3.2_s_091"
    s "Even if we don't share a language, if the nuance — or the vibe, or whatever — gets through, maybe we could communicate.{#ch3_2_088}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 水着 ポーズＡ 呆れ",))
    voice "ch3.2_il_036"
    il "…And you think that actually works?{#ch3_2_089}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 水着 ポーズＡ 悲しみ",))
    voice "ch3.2_tf_039"
    tf "I'd like to believe that, but…{#ch3_2_090}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 水着 ポーズＡ 悲しみ",))
    voice "ch3.2_h_052"
    h "……{#ch3_2_091}"
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＢ",))
    voice "ch3.2_h_053"
    h "All right… I'll take on that role!{#ch3_2_092}"
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3.2_s_092"
    s "Princess…{#ch3_2_093}"
    voice "ch3.2_h_054"
    h "I am the queen of a kingdom, you know. Leave it to me.{#ch3_2_094}"
    voice "ch3.2_s_093"
    s "All right… please do.{#ch3_2_095}"
    $ show_sprites(("アンリエッタ 水着 ポーズＢ 笑い",))
    voice "ch3.2_h_055"
    h "Yes!{#ch3_2_096}"
    th "And so, the queen's challenge began!!{#ch3_2_097}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    $ fade_fx("flblack")
    $ fade_fx("ev30c", type="cg", new_music="bgm22")
    voice "ch3.2_h_056"
    h "Louise!{#ch3_2_098}"
    voice "ch3.2_l_008"
    l "Princess… no! Don't come over here…{#ch3_2_099}"
    voice "ch3.2_h_057"
    h "No! If it's to save you, a little danger is…{#ch3_2_100}"
    voice "ch3.2_l_009"
    l "Princess…{#ch3_2_101}"
    voice "ch3.2_h_058"
    h "Hey, you there!!{#ch3_2_102}"
    $ dissolve_fx("ev30a", type="cg")
    voice "ch3.2_mk_003"
    mk "Uki?{#ch3_2_103}"
    voice "ch3.2_h_059"
    h "By the name of Henrietta de Tristain, I command you! Release Louise at once!{#ch3_2_104}"
    voice "ch3.2_mk_004"
    mk "……{#ch3_2_105}"
    voice "ch3.2_h_060"
    h "……{#ch3_2_106}"
    voice "ch3.2_mk_005"
    mk "Hmph!{#ch3_2_107}"
    voice "ch3.2_h_061"
    h "Wha—!!{#ch3_2_108}"
    $ dissolve_fx("ev30c", type="cg")
    voice "ch3.2_l_010"
    l "Hey, you! How dare you be rude to the princess…{#ch3_2_109}"
    voice "ch3.2_mk_006"
    mk "Uki, ukikii.{#ch3_2_110}"
    voice "ch3.2_l_011"
    l "Listen when people are talking to you!{#ch3_2_111}"
    $ dissolve_fx("ev30a", type="cg")
    voice "ch3.2_s_094"
    s "No good, huh…{#ch3_2_112}"
    voice "ch3.2_il_037"
    il "So the language barrier is pretty big, isn't it?{#ch3_2_113}"
    voice "ch3.2_h_062"
    h "Ugh…{#ch3_2_114}"
    voice "ch3.2_tf_040"
    tf "Y-Your Majesty, cheer up.{#ch3_2_115}"
    voice "ch3.2_h_063"
    h "I suppose I lack dignity, don't I. I-I'm trying my best, too…{#ch3_2_116}"
    voice "ch3.2_s_095"
    s "…The princess is taking this harder than I am, I see.{#ch3_2_117}"

    # JA 782-790: fade-out FX not ported (no proven asset id).
    # JA 791: → next scene 26 (events_full 3013 next(BK1C_04.ks))
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump ch3_3

