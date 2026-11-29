# RENPY_GAME/game/chapters/3/script-ch3_5.rpy
# Part 3_5: canonical JA source chapter_03_scenes0022-0033.txt lines 1749-2108
# (tail of scene 0031 choice, scenes 0032=BEACH/M02 and 0033=CAVE/M03; 95 voices).
# EN base from JA; JA/RU in tl/. Exact args: events_full 6528-7835 (seladd/select/
# goto(*sel_join)/LIKE f.like_anl,tef,syl +/-10/tsundere +/-80/TITLE 6810,7316).
# Assets (BG/CG/sprites/BGM bgmb12/bgmb13/SE/LAYER): no proven id -> PROVISIONAL,
# not ported; see WORKFLOW/reports/ch3/5.md. Overlay K=33,34 (next_free was 33).
# This is the FINAL part of chapter 3: falls through to project_entry (PROVISIONAL).

label ch3_5:

    # Continuation of the 3_4 choice (events_full 6524-6527). The three bodies
    # are JA 1749-1797; *sel_join is events_full 6728 (JA 1798+).
    if choice_result == "ch3_4_smaller":
        $ show_sprites(("サイト 平常 水着 ポーズＡ",))
        voice "ch3.s_203"
        s "It would be better to make it smaller.{#ch3_5_001}"
        $ show_sprites(("アンリエッタ 水着 ポーズＢ 悲しみ",))
        voice "ch3.h_111"
        h "Smaller…? But…{#ch3_5_002}"
        $ show_sprites(("サイト 平常 水着 ポーズＢ",))
        voice "ch3.s_204"
        s "A smaller one is harder to spot, and if you set something with a big effect on it, size doesn't matter.{#ch3_5_003}"
        voice "ch3.h_112"
        h "Something with a big effect… What do you mean?{#ch3_5_004}"
        $ show_sprites(("サイト 水着 怒り ポーズＢ",))
        voice "ch3.s_205"
        s "Well… poison, for example…{#ch3_5_005}"
        $ show_sprites(("アンリエッタ 水着 ポーズＡ 悲しみ",))
        voice "ch3.h_113"
        h "Um… but the point isn't to kill it…{#ch3_5_006}"
        $ show_sprites(("サイト 水着 ポーズＢ 悲しみ",))
        voice "ch3.s_206"
        s "Ah, that's right, wasn't it…{#ch3_5_007}"
        # JA 1766 → next scene 31 = goto(*sel_join), events_full 6599.
        jump trap_join_ch3_5

    elif choice_result == "ch3_4_bigger":
        $ show_sprites(("サイト 平常 水着 ポーズＡ",))
        voice "ch3.s_207"
        s "Of course, you have to make it big.{#ch3_5_008}"
        voice "ch3.s_208"
        s "Even if it's only to hold it back, something that breaks right away is no use.{#ch3_5_009}"
        # JA 1773 【好感度】anl + = events_full 6623 f.like_anl+=10.
        $ update_sympathy(10, char_key="henrietta")
        # JA 1774 【好感度】tundere -80 (events_full 6627) — mechanic not implemented.
        $ show_sprites(("アンリエッタ 平常 水着 ポーズＡ",))
        $ tndl(-80)
        voice "ch3.h_114"
        h "I thought as much.{#ch3_5_010}"
        $ show_sprites(("サイト 平常 水着 ポーズＢ",))
        voice "ch3.s_209"
        s "We're short on time, too, so something simple is fine, I think.{#ch3_5_011}"
        voice "ch3.s_210"
        s "Just making it big takes time, you know.{#ch3_5_012}"
        $ show_sprites(("アンリエッタ 平常 水着 ポーズＢ",))
        voice "ch3.h_115"
        h "I see… That's very informative.{#ch3_5_013}"
        # JA 1783 → next scene 31 = goto(*sel_join), events_full 6668.
        jump trap_join_ch3_5

    else:
        $ show_sprites(("サイト 平常 水着 ポーズＡ",))
        voice "ch3.s_211"
        s "Size doesn't matter.{#ch3_5_014}"
        # JA 1787 【好感度】anl -? = events_full 6680 f.like_anl-=10.
        $ update_sympathy(-10, char_key="henrietta")
        # JA 1788 【好感度】tundere 80 (events_full 6684) — mechanic not implemented.
        $ show_sprites(("アンリエッタ 水着 ポーズＡ 悲しみ",))
        $ tndl(80)
        voice "ch3.h_116"
        h "Eh?{#ch3_5_015}"
        voice "ch3.s_212"
        s "Big is convenient, sure, but there are small things that work just as well.{#ch3_5_016}"
        voice "ch3.s_213"
        s "So it's never a case of having to choose one or the other…{#ch3_5_017}"
        $ show_sprites(("アンリエッタ 水着 ポーズＡ 呆れ",))
        voice "ch3.h_117"
        h "Um… That's exactly why I'm asking — because I don't understand…{#ch3_5_018}"
        # JA 1798+ is *sel_join; fall through (events_full 6728).

