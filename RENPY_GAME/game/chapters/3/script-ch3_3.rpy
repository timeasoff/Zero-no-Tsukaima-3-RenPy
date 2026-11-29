# RENPY_GAME/game/chapters/3/script-ch3_3.rpy
# Part 3_3: canonical JA source chapter_03_scenes0022-0033.txt lines 792-1328
# (scenes 0026-0028; 127 voices). EN base from JA; JA/RU in tl/.
# Sympathy, choice targets and scene transitions: events_full chapter_03_scenes0022-0033.txt
# exact: TITLE 3021/3560/4181; seladd 3702-3704/select 3705; LIKE 3718/3847/3861/3875/3887;
# GOTO goto(*sel_join) 3834/3918; DECL *sel_join 3983; next 3552/4173/4865.
# BG/CG/sprites/BGM/SE/LAYER: no proven id-to-asset mapping -> PROVISIONAL, not ported
# (see WORKFLOW/reports/ch3/3.md). Title cards: new unique overlay K=27,28,29.

label ch3_3:

    # JA 793 TITLE -> new unique overlay K=27 (events_full 3021).
    call overlay_screen("title", "The Solitary Island in the South Seas{#ch3_3_s26}") from _call_overlay_screen_27
    # JA 794-805 / 857-874 / 923-929: FX, BGM bgmb04/bgm20, SE — no proven asset id; not ported.
    $ fade_fx("flblack", new_music="bgmb04")
    $ show_sprites(("サイト 出 水着 ポーズＡ 中央 笑い",))
    voice "ch3.3_s_096"
    s "…Next up is seduction.{#ch3_3_001}"
    $ show_sprites(None)
    $ show_sprites(("サイト 出 左",))
    $ show_sprites(("ティファニア 出 水着 ポーズＡ 呆れ 右",))
    voice "ch3.3_tf_041"
    tf "Eh?{#ch3_3_002}"
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3.3_s_097"
    s "If persuasion doesn't work, we'll just have to beg.{#ch3_3_003}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 水着 ポーズＡ 悲しみ 右",))
    voice "ch3.3_h_064"
    h "So… you're suggesting seduction?{#ch3_3_004}"
    $ show_sprites(("サイト 怒り",))
    voice "ch3.3_s_098"
    s "Monkeys and humans are both primates! They're sure to be weak to feminine charms!! If we're asking for a favor, that's the angle to play!{#ch3_3_005}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 平常 水着 ポーズＢ 右",))
    voice "ch3.3_il_038"
    il "I get what Saito's getting at. The question is who's going to play that role. Kyu.{#ch3_3_006}"
    th "Everyone here is an attractive beauty, but… When it comes to starting a revolution with your chest, there's only one girl who can do it…{#ch3_3_007}"
    $ show_sprites(("サイト 疑念",))
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 水着 ポーズＡ 疑念 右",))
    voice "ch3.3_h_065"
    h "……{#ch3_3_008}"
    il "……{#ch3_3_009}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 水着 ポーズＡ 疑念 右",))
    voice "ch3.3_s_099"
    s "Jiiiiii.{#ch3_3_010}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 平常 水着 ポーズＢ 右",))
    voice "ch3.3_tf_042"
    tf "…Eh? D-Don't tell me… you mean me?!{#ch3_3_011}"
    $ show_sprites(("サイト 水着 ポーズＡ 笑い",))
    voice "ch3.3_s_100"
    s "Tefa… will you do it?{#ch3_3_012}"
    $ show_sprites(("ティファニア 水着 ポーズＡ 怒り",))
    voice "ch3.3_tf_043"
    tf "B-But you can't just ask me that… I don't know anything about seduction!{#ch3_3_013}"
    $ show_sprites(("サイト ポーズＢ",))
    voice "ch3.3_s_101"
    s "It's fine! If it's you, Tefa, you can do it!!{#ch3_3_014}"
    $ show_sprites(("ティファニア 悲しみ",))
    voice "ch3.3_tf_044"
    tf "I-If I can do it, then… that's…{#ch3_3_015}"
    $ show_sprites(("サイト 水着 怒り ポーズＢ",))
    voice "ch3.3_s_102"
    s "It's for Louise's sake! See? I'm begging you!!{#ch3_3_016}"
    $ show_sprites(("ティファニア 水着 ポーズＡ 呆れ",))
    voice "ch3.3_tf_045"
    tf "Uuuuu… O-Okay… I'll do it…{#ch3_3_017}"
    th "And so, Tiffania's challenge began!!{#ch3_3_018}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    $ fade_fx("flblack")
    $ fade_fx("ev30c", type="cg", new_music="bgm20")
    voice "ch3.3_tf_046"
    tf "……{#ch3_3_019}"
    voice "ch3.3_l_012"
    l "…Tiffania?{#ch3_3_020}"
    voice "ch3.3_tf_047"
    tf "U-Um… uuu…{#ch3_3_021}"
    voice "ch3.3_s_103"
    s "Tefa! You can do it!!{#ch3_3_022}"
    voice "ch3.3_l_013"
    l "Hm? What is it?{#ch3_3_023}"
    voice "ch3.3_tf_048"
    tf "Th-That's…!!{#ch3_3_024}"
    $ dissolve_fx("ev30a", type="cg")
    voice "ch3.3_mk_007"
    mk "Uki?{#ch3_3_025}"
    voice "ch3.3_tf_049"
    tf "L-Louise… please let her go…{#ch3_3_026}"
    voice "ch3.3_mk_008"
    mk "Ukikki?{#ch3_3_027}"
    voice "ch3.3_tf_050"
    tf "If you let her go, I'll… I'll… in exchange… you can… do whatever you want with me!{#ch3_3_028}"
    voice "ch3.3_l_014"
    l "Wha—?!{#ch3_3_029}"
    voice "ch3.3_s_104"
    s "Guh!!{#ch3_3_030}"
    th "This is bad… Tefa's approach is way too stimulating!!!{#ch3_3_031}"
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    voice "ch3.3_mk_009"
    mk "……{#ch3_3_032}"
    voice "ch3.3_tf_051"
    tf "And… if you touch me… or something… uuu…{#ch3_3_033}"
    th "Fooooo!!!{#ch3_3_034}"
    voice "ch3.3_il_039"
    il "…Saito's in danger from all that blood loss.{#ch3_3_035}"
    voice "ch3.3_h_066"
    h "Familiar…{#ch3_3_036}"
    voice "ch3.3_tf_052"
    tf "Someone else… anyone else…{#ch3_3_037}"
    voice "ch3.3_tf_053"
    tf "……{#ch3_3_038}"
    voice "ch3.3_l_015"
    l "Ti-Tiffania? Are you all right?{#ch3_3_039}"
    voice "ch3.3_tf_054"
    tf "I-I can't do it after all!!!!{#ch3_3_040}"
    stop sound
    play sound seb36
    $ fade_fx("ev30c", type="cg")
    voice "ch3.3_l_016"
    l "Ah! Wait a second!!{#ch3_3_041}"
    voice "ch3.3_h_067"
    h "That was a failure… wasn't it.{#ch3_3_042}"
    voice "ch3.3_il_040"
    il "Honestly, thinking about it normally, something like that could never work.{#ch3_3_043}"
    th "No good… At this rate I'm going to die…{#ch3_3_044}"
    voice "ch3.3_il_041"
    il "Well, it seems to have been extremely effective on Saito… apparently.{#ch3_3_045}"

    # JA 930: → next scene 27 (events_full 3552 next(BK1C_05.ks)).
    jump ch3_3_s27

