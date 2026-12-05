# ============================================================
# Chapter 17, part 3 — script-ch17_3.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_17_scenes0204-0215.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_17_scenes0204-0215.txt
# Chapter 17 = source chapter_17 (scenes 0204..0215, 12 scenes, 352 voices total).
# Part 3 = scenes 0210 + 0211 + 0212 + 0213 + 0214 = 116 voices (+ thoughts + choices).
# 17_1 = 0204-0206 (90), 17_2 = 0207-0209 (127), 17_3 = 0210-0214 (116), 17_4 = 0215 (19).
# 90+127+116+19 = 352. label ch17_3. EXACTLY 116 voices, sequential per-speaker ch17.3_<spk>_<NNN>.
# [TITLE] repeat not ported. [LAYER]/[TRANS]/black fades/scene-end fades not ported (convention).
# Sympathy exact per events_full; clamps inside update_sympathy NOT separate.
#   0210: *sel1_2 riz+10+tundere80; *sel1_3 riz-10+tundere-80 (riz->louise, tundere->tndl).
#   0212: *sel1_2 tundere60; *sel1_3 tundere-60.
#   0213: start syl+10+riz+10; *sel1_2 syl+10+tundere-80; *sel1_3 riz+10+tundere80 (syl->sylphid).
#   0214: start cat+5; *sel1_1 cat+10+tundere-80; *sel1_3 cat-10+tundere80 (cat->cattleya).
# `【選択肢】`×3 → menu + *sel_join; all branches reconverge. `【移動】` not ported (PROVISIONAL).
# scene 0210 `【移動】`→scene212/213/214/215 PROVISIONAL (not boundary); →next211. 0211→212. 0212→213.
#   0213→214. 0214→215 **`jump ch17_4`**. `null:・・・` no voice→th. Speakers s/l/g/si/c/il+th.
# Symbolic sprites PROVISIONAL; service flags 出/消去/左/右/中 dropped; [SPRITE hide] omitted; allchar->None.
# BG `stage`,`flblack`,`洞窟内神殿`; BGM `bgm24`,`bgm20`,`bgm17`,`bgm09`,`bgmb13`,`bgmb10`; SE `seb28`,`seb17`.
#   no numeric +K -> no id(K)/t{K-1}. [BGM stop=N]->stop music fadeout; [SE stop]->stop sound. `‥‥‥‥。` no voice->`…………`.
# ============================================================

