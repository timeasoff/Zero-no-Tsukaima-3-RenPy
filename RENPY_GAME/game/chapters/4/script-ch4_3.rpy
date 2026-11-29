# RENPY_GAME/game/chapters/4/script-ch4_3.rpy
# Part 4_3: canonical JA source chapter_04_scenes0034-0045.txt lines 1011-1608 inclusive
# (branch *sel1_3 of the second choice, scenes 0040 and 0041; 130 voiced lines + 14 thoughts).
# EN base written from JA; JA/RU live in tl/. Exact event arguments:
# events_full chapter_04_scenes0034-0045.txt (moveinit 3458 + moveadd 3459-3462,
# choice 4257-4259/4260, likes 3341/4318/4364, goto(*sel_join) 4305/4325/4392,
# next scene 41 = scene label BK2A_07 at 4777). Etalon retrofit (fx -> sprites ->
# voice) done with JA symbolic names; id-to-asset unproven -> PROVISIONAL
# (see WORKFLOW/reports/ch4/etalon.md). New overlay K=41,42.

label ch4_3:

    # JA 1011-1053: branch *sel1_3 of the choice made at the end of part 4_2.
    # events 3326-3388; goto(*sel_join) 3389 already closed by 4_2.
    # S8: gate this branch by the second choice result; "a"/"b" goto(*sel_join)
    # at events 3285/3325 and must see only the common part from JA 1028 on.
    if choice_result == "c":
        # JA 1011-1011: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites("サイト ポーズＢ 疑念")
        voice "ch4.s_040"
        s "There's no way I can. I don't even know where the sensors are.{#ch4_3_001}"
        # JA 1015-1015: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        # JA 1016; events 3341-3343: f.like_riz-=10 (clamped at 0).
        $ update_sympathy(-10, char_key="louise")
        # JA 1017: 【好感度】tundere -80 — tsundere parameter not implemented (OPEN).
        $ tndl(-80)  # JA ツンデレパラメータ
        $ show_sprites(("サイト ポーズＢ 疑念", "ルイズ 呆れ ポーズＢ"))
        voice "ch4.l_042"
        l "At this rate, you'll never escape being an apprentice, you know?{#ch4_3_002}"
        # JA 1020-1020: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト 呆れ ポーズＢ", "ルイズ 呆れ ポーズＢ"))
        voice "ch4.s_041"
        s "Before that, I just hope we can get out of this museum in one piece.{#ch4_3_003}"
        # JA 1023-1023: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト 呆れ ポーズＢ", "ルイズ 怒り ポーズＢ"))
        voice "ch4.l_043"
        l "Good grief, giving up before you've even started! Think for yourself and do something!{#ch4_3_004}"
        # JA 1026-1026: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("サイト ポーズＢ 疑念", "ルイズ 怒り ポーズＢ"))
        voice "ch4.s_042"
        s "Heeeey.{#ch4_3_005}"
    # JA 1028-1028: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト ポーズＢ 疑念", "ルイズ 平常 ポーズＡ"))
    voice "ch4.l_044"
    l "Well then, see you later.{#ch4_3_006}"
    # JA 1030-1030: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 平常 ポーズＡ"))
    voice "ch4.s_043"
    s "Yeah. Call me right away if anything happens, okay?{#ch4_3_007}"
    voice "ch4.l_045"
    l "Yes. Well, see you.{#ch4_3_008}"
    # JA 1035-1038: se, allchar, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    play sound seb36  # PROVISIONAL: JA SE seb36
    $ show_sprites(None)
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch4.s_044"
    s "…She's gone. All right, I'll go too, then!{#ch4_3_009}"
    # JA 1041-1049: se, bgm, blackbase, event — FX/SE/BGM ported (PROVISIONAL id-to-asset).

    # JA 1050-1053; events 3458-3462 moveinit/moveadd:
    #   BK2A_M00.KS 美術館内部 (TCG01_1C1) -> scene 42
    #   BK2A_M01.KS 美術館廊下 (TCG33_1C1) -> scene 43
    #   BK2A_M02.KS 美術館内部 (TCG32_1C1) -> scene 44
    #   BK2A_M03.KS 美術館廊下 (TCG05_1E1) -> scene 45
    # PROVISIONAL: scene 42-45 start at JA lines 1609/1721/1828/1948;
    # they are handed over to part 4_4 (stub marked accordingly).
    # S6: remember the chosen move so ch4_4 does not replay it in its main line.
    $ ch4_move_chosen = None
    $ sprite_choice([
        {"char": "saito", "text": "Inside the museum{#ch4_3_m00}", "target": "ch4_3_map_00"},
        {"char": "louise", "text": "Museum corridor{#ch4_3_m01}", "target": "ch4_3_map_01"},
        {"char": "saito", "text": "Inside the museum{#ch4_3_m02}", "target": "ch4_3_map_02"},
        {"char": "louise", "text": "Museum corridor{#ch4_3_m03}", "target": "ch4_3_map_03"},
    ])
    jump ch4_3_s40

    # ---- ---- SCENE 0040 ---- (JA line 1054) ----
    # JA 1055-1067: title("『三姉妹物語』")], blackbase, event, stage, bgm, ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).

    label ch4_3_s40:

    call overlay_screen("title", "Tale of the Three Sisters{#ch4_3_s40}") from _call_overlay_screen_41
    stop music fadeout 2.0
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgma17")  # PROVISIONAL: JA BGM bgma17, no numeric K
    $ show_sprites("ルイズ ポーズＢ 笑い 魔法少女")
    voice "ch4.l_046"
    l "I found it!{#ch4_3_010}"
    # JA 1069-1071: allchar, ルイズ, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites(("ルイズ", "サイト タキシード ポーズＢ 笑い"))
    voice "ch4.s_045"
    s "Louise, the sapphire's been found!?{#ch4_3_011}"
    # JA 1073-1073: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 呆れ", "サイト タキシード ポーズＢ 笑い"))
    voice "ch4.l_047"
    l "Shh! You're too loud!{#ch4_3_012}"
    # JA 1076-1076: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 呆れ", "サイト ポーズＡ 悲しみ"))
    voice "ch4.s_046"
    s "Ah, sorry…{#ch4_3_013}"
    # JA 1078-1079: サイト, カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("カトレア ポーズＡ 笑い 魔法少女")
    voice "ch4.c_008"
    c "Fufu. Louise, you're rather loud yourself, aren't you?{#ch4_3_014}"
    # JA 1082-1082: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch4.l_048"
    l "Ah, sorry! Really, it's all Saito's fault that I got scolded.{#ch4_3_015}"
    # JA 1086-1087: カトレア, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト タキシード ポーズＡ 疑念")
    voice "ch4.s_047"
    s "It's my fault? Well, whatever…{#ch4_3_016}"
    # JA 1090-1091: サイト, エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＢ 魔法少女")
    voice "ch4.e_015"
    e "So, where's the sapphire?{#ch4_3_017}"
    # JA 1093-1093: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch4.l_049"
    l "Over there. It's in that case.{#ch4_3_018}"
    # JA 1096-1097: エレオノール, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト タキシード 平常 ポーズＢ")
    voice "ch4.s_048"
    s "I see. It's lit up, so it's easy to spot.{#ch4_3_019}"
    # JA 1100-1100: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    th "Come to think of it, I wonder what happened to Tabitha and Guiche.{#ch4_3_t01}"
    th "I thought they might interfere with something… Well, whatever.{#ch4_3_t02}"
    # JA 1105-1106: サイト, エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("サイト 疑念")
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＡ 魔法少女")
    voice "ch4.e_016"
    e "Then let's hurry up and take it back.{#ch4_3_020}"
    # JA 1108-1109: エレオノール, カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("カトレア ポーズＢ 笑い 魔法少女")
    voice "ch4.c_009"
    c "Yes, quite.{#ch4_3_021}"
    # JA 1111-1111: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch4.l_050"
    l "Then I'll open the case, okay?{#ch4_3_022}"
    # JA 1113-1114: カトレア, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト タキシード 平常 ポーズＢ")
    voice "ch4.s_049"
    s "Open it slowly, okay? If the alarm goes off the moment you open it, we're in trouble.{#ch4_3_023}"
    # JA 1118-1118: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch4.l_051"
    l "It's fine. I wouldn't make a mistake like that.{#ch4_3_024}"
    # JA 1120-1121: サイト, カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("カトレア ポーズＡ 呆れ 魔法少女")
    voice "ch4.c_010"
    c "But isn't it the kind of thing that makes a noise when you open it?{#ch4_3_025}"
    # JA 1124-1125: カトレア, エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＢ 魔法少女")
    voice "ch4.e_017"
    e "The security system had been shut off by someone. So even if you open it normally, it shouldn't go off.{#ch4_3_026}"
    # JA 1129-1129: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch4.l_052"
    l "It seems Sister's right. I opened it and the alarm didn't go off.{#ch4_3_027}"
    # JA 1132-1133: エレオノール, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト タキシード 平常 ポーズＡ")
    voice "ch4.s_050"
    s "Sure enough, it's not going off.{#ch4_3_028}"
    # JA 1135-1135: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    th "But there's no one among us who could have disabled the security system.{#ch4_3_t03}"
    th "Or was there no security system to begin with?{#ch4_3_t04}"
    # JA 1140-1147: blackbase, event — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ fade_fx("ev31", type="cg")  # PROVISIONAL: JA ev31
    $ show_sprites("サイト 疑念")
    voice "ch4.l_053"
    l "Here it is. No doubt about it—it's the real sapphire.{#ch4_3_029}"
    voice "ch4.s_051"
    s "I see. Then let's get out of here quickly…{#ch4_3_030}"
    # JA 1152-1152: bgm — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    stop music fadeout 0.5
    voice "ch4.unk_001"
    unk "Hahahahahaha!{#ch4_3_031}"
    # JA 1154-1164: bgm, blackbase, event, エレオノール, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgma14")  # PROVISIONAL: JA BGM bgma14, no numeric K
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ show_sprites(("エレオノール 怒り ポーズＢ", "サイト 疑念"))
    $ show_sprites(("エレオノール 怒り ポーズＢ", "サイト"))
    voice "ch4.e_018"
    e "Wh-Who's there!? Where are you!?{#ch4_3_032}"
    # JA 1167-1167: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("エレオノール 怒り ポーズＢ", "サイト 怒り ポーズＢ"))
    voice "ch4.s_052"
    s "Up on that pillar!{#ch4_3_033}"
    # JA 1169-1170: allchar, ギーシュ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ギーシュ スーツ 平常 ポーズＢ")
    voice "ch4.g_001"
    g "That's far enough, you three sisters led by the phantom thief Louise! I see right through your misdeeds!{#ch4_3_034}"
    # JA 1174-1176: allchar, ルイズ, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ルイズ 怒り ポーズＢ 魔法少女")
    $ show_sprites(("ルイズ 怒り ポーズＢ 魔法少女", "サイト タキシード ポーズＡ 怒り"))
    voice "ch4.s_053"
    s "That voice… is it Guiche!?{#ch4_3_035}"
    voice "ch4.l_054"
    l "Guiche!? He always, always shows up to interfere…!{#ch4_3_036}"
    # JA 1181-1181: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 怒り ポーズＢ 魔法少女", "サイト タキシード ポーズＡ 呆れ"))
    voice "ch4.s_054"
    s "Hold on—I'm not counted in that number!{#ch4_3_037}"
    voice "ch4.g_002"
    g "Counting an apprentice among them is an insult to the phantom thief Louise, isn't it?{#ch4_3_038}"
    # JA 1185-1185: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 笑い", "サイト タキシード ポーズＡ 呆れ"))
    voice "ch4.l_055"
    l "Hmph. At least you understand that much.{#ch4_3_039}"
    # JA 1188-1188: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    th "Is this how I get treated in every world…?{#ch4_3_t05}"
    # JA 1191-1192: allchar, ギーシュ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 笑い", "サイト ポーズＢ 疑念"))
    $ show_sprites(None)
    $ show_sprites("ギーシュ スーツ ポーズＢ 笑い")
    voice "ch4.g_003"
    g "As long as I, Guiche de Gramont, am here, evil will never triumph!{#ch4_3_040}"
    # JA 1195-1196: allchar, ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 魔法少女 疑念")
    voice "ch4.l_056"
    l "You say that every time, but you've never actually caught us once.{#ch4_3_041}"
    th "That's Guiche for you.{#ch4_3_t06}"
    # JA 1200-1201: allchar, ギーシュ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ギーシュ ポーズＡ 怒り")
    voice "ch4.g_004"
    g "Silence! Today I'll catch you for sure! So stay right there!{#ch4_3_042}"
    # JA 1204-1205: allchar, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト タキシード 平常 ポーズＡ")
    voice "ch4.s_055"
    s "You're not going to tell me you can't jump down from there, are you?{#ch4_3_043}"
    # JA 1208-1209: allchar, ギーシュ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ギーシュ 平常 ポーズＢ")
    voice "ch4.g_005"
    g "You're such an idiot. Jump down from there and you'd injure your legs, wouldn't you?{#ch4_3_044}"
    # JA 1213-1214: allchar, エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＡ 呆れ 魔法少女")
    voice "ch4.e_019"
    e "He can't even climb down, yet he climbed up—what an idiot.{#ch4_3_045}"
    # JA 1217-1217: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("エレオノール 平常 ポーズＡ 魔法少女")
    voice "ch4.e_020"
    e "Come on, Louise. Let's take the sapphire and go.{#ch4_3_046}"
    # JA 1220-1222: allchar, エレオノール, ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("エレオノール")
    $ show_sprites(("エレオノール", "ルイズ 平常 ポーズＡ 魔法少女"))
    voice "ch4.l_057"
    l "Yes, let's. …Eh?{#ch4_3_047}"
    # JA 1225-1226: allchar, ギーシュ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ギーシュ ポーズＡ 呆れ")
    voice "ch4.g_006"
    g "H-Hey, wait! Can't you wait until I get down…?{#ch4_3_048}"
    # JA 1229-1233: allchar, se, サイト, ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    play sound seb18  # PROVISIONAL: JA SE seb18
    $ show_sprites(None)
    $ show_sprites("サイト タキシード 平常 ポーズＡ")
    $ show_sprites(("サイト タキシード 平常 ポーズＡ", "ルイズ ポーズＡ 呆れ 魔法少女"))
    voice "ch4.s_056"
    s "What's wrong, Louise? Huh? Is that… handcuffs?{#ch4_3_049}"
    # JA 1237-1237: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    th "Somehow, handcuffs had been slipped onto Louise's hand as she clutched the sapphire.{#ch4_3_t07}"
    # JA 1240-1241: サイト, カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("サイト 怒り", "ルイズ ポーズＡ 呆れ 魔法少女"))
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ 魔法少女")
    voice "ch4.c_011"
    c "Caught in the act—so I'm arresting you.{#ch4_3_050}"
    # JA 1243-1244: ルイズ, エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＡ 呆れ 魔法少女")
    voice "ch4.e_021"
    e "Cattleya? What's come over you?{#ch4_3_051}"
    # JA 1247-1248: エレオノール, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト タキシード ポーズＡ 怒り")
    voice "ch4.s_057"
    s "I see! Louise, get away from her! That's not your sister!{#ch4_3_052}"
    # JA 1252-1255: se, カトレア, タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    play sound seb14  # PROVISIONAL: JA SE seb14
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ 平常 ポーズＡ")
    voice "ch4.t_001"
    t "It's me.{#ch4_3_053}"
    # JA 1257-1257: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("タバサ スーツ 平常 ポーズＡ", "サイト 呆れ"))
    voice "ch4.s_058"
    s "Tabitha!? When did you switch places!?{#ch4_3_054}"
    voice "ch4.t_002"
    t "A secret.{#ch4_3_055}"
    # JA 1261-1262: サイト, ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 悲しみ 魔法少女")
    voice "ch4.l_058"
    l "Is the real Sister Cattleya all right!?{#ch4_3_056}"
    voice "ch4.t_003"
    t "Over there.{#ch4_3_057}"
    # JA 1266-1266: allchar — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    th "In the direction Tabitha pointed, I saw Cattleya lying on the ground.{#ch4_3_t08}"
    # JA 1269-1269: エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＡ 悲しみ 魔法少女")
    voice "ch4.e_022"
    e "Cattleya! Are you all right?{#ch4_3_058}"
    # JA 1272-1274: allchar, エレオノール, カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("エレオノール")
    $ show_sprites(("エレオノール", "カトレア ポーズＢ 悲しみ 魔法少女"))
    voice "ch4.c_012"
    c "N-No… Sister? What… what happened to me…?{#ch4_3_059}"
    # JA 1277-1279: allchar, ルイズ, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ルイズ 平常 ポーズＡ 魔法少女")
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女", "サイト タキシード 怒り ポーズＢ"))
    voice "ch4.l_059"
    l "Phew. I'm glad you're safe.{#ch4_3_060}"
    voice "ch4.s_059"
    s "Idiot, that's not 'good'! We can't escape with those handcuffs still on!{#ch4_3_061}"
    # JA 1283-1284: ルイズ, タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ 平常 ポーズＡ")
    voice "ch4.t_004"
    t "The key to the handcuffs is right here.{#ch4_3_062}"
    th "Damn. Without that key, we can't escape. At this rate…{#ch4_3_t09}"

    # JA 1289-1291; events 4257-4259 seladd + 4260 select.
    $ choice_result = None
    menu:
        "Ask her for the key!{#ch4_3_c01}":
            $ choice_result = "a"
        "Challenge her for the key!{#ch4_3_c02}":
            $ choice_result = "b"
        "Ah, Sylphid's over there!{#ch4_3_c03}":
            $ choice_result = "c"
    if choice_result == "a":
        # JA 1293-1303; branch *sel1_1 (events 4261-4305).
        # JA 1292-1292: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＡ", "サイト 怒り ポーズＢ"))
        voice "ch4.s_060"
        s "How about you hand over that key?!{#ch4_3_063}"
        # JA 1294-1294: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ 呆れ ポーズＢ", "サイト 怒り ポーズＢ"))
        voice "ch4.t_005"
        t "No. If I were going to hand it over when asked, I wouldn't have put the handcuffs on in the first place.{#ch4_3_064}"
        # JA 1298-1299: タバサ, エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(None)
        $ show_sprites("エレオノール 平常 ポーズＢ 魔法少女")
        voice "ch4.e_023"
        e "Well, that's a fair point.{#ch4_3_065}"
        # JA 1301-1301: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("エレオノール 平常 ポーズＢ 魔法少女", "サイト 怒り ポーズＢ"))
        voice "ch4.s_061"
        s "Is this the time to be impressed?! Then I'll fight you for that key!{#ch4_3_066}"
    elif choice_result == "b":
        # JA 1306-1309; branch *sel1_2 (events 4306-4325).
        # JA 1305-1305: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("エレオノール 平常 ポーズＢ 魔法少女", "サイト 怒り ポーズＢ"))
        voice "ch4.s_062"
        s "Tabitha! Fight me for that key!{#ch4_3_067}"
        # JA 1308; events 4318-4320: f.like_tav+=10 (clamped).
        $ update_sympathy(10, char_key="tabitha")
        # JA 1309: 【好感度】tundere -80 — tsundere parameter not implemented (OPEN).
        $ tndl(-80)  # JA ツンデレパラメータ
    else:
        # JA 1312-1330; branch *sel1_3 (events 4326-4392).
        # JA 1311-1311: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("エレオノール 平常 ポーズＢ 魔法少女", "サイト 平常 ポーズＢ"))
        voice "ch4.s_063"
        s "Ah, there's Sylphid over there!{#ch4_3_068}"
        # JA 1314-1315: タバサ, ギーシュ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(None)
        $ show_sprites("ギーシュ スーツ 呆れ ポーズＢ")
        voice "ch4.g_007"
        g "What was that? Sylphid's here too?{#ch4_3_069}"
        # JA 1318-1319: ギーシュ, ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(None)
        $ show_sprites("ルイズ 呆れ ポーズＢ 魔法少女")
        voice "ch4.l_060"
        l "…? I don't see her anywhere.{#ch4_3_070}"
        # JA 1322-1323: ルイズ, タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        # JA 1324; events 4364-4366: f.like_tav-=10 (clamped).
        $ update_sympathy(-10, char_key="tabitha")
        # JA 1325: 【好感度】tundere 80 — tsundere parameter not implemented (OPEN).
        $ tndl(80)  # JA ツンデレパラメータ
        $ show_sprites(None)
        $ show_sprites("タバサ スーツ 平常 ポーズＢ")
        voice "ch4.t_006"
        t "Lying won't work. Trying to create an opening won't work either.{#ch4_3_071}"
        # JA 1328-1328: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
        $ show_sprites(("タバサ スーツ 平常 ポーズＢ", "サイト 怒り ポーズＢ"))
        voice "ch4.s_064"
        s "Damn it. Then fight me for that key!{#ch4_3_072}"

    # JA 1332-1439: branch *sel_join (events 4393-4776), common continuation.
    # JA 1332-1333: allchar, タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＡ 笑い")
    voice "ch4.t_007"
    t "All right.{#ch4_3_073}"
    # JA 1335-1341: se, stage, vibrate(1)], allchar, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ hit_fx()  # JA seb21 + vibrate(1)
    $ fade_fx("stage")  # PROVISIONAL: JA stage
    $ shake_fx(strength=1)  # JA vibrate(1)
    $ fade_fx("stage")  # PROVISIONAL: JA stage
    $ show_sprites(None)
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch4.s_065"
    s "Damn. Even though I can't use magic, the pressure is incredible.{#ch4_3_074}"
    # JA 1345-1345: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch4.s_066"
    s "Damn, at this rate…{#ch4_3_075}"
    # JA 1347-1348: allchar, カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ 魔法少女")
    voice "ch4.c_013"
    c "Saito, here!{#ch4_3_076}"
    # JA 1350-1353: se, allchar, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    play sound seb27  # PROVISIONAL: JA SE seb27
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 笑い")
    voice "ch4.s_067"
    s "Oh, a baton! Thanks, Sister!{#ch4_3_077}"
    # JA 1356-1356: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch4.s_068"
    s "With a weapon, I can manage something. Let's go, Tabitha!{#ch4_3_078}"
    # JA 1359-1360: allchar, タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ ポーズＡ 怒り")
    voice "ch4.t_008"
    t "I won't let you get close that easily.{#ch4_3_079}"
    # JA 1362-1363: allchar, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch4.s_069"
    s "I'll show you—I'll save Louise! Whaaaah!{#ch4_3_080}"
    # JA 1366-1367: allchar, タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＢ 笑い")
    voice "ch4.t_009"
    t "Naive.{#ch4_3_081}"
    # JA 1369-1375: se, stage, vibrate(1)], allchar, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ hit_fx()  # JA seb21 + vibrate(1)
    $ fade_fx("stage")  # PROVISIONAL: JA stage
    $ shake_fx(strength=1)  # JA vibrate(1)
    $ fade_fx("stage")  # PROVISIONAL: JA stage
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch4.s_070"
    s "Gah! Damn, I can't get close like this!{#ch4_3_082}"
    # JA 1378-1380: allchar, ルイズ, タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＢ 悲しみ 魔法少女")
    $ show_sprites(("ルイズ ポーズＢ 悲しみ 魔法少女", "タバサ"))
    voice "ch4.l_061"
    l "Saito, stop it! Don't worry about me—run!{#ch4_3_083}"
    # JA 1383-1384: allchar, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch4.s_071"
    s "Heh, don't say stupid things. I came here to save you, didn't I? You think I'd abandon you over something like this?!{#ch4_3_084}"
    # JA 1388-1389: allchar, タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ ポーズＡ 呆れ")
    voice "ch4.t_010"
    t "You're still getting up?{#ch4_3_085}"
    # JA 1391-1392: allchar, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch4.s_072"
    s "Of course! I'll definitely win!{#ch4_3_086}"
    # JA 1395-1396: allchar, エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("エレオノール 怒り ポーズＢ 魔法少女")
    voice "ch4.e_024"
    e "Idiot! If you charge in carelessly, you'll get blown away again!{#ch4_3_087}"
    # JA 1400-1401: allchar, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    th "Last time I tried to dodge, so I lost my balance and got blown away.{#ch4_3_t10}"
    # JA 1404-1404: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    th "Then I'll just break through head-on!{#ch4_3_t11}"
    # JA 1406-1407: allchar, タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト 呆れ ポーズＢ")
    $ show_sprites("サイト ポーズＡ 怒り")
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ ポーズＡ 怒り")
    voice "ch4.t_011"
    t "Get blown away once more.{#ch4_3_088}"
    # JA 1409-1415: se, stage, vibrate(1)], allchar, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ hit_fx()  # JA seb21 + vibrate(1)
    $ fade_fx("stage")  # PROVISIONAL: JA stage
    $ shake_fx(strength=1)  # JA vibrate(1)
    $ fade_fx("stage")  # PROVISIONAL: JA stage
    $ show_sprites(None)
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch4.s_073"
    s "Gwoooooh!{#ch4_3_089}"
    # JA 1417-1418: allchar, ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＢ 悲しみ 魔法少女")
    voice "ch4.l_062"
    l "Saitooo!{#ch4_3_090}"
    # JA 1420-1421: allchar, カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("カトレア 呆れ ポーズＢ 魔法少女")
    voice "ch4.c_014"
    c "He dodged that martial arts move… Don't tell me he's taking it head-on!?{#ch4_3_091}"
    # JA 1424-1425: allchar, タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＡ 呆れ 魔法少女")
    voice "ch4.t_012"
    t "…No way.{#ch4_3_092}"
    # JA 1427-1429: allchar, タバサ, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("タバサ")
    $ show_sprites(("タバサ", "サイト ポーズＡ 怒り"))
    voice "ch4.s_074"
    s "Now! Take thiiiiis!{#ch4_3_093}"
    # JA 1431-1439: se, bgm, blackbase, event — FX/SE/BGM ported (PROVISIONAL id-to-asset).

    # JA 1440; events 4776 -> scene 0041, which continues in this part.
    # (label ch4_3_s41 is placed at the first line of scene 0041.)

    # ---- ---- SCENE 0041 ---- (JA line 1441) ----
    # JA 1442-1458: title("『三姉妹物語』")], blackbase, event, stage, bgm, タバサ, サイト, se — FX/SE/BGM ported (PROVISIONAL id-to-asset).

    label ch4_3_s41:

    call overlay_screen("title", "Tale of the Three Sisters{#ch4_3_s41}") from _call_overlay_screen_42
    stop music fadeout 2.0
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgmb05")  # PROVISIONAL: JA BGM bgmb05, no numeric K
    play sound seb28  # PROVISIONAL: JA SE seb28
    $ show_sprites(("タバサ スーツ ポーズＡ 悲しみ", "サイト ポーズＡ 怒り"))
    $ show_sprites(("タバサ スーツ ポーズＡ 悲しみ", "サイト タキシード 怒り ポーズＢ"))
    $ show_sprites(("タバサ ポーズＢ", "サイト タキシード 怒り ポーズＢ"))
    voice "ch4.t_013"
    t "I give up…{#ch4_3_094}"
    # JA 1460-1460: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("タバサ ポーズＢ", "サイト タキシード ポーズＡ 怒り"))
    voice "ch4.s_075"
    s "Pant, pant, pant… I won, didn't I?{#ch4_3_095}"
    # JA 1463-1464: allchar, ギーシュ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ギーシュ スーツ ポーズＢ 悲しみ")
    voice "ch4.g_008"
    g "Wh-What? Tabitha lost!? Ooh, you'll remember this!{#ch4_3_096}"
    # JA 1467-1470: se, allchar, エレオノール — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    play sound seb36  # PROVISIONAL: JA SE seb36
    $ show_sprites(None)
    $ show_sprites("エレオノール 呆れ ポーズＢ 魔法少女")
    voice "ch4.e_025"
    e "He's certainly quick when it comes to running away.{#ch4_3_097}"
    # JA 1472-1473: allchar, ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＢ 悲しみ 魔法少女")
    voice "ch4.l_063"
    l "Saito, are you all right!?{#ch4_3_098}"
    # JA 1475-1477: allchar, ルイズ, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites(("ルイズ", "サイト タキシード 平常 ポーズＢ"))
    voice "ch4.s_076"
    s "Yeah, I'm perfectly fine, as you can see.{#ch4_3_099}"
    # JA 1479-1479: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 平常", "サイト タキシード 平常 ポーズＢ"))
    voice "ch4.l_064"
    l "Phew. Good…{#ch4_3_100}"
    # JA 1481-1482: ルイズ, タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ 平常 ポーズＡ")
    voice "ch4.t_014"
    t "…I lost. I'll give you the key.{#ch4_3_101}"
    # JA 1485-1485: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("タバサ スーツ 平常 ポーズＡ", "サイト 笑い"))
    voice "ch4.s_077"
    s "Ah, thanks. …Say, Tabitha.{#ch4_3_102}"
    # JA 1488-1488: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("タバサ スーツ ポーズＢ", "サイト 笑い"))
    voice "ch4.t_015"
    t "…?{#ch4_3_103}"
    # JA 1490-1490: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("タバサ スーツ ポーズＢ", "サイト ポーズＡ"))
    voice "ch4.s_078"
    s "During that last attack, you weakened it, didn't you?{#ch4_3_104}"
    # JA 1493-1493: タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("タバサ ポーズＡ", "サイト ポーズＡ"))
    voice "ch4.t_016"
    t "…Well, then.{#ch4_3_105}"
    # JA 1495-1497: se, タバサ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    th "She really did hold back. Thank you, Tabitha.{#ch4_3_t12}"
    # JA 1500-1500: カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    play sound seb36  # PROVISIONAL: JA SE seb36
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ 魔法少女")
    voice "ch4.c_015"
    c "Saito, could you use that key to unlock Louise's handcuffs?{#ch4_3_106}"
    voice "ch4.s_079"
    s "Ah, sorry to keep you waiting, Louise.{#ch4_3_107}"
    # JA 1504-1505: カトレア, ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 怒り 魔法少女")
    voice "ch4.l_065"
    l "I-I wasn't waiting or anything.{#ch4_3_108}"
    # JA 1507-1509: se, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    play sound seb18  # PROVISIONAL: JA SE seb18
    $ show_sprites(("ルイズ ポーズＡ 怒り 魔法少女", "サイト 平常 ポーズＢ"))
    voice "ch4.s_080"
    s "Yeah, yeah. …There, they're off.{#ch4_3_109}"
    # JA 1512-1512: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 照れ ポーズＢ 魔法少女", "サイト 平常 ポーズＢ"))
    voice "ch4.l_066"
    l "…Mm. …Thank you.{#ch4_3_110}"
    # JA 1515-1515: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 照れ ポーズＢ 魔法少女", "サイト ポーズＡ"))
    voice "ch4.s_081"
    s "Hmm? Did you say something?{#ch4_3_111}"
    # JA 1518-1518: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 怒り ポーズＢ 魔法少女", "サイト ポーズＡ"))
    voice "ch4.l_067"
    l "I-I didn't say anything!{#ch4_3_112}"
    # JA 1520-1520: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 怒り ポーズＢ 魔法少女", "サイト ポーズＡ 呆れ"))
    voice "ch4.s_082"
    s "There's no reason to get angry, is there? Honestly, treating apprentices this way is too much.{#ch4_3_113}"
    # JA 1523-1523: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 照れ ポーズＢ 魔法少女", "サイト ポーズＡ 呆れ"))
    voice "ch4.l_068"
    l "Th-That's just it…{#ch4_3_114}"
    voice "ch4.l_069"
    l "U-Until now you were a temporary companion, but from now on I'll make you a real one.{#ch4_3_115}"
    # JA 1527-1527: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 照れ ポーズＢ 魔法少女", "サイト 平常"))
    voice "ch4.s_083"
    s "Does that mean you've accepted me?{#ch4_3_116}"
    # JA 1529-1529: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 怒り ポーズＢ 魔法少女", "サイト 平常"))
    voice "ch4.l_070"
    l "Don't ask me every little thing. …I said yes, okay?{#ch4_3_117}"
    # JA 1532-1532: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(("ルイズ 怒り ポーズＢ 魔法少女", "サイト 笑い"))
    voice "ch4.s_084"
    s "I see. Thanks, Louise.{#ch4_3_118}"
    # JA 1535-1542: blackbase, event — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ dissolve_fx("ev31b", type="cg")  # PROVISIONAL: JA ev31b
    voice "ch4.l_071"
    l "…Mm-hm!{#ch4_3_119}"
    # JA 1544-1552: blackbase, event, エレオノール, カトレア — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ show_sprites(("エレオノール 平常 ポーズＡ 魔法少女", "サイト 笑い"))
    $ show_sprites(("エレオノール 平常 ポーズＡ 魔法少女", "カトレア ポーズＢ 笑い 魔法少女"))
    voice "ch4.e_026"
    e "Well, that settles that, then.{#ch4_3_120}"
    voice "ch4.c_016"
    c "I'm glad it all worked out safely. And it's all thanks to Saito.{#ch4_3_121}"
    # JA 1556-1557: エレオノール, サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("サイト タキシード ポーズＡ 笑い")
    voice "ch4.s_085"
    s "Nah, it was nothing… Ouch!{#ch4_3_122}"
    # JA 1560-1561: カトレア, ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 怒り 魔法少女")
    voice "ch4.l_072"
    l "Sa~i~to~? Were you flirting with Sister?{#ch4_3_123}"
    # JA 1564-1564: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch4.s_086"
    s "Huh? No, I wasn't flirting or anything…{#ch4_3_124}"
    # JA 1567-1567: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch4.l_073"
    l "Heh… You're talking back to me?{#ch4_3_125}"
    # JA 1569-1569: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch4.s_087"
    s "W-Wait a second. Didn't I stop being an apprentice? Then this treatment is a bit much, don't you think?{#ch4_3_126}"
    # JA 1573-1573: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch4.l_074"
    l "You went from apprentice to rookie, didn't you? Do rookies get to talk like that?{#ch4_3_127}"
    # JA 1576-1576: サイト — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch4.s_088"
    s "No, um, well… Let's talk about this calmly, okay?{#ch4_3_128}"
    # JA 1579-1579: ルイズ — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch4.l_075"
    l "You… idiooooot!{#ch4_3_129}"
    # JA 1581-1593: blackbase, event, se, stage, vibrate(3)] — FX/SE/BGM ported (PROVISIONAL id-to-asset).
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ dissolve_fx("BGA30C", type="cg")  # PROVISIONAL: JA BGA30C
    $ blow_fx()  # JA seb17 + vibrate(3)
    $ fade_fx("stage")  # PROVISIONAL: JA stage
    $ shake_fx(strength=3)  # JA vibrate(3)
    $ fade_fx("stage")  # PROVISIONAL: JA stage
    voice "ch4.s_089"
    s "Gyeheeee!{#ch4_3_130}"
    th "It's the usual pattern, but I got to see Louise smile, so I'll call it a win.{#ch4_3_t13}"
    th "After that, the three beautiful sisters will stir up an incident that leaves the world gasping—but that's a story for later…{#ch4_3_t14}"
    # JA 1600-1608: se, bgm, blackbase, event — FX/SE/BGM ported (PROVISIONAL id-to-asset).

    # JA 1608: end of scene 0041 -> part 4_4.
    jump ch4_4


label ch4_3_map_00:

    # BK2A_M00.KS / scene 42 — target of 【移動】;  renpy.call() returns here (PROVISIONAL mapping).
    # S6: mark the pick; ch4_4_main skips scene 42 so it is not played twice.
    $ ch4_move_chosen = 0
    call ch4_4_map_00 from _call_ch4_4_map_00
    return

label ch4_3_map_01:

    # BK2A_M01.KS / scene 43 — target of 【移動】;  renpy.call() returns here (PROVISIONAL mapping).
    $ ch4_move_chosen = 1
    call ch4_4_map_01 from _call_ch4_4_map_01
    return

label ch4_3_map_02:

    # BK2A_M02.KS / scene 44 — target of 【移動】;  renpy.call() returns here (PROVISIONAL mapping).
    $ ch4_move_chosen = 2
    call ch4_4_map_02 from _call_ch4_4_map_02
    return

label ch4_3_map_03:

    # BK2A_M03.KS / scene 45 — target of 【移動】;  renpy.call() returns here (PROVISIONAL mapping).
    $ ch4_move_chosen = 3
    call ch4_4_map_03 from _call_ch4_4_map_03
    return