label ch3_3_s27:

    # JA 932 TITLE -> new unique overlay K=28 (events_full 3560).
    call overlay_screen("title", "The Solitary Island in the South Seas{#ch3_3_s27}") from _call_overlay_screen_28
    # JA 933-945: FX, BGM bgm24 — no proven asset id; not ported.
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgm24")
    $ show_sprites(("サイト 出 水着 照れ ポーズＡ 左",))
    $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＢ 右",))
    voice "ch3.3_s_105"
    s "Haah… haah… haah…{#ch3_3_046}"
    voice "ch3.3_h_068"
    h "Familiar. Have you calmed down?{#ch3_3_047}"
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3.3_s_106"
    s "Y-Yes… I'm sorry.{#ch3_3_048}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 水着 ポーズＡ 呆れ 右",))
    voice "ch3.3_il_042"
    il "You got far too excited.{#ch3_3_049}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 水着 照れ ポーズＡ 右",))
    voice "ch3.3_tf_055"
    tf "Augh!{#ch3_3_050}"
    $ show_sprites(("サイト 水着 照れ ポーズＡ",))
    voice "ch3.3_s_107"
    s "Ugh…{#ch3_3_051}"
    th "I-It can't be helped! I'm a healthy young man, too!!{#ch3_3_052}"
    $ show_sprites(("サイト 疑念",))
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 水着 ポーズＡ 悲しみ 右",))
    $ show_sprites(("サイト 平常",))
    voice "ch3.3_h_069"
    h "But… what are we really supposed to do…? At this rate, Louise…{#ch3_3_053}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 水着 ポーズＡ 悲しみ 右",))
    voice "ch3.3_tf_056"
    tf "……{#ch3_3_054}"
    $ show_sprites(("サイト 水着 ポーズＡ 悲しみ",))
    voice "ch3.3_s_108"
    s "I guess we can't settle this peacefully after all. Can't be helped… now that it's come to this…{#ch3_3_055}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＢ 右",))
    voice "ch3.3_h_070"
    h "Familiar?{#ch3_3_056}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 平常 水着 ポーズＢ 右",))
    voice "ch3.3_tf_057"
    tf "Saito-san?{#ch3_3_057}"

    # JA 980-982: 【選択肢】×3 (events_full 3702-3704 seladd, 3705 select).
    $ choice_result = None
    menu:
        "We have to find an opening!{#ch3_3_c01}":
            $ choice_result = "ch3_3_gap"
        "Run away!{#ch3_3_c02}":
            $ choice_result = "ch3_3_run"
        "A war of attrition!{#ch3_3_c03}":
            $ choice_result = "ch3_3_attrition"
    if choice_result == "ch3_3_gap":
        # *sel1_1 (events_full 3706-3834), JA 984-1016.
        # JA 987 【好感度】riz + -> events_full 3718 f.like_riz+=10
        $ update_sympathy(10, char_key="louise")
        # JA 988 【好感度】tundere 80 (events_full 3722) — механика не реализована.
        $ show_sprites(("サイト 怒り",))
        voice "ch3.3_s_109"
        s "We just have to seize an opening and take her back!{#ch3_3_058}"
        $ show_sprites(None)
        $ show_sprites(("アンリエッタ 出 水着 ポーズＡ 呆れ 右",))
        $ tndl(80)
        voice "ch3.3_h_071"
        h "An opening…?{#ch3_3_059}"
        voice "ch3.3_s_110"
        s "Any creature, no matter what, can't stay on guard forever. So… even if it's just for a second, we strike when they let their guard down!{#ch3_3_060}"
        $ show_sprites(None)
        $ show_sprites(("ティファニア 出 水着 ポーズＡ 悲しみ 右",))
        voice "ch3.3_tf_058"
        tf "B-But… if we're found out…{#ch3_3_061}"
        $ show_sprites(None)
        $ show_sprites(("シルフィード 出 水着 怒り ポーズＢ 右",))
        voice "ch3.3_il_043"
        il "Yes… yes, it's far too dangerous!{#ch3_3_062}"
        voice "ch3.3_s_111"
        s "For Louise's sake, I…{#ch3_3_063}"
        $ show_sprites(None)
        $ show_sprites(("アンリエッタ 出 水着 ポーズＡ 怒り 右",))
        voice "ch3.3_h_072"
        h "No.{#ch3_3_064}"
        $ show_sprites(("サイト 平常",))
        voice "ch3.3_s_112"
        s "Princess…{#ch3_3_065}"
        $ show_sprites(("アンリエッタ 水着 ポーズＢ 悲しみ",))
        voice "ch3.3_h_073"
        h "If any harm comes to the familiar, Louise will grieve. Even so… can you still go?{#ch3_3_066}"
        $ show_sprites(("サイト 悲しみ",))
        voice "ch3.3_s_113"
        s "Th-That's…{#ch3_3_067}"
        voice "ch3.3_s_114"
        s "……{#ch3_3_068}"
        $ show_sprites(None)
        $ show_sprites(("ティファニア 出 水着 ポーズＡ 悲しみ 右",))
        voice "ch3.3_tf_059"
        tf "Saito-san…{#ch3_3_069}"
        # JA 1017 → next scene 27 = events_full 3834 goto(*sel_join)
        jump ch3_3_s27_join

    elif choice_result == "ch3_3_run":
        # *sel1_2 (events_full 3835-3918), JA 1019-1041.
        # JA 1022 【好感度】anl -? -> events_full 3847 f.like_anl-=10
        $ update_sympathy(-10, char_key="henrietta")
        $ show_sprites(None)
        $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＡ 右",))
        $ show_sprites(("サイト 平常 水着 ポーズＢ",))
        voice "ch3.3_s_115"
        s "We have to run!{#ch3_3_070}"
        $ show_sprites(None)
        $ show_sprites(("アンリエッタ 出 水着 ポーズＡ 疑念 右",))
        voice "ch3.3_h_074"
        h "……{#ch3_3_071}"
        # JA 1026 【好感度】tef -? -> events_full 3861 f.like_tef-=10
        $ update_sympathy(-10, char_key="tiffania")
        $ show_sprites(None)
        $ show_sprites(("ティファニア 出 水着 ポーズＡ 疑念 右",))
        voice "ch3.3_tf_060"
        tf "……{#ch3_3_072}"
        # JA 1030 【好感度】syl -? -> events_full 3875 f.like_syl-=10
        $ update_sympathy(-10, char_key="sylphid")
        $ show_sprites(None)
        $ show_sprites(("シルフィード 出 水着 ポーズＡ 疑念 右",))
        voice "ch3.3_il_044"
        il "……{#ch3_3_073}"
        # JA 1032 【好感度】riz -? -> events_full 3887 f.like_riz-=10
        $ update_sympathy(-10, char_key="louise")
        # JA 1033 【好感度】tundere -80 (events_full 3891) — не реализовано.
        th "Guh… It hurts… Their stares hurt so much…{#ch3_3_074}"
        $ tndl(-80)
        $ show_sprites(("サイト 疑念",))
        $ show_sprites(("サイト 呆れ",))
        voice "ch3.3_s_116"
        s "U-Um… th-that was a lie… I'm sorry.{#ch3_3_075}"
        # JA 1042 → next scene 27 = events_full 3918 goto(*sel_join)
        jump ch3_3_s27_join

    else:
        # *sel1_3 (events_full 3919-3982), JA 1043-1058; fall-through в *sel_join.
        $ show_sprites(None)
        $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＡ 右",))
        voice "ch3.3_s_117"
        s "A war of attrition, then.{#ch3_3_076}"
        $ show_sprites(None)
        $ show_sprites(("アンリエッタ 出 水着 ポーズＡ 悲しみ 右",))
        voice "ch3.3_h_075"
        h "We shouldn't take too much time…{#ch3_3_077}"
        voice "ch3.3_s_118"
        s "But that's all we can do now.{#ch3_3_078}"
        $ show_sprites(None)
        $ show_sprites(("ティファニア 出 水着 ポーズＡ 悲しみ 右",))
        voice "ch3.3_tf_061"
        tf "I think we should avoid putting Louise in danger as much as possible.{#ch3_3_079}"
        $ show_sprites(None)
        $ show_sprites(("シルフィード 出 水着 ポーズＡ 悲しみ 右",))
        voice "ch3.3_il_045"
        il "Yes, and I think Louise is starting to suffer, too.{#ch3_3_080}"
        $ show_sprites(("サイト 悲しみ",))
        voice "ch3.3_s_119"
        s "I see… You're right, Louise is under a lot of stress, too…{#ch3_3_081}"

label ch3_3_s27_join:

    # DECL *sel_join (events_full 3983): JA 1062-1106.
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＡ 右",))
    $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
    voice "ch3.3_s_120"
    s "Then we really have no choice but to fight directly.{#ch3_3_082}"
    $ show_sprites(("アンリエッタ 怒り",))
    voice "ch3.3_h_076"
    h "No! You can't!{#ch3_3_083}"
    voice "ch3.3_s_121"
    s "But… this is the only way left…{#ch3_3_084}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 水着 ポーズＡ 怒り 右",))
    voice "ch3.3_tf_062"
    tf "No! You don't even have a weapon…{#ch3_3_085}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 水着 ポーズＡ 悲しみ 左",))
    voice "ch3.3_h_077"
    h "Exactly! No matter that he's Gandálfr, without a weapon the familiar…{#ch3_3_086}"
    th "It's true — Derf isn't in this book, and I have no weapon.{#ch3_3_087}"
    th "But I can't just stand by and watch, can I?!{#ch3_3_088}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 水着 怒り ポーズＢ 右",))
    voice "ch3.3_il_046"
    il "Saito… wait.{#ch3_3_089}"
    $ show_sprites(None)
    $ show_sprites(("サイト 出 平常 水着 ポーズＡ 左",))
    voice "ch3.3_s_122"
    s "Eh?{#ch3_3_090}"
    $ show_sprites(("シルフィード 平常 水着 ポーズＢ",))
    voice "ch3.3_il_047"
    il "Saito doesn't have to push himself. Irukukuu has a final measure.{#ch3_3_091}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 水着 ポーズＢ 悲しみ 左",))
    voice "ch3.3_h_078"
    h "A final measure…{#ch3_3_092}"
    $ show_sprites(None)
    $ show_sprites(("サイト 出 水着 ポーズＡ 呆れ 左",))
    voice "ch3.3_s_123"
    s "What's that supposed to mean, 'final measure'?{#ch3_3_093}"
    $ show_sprites(("シルフィード 水着 ポーズＢ 悲しみ",))
    voice "ch3.3_il_048"
    il "I can't tell you… until the time comes.{#ch3_3_094}"
    $ show_sprites(("シルフィード 平常 水着 ポーズＡ",))
    voice "ch3.3_il_049"
    il "But it's absolutely going to work! Please believe me!{#ch3_3_095}"
    $ show_sprites(("サイト 平常",))
    voice "ch3.3_s_124"
    s "…All right. I'll leave it to Irukukuu.{#ch3_3_096}"
    $ show_sprites(("シルフィード 水着 ポーズＢ 笑い",))
    voice "ch3.3_il_050"
    il "Saito! Thank you!{#ch3_3_097}"

    # JA 1107-1115: FX/BGM/SE — no proven asset id; not ported.
    # JA 1116: → next scene 28 (events_full 4173 next(BK1C_06.ks)).
    jump ch3_3_s28