label ch17_3:

    # ============================ SCENE 0210 ============================
    $ show_sprites(None)
    stop music fadeout 0.0
    play music "bgm24"
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 悲しみ 左")
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 悲しみ 右")
    stop sound
    play sound "seb28"
    voice "ch17.3_s_001"
    s "The door's closed shut. This hand's no good either…{#ch17.3_001}"
    voice "ch17.3_g_001"
    g "We've run out of ideas.{#ch17.3_002}"
    $ show_sprites(None)
    $ show_sprites("イルククゥ 呆れ ＲＰＧ服 ポーズＢ 右")
    voice "ch17.3_il_001"
    il "Haaah, I'm tired… Carrying the treasure out must be impossible, after all. What a pity…{#ch17.3_003}"
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 怒り")
    voice "ch17.3_il_002"
    il "I'm giving up and heading back to the surface. I hate cramped places! Kyui!{#ch17.3_004}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 怒り 左")
    voice "ch17.3_l_001"
    l "I'm not giving up yet!{#ch17.3_005}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")
    voice "ch17.3_l_002"
    l "We've got the treasure in hand, and we can't carry it back?! That's impossible!{#ch17.3_006}"
    $ show_sprites(None)
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ 右")
    voice "ch17.3_s_002"
    s "That's what you say, but…{#ch17.3_007}"
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＡ")
    th "She's completely charmed by the treasure…{#ch17.3_t001}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch17.3_l_003"
    l "If you want, you all can go back. I'll stay here alone and figure something out.{#ch17.3_008}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 怒り 右")
    voice "ch17.3_g_002"
    g "What stupid thing are you saying?{#ch17.3_009}"
    $ show_sprites(None)
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 悲しみ 右")
    th "It really is a stupid thing to say…{#ch17.3_t002}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")
    th "For Louise, it's the first treasure she found with her own power.{#ch17.3_t003}"
    th "If she brings it back, she thinks she can show up those who mocked her.{#ch17.3_t004}"
    th "So she really wants to bring it back — I can't blame Louise's feelings…{#ch17.3_t005}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 悲しみ")
    th "What should I say to Louise?{#ch17.3_t006}"

    menu:
        "There are plenty of other treasures{#ch17.3_c01}":
            $ show_sprites("サイト 呆れ ポーズＢ")
            voice "ch17.3_s_003"
            s "There are plenty of other treasures. You don't need to obsess over this one, right?{#ch17.3_010}"
            $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")
            voice "ch17.3_l_004"
            l "I know that! But the treasure I found is just this one!{#ch17.3_011}"
            jump ch17.3_0210_join
        "There are things more important than treasure in this world{#ch17.3_c02}":
            $ show_sprites("サイト 呆れ ポーズＢ")
            voice "ch17.3_s_004"
            s "There are things more important than treasure in this world. That's something you should give up.{#ch17.3_012}"
            $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch17.3_l_005"
            l "Just because you say it bluntly doesn't mean I'll accept it!{#ch17.3_013}"
            jump ch17.3_0210_join
        "Why not stay here with the treasure?{#ch17.3_c03}":
            $ show_sprites("サイト 呆れ ポーズＢ")
            th "Maybe I should push her away a little…{#ch17.3_t007}"
            $ show_sprites("サイト 怒り ポーズＢ")
            voice "ch17.3_s_005"
            s "If you really want to stay, stay with the treasure then.{#ch17.3_014}"
            $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            voice "ch17.3_l_006"
            l "Yes, I'm saying I'll stay!{#ch17.3_015}"
            $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
            s "…………"
            $ show_sprites("サイト ＲＰＧ服 ポーズＡ 悲しみ")
            voice "ch17.3_s_006"
            s "Louise, you might think I've become a weird guy, but let me have a serious talk.{#ch17.3_016}"
            $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")
            voice "ch17.3_l_007"
            l "…Wh-what is it?{#ch17.3_017}"
            voice "ch17.3_s_007"
            s "Isn't it not the treasure itself that matters, but the fact that you found it?{#ch17.3_018}"
            $ show_sprites("サイト ポーズＢ 悲しみ")
            voice "ch17.3_s_008"
            s "Besides, even if you give up here, the fact that Louise found the treasure first doesn't change.{#ch17.3_019}"
            $ show_sprites(None)
            $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 笑い 左")
            voice "ch17.3_g_003"
            g "That's right. Good job finding the treasure. As expected of the mapper.{#ch17.3_020}"
            $ show_sprites(None)
            $ show_sprites("カトレア ＲＰＧ服 ポーズＢ 笑い 右")
            voice "ch17.3_c_001"
            c "Yes, well done, Louise. Just seeing this golden statue like this is enough to satisfy me.{#ch17.3_021}"
            $ show_sprites(None)
            $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 悲しみ 左")
            voice "ch17.3_l_008"
            l "…………{#ch17.3_022}"
    label ch17.3_0210_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0211 ============================
    $ show_sprites(None)
    stop music fadeout 0.0
    play music "bgm20"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 悲しみ 左")
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 右")
    voice "ch17.3_s_009"
    s "Louise. As adventurers, all sorts of experiences are our treasure.{#ch17.3_023}"
    voice "ch17.3_s_010"
    s "This treasure will shine when we return safely and set out on the next adventure. So let's give up this time and head back to the surface.{#ch17.3_024}"
    voice "ch17.3_l_009"
    l "But…{#ch17.3_025}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ ＲＰＧ服 右")
    voice "ch17.3_c_002"
    c "Louise, you got a big treasure this time, didn't you? It would be a loss not to go back.{#ch17.3_026}"
    $ show_sprites(None)
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 笑い 右")
    voice "ch17.3_s_011"
    s "Right, big sis is right. Let's go back, and next time we'll get an even bigger treasure.{#ch17.3_027}"
    $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＢ")
    voice "ch17.3_s_012"
    s "Together with us again. Right, Guiche?{#ch17.3_028}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 悲しみ 右")
    voice "ch17.3_g_004"
    g "Eh? Um… well, that's right.{#ch17.3_029}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch17.3_l_010"
    l "…O-Okay.{#ch17.3_030}"
    $ show_sprites(None)
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 笑い 右")
    voice "ch17.3_s_013"
    s "All right. It's decided. Let's go back, to the surface!{#ch17.3_031}"
    $ show_sprites(None)
    $ show_sprites("イルククゥ ＲＰＧ服 ポーズＢ 笑い 左")
    voice "ch17.3_il_003"
    il "Finally we can go back! Kyui kyui!{#ch17.3_032}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    $ show_sprites(None)
    stop music fadeout 0.0
    play music "bgm17"
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服 左")
    $ show_sprites("ギーシュ 平常 ポーズＡ ＲＰＧ服 右")
    voice "ch17.3_g_005"
    g "Louise, you made the 12th floor map, right?{#ch17.3_033}"
    voice "ch17.3_l_011"
    l "Yes.{#ch17.3_034}"
    voice "ch17.3_g_006"
    g "Then which way is the next path?{#ch17.3_035}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 笑い")
    voice "ch17.3_l_012"
    l "Left!{#ch17.3_036}"
    stop sound
    play sound "seb17"
    $ fade_fx("stage")
    $ shake_fx()
    $ fade_fx("stage")
    $ show_sprites("ギーシュ ポーズＡ 呆れ ＲＰＧ服")
    voice "ch17.3_g_007"
    g "Ahem, ahem… What's this!? We took the wrong path again!{#ch17.3_037}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch17.3_l_013"
    l "That's not…{#ch17.3_038}"
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch17.3_l_014"
    l "Ah! I was looking at the map backwards on the way back!{#ch17.3_039}"
    $ show_sprites(None)
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 怒り 右")
    voice "ch17.3_il_004"
    il "As I thought, you're a hopeless mapper! Kyui kyui!{#ch17.3_040}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch17.3_l_015"
    l "Uuu…{#ch17.3_041}"
    $ show_sprites(None)
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 呆れ 右")
    th "Well, she's not going to change all of a sudden…{#ch17.3_t008}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch17.3_s_014"
    s "Haa…{#ch17.3_042}"
    th "Will we really be able to get back to the surface properly?{#ch17.3_t009}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    th "After overcoming many adventures, we finally made it to the surface, but that's another story…{#ch17.3_t010}"

    # ============================ SCENE 0212 ============================
    $ show_sprites(None)
    stop music fadeout 0.0
    play music "bgm09"
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 中央")
    voice "ch17.3_s_015"
    s "Hm? Crouching over there is… Guiche.{#ch17.3_043}"
    voice "ch17.3_s_016"
    s "What is it? Something wrong?{#ch17.3_044}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ 平常 ポーズＡ ＲＰＧ服 左")
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 右")
    voice "ch17.3_g_008"
    g "Saito. I was just thinking about something.{#ch17.3_045}"
    voice "ch17.3_s_017"
    s "About the treasure?{#ch17.3_046}"
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch17.3_g_009"
    g "Not exactly…{#ch17.3_047}"
    $ show_sprites("ギーシュ 平常 ＲＰＧ服 ポーズＢ")
    voice "ch17.3_g_010"
    g "Yes. I wanted to ask you something.{#ch17.3_048}"
    voice "ch17.3_g_011"
    g "After this adventure is over, I want to remove Louise from the party. What do you think?{#ch17.3_049}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")
    th "Kicking Louise out of the party—I can't accept that.{#ch17.3_t011}"
    voice "ch17.3_s_018"
    s "I can't agree to that. Louise has a role only Louise can fulfill.{#ch17.3_050}"
    $ show_sprites("ギーシュ ポーズＡ 呆れ")
    voice "ch17.3_g_012"
    g "…A role? What do you mean?{#ch17.3_051}"

    menu:
        "The role of a mapper{#ch17.3_c04}":
            voice "ch17.3_s_019"
            s "Of course, the role of a mapper.{#ch17.3_052}"
            $ show_sprites("ギーシュ 呆れ ＲＰＧ服 ポーズＢ")
            voice "ch17.3_g_013"
            g "It's because you're not fulfilling that role that we're talking about removing you.{#ch17.3_053}"
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 疑念")
            s "…………"
            $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＢ")
            voice "ch17.3_s_020"
            s "Sure, you're lacking strength right now, but you'll grow soon enough.{#ch17.3_054}"
            $ show_sprites("ギーシュ ポーズＡ ＲＰＧ服 悲しみ")
            voice "ch17.3_g_014"
            g "I see…{#ch17.3_055}"
            jump ch17.3_0212_join
        "The role of the party's flower{#ch17.3_c05}":
            voice "ch17.3_s_021"
            s "The role of the party's flower.{#ch17.3_056}"
            $ tndl(60)
            voice "ch17.3_g_015"
            g "…Flower?{#ch17.3_057}"
            $ show_sprites("ギーシュ 呆れ ＲＰＧ服 ポーズＢ")
            voice "ch17.3_g_016"
            g "Miss Cattleya I can understand, but Miss Vallière is not up to the role, is she?{#ch17.3_058}"
            voice "ch17.3_s_022"
            s "Sorry about that.{#ch17.3_059}"
            jump ch17.3_0212_join
        "The role of the failure{#ch17.3_c06}":
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")
            voice "ch17.3_s_023"
            s "Well, it's the role of the failure. Hahaha!{#ch17.3_060}"
            $ tndl(-60)
            $ show_sprites("ギーシュ ＲＰＧ服 ポーズＢ 悲しみ")
            voice "ch17.3_g_017"
            g "I'm not joking. This is a serious matter.{#ch17.3_061}"
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")
            voice "ch17.3_s_024"
            s "…That's too bad.{#ch17.3_062}"
            $ show_sprites("ギーシュ 平常 ＲＰＧ服")
            voice "ch17.3_g_018"
            g "Well then.{#ch17.3_063}"
            voice "ch17.3_g_019"
            g "I understand you're against it. We'll discuss this again later.{#ch17.3_064}"
            voice "ch17.3_g_020"
            g "Well then, I'll go investigate somewhere else. Excuse me.{#ch17.3_065}"
    label ch17.3_0212_join:
    voice "ch17.3_s_025"
    s "Right.{#ch17.3_066}"
    th "…Should I go too?{#ch17.3_t012}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0213 ============================
    $ show_sprites(None)
    stop music fadeout 0.0
    play music "bgmb13"
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 中央")
    th "…Hm?{#ch17.3_t013}"
    th "That's Louise and Irukukuu. A rare combo.{#ch17.3_t014}"
    th "I'll keep quiet and watch them for a while.{#ch17.3_t015}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服 左")
    $ show_sprites("イルククゥ 平常 ＲＰＧ服 ポーズＢ 右")
    voice "ch17.3_il_005"
    il "Ahem!{#ch17.3_067}"
    $ show_sprites("イルククゥ ポーズＡ 呆れ ＲＰＧ服")
    voice "ch17.3_il_006"
    il "Louise. Traps and bad paths have a strange smell.{#ch17.3_068}"
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 笑い")
    voice "ch17.3_il_007"
    il "So if you pick the way without a strange smell, this door will open! Simple, right?{#ch17.3_069}"
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch17.3_l_016"
    l "…Smell?{#ch17.3_070}"
    th "I don't know the circumstances, but Louise seems to be being taught by Irukukuu.{#ch17.3_t016}"
    $ show_sprites("イルククゥ 平常 ＲＰＧ服 ポーズＢ")
    voice "ch17.3_il_008"
    il "This door clearly has two suspicious buttons.{#ch17.3_071}"
    voice "ch17.3_il_009"
    il "Sniff sniff…{#ch17.3_072}"
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 怒り")
    voice "ch17.3_il_010"
    il "A strange smell comes from the right!{#ch17.3_073}"
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 笑い")
    voice "ch17.3_il_011"
    il "So if we press the left, this door opens!{#ch17.3_074}"
    voice "ch17.3_il_012"
    il "Press…{#ch17.3_075}"
    $ show_sprites("イルククゥ ポーズＡ 呆れ ＲＰＧ服")
    voice "ch17.3_il_013"
    il "Huh?{#ch17.3_076}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 疑念")
    voice "ch17.3_l_017"
    l "The door's not opening.{#ch17.3_077}"
    $ show_sprites(None)
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 中央")
    th "Hm? Something's making noise above their heads.{#ch17.3_t017}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り")
    voice "ch17.3_s_026"
    s "Rocks are falling from above! Run! Irukukuu! Louise!{#ch17.3_078}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ 左")
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 悲しみ 右")
    $ update_sympathy(10, char_key="sylphid")
    $ update_sympathy(10, char_key="louise")
    voice "ch17.3_il_014"
    il "Eh?!{#ch17.3_079}"
    voice "ch17.3_l_018"
    l "Kyaa!{#ch17.3_080}"
    stop sound
    play sound "seb28"
    $ show_sprites("イルククゥ ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch17.3_il_015"
    il "Ah, that was dangerous.{#ch17.3_081}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")
    voice "ch17.3_l_019"
    l "That was dangerous, wasn't it! Not good at all!{#ch17.3_082}"
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch17.3_il_016"
    il "…Uuu.{#ch17.3_083}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り 右")
    voice "ch17.3_s_027"
    s "Don't get so angry. Louise, things like this happen, right?{#ch17.3_084}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch17.3_l_020"
    l "…Uuu.{#ch17.3_085}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")
    th "Damn. I made her feel down…{#ch17.3_t018}"
    th "They're both dejected. I've got to cheer them up somehow…{#ch17.3_t019}"

    menu:
        "Failure is the mother of success{#ch17.3_c07}":
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 笑い")
            voice "ch17.3_s_028"
            s "Failure is the mother of success.{#ch17.3_086}"
            voice "ch17.3_s_029"
            s "In other words, the more you fail, the closer you get to success.{#ch17.3_087}"
            $ show_sprites("ルイズ ポーズＡ 呆れ ＲＰＧ服")
            voice "ch17.3_l_021"
            l "You know? That's what they call sophistry.{#ch17.3_088}"
            $ show_sprites(None)
            $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 怒り 右")
            voice "ch17.3_il_017"
            il "Sophistry?!{#ch17.3_089}"
            jump ch17.3_0213_join
        "You're alive. There's always next time{#ch17.3_c08}":
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 笑い")
            voice "ch17.3_s_030"
            s "You're alive. There's always next time.{#ch17.3_090}"
            $ show_sprites(None)
            $ show_sprites("イルククゥ 照れ ポーズＡ ＲＰＧ服 右")
            $ update_sympathy(10, char_key="sylphid")
            $ tndl(-80)
            voice "ch17.3_il_018"
            il "Saito, you said something good! As long as you're alive, you can challenge as many times as you want!{#ch17.3_091}"
            $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")
            voice "ch17.3_l_022"
            l "But I don't want to fail anymore…{#ch17.3_092}"
            jump ch17.3_0213_join
        "Nothing in this world is perfect{#ch17.3_c09}":
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 笑い")
            voice "ch17.3_s_031"
            s "Nothing in this world is perfect. In other words, failing is only natural.{#ch17.3_093}"
            $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 笑い")
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch17.3_l_023"
            l "Y-Yeah, right!{#ch17.3_094}"
            $ show_sprites(None)
            $ show_sprites("イルククゥ 呆れ ＲＰＧ服 ポーズＢ 右")
            voice "ch17.3_il_019"
            il "But Louise fails all the time, doesn't she?{#ch17.3_095}"
            $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")
            voice "ch17.3_l_024"
            l "Uuu…{#ch17.3_096}"
            $ show_sprites(None)
            $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 右")
            voice "ch17.3_s_032"
            s "Anyway, cheer up. Luck doesn't come to those without spirit.{#ch17.3_097}"
            $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")
            voice "ch17.3_l_025"
            l "…I know.{#ch17.3_098}"
            voice "ch17.3_s_033"
            s "Well, I'm going, but you two be careful.{#ch17.3_099}"
            $ show_sprites(None)
            $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 笑い 左")
            voice "ch17.3_il_020"
            il "Got it!{#ch17.3_100}"
    label ch17.3_0213_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0214 ============================
    $ show_sprites(None)
    stop music fadeout 0.0
    play music "bgmb10"
    $ show_sprites("カトレア 平常 ポーズＡ ＲＰＧ服 左")
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 右")
    voice "ch17.3_c_003"
    c "…………{#ch17.3_101}"
    voice "ch17.3_s_034"
    s "Big sis, what's wrong? Staring blankly at the temple?{#ch17.3_102}"
    $ show_sprites("カトレア 平常 ＲＰＧ服 ポーズＢ")
    $ update_sympathy(5, char_key="cattleya")
    voice "ch17.3_c_004"
    c "I was moved by the wonderfulness of this temple. Judging by the architectural style of this temple, it seems quite old.{#ch17.3_103}"
    voice "ch17.3_c_005"
    c "I can feel the eons of time. This temple ruin itself might be the treasure.{#ch17.3_104}"
    th "As expected of big sis. Different from those who only have eyes for valuables.{#ch17.3_t020}"

    menu:
        "The temple is wonderful{#ch17.3_c10}":
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")
            voice "ch17.3_s_035"
            s "The temple is wonderful.{#ch17.3_105}"
            $ show_sprites("カトレア ポーズＡ ＲＰＧ服 笑い")
            $ update_sympathy(10, char_key="cattleya")
            $ tndl(-80)
            voice "ch17.3_c_006"
            c "Oh, you understand too, Saito-san?{#ch17.3_106}"
            voice "ch17.3_s_036"
            s "If big sis is impressed, everything looks wonderful.{#ch17.3_107}"
            $ show_sprites("カトレア 照れ ＲＰＧ服 ポーズＢ")
            voice "ch17.3_c_007"
            c "Oh, you're good at this. Hehehe.{#ch17.3_108}"
            jump ch17.3_0214_join
        "What's truly wonderful is you, big sis{#ch17.3_c11}":
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")
            voice "ch17.3_s_037"
            s "What's truly wonderful is you, big sis.{#ch17.3_109}"
            $ show_sprites("カトレア ポーズＡ ＲＰＧ服 笑い")
            voice "ch17.3_c_008"
            c "Oh, is that flattery?{#ch17.3_110}"
            $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＡ")
            voice "ch17.3_s_038"
            s "No. It's that big sis, who can see this temple as treasure, that's wonderful.{#ch17.3_111}"
            $ show_sprites("カトレア 照れ ＲＰＧ服 ポーズＢ")
            voice "ch17.3_c_009"
            c "My my.{#ch17.3_112}"
            jump ch17.3_0214_join
        "I'd rather have gold and silver treasure{#ch17.3_c12}":
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")
            voice "ch17.3_s_039"
            s "I'd rather have gold and silver treasure.{#ch17.3_113}"
            $ show_sprites("カトレア ＲＰＧ服 ポーズＢ 悲しみ")
            $ update_sympathy(-10, char_key="cattleya")
            $ tndl(80)
            voice "ch17.3_c_010"
            c "I see… But there are things that can't be filled with just that.{#ch17.3_114}"
            $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＢ")
            voice "ch17.3_s_040"
            s "Well then, I'm heading out to explore the treasure soon.{#ch17.3_115}"
            $ show_sprites("カトレア ポーズＡ ＲＰＧ服 笑い")
            voice "ch17.3_c_011"
            c "Yes. Good luck.{#ch17.3_116}"
    label ch17.3_0214_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    # scene 0214 `→ next scene 215` — part boundary; `jump ch17_4`.
    jump ch17_4