label trap_join_ch3_5:

    # DECL *sel_join (events_full 6728): JA 1798-1811.
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＢ",))
    voice "ch3.h_118"
    h "…All right. I'll think about it a little more, in my own way.{#ch3_5_019}"
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＡ",))
    voice "ch3.h_119"
    h "I'm sorry — I seem to have unloaded my complaints on you.{#ch3_5_020}"
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3.s_214"
    s "Not at all. If it cheered you up even a little, Princess, I'm glad.{#ch3_5_021}"
    $ show_sprites(("サイト 水着 ポーズＢ 笑い",))
    voice "ch3.s_215"
    s "Hang in there.{#ch3_5_022}"
    $ show_sprites(("アンリエッタ 水着 ポーズＢ 笑い",))
    voice "ch3.h_120"
    h "Familiar… thank you.{#ch3_5_023}"
    # JA 1812-1820 SE/BGM stop, blackbase, CG hide; scene 0032 follows on the
    # main line. A side trip for scene 31 returns to scene 25 here.
    if ch3_move_chosen is not None:
        $ ch3_move_chosen = None
        return
    jump beach_ch3_5

label beach_ch3_5:

    # JA 1822 TITLE (events_full 6810), scene 0032 = BK1C_M02 / ch3_2_map_02.
    call overlay_screen("title", "The Solitary Island in the South Seas{#ch3_5_s32}") from _call_overlay_screen_33
    # JA 1823-1834 FX/BGM bgmb12 — no proven id; not ported.
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgmb12")
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3.s_216"
    s "So this is… the shore.{#ch3_5_024}"
    th "Huh, the sea was closer than I thought.{#ch3_5_t01}"
    voice "ch3.tf_071"
    tf "Heh, it's cold.{#ch3_5_025}"
    $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
    voice "ch3.s_217"
    s "…Hmm?{#ch3_5_026}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 水着 ポーズＡ 笑い",))
    voice "ch3.tf_072"
    tf "Eep! That startled me. Waves sure get big all of a sudden, don't they?{#ch3_5_027}"
    th "Tefa… what are you doing?{#ch3_5_t02}"
    $ show_sprites(("ティファニア 照れ",))
    voice "ch3.tf_073"
    tf "But… it feels nice…{#ch3_5_028}"
    $ show_sprites(None)
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3.s_218"
    s "…Tefa?{#ch3_5_029}"
    # JA 1854 【好感度】tef + = events_full 6916 f.like_tef+=10.
    $ update_sympathy(10, char_key="tiffania")
    $ show_sprites(None)
    $ show_sprites(("ティファニア 水着 ポーズＢ 悲しみ",))
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3.tf_074"
    tf "Eh! S-Saito-san!?{#ch3_5_030}"
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3.s_219"
    s "…Maybe I shouldn't have called out to you?{#ch3_5_031}"
    voice "ch3.tf_075"
    tf "N-No, that's not it, but… S-Since when have you been there?{#ch3_5_032}"
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3.s_220"
    s "No, I only just got here.{#ch3_5_033}"
    $ show_sprites(("ティファニア ポーズＡ 悲しみ",))
    voice "ch3.tf_076"
    tf "I-Is that so…{#ch3_5_034}"
    $ show_sprites(("サイト 呆れ",))
    voice "ch3.s_221"
    s "…Tefa?{#ch3_5_035}"
    voice "ch3.tf_077"
    tf "U-Um… well…{#ch3_5_036}"
    th "Something's off about Tefa.{#ch3_5_t03}"
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3.s_222"
    s "What were you doing here, Tefa? Did you think of a good idea or something?{#ch3_5_037}"
    $ show_sprites(("ティファニア ポーズＢ",))
    voice "ch3.tf_078"
    tf "That's…{#ch3_5_038}"
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3.s_223"
    s "Knowing you, surely you weren't just playing around?{#ch3_5_039}"
    voice "ch3.tf_079"
    tf "……{#ch3_5_040}"
    $ show_sprites(("サイト 呆れ",))
    voice "ch3.s_224"
    s "Tefa?{#ch3_5_041}"
    voice "ch3.tf_080"
    tf "I-I'm sorry…{#ch3_5_042}"
    $ show_sprites(("サイト ポーズＡ 怒り",))
    voice "ch3.s_225"
    s "Hey, now…{#ch3_5_043}"

    # JA 1883-1885 【選択肢】×3 (events_full 7055-7058 seladd/select).
    $ choice_result = None
    menu:
        "Louise is suffering, you know{#ch3_5_ba}":
            $ choice_result = "ch3_5_beach_scold"
        "That's not like you, Tefa{#ch3_5_bb}":
            $ choice_result = "ch3_5_beach_unbecoming"
        "I understand the feeling, though{#ch3_5_bc}":
            $ choice_result = "ch3_5_beach_understanding"
    if choice_result == "ch3_5_beach_scold":
        # *sel1_1 (events_full 7059-7119), JA 1886-1900.
        $ show_sprites(("サイト 水着 怒り ポーズＢ",))
        voice "ch3.s_226"
        s "Louise is suffering right now, even as we speak — and yet…{#ch3_5_044}"
        # JA 1890 【好感度】tef -? = events_full 7072 f.like_tef-=10.
        $ update_sympathy(-10, char_key="tiffania")
        # JA 1891 【好感度】tundere 80 — mechanic not implemented.
        $ show_sprites(("ティファニア ポーズＡ 悲しみ",))
        $ tndl(80)
        voice "ch3.tf_081"
        tf "I-I'm… sorry. I, um…{#ch3_5_045}"
        s "……{#ch3_5_p01}"
        $ show_sprites(("サイト 水着 呆れ ポーズＢ",))
        $ show_sprites(("サイト 平常 水着 ポーズＢ",))
        voice "ch3.s_227"
        s "…No, I'm sorry. I went too far. Tefa understands perfectly well, too…{#ch3_5_046}"
        voice "ch3.tf_082"
        tf "Saito-san…{#ch3_5_047}"
        # JA 1901 → next scene 32 = goto(*sel_join), events_full 7119.
        jump beach_join_ch3_5

    elif choice_result == "ch3_5_beach_unbecoming":
        # *sel1_2 (events_full 7120-7149), JA 1902-1907.
        $ show_sprites(("サイト 平常 水着 ポーズＡ",))
        voice "ch3.s_228"
        s "That's not like you, Tefa. Playing around at a time like this…{#ch3_5_048}"
        $ show_sprites(("ティファニア ポーズＡ 悲しみ",))
        voice "ch3.tf_083"
        tf "I'm sorry…{#ch3_5_049}"
        voice "ch3.s_229"
        s "Ah, no, you don't have to apologize.{#ch3_5_050}"
        # JA 1908 → next scene 32 = goto(*sel_join), events_full 7149.
        jump beach_join_ch3_5

    else:
        # *sel1_3 (events_full 7150-7223), JA 1909-1928; fall-through.
        $ show_sprites(("サイト 平常 水着 ポーズＢ",))
        voice "ch3.s_230"
        s "Well, I can see the appeal. Looking at sea this beautiful, you'd want to play, too, right?{#ch3_5_051}"
        $ show_sprites(("ティファニア 平常 ポーズＡ",))
        voice "ch3.tf_084"
        tf "…Does the sea come in clean and dirty kinds?{#ch3_5_052}"
        $ show_sprites(("サイト 平常 水着 ポーズＡ",))
        voice "ch3.s_231"
        s "It does… At least, the sea where I come from was dirty.{#ch3_5_053}"
        $ show_sprites(("ティファニア 悲しみ",))
        voice "ch3.tf_085"
        tf "Saito-san…{#ch3_5_054}"
        $ show_sprites(("サイト 平常 水着 ポーズＢ",))
        voice "ch3.s_232"
        s "So, honestly — seeing sea this pretty makes me want to play, too.{#ch3_5_055}"
        # JA 1926 【好感度】tef + = events_full 7209 f.like_tef+=10.
        $ update_sympathy(10, char_key="tiffania")
        # JA 1927 【好感度】tundere -80 — mechanic not implemented.
        $ show_sprites(("ティファニア 笑い",))
        $ tndl(-80)
        voice "ch3.tf_086"
        tf "Heh, really…{#ch3_5_056}"

