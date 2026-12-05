# ============================================================
# Chapter 17, part 3 — script-ch17_3.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_17_scenes0204-0215.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_17_scenes0204-0215.txt
# Chapter 17 = source chapter_17 (scenes 0204..0215, 12 scenes, 352 voices total).
# Part 3 = scenes 0210 + 0211 + 0212 + 0213 + 0214 = 116 voices (+ thoughts + choices + overlay).
# 17_1 = 0204-0206 (90), 17_2 = 0207-0209 (127), 17_3 = 0210-0214 (116), 17_4 = 0215 (19).
# 90+127+116+19 = 352 voices = chapter_stats.json key "17". label ch17_3.
# [TITLE] — repeated [TITLE] in 0210..0214 NOT ported (convention 17_1-17_2 / ch16).
# scene 0210 `【選択肢】`×3 → menu → *sel1_1/1_2/1_3 → *sel_join reconverge (`→ next scene 210`).
#   `【好感度】riz +`+`tundere 80` in *sel1_2 (「世の中には宝より大切なものがある」);
#   `【好感度】riz -?`+`tundere -80` in *sel1_3 (「宝と一緒にここに残ればいい」);
#   *sel1_1 (「宝なんていくつもあるぞ」) no sympathy. `→ next scene 211` scene-end.
# scene 0211 linear: `→ next scene 212` scene-end. BGM bgm20→bgm17 (stop=500 between).
#   留まりたがるギーシュ / ルイズの地図間違い → `【移動】`への言及のみ (move not ported).
# scene 0212 `【選択肢】`×3 → menu → *sel1_1/1_2/1_3 → *sel_join reconverge (`→ next scene 212`).
#   `【好感度】tundere 60` in *sel1_2 (「パーティーの花」); `tundere -60` in *sel1_3 (「失敗役」).
#   *sel1_1 (「マッパーとしての役目」) no sympathy. `→ next scene 212` scene-end.
# scene 0213 `【選択肢】`×3 → menu → *sel1_1/1_2/1_3 → *sel_join reconverge (`→ next scene 213`).
#   `【好感度】syl +`+`riz +` at scene start (rock fall, saving Louise/Irukukuu).
#   `【好感度】syl +`+`tundere -80` in *sel1_2 (「生きているんだ」); `riz +`+`tundere 80` in *sel1_3 (「完璧なことなんてない」).
#   *sel1_1 (「失敗は成功の元」) no sympathy. `→ next scene 214` scene-end.
# scene 0214 `【選択肢】`×3 → menu → *sel1_1/1_2/1_3 → *sel_join reconverge (`→ next scene 214`).
#   `【好感度】cat +` in *sel1_1 (「素晴らしい神殿」); `cat +`+`tundere -80` in *sel1_2 (「お姉さん」);
#   `cat -?`+`tundere 80` in *sel1_3 (「金銀財宝」). `→ next scene 215` **part boundary: `jump ch17_4`**.
# `null：　・・・` (no voice) -> `th "…"` PROVISIONAL no voice; `null`->th.
# Speakers s/l/g/si/c/il + th; all defined in characters.rpy (not edited).
#   イルククゥ -> `il`, syl->sylphid PROVISIONAL.
# Symbolic sprite tags PROVISIONAL; service flags 出/消去/左/右/中 dropped; [SPRITE hide] omitted;
#   allchar->show_sprites(None). Symbolic BG `stage`,`flblack`, CG none, BGM `bgm24`,`bgm20`,`bgm17`,`bgm09`,`bgmb13`,`bgmb10`,
#   SE `seb28`,`seb17`; no numeric +K -> no id(K)/t{K-1}.
# [LAYER]/opacity/time/hide, wait, msgon/msgoff, savepoint, scene-open book-title layer, [TRANS],
#   black fades, scene-end fades not ported (convention). [BGM stop=N]->stop music fadeout;
#   [SE stop]->stop sound. Voice ch17.3_<spk>_<NNN> (part 3+ form). 116 voices.
# ============================================================