label ch3_3_s28:

    # JA 1118 TITLE -> new unique overlay K=29 (events_full 4181).
    call overlay_screen("title", "The Solitary Island in the South Seas{#ch3_3_s28}") from _call_overlay_screen_29
    # JA 1119-1131: FX, BGM bgmb04 — no proven asset id; not ported.
    # JA 1152-1173 / 1182-1187 / 1207-1219 / 1237-1254 / 1267-1295: SE/FX — PROVISIONAL, not ported.
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgmb04")
    $ show_sprites(("サイト 出 平常 水着 ポーズＡ 左",))
    $ show_sprites(("シルフィード 出 平常 水着 ポーズＡ 右",))
    voice "ch3.3_il_051"
    il "Well then, I'll go get ready! Everyone, please wait here!{#ch3_3_098}"
    $ show_sprites(None)
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3.3_s_125"
    s "Ah! H-Hey!{#ch3_3_099}"
    $ show_sprites(("アンリエッタ 出 水着 ポーズＡ 悲しみ 右",))
    voice "ch3.3_h_079"
    h "…She's gone. I wonder what that 'final measure' is.{#ch3_3_100}"
    th "Maybe it's something she can't do while we're here.{#ch3_3_101}"
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 平常 水着 ポーズＡ 右",))
    voice "ch3.3_tf_063"
    tf "For now… I think we have no choice but to wait.{#ch3_3_102}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＢ 右",))
    voice "ch3.3_h_080"
    h "Yes. She said we'd know if we waited, so it's best not to move around too much.{#ch3_3_103}"
    stop sound
    play sound seb19
    $ show_sprites(("サイト 呆れ",))
    voice "ch3.3_s_126"
    s "…Hm?{#ch3_3_104}"
    th "What's that? Some kind of sound…{#ch3_3_105}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 平常 水着 ポーズＡ 右",))
    voice "ch3.3_tf_064"
    tf "Saito-san? Is something wrong?{#ch3_3_106}"
    $ show_sprites(("サイト 平常",))
    voice "ch3.3_s_127"
    s "Hey… you don't hear something?{#ch3_3_107}"
    $ show_sprites(("ティファニア 悲しみ",))
    voice "ch3.3_tf_065"
    tf "…You're right, I can hear something.{#ch3_3_108}"
    stop sound
    play sound seb19
    stop sound
    play sound seb19
    stop sound
    play sound seb19
    voice "ch3.3_s_128"
    s "Where's this sound coming from… From above? No way…{#ch3_3_109}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    $ fade_fx("ev30d")
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage", new_music="bgm22")
    voice "ch3.3_s_129"
    s "EEEEEEEEEEEEEE!!!{#ch3_3_110}"
    voice "ch3.3_h_081"
    h "A-A dragon! Why is it here?!{#ch3_3_111}"
    voice "ch3.3_s_130"
    s "Never mind that… it's coming this way! Everyone, get down!!!{#ch3_3_112}"
    voice "ch3.3_mk_010"
    mk "Ooooooo!!!{#ch3_3_113}"
    voice "ch3.3_dr_001"
    dr "Kyuuuuiii!!!{#ch3_3_114}"
    voice "ch3.3_tf_066"
    tf "This dragon… could it be… Is it threatening the monkey?{#ch3_3_115}"
    $ fade_fx("ev30a", type="cg")
    voice "ch3.3_mk_011"
    mk "Uki! Ukikiki!!{#ch3_3_116}"
    $ dissolve_fx("ev30b", type="cg")
    voice "ch3.3_dr_002"
    dr "Kyu! Kyu!! Kyu!!{#ch3_3_117}"
    $ dissolve_fx("ev30c", type="cg")
    voice "ch3.3_l_017"
    l "W-Wait, that's dangerous… Kyaaaa!!!{#ch3_3_118}"
    th "The monkey got so absorbed in the dragon that it let go of Louise! I have to help!!{#ch3_3_119}"
    $ fade_fx("flblack")
    $ show_sprites(("サイト 出 水着 ポーズＡ 呆れ 中央",))
    stop sound
    play sound seb28
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    voice "ch3.3_s_131"
    s "Phew… That was close.{#ch3_3_120}"
    th "Good thing I managed to catch her…{#ch3_3_121}"
    $ show_sprites(("サイト 平常",))
    voice "ch3.3_s_132"
    s "Louise, are you all right?{#ch3_3_122}"
    $ show_sprites(None)
    $ show_sprites(("サイト 出 左",))
    $ show_sprites(("ルイズ 出 水着 ポーズＡ 呆れ 右",))
    voice "ch3.3_l_018"
    l "Y-Yes… But that dragon…{#ch3_3_123}"
    $ show_sprites(("サイト 呆れ",))
    voice "ch3.3_s_133"
    s "I don't get it either. But anyway, it doesn't seem to be an enemy.{#ch3_3_124}"
    th "Of course, that doesn't mean it's an ally.{#ch3_3_125}"
    $ show_sprites(("サイト 平常",))
    voice "ch3.3_s_134"
    s "Louise, can you stand?{#ch3_3_126}"
    $ show_sprites(("ルイズ 平常",))
    voice "ch3.3_l_019"
    l "Yes, I'm fine.{#ch3_3_127}"
    $ fade_fx("flblack")
    $ fade_fx("ev30b", type="cg")
    voice "ch3.3_dr_003"
    dr "Kyuuii!! Kyuuiii!! Kyu!!{#ch3_3_128}"
    voice "ch3.3_mk_012"
    mk "Ukya! Ukyaaaaaa!!!{#ch3_3_129}"
    $ fade_fx("flblack")
    $ show_sprites(("サイト 出 左",))
    $ show_sprites(("アンリエッタ 出 水着 ポーズＡ 笑い 右",))
    voice "ch3.3_h_082"
    h "We did it! The monkey is running away!{#ch3_3_130}"
    $ show_sprites(("サイト 呆れ",))
    voice "ch3.3_s_135"
    s "But… I don't know.{#ch3_3_131}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 水着 ポーズＢ 悲しみ 右",))
    voice "ch3.3_tf_067"
    tf "Eh?{#ch3_3_132}"
    $ show_sprites(("サイト 平常",))
    voice "ch3.3_s_136"
    s "Next time the dragon attacks, it could be us…{#ch3_3_133}"
    dr "……{#ch3_3_134}"
    s "……{#ch3_3_135}"
    $ fade_fx("flblack")
    voice "ch3.3_dr_004"
    dr "Kyuuiiii.{#ch3_3_136}"
    $ show_sprites(None)
    stop sound
    play sound seb19
    $ fade_fx("flblack")
    $ show_sprites(("サイト 出 左",))
    $ show_sprites(("ルイズ 出 水着 ポーズＡ 悲しみ 右",))
    voice "ch3.3_l_020"
    l "Ah!{#ch3_3_137}"
    stop sound
    play sound seb19
    stop sound
    play sound seb19
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 平常 水着 ポーズＡ 右",))
    voice "ch3.3_tf_068"
    tf "It's leaving… It seems it wasn't an enemy after all.{#ch3_3_138}"
    $ show_sprites(("サイト 平常",))
    voice "ch3.3_s_137"
    s "…Phew, that's a relief. We'd finally saved Louise, and then I thought it was a dragon this time.{#ch3_3_139}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 水着 ポーズＡ 笑い 右",))
    voice "ch3.3_h_083"
    h "Heh. But what matters most is that Louise is safe.{#ch3_3_140}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ 出 水着 ポーズＡ 悲しみ 左",))
    voice "ch3.3_l_021"
    l "Princess… I'm sorry for worrying you.{#ch3_3_141}"
    $ show_sprites(("アンリエッタ 平常",))
    voice "ch3.3_h_084"
    h "It's all right, Louise. Just knowing you're safe is enough for me…{#ch3_3_142}"
    $ show_sprites(("ルイズ 照れ",))
    voice "ch3.3_l_022"
    l "Princess…{#ch3_3_143}"
    $ show_sprites(None)
    $ show_sprites(("サイト 出 水着 ポーズＡ 笑い 右",))
    voice "ch3.3_s_138"
    s "Anyway, that's one problem settled.{#ch3_3_144}"

    # JA 1319-1327: FX/BGM stop — no proven asset id; not ported.
    # JA 1328: → next scene 29 (events_full 4865 next(BK1C_07.ks)).
    # PART 3_4 IS A STUB — replacement is the next task.
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump ch3_4