label beach_join_ch3_5:

    # DECL *sel_join (events_full 7224): JA 1929-1944.
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3.s_233"
    s "But why are you in a place like this?{#ch3_5_057}"
    $ show_sprites(("ティファニア 悲しみ",))
    voice "ch3.tf_087"
    tf "Actually… you see… the sea is a rare sight for me. I grew up in a forest, you know.{#ch3_5_058}"
    $ show_sprites(("サイト 水着 呆れ ポーズＢ",))
    voice "ch3.s_234"
    s "R-Right, of course… But we've got Louise to worry about, so we can't play too much.{#ch3_5_059}"
    voice "ch3.tf_088"
    tf "…You're right.{#ch3_5_060}"
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3.s_235"
    s "Don't be so down. Once Louise is safe, we can play as much as we like. We should have time for that.{#ch3_5_061}"
    $ show_sprites(("ティファニア 平常",))
    voice "ch3.tf_089"
    tf "Saito-san, I understand!{#ch3_5_062}"
    # JA 1945-1953 SE/BGM stop, blackbase, CG hide; scene 0033 follows on the
    # main line. A side trip for scene 32 returns to scene 25 here.
    if ch3_move_chosen is not None:
        $ ch3_move_chosen = None
        return
    jump cave_ch3_5

label cave_ch3_5:

    # JA 1955 TITLE (events_full 7316), scene 0033 = BK1C_M03 / ch3_2_map_03.
    call overlay_screen("title", "The Solitary Island in the South Seas{#ch3_5_s33}") from _call_overlay_screen_34
    # JA 1956-1967 FX/BGM bgmb13 — no proven id; not ported.
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgmb13")
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3.s_236"
    s "…Hmm?{#ch3_5_063}"
    th "Something smells good…{#ch3_5_t04}"
    $ show_sprites(("サイト 水着 ポーズＡ 笑い",))
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3.s_237"
    s "Come to think of it, I haven't eaten anything since I woke up, have I?{#ch3_5_064}"
    th "Even in a book, the things that run out do run out…{#ch3_5_t05}"
    th "Since I have the chance, let's follow the source of that smell…{#ch3_5_t06}"
    $ show_sprites(("サイト 水着 呆れ ポーズＢ",))
    voice "ch3.s_238"
    s "…Wait, that's coming from our cave!{#ch3_5_065}"
    th "What? It didn't smell like this a moment ago. Why now…{#ch3_5_t07}"
    $ show_sprites(("サイト 水着 ポーズＢ 疑念",))
    $ fade_fx("flblack")
    $ show_sprites(("シルフィード 平常 水着 ポーズＡ",))
    voice "ch3.il_056"
    il "Mugumugu… it's delicious.{#ch3_5_066}"
    th "…Irukukuu? What on earth is she doing?{#ch3_5_t08}"
    $ show_sprites(("シルフィード 笑い",))
    voice "ch3.il_057"
    il "Mm, it's good — absolutely irresistible.{#ch3_5_067}"
    th "Wait! Is she eating? With everything going on, she sure is carefree…{#ch3_5_t09}"
    $ show_sprites(("シルフィード 照れ",))
    voice "ch3.il_058"
    il "Nmu, nmu… I'm so happy.{#ch3_5_068}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 水着 照れ ポーズＡ",))
    $ show_sprites(("サイト 水着 怒り ポーズＢ",))
    voice "ch3.s_239"
    s "Hey!! What are you doing in there?!{#ch3_5_069}"
    $ show_sprites(("シルフィード 怒り ポーズＢ",))
    voice "ch3.il_059"
    il "Kyuuiiii!!! N-Not doing anything bad at all!!{#ch3_5_070}"
    # JA 2010 【好感度】syl + = events_full 7494 f.like_syl+=10.
    $ update_sympathy(10, char_key="sylphid")
    $ show_sprites(("シルフィード ポーズＡ 怒り",))
    voice "ch3.il_060"
    il "I-I got such a shock I forgot the taste! How mean! Kyui-kyui!!{#ch3_5_071}"
    $ show_sprites(("サイト 怒り",))
    voice "ch3.s_240"
    s "In that case, you're the one in the wrong — everyone's working hard and you're calmly eating!{#ch3_5_072}"
    th "Now, what should I do…{#ch3_5_t10}"

    # JA 2020-2022 【選択肢】×3 (events_full 7530-7533 seladd/select).
    $ choice_result = None
    menu:
        "Confiscate it all{#ch3_5_ca}":
            $ choice_result = "ch3_5_cave_confiscate"
        "We'll all share it, so don't eat any more{#ch3_5_cb}":
            $ choice_result = "ch3_5_cave_share"
        "Give me half, too{#ch3_5_cc}":
            $ choice_result = "ch3_5_cave_half"
    if choice_result == "ch3_5_cave_confiscate":
        # *sel1_1 (events_full 7534-7575), JA 2023-2033.
        $ show_sprites(("サイト ポーズＡ",))
        $ show_sprites(("サイト 平常 水着 ポーズＡ",))
        voice "ch3.s_241"
        s "For starters, I'm confiscating all of this.{#ch3_5_073}"
        # JA 2026 【好感度】syl -? = events_full 7545 f.like_syl-=10.
        $ update_sympathy(-10, char_key="sylphid")
        # JA 2027 【好感度】tundere 80 — mechanic not implemented.
        $ show_sprites(("シルフィード ポーズＢ 悲しみ",))
        $ tndl(80)
        voice "ch3.il_061"
        il "Ahh!!! How mean! You didn't have to take it all!!{#ch3_5_074}"
        $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
        voice "ch3.s_242"
        s "If you've got time to eat, you've got time to think of a way to help Louise!{#ch3_5_075}"
        # JA 2034 → next scene 33 = goto(*sel_join), events_full 7575.
        jump cave_join_ch3_5

    elif choice_result == "ch3_5_cave_share":
        # *sel1_2 (events_full 7576-7628), JA 2035-2048.
        $ show_sprites(("サイト 平常 水着 ポーズＡ",))
        voice "ch3.s_243"
        s "For starters, stop eating.{#ch3_5_076}"
        $ show_sprites(("シルフィード ポーズＢ 悲しみ",))
        voice "ch3.il_062"
        il "Buu…{#ch3_5_077}"
        $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
        voice "ch3.s_244"
        s "Nobody else has eaten yet… I'm not saying don't eat, just don't overdo it.{#ch3_5_078}"
        # JA 2044 【好感度】syl + = events_full 7609 f.like_syl+=10.
        $ update_sympathy(10, char_key="sylphid")
        # JA 2045 【好感度】tundere -80 — mechanic not implemented.
        $ show_sprites(("シルフィード ポーズＡ 悲しみ",))
        $ tndl(-80)
        voice "ch3.il_063"
        il "Uu… Th-That's reasonable, of course… but I'm still eating my own share.{#ch3_5_079}"
        # JA 2049 → next scene 33 = goto(*sel_join), events_full 7628.
        jump cave_join_ch3_5

    else:
        # *sel1_3 (events_full 7629-7687), JA 2050-2065.
        $ show_sprites(("サイト 平常 水着 ポーズＢ",))
        voice "ch3.s_245"
        s "Give me half! I'm hungry too!{#ch3_5_080}"
        $ show_sprites(("シルフィード 平常",))
        voice "ch3.il_064"
        il "…Is that so?{#ch3_5_081}"
        $ show_sprites(("サイト 平常 水着 ポーズＡ",))
        voice "ch3.s_246"
        s "The smell drifted all the way out of the cave. Smell something like that and of course you get hungry.{#ch3_5_082}"
        $ show_sprites(("シルフィード ポーズＡ 呆れ",))
        voice "ch3.il_065"
        il "I see… I understand now. But this is Irukukuu's food, and I'm not giving any to Saito.{#ch3_5_083}"
        $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
        voice "ch3.s_247"
        s "What a stingy one you are… Wait! That's not the point now!{#ch3_5_084}"
        # JA 2066 → next scene 33 = goto(*sel_join), events_full 7687.
        jump cave_join_ch3_5

label cave_join_ch3_5:

    # DECL *sel_join (events_full 7688): JA 2067-2099.
    $ show_sprites(("サイト 水着 呆れ ポーズＢ",))
    voice "ch3.s_248"
    s "Look… Don't you think the problem is that you're eating so calmly in the first place?{#ch3_5_085}"
    $ show_sprites(("シルフィード 平常 ポーズＢ",))
    voice "ch3.il_066"
    il "What's the problem?{#ch3_5_086}"
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3.s_249"
    s "Princess and Tefa are still out in the jungle, thinking of a way to rescue Louise. Won't you help even a little?{#ch3_5_087}"
    $ show_sprites(("シルフィード 怒り",))
    voice "ch3.il_067"
    il "How rude. Irukukuu does mean to help Louise, you know!{#ch3_5_088}"
    $ show_sprites(("シルフィード 平常",))
    voice "ch3.il_068"
    il "But…{#ch3_5_089}"
    $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
    voice "ch3.s_250"
    s "…But?{#ch3_5_090}"
    $ show_sprites(("シルフィード 悲しみ",))
    voice "ch3.il_069"
    il "When I'm hungry, I can't bring out my power. That's why I eat.{#ch3_5_091}"
    $ show_sprites(("サイト 水着 呆れ ポーズＢ",))
    voice "ch3.s_251"
    s "Daaaaah…{#ch3_5_092}"
    $ show_sprites(("シルフィード 平常 ポーズＢ",))
    voice "ch3.il_070"
    il "Once I've finished eating, I'll do my best. I promise.{#ch3_5_093}"
    th "Hearing that while she's still eating is hardly convincing.{#ch3_5_t11}"
    $ show_sprites(("サイト 水着 ポーズＢ 疑念",))
    $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
    voice "ch3.s_252"
    s "Hah… do whatever you want, then. But once you're done eating, get it together, okay?{#ch3_5_094}"
    $ show_sprites(("シルフィード ポーズＢ 笑い",))
    voice "ch3.il_071"
    il "Understood.{#ch3_5_095}"
    # JA 2100-2108 closing SE/BGM stop and blackbase; end of chapter 3.
    # Etalon convention: end of chapter -> jump to the next chapter label.
    # A side trip for scene 33 returns to scene 25 instead.
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    if ch3_move_chosen is not None:
        $ ch3_move_chosen = None
        return
    jump ch4
    return              # unreachable, left for parser clarity (etalon)