label ch17_3:

    # ============================ SCENE 0210 ============================
    # [TITLE] repeat — not ported (convention 17_1-17_2 / ch16 / ch17_2)
    $ show_sprites(None)  # [EVENT_CG event hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgm24"  # symbolic BGM PROVISIONAL
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 悲しみ 左")  # PROVISIONAL symbolic (出 dropped)
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 悲しみ 右")  # PROVISIONAL symbolic (出 dropped)
    stop sound  # [SE se stop=true]
    play sound "seb28"  # [SE se play=seb28] symbolic PROVISIONAL
    voice "ch17.3_s_001"
    s "The door's closed shut.{#ch17.3_001}"
    voice "ch17.3_s_002"
    s "This hand's no good either…{#ch17.3_002}"
    voice "ch17.3_g_001"
    g "We've run out of ideas.{#ch17.3_003}"
    $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
    $ show_sprites("イルククゥ 呆れ ＲＰＧ服 ポーズＢ 右")  # PROVISIONAL symbolic
    voice "ch17.3_il_001"
    il "Haaah, I'm tired…{#ch17.3_004}"
    voice "ch17.3_il_002"
    il "Carrying the treasure out must be impossible, after all. What a pity…{#ch17.3_005}"
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch17.3_il_003"
    il "I'm giving up and heading back to the surface.{#ch17.3_006}"
    voice "ch17.3_il_004"
    il "I hate cramped places!{#ch17.3_007}"
    voice "ch17.3_il_005"
    il "Kyui!{#ch17.3_008}"
    $ show_sprites(None)  # [SPRITE ギーシュ hide]; hide omitted; clear
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 怒り 左")  # PROVISIONAL symbolic
    voice "ch17.3_l_001"
    l "I'm not giving up yet!{#ch17.3_009}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.3_l_002"
    l "We've got the treasure in hand,{#ch17.3_010}"
    voice "ch17.3_l_003"
    l "and we can't carry it back?! That's impossible!{#ch17.3_011}"
    $ show_sprites(None)  # [SPRITE シルフィード hide]; hide omitted; clear
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ 右")  # PROVISIONAL symbolic
    voice "ch17.3_s_003"
    s "That's what you say, but…{#ch17.3_012}"
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＡ")  # PROVISIONAL symbolic (出 dropped)
    th "She's completely charmed by the treasure…{#ch17.3_t001}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.3_l_004"
    l "If you want, you all can go back.{#ch17.3_013}"
    voice "ch17.3_l_005"
    l "I'll stay here alone and figure something out.{#ch17.3_014}"
    $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 怒り 右")  # PROVISIONAL symbolic
    voice "ch17.3_g_002"
    g "What stupid thing are you saying?{#ch17.3_015}"
    $ show_sprites(None)  # [SPRITE ギーシュ hide]; hide omitted; clear
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 悲しみ 右")  # PROVISIONAL symbolic
    th "It really is a stupid thing to say…{#ch17.3_t002}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    th "For Louise, it's the first treasure she found with her own power.{#ch17.3_t003}"
    th "If she brings it back, she thinks she can show up those who mocked her.{#ch17.3_t004}"
    th "So she really wants to bring it back — I can't blame Louise's feelings…{#ch17.3_t005}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    th "What should I say to Louise?{#ch17.3_t006}"

    # 【選択肢】scene 0210 ×3 → menu; all `→ next scene 210` reconverge; `【好感度】` per branch.
    menu:
        "There are plenty of other treasures{#ch17.3_c01}":
            $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.3_s_004"
            s "There are plenty of other treasures.{#ch17.3_016}"
            voice "ch17.3_s_005"
            s "You don't need to obsess over this one, right?{#ch17.3_017}"
            $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.3_l_006"
            l "I know that!{#ch17.3_018}"
            voice "ch17.3_l_007"
            l "But the treasure I found is just this one!{#ch17.3_019}"
            jump ch17.3_0210_join
        "There are things more important than treasure in this world{#ch17.3_c02}":
            $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.3_s_006"
            s "There are things more important than treasure in this world.{#ch17.3_020}"
            voice "ch17.3_s_007"
            s "That's something you should give up.{#ch17.3_021}"
            $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
            $ update_sympathy(10, char_key="louise")  # 【好感度】riz + ONLY *sel1_2 (f.like_riz+=10)
            $ tndl(80)  # 【好感度】tundere 80 ONLY *sel1_2
            voice "ch17.3_l_008"
            l "Just because you say it bluntly doesn't mean I'll accept it!{#ch17.3_022}"
            jump ch17.3_0210_join
        "Why not stay here with the treasure?{#ch17.3_c03}":
            $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
            th "Maybe I should push her away a little…{#ch17.3_t007}"
            $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.3_s_008"
            s "If you really want to stay, stay with the treasure then.{#ch17.3_023}"
            $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
            $ update_sympathy(-10, char_key="louise")  # 【好感度】riz -? ONLY *sel1_3 (f.like_riz-=10)
            $ tndl(-80)  # 【好感度】tundere -80 ONLY *sel1_3
            voice "ch17.3_l_009"
            l "Yes, I'm saying I'll stay!{#ch17.3_024}"
            $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch17.3_s_009"
            s "……{#ch17.3_025}"
            $ show_sprites("サイト ＲＰＧ服 ポーズＡ 悲しみ")  # PROVISIONAL symbolic
            voice "ch17.3_s_010"
            s "Louise, you might think I've become a weird guy,{#ch17.3_026}"
            voice "ch17.3_s_011"
            s "but let me have a serious talk.{#ch17.3_027}"
            $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
            voice "ch17.3_l_010"
            l "…Wh-what is it?{#ch17.3_028}"
            voice "ch17.3_s_012"
            s "Isn't it not the treasure itself that matters,{#ch17.3_029}"
            voice "ch17.3_s_013"
            s "but the fact that you found it?{#ch17.3_030}"
            $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch17.3_s_014"
            s "Besides, even if you give up here,{#ch17.3_031}"
            voice "ch17.3_s_015"
            s "the fact that Louise found the treasure first doesn't change.{#ch17.3_032}"
            $ show_sprites(None)  # [SPRITE ルイズ hide]; hide omitted; clear
            $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 笑い 左")  # PROVISIONAL symbolic
            voice "ch17.3_g_003"
            g "That's right.{#ch17.3_033}"
            voice "ch17.3_g_004"
            g "Good job finding the treasure.{#ch17.3_034}"
            voice "ch17.3_g_005"
            g "As expected of the mapper.{#ch17.3_035}"
            $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
            $ show_sprites("カトレア ＲＰＧ服 ポーズＢ 笑い 右")  # PROVISIONAL symbolic
            voice "ch17.3_c_001"
            c "Yes, well done, Louise.{#ch17.3_036}"
            voice "ch17.3_c_002"
            c "Just seeing this golden statue like this is enough to satisfy me.{#ch17.3_037}"
            $ show_sprites(None)  # [SPRITE ギーシュ hide]; hide omitted; clear
            $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 悲しみ 左")  # PROVISIONAL symbolic
            voice "ch17.3_l_011"
            l "……{#ch17.3_038}"
            stop sound  # [SE se stop=true]
            stop music fadeout 2.0  # [BGM bgm stop=2000]
            $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255]; scene-end fade
            $ show_sprites(None)  # [EVENT_CG event hide]; cleared
            # [LAYER blackbase hide] not ported
            # `→ next scene 211` scene-end.

    label ch17.3_0210_join:

    # ============================ SCENE 0211 ============================
    # [TITLE] repeat — not ported
    $ show_sprites(None)  # [EVENT_CG event hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgm20"  # symbolic BGM PROVISIONAL
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 悲しみ 左")  # PROVISIONAL symbolic
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 右")  # PROVISIONAL symbolic
    voice "ch17.3_s_016"
    s "Louise.{#ch17.3_039}"
    voice "ch17.3_s_017"
    s "As adventurers, all sorts of experiences are our treasure.{#ch17.3_040}"
    voice "ch17.3_s_018"
    s "This treasure will shine when we return safely and set out on the next adventure.{#ch17.3_041}"
    voice "ch17.3_s_019"
    s "So let's give up this time and head back to the surface.{#ch17.3_042}"
    voice "ch17.3_l_012"
    l "But…{#ch17.3_043}"
    $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
    $ show_sprites("カトレア 平常 ポーズＡ ＲＰＧ服 右")  # PROVISIONAL symbolic
    voice "ch17.3_c_003"
    c "Louise, you got a big treasure this time, didn't you?{#ch17.3_044}"
    voice "ch17.3_c_004"
    c "It would be a loss not to go back.{#ch17.3_045}"
    $ show_sprites(None)  # [SPRITE カトレア hide]; hide omitted; clear
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 笑い 右")  # PROVISIONAL symbolic
    voice "ch17.3_s_020"
    s "Right, big sis is right.{#ch17.3_046}"
    voice "ch17.3_s_021"
    s "Let's go back, and next time we'll get an even bigger treasure.{#ch17.3_047}"
    $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.3_s_022"
    s "Together with us again.{#ch17.3_048}"
    voice "ch17.3_s_023"
    s "Right, Guiche?{#ch17.3_049}"
    $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 悲しみ 右")  # PROVISIONAL symbolic
    voice "ch17.3_g_006"
    g "Eh?{#ch17.3_050}"
    voice "ch17.3_g_007"
    g "Um… well, that's right.{#ch17.3_051}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.3_l_013"
    l "…O-Okay.{#ch17.3_052}"
    $ show_sprites(None)  # [SPRITE ギーシュ hide]; hide omitted; clear
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 笑い 右")  # PROVISIONAL symbolic
    voice "ch17.3_s_024"
    s "All right.{#ch17.3_053}"
    voice "ch17.3_s_025"
    s "It's decided.{#ch17.3_054}"
    voice "ch17.3_s_026"
    s "Let's go back, to the surface!{#ch17.3_055}"
    $ show_sprites(None)  # [SPRITE ルイズ hide]; hide omitted; clear
    $ show_sprites("イルククゥ ＲＰＧ服 ポーズＢ 笑い 左")  # PROVISIONAL symbolic
    voice "ch17.3_il_006"
    il "Finally we can go back!{#ch17.3_056}"
    voice "ch17.3_il_007"
    il "Kyui kyui!{#ch17.3_057}"
    stop music fadeout 0.5  # [BGM bgm stop=500]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255]; scene segment fade
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgm17"  # symbolic BGM PROVISIONAL
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服 左")  # PROVISIONAL symbolic
    $ show_sprites("ギーシュ 平常 ポーズＡ ＲＰＧ服 右")  # PROVISIONAL symbolic
    voice "ch17.3_g_008"
    g "Louise, you made the 12th floor map, right?{#ch17.3_058}"
    voice "ch17.3_l_014"
    l "Yes.{#ch17.3_059}"
    voice "ch17.3_g_009"
    g "Then which way is the next path?{#ch17.3_060}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch17.3_l_015"
    l "Left!{#ch17.3_061}"
    stop sound  # [SE se stop=true]
    play sound "seb17"  # [SE se play=seb17] symbolic PROVISIONAL
    $ fade_fx("stage")  # [BG stage image=stage level=200]; symbolic PROVISIONAL
    $ shake_fx()  # [VIBRATE vibrate(3)]
    $ fade_fx("stage")  # [BG stage image=stage level=200]; symbolic PROVISIONAL
    $ show_sprites("ギーシュ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch17.3_g_010"
    g "Ahem, ahem…{#ch17.3_062}"
    voice "ch17.3_g_011"
    g "What's this!?{#ch17.3_063}"
    voice "ch17.3_g_012"
    g "We took the wrong path again!{#ch17.3_064}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.3_l_016"
    l "That's not…{#ch17.3_065}"
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.3_l_017"
    l "Ah! I was looking at the map backwards on the way back!{#ch17.3_066}"
    $ show_sprites(None)  # [SPRITE ギーシュ hide]; hide omitted; clear
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 怒り 右")  # PROVISIONAL symbolic
    voice "ch17.3_il_008"
    il "As I thought, you're a hopeless mapper!{#ch17.3_067}"
    voice "ch17.3_il_009"
    il "Kyui kyui!{#ch17.3_068}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.3_l_018"
    l "Uuu…{#ch17.3_069}"
    $ show_sprites(None)  # [SPRITE シルフィード hide]; hide omitted; clear
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 呆れ 右")  # PROVISIONAL symbolic
    th "Well, she's not going to change all of a sudden…{#ch17.3_t008}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.3_s_027"
    s "Haa…{#ch17.3_070}"
    th "Will we really be able to get back to the surface properly?{#ch17.3_t009}"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255]; scene-end fade
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    # [LAYER blackbase hide] not ported
    # （その後、幾多の冒険をくぐり抜け、やっと地上に出ることができたのですが、
    #   それは他の物語…ということで） — epilogue thought, no voice.
    th "After overcoming many adventures, we finally made it to the surface, but that's another story…{#ch17.3_t010}"
    # scene 0211 `→ next scene 212` scene-end.

    # ============================ SCENE 0212 ============================
    # [TITLE] repeat — not ported
    $ show_sprites(None)  # [EVENT_CG event hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgm09"  # symbolic BGM PROVISIONAL
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 中央")  # PROVISIONAL symbolic
    voice "ch17.3_s_028"
    s "Hm?{#ch17.3_071}"
    voice "ch17.3_s_029"
    s "Crouching over there is… Guiche.{#ch17.3_072}"
    voice "ch17.3_s_030"
    s "What is it? Something wrong?{#ch17.3_073}"
    $ show_sprites(None)  # [SPRITE allchar image=hide]; hide omitted; clear
    $ show_sprites("ギーシュ 平常 ポーズＡ ＲＰＧ服 左")  # PROVISIONAL symbolic
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 右")  # PROVISIONAL symbolic
    voice "ch17.3_g_013"
    g "Saito.{#ch17.3_074}"
    voice "ch17.3_g_014"
    g "I was just thinking about something.{#ch17.3_075}"
    voice "ch17.3_s_031"
    s "About the treasure?{#ch17.3_076}"
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.3_g_015"
    g "Not exactly…{#ch17.3_077}"
    $ show_sprites("ギーシュ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.3_g_016"
    g "Yes.{#ch17.3_078}"
    voice "ch17.3_g_017"
    g "I wanted to ask you something.{#ch17.3_079}"
    voice "ch17.3_g_018"
    g "After this adventure is over,{#ch17.3_080}"
    voice "ch17.3_g_019"
    g "I want to remove Louise from the party.{#ch17.3_081}"
    voice "ch17.3_g_020"
    g "What do you think?{#ch17.3_082}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    th "Kicking Louise out of the party—I can't accept that.{#ch17.3_t011}"
    voice "ch17.3_s_032"
    s "I can't agree to that.{#ch17.3_083}"
    voice "ch17.3_s_033"
    s "Louise has a role only Louise can fulfill.{#ch17.3_084}"
    $ show_sprites("ギーシュ ポーズＡ 呆れ")  # PROVISIONAL symbolic
    voice "ch17.3_g_021"
    g "…A role?{#ch17.3_085}"
    voice "ch17.3_g_022"
    g "What do you mean?{#ch17.3_086}"

    # 【選択肢】scene 0212 ×3 → menu; all `→ next scene 212` reconverge; `【好感度】` per branch.
    menu:
        "The role of a mapper{#ch17.3_c04}":
            voice "ch17.3_s_034"
            s "Of course, the role of a mapper.{#ch17.3_087}"
            $ show_sprites("ギーシュ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.3_g_023"
            g "It's because you're not fulfilling that role{#ch17.3_088}"
            voice "ch17.3_g_024"
            g "that we're talking about removing you.{#ch17.3_089}"
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 疑念")  # PROVISIONAL symbolic
            voice "ch17.3_s_035"
            s "……{#ch17.3_090}"
            $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.3_s_036"
            s "Sure, you're lacking strength right now,{#ch17.3_091}"
            voice "ch17.3_s_037"
            s "but you'll grow soon enough.{#ch17.3_092}"
            $ show_sprites("ギーシュ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
            voice "ch17.3_g_025"
            g "I see…{#ch17.3_093}"
            jump ch17.3_0212_join
        "The role of the party's flower{#ch17.3_c05}":
            voice "ch17.3_s_038"
            s "The role of the party's flower.{#ch17.3_094}"
            $ update_sympathy(60, char_key="tundere")  # 【好感度】tundere 60 ONLY *sel1_2 (PROVISIONAL key)
            voice "ch17.3_g_026"
            g "…Flower?{#ch17.3_095}"
            $ show_sprites("ギーシュ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.3_g_027"
            g "Miss Cattleya I can understand,{#ch17.3_096}"
            voice "ch17.3_g_028"
            g "but Miss Vallière is not up to the role, is she?{#ch17.3_097}"
            voice "ch17.3_s_039"
            s "Sorry about that.{#ch17.3_098}"
            jump ch17.3_0212_join
        "The role of the failure{#ch17.3_c06}":
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
            voice "ch17.3_s_040"
            s "Well, it's the role of the failure.{#ch17.3_099}"
            voice "ch17.3_s_041"
            s "Hahaha!{#ch17.3_100}"
            $ update_sympathy(-60, char_key="tundere")  # 【好感度】tundere -60 ONLY *sel1_3 (PROVISIONAL key)
            $ show_sprites("ギーシュ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch17.3_g_029"
            g "I'm not joking.{#ch17.3_101}"
            voice "ch17.3_g_030"
            g "This is a serious matter.{#ch17.3_102}"
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch17.3_s_042"
            s "…That's too bad.{#ch17.3_103}"
            $ show_sprites("ギーシュ 平常 ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch17.3_g_031"
            g "Well then.{#ch17.3_104}"
            voice "ch17.3_g_032"
            g "I understand you're against it.{#ch17.3_105}"
            voice "ch17.3_g_033"
            g "We'll discuss this again later.{#ch17.3_106}"
            voice "ch17.3_g_034"
            g "Well then, I'll go investigate somewhere else.{#ch17.3_107}"
            voice "ch17.3_g_035"
            g "Excuse me.{#ch17.3_108}"
            $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＡ")  # PROVISIONAL symbolic
            voice "ch17.3_s_043"
            s "Right.{#ch17.3_109}"
            th "…Should I go too?{#ch17.3_t012}"

    label ch17.3_0212_join:
    # scene 0212 `→ next scene 212` scene-end; fall-through to 0213.

    # ============================ SCENE 0213 ============================
    # [TITLE] repeat — not ported
    $ show_sprites(None)  # [EVENT_CG event hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgmb13"  # symbolic BGM PROVISIONAL
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 中央")  # PROVISIONAL symbolic
    th "…Hm?{#ch17.3_t013}"
    th "That's Louise and Irukukuu.{#ch17.3_t014}"
    th "A rare combo.{#ch17.3_t015}"
    th "I'll keep quiet and watch them for a while.{#ch17.3_t016}"
    $ show_sprites(None)  # [SPRITE allchar image=hide]; hide omitted; clear
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服 左")  # PROVISIONAL symbolic
    $ show_sprites("イルククゥ 平常 ＲＰＧ服 ポーズＢ 右")  # PROVISIONAL symbolic
    voice "ch17.3_il_010"
    il "Ahem!{#ch17.3_110}"
    $ show_sprites("イルククゥ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch17.3_il_011"
    il "Louise.{#ch17.3_111}"
    voice "ch17.3_il_012"
    il "Traps and bad paths have a strange smell.{#ch17.3_112}"
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch17.3_il_013"
    il "So if you pick the way without a strange smell,{#ch17.3_113}"
    voice "ch17.3_il_014"
    il "this door will open!{#ch17.3_114}"
    voice "ch17.3_il_015"
    il "Simple, right?{#ch17.3_115}"
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.3_l_019"
    l "…Smell?{#ch17.3_116}"
    th "I don't know the circumstances, but Louise seems to be being taught by Irukukuu.{#ch17.3_t017}"
    $ show_sprites("イルククゥ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.3_il_016"
    il "This door clearly has two suspicious buttons.{#ch17.3_117}"
    voice "ch17.3_il_017"
    il "Sniff sniff…{#ch17.3_118}"
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch17.3_il_018"
    il "A strange smell comes from the right!{#ch17.3_119}"
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch17.3_il_019"
    il "So if we press the left, this door opens!{#ch17.3_120}"
    voice "ch17.3_il_020"
    il "Press…{#ch17.3_121}"
    $ show_sprites("イルククゥ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch17.3_il_021"
    il "Huh?{#ch17.3_122}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 疑念")  # PROVISIONAL symbolic
    voice "ch17.3_l_020"
    l "The door's not opening.{#ch17.3_123}"
    $ show_sprites(None)  # [SPRITE allchar image=hide]; hide omitted; clear
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 中央")  # PROVISIONAL symbolic
    th "Hm?{#ch17.3_t018}"
    th "Something's making noise above their heads.{#ch17.3_t019}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch17.3_s_044"
    s "Rocks are falling from above!{#ch17.3_124}"
    voice "ch17.3_s_045"
    s "Run!{#ch17.3_125}"
    voice "ch17.3_s_046"
    s "Irukukuu! Louise!{#ch17.3_126}"
    $ show_sprites(None)  # [SPRITE allchar image=hide]; hide omitted; clear
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ 左")  # PROVISIONAL symbolic
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 悲しみ 右")  # PROVISIONAL symbolic
    $ update_sympathy(10, char_key="sylphid")  # 【好感度】syl + at scene start
    $ update_sympathy(10, char_key="louise")  # 【好感度】riz + at scene start
    voice "ch17.3_il_022"
    il "Eh?!{#ch17.3_127}"
    voice "ch17.3_l_021"
    l "Kyaa!{#ch17.3_128}"
    stop sound  # [SE se stop=true]
    play sound "seb28"  # [SE se play=seb28] symbolic PROVISIONAL
    $ show_sprites("イルククゥ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.3_il_023"
    il "Ah, that was dangerous.{#ch17.3_129}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.3_l_022"
    l "That was dangerous, wasn't it!{#ch17.3_130}"
    voice "ch17.3_l_023"
    l "Not good at all!{#ch17.3_131}"
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.3_il_024"
    il "…Uuu.{#ch17.3_132}"
    $ show_sprites(None)  # [SPRITE シルフィード hide]; hide omitted; clear
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り 右")  # PROVISIONAL symbolic
    voice "ch17.3_s_047"
    s "Don't get so angry.{#ch17.3_133}"
    voice "ch17.3_s_048"
    s "Louise, things like this happen, right?{#ch17.3_134}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.3_l_024"
    l "…Uuu.{#ch17.3_135}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    th "Damn. I made her feel down…{#ch17.3_t020}"
    th "They're both dejected. I've got to cheer them up somehow…{#ch17.3_t021}"

    # 【選択肢】scene 0213 ×3 → menu; all `→ next scene 213` reconverge; `【好感度】` per branch.
    menu:
        "Failure is the mother of success{#ch17.3_c07}":
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
            voice "ch17.3_s_049"
            s "Failure is the mother of success.{#ch17.3_136}"
            voice "ch17.3_s_050"
            s "In other words, the more you fail, the closer you get to success.{#ch17.3_137}"
            $ show_sprites("ルイズ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch17.3_l_025"
            l "You know?{#ch17.3_138}"
            voice "ch17.3_l_026"
            l "That's what they call sophistry.{#ch17.3_139}"
            $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
            $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 怒り 右")  # PROVISIONAL symbolic
            voice "ch17.3_il_025"
            il "Sophistry?!{#ch17.3_140}"
            jump ch17.3_0213_join
        "You're alive. There's always next time{#ch17.3_c08}":
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
            voice "ch17.3_s_051"
            s "You're alive.{#ch17.3_141}"
            voice "ch17.3_s_052"
            s "There's always next time.{#ch17.3_142}"
            $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
            $ show_sprites("イルククゥ 照れ ポーズＡ ＲＰＧ服 右")  # PROVISIONAL symbolic
            $ update_sympathy(10, char_key="sylphid")  # 【好感度】syl + ONLY *sel1_2
            $ tndl(-80)  # 【好感度】tundere -80 ONLY *sel1_2
            voice "ch17.3_il_026"
            il "Saito, you said something good!{#ch17.3_143}"
            voice "ch17.3_il_027"
            il "As long as you're alive, you can challenge as many times as you want!{#ch17.3_144}"
            $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch17.3_l_027"
            l "But I don't want to fail anymore…{#ch17.3_145}"
            jump ch17.3_0213_join
        "Nothing in this world is perfect{#ch17.3_c09}":
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
            voice "ch17.3_s_053"
            s "Nothing in this world is perfect.{#ch17.3_146}"
            voice "ch17.3_s_054"
            s "In other words, failing is only natural.{#ch17.3_147}"
            $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
            $ update_sympathy(10, char_key="louise")  # 【好感度】riz + ONLY *sel1_3
            $ tndl(80)  # 【好感度】tundere 80 ONLY *sel1_3
            voice "ch17.3_l_028"
            l "Y-Yeah, right!{#ch17.3_148}"
            $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
            $ show_sprites("イルククゥ 呆れ ＲＰＧ服 ポーズＢ 右")  # PROVISIONAL symbolic
            voice "ch17.3_il_028"
            il "But Louise fails all the time, doesn't she?{#ch17.3_149}"
            $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
            voice "ch17.3_l_029"
            l "Uuu…{#ch17.3_150}"
            $ show_sprites(None)  # [SPRITE シルフィード hide]; hide omitted; clear
            $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 右")  # PROVISIONAL symbolic
            voice "ch17.3_s_055"
            s "Anyway, cheer up.{#ch17.3_151}"
            voice "ch17.3_s_056"
            s "Luck doesn't come to those without spirit.{#ch17.3_152}"
            $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch17.3_l_030"
            l "…I know.{#ch17.3_153}"
            voice "ch17.3_s_057"
            s "Well, I'm going, but you two be careful.{#ch17.3_154}"
            $ show_sprites(None)  # [SPRITE ルイズ hide]; hide omitted; clear
            $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 笑い 左")  # PROVISIONAL symbolic
            voice "ch17.3_il_029"
            il "Got it!{#ch17.3_155}"
            stop sound  # [SE se stop=true]
            stop music fadeout 2.0  # [BGM bgm stop=2000]
            $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255]; scene-end fade
            $ show_sprites(None)  # [EVENT_CG event hide]; cleared
            # [LAYER blackbase hide] not ported
            # `→ next scene 214` scene-end.

    label ch17.3_0213_join:

    # ============================ SCENE 0214 ============================
    # [TITLE] repeat — not ported
    $ show_sprites(None)  # [EVENT_CG event hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgmb10"  # symbolic BGM PROVISIONAL
    $ show_sprites("カトレア 平常 ポーズＡ ＲＰＧ服 左")  # PROVISIONAL symbolic
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 右")  # PROVISIONAL symbolic
    voice "ch17.3_c_005"
    c "……{#ch17.3_156}"
    voice "ch17.3_s_058"
    s "Big sis, what's wrong?{#ch17.3_157}"
    voice "ch17.3_s_059"
    s "Staring blankly at the temple?{#ch17.3_158}"
    $ show_sprites("カトレア 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    $ update_sympathy(5, char_key="cattleya")  # 【好感度】cat + at scene start
    voice "ch17.3_c_006"
    c "I was moved by the wonderfulness of this temple.{#ch17.3_159}"
    voice "ch17.3_c_007"
    c "Judging by the architectural style of this temple,{#ch17.3_160}"
    voice "ch17.3_c_008"
    c "it seems quite old.{#ch17.3_161}"
    voice "ch17.3_c_009"
    c "I can feel the eons of time.{#ch17.3_162}"
    voice "ch17.3_c_010"
    c "This temple ruin itself might be the treasure.{#ch17.3_163}"
    th "As expected of big sis.{#ch17.3_t022}"
    th "Different from those who only have eyes for valuables.{#ch17.3_t023}"

    # 【選択肢】scene 0214 ×3 → menu; all `→ next scene 214` reconverge; `【好感度】` per branch.
    menu:
        "The temple is wonderful{#ch17.3_c10}":
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
            voice "ch17.3_s_060"
            s "The temple is wonderful.{#ch17.3_164}"
            $ show_sprites("カトレア ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
            $ update_sympathy(5, char_key="cattleya")  # 【好感度】cat + ONLY *sel1_1
            $ tndl(-80)  # 【好感度】tundere -80 ONLY *sel1_1
            voice "ch17.3_c_011"
            c "Oh, you understand too, Saito-san?{#ch17.3_165}"
            voice "ch17.3_s_061"
            s "If big sis is impressed,{#ch17.3_166}"
            voice "ch17.3_s_062"
            s "everything looks wonderful.{#ch17.3_167}"
            $ show_sprites("カトレア 照れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.3_c_012"
            c "Oh, you're good at this.{#ch17.3_168}"
            voice "ch17.3_c_013"
            c "Hehehe.{#ch17.3_169}"
            jump ch17.3_0214_join
        "What's truly wonderful is you, big sis{#ch17.3_c11}":
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
            voice "ch17.3_s_063"
            s "What's truly wonderful is you, big sis.{#ch17.3_170}"
            $ show_sprites("カトレア ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
            voice "ch17.3_c_014"
            c "Oh, is that flattery?{#ch17.3_171}"
            $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＡ")  # PROVISIONAL symbolic
            voice "ch17.3_s_064"
            s "No.{#ch17.3_172}"
            voice "ch17.3_s_065"
            s "It's that big sis, who can see this temple as treasure,{#ch17.3_173}"
            voice "ch17.3_s_066"
            s "that's wonderful.{#ch17.3_174}"
            $ show_sprites("カトレア 照れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.3_c_015"
            c "My my.{#ch17.3_175}"
            jump ch17.3_0214_join
        "I'd rather have gold and silver treasure{#ch17.3_c12}":
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
            voice "ch17.3_s_067"
            s "I'd rather have gold and silver treasure.{#ch17.3_176}"
            $ show_sprites("カトレア ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            $ update_sympathy(-10, char_key="cattleya")  # 【好感度】cat -? ONLY *sel1_3
            $ tndl(80)  # 【好感度】tundere 80 ONLY *sel1_3
            voice "ch17.3_c_016"
            c "I see…{#ch17.3_177}"
            voice "ch17.3_c_017"
            c "But there are things that can't be filled with just that.{#ch17.3_178}"
            $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.3_s_068"
            s "Well then, I'm heading out to explore the treasure soon.{#ch17.3_179}"
            $ show_sprites("カトレア ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
            voice "ch17.3_c_018"
            c "Yes.{#ch17.3_180}"
            voice "ch17.3_c_019"
            c "Good luck.{#ch17.3_181}"
            jump ch17.3_0214_join

    label ch17.3_0214_join:
    # scene 0214 `→ next scene 215` — part boundary; `jump ch17_4` (scene 0215 in part 17_4). scene-end.

    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255]; scene-end fade
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    # [LAYER blackbase hide] not ported

    jump ch17_4