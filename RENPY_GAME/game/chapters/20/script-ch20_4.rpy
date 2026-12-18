# ============================================================
# Chapter 20, part 4 — script-ch20_4.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_20_scenes0229-0252.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_20_scenes0229-0252.txt
# Part 4 = scene 0244 (main flow, 25 voices) + side scenes 0245-0250 (M00-M05,
#   90 voices) = 115 voices total. Scene 0244 is the convergence target of hub
#   0243 (ch20_3; moveinit storage=ST01_15) and ends with tndlcheck + COFFEE
#   -> chapter end (same pattern as ch21 scene 0261). Scenes 0251/0252 (M06/M07)
#   are in script-ch20_5.rpy.
# label ch20_4; side-scene labels scene0245..0250_ch20_4 are sprite_choice targets
#   from hub 0233 (ch20_1: M00-M03) and hub 0243 (ch20_3: M04/M05); each side scene
#   ends with `return` (source: bare MAPDEST move() = return to hub). No linear
#   chaining between side scenes (corrects the earlier misread "chain as ch15_3":
#   ch15's chain applied only to scene 0189, which had a real next-file marker).
# Title repeats NOT ported. `[COFFEE]` 0244 end -> `$ pause(1.0)` (coffee not implemented);
#   the 『１章コーヒーブレイク』 card is not ported (PROVISIONAL).
# Sympathy exact per events_full (clamps NOT separate, RECONCILE):
#   0245: *sel1_1 riz-10+tndl-60; *sel1_2 riz+10+tndl+100; *sel1_3 none; then riz-10+tndl-60 (10192).
#   0246: start sie+10; *sel1_1 sie+10+tndl-80; *sel1_2 sie-10+tndl+80; *sel1_3 none.
#   0247: start tav+10; *sel1_1 tav+10+tndl-80; *sel1_2 tav-10+tndl+80; *sel1_3 none.
#   0248: *sel1_1 tef-10+tndl+60; *sel1_2 none; *sel1_3 tef+10+tndl-100.
#   0249: *sel1_1 none; *sel1_2 riz-10+tndl-60; *sel1_3 riz-10+tndl-80.
#   0250: *sel1_1 riz-10+tndl-80; *sel1_2 riz+10+tndl+80; *sel1_3 riz-10+tndl-60.
# Symbolic sprites/BG/CG/BGM/SE PROVISIONAL; service flags 出/消去 dropped, positions kept.
# ============================================================

label ch20_4:

    # ============================ SCENE 0244 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb27"
    $ show_sprites("デルフリンガー 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 ポーズＡ 悲しみ 右")
    voice "ch20.4_s_001"
    s "Where on earth did Louise go? Even after searching this much, she's nowhere.{#ch20_4_001}"
    voice "ch20.4_df_001"
    df "No matter how big it is, there's a limit, after all.{#ch20_4_002}"
    voice "ch20.4_s_002"
    s "Maybe she went back to the inn alone after all?{#ch20_4_003}"
    voice "ch20.4_df_002"
    df "That can't be. There was no sign the entrance was opened, right?{#ch20_4_004}"
    voice "ch20.4_s_003"
    s "Well, that's true……{#ch20_4_005}"
    $ show_sprites("デルフリンガー 怒り")
    voice "ch20.4_df_003"
    df "Hey, partner! Look at that.{#ch20_4_006}"
    $ show_sprites("サイト 怒り")
    voice "ch20.4_s_004"
    s "!!{#ch20_4_007}"
    stop sound
    play sound "seb36"
    $ fade_fx("ev01", type="cg")
    voice "ch20.4_s_005"
    s "Louise, it really is Louise! Hey, why are you sleeping in a place like this!{#ch20_4_008}"
    voice "ch20.4_df_004"
    df "Partner, don't shake her so hard. If she collapsed here, she might have hit somewhere.{#ch20_4_009}"
    voice "ch20.4_s_006"
    s "Ah, yeah…… right. Louise, pull yourself together, Louise!{#ch20_4_010}"
    th "Collapsed here…… What on earth happened?{#ch20_4_t001}"
    voice "ch20.4_s_007"
    s "Louise, hey, pull yourself together, Louise!{#ch20_4_011}"
    $ dissolve_fx("ev01a", type="cg")
    voice "ch20.4_l_001"
    l "Nn, nn……{#ch20_4_012}"
    voice "ch20.4_s_008"
    s "You came to? Are you okay, Louise? Does anywhere hurt?{#ch20_4_013}"
    voice "ch20.4_l_002"
    l "……{#ch20_4_014}"
    voice "ch20.4_s_009"
    s "Sorry. I was stubborn and slow to come look for you……{#ch20_4_015}"
    voice "ch20.4_l_003"
    l "……{#ch20_4_016}"
    voice "ch20.4_s_010"
    s "I'll take plenty of punishment later, so. Come on, you stupid dog.{#ch20_4_017}"
    voice "ch20.4_l_004"
    l "……{#ch20_4_018}"
    voice "ch20.4_s_011"
    s "Louise! Pull yourself together!{#ch20_4_019}"
    voice "ch20.4_l_005"
    l "Nn…… Who are you?{#ch20_4_020}"
    voice "ch20.4_s_012"
    s "Louise, what are you saying……?{#ch20_4_021}"
    voice "ch20.4_l_006"
    l "Who are you? And…… who am I?{#ch20_4_022}"
    voice "ch20.4_s_013"
    s "Hey hey, what are you saying, Louise?{#ch20_4_023}"
    voice "ch20.4_df_005"
    df "Calm down, partner. She may just be confused by the suddenness. For now, we should let her sleep in the waiting room.{#ch20_4_024}"
    voice "ch20.4_s_014"
    s "Y-yeah. What am I getting flustered for. Let's carry Louise right away……{#ch20_4_025}"
    $ fade_fx("BGA30C", type="cg")
    th "At that moment, I should have noticed. That a great incident had begun right then……{#ch20_4_t002}"
    # [LAYER laytitle image=title_next] title card NOT ported (image-based, no text source; PROVISIONAL).
    $ pause(1.0)  # [COFFEE] + 『１章コーヒーブレイク』 card: coffee not implemented -> pause; PROVISIONAL
    # Main flow ends here: scene 0244 (convergence target of hub 0243, storage=ST01_15)
    # finishes with tndlcheck + COFFEE (coffee-break file st02_00.ks, not ported).
    # Scenes 0245-0250 below are sprite_choice side scenes only (hubs in ch20_1/ch20_3).
    return  # E7: end of chapter 20

    # ============================ SCENE 0245 ============================
    label scene0245_ch20_4:
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm04"
    $ show_sprites("デルフリンガー 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 ポーズＡ 呆れ 右")
    voice "ch20.4_s_015"
    s "But still…… why is it bad if I enter the room just to get clothes ready?{#ch20_4_026}"
    voice "ch20.4_s_016"
    s "I really don't get it. Derf, do you understand?{#ch20_4_027}"
    $ show_sprites("デルフリンガー 悲しみ")
    voice "ch20.4_df_006"
    df "How would I know? At times like this, leave well enough alone, partner.{#ch20_4_028}"
    th "Actually, is there something among what she's preparing that she doesn't want me to see? For example……{#ch20_4_t003}"

    menu:
        "A lucky bra or something?{#ch20_4_c01}":
            $ show_sprites("サイト 照れ ポーズＢ")
            voice "ch20.4_s_017"
            s "Yeah, like a lucky bra!{#ch20_4_029}"
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-60)
            $ show_sprites("デルフリンガー 平常")
            voice "ch20.4_df_007"
            df "What, are you going to a duel?{#ch20_4_030}"
            $ show_sprites("サイト 平常 ポーズＡ" )
            voice "ch20.4_s_018"
            s "No, not that kind of match.{#ch20_4_031}"
            voice "ch20.4_df_008"
            df "Then what kind of match is it?{#ch20_4_032}"
            $ show_sprites("サイト 照れ")
            voice "ch20.4_s_019"
            s "There's no way I could say!{#ch20_4_033}"
            jump ch20_4_0245_join
        "Makeup or something?{#ch20_4_c02}":
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch20.4_s_020"
            s "Ah, maybe because she's meeting the Princess, she's picking out makeup? I'm a guy, so I have no idea.{#ch20_4_034}"
            $ update_sympathy(10, char_key="louise")
            $ tndl(100)
            $ show_sprites("デルフリンガー 平常")
            voice "ch20.4_df_009"
            df "Have you ever seen that girl putting on makeup?{#ch20_4_035}"
            $ show_sprites("サイト 呆れ ポーズＢ")
            voice "ch20.4_s_021"
            s "No, never.{#ch20_4_036}"
            jump ch20_4_0245_join
        "I wonder what it is?{#ch20_4_c03}":
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch20.4_s_022"
            s "Hmm, I don't know.{#ch20_4_037}"
            $ show_sprites("デルフリンガー 平常")
            voice "ch20.4_df_010"
            df "What, how pathetic.{#ch20_4_038}"
            $ show_sprites("サイト 平常 ポーズＢ")
            voice "ch20.4_s_023"
            s "Then…… I guess the best thing is to ask her directly.{#ch20_4_039}"

    label ch20_4_0245_join:
    $ fade_fx("flblack")
    th "・　・　・{#ch20_4_t004}"
    $ fade_fx("ev51a", type="cg")
    voice "ch20.4_s_024"
    s "……And that's why I opened the door, master.{#ch20_4_040}"
    $ update_sympathy(-10, char_key="louise")
    $ tndl(-60)
    voice "ch20.4_l_007"
    l "Heeh…… while peeking at me changing, what a long excuse.{#ch20_4_041}"
    voice "ch20.4_s_025"
    s "No, um, so…… this wasn't on purpose, it was force majeure……{#ch20_4_042}"
    voice "ch20.4_l_008"
    l "Even if opening it first was force majeure, you kept watching me change while making excuses, right?{#ch20_4_043}"
    voice "ch20.4_s_026"
    s "……Yes.{#ch20_4_044}"
    $ fade_fx("ev51", type="cg")
    voice "ch20.4_l_009"
    l "I'll end it in a moment without suffering, so prepare yourself.{#ch20_4_045}"
    $ fade_fx("flblack")
    voice "ch20.4_l_010"
    l "Saito, you idiot!!{#ch20_4_046}"
    stop sound
    play sound "seb17"
    $ fade_fx("stage")
    $ shake_fx()
    $ fade_fx("stage")
    voice "ch20.4_df_011"
    df "Ahh. I told you so……{#ch20_4_047}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    return  # sprite_choice target returns to the hub (scene 0245, M00)

    # ============================ SCENE 0246 ============================
    label scene0246_ch20_4:
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm05"
    $ show_sprites("サイト 基本服 ポーズＡ 中央 笑い")
    voice "ch20.4_s_027"
    s "As always, it smells good……{#ch20_4_048}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 右")
    $ update_sympathy(10, char_key="siesta")
    voice "ch20.4_si_001"
    si "Oh, Saito-san. Is it something Miss Vallière asked you?{#ch20_4_049}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch20.4_s_028"
    s "Ah, Siesta. No, it's not really that, but……{#ch20_4_050}"
    $ show_sprites("シエスタ 照れ ポーズＢ")
    voice "ch20.4_si_002"
    si "Then maybe you came to see me?{#ch20_4_051}"

    menu:
        "I guess so{#ch20_4_c04}":
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch20.4_s_029"
            s "Hmm, does it come to that?{#ch20_4_052}"
            $ show_sprites("シエスタ ポーズＡ")
            $ update_sympathy(10, char_key="siesta")
            $ tndl(-80)
            voice "ch20.4_si_003"
            si "I'm happy! Then I'll finish tidying up here right away.{#ch20_4_053}"
            jump ch20_4_0246_join
        "That's not it{#ch20_4_c05}":
            $ show_sprites("サイト 悲しみ")
            voice "ch20.4_s_030"
            s "No, it's not like that, but……{#ch20_4_054}"
            th "I can't say I was chased out by Louise and came here……{#ch20_4_t005}"
            $ show_sprites("シエスタ ポーズＡ 悲しみ")
            $ update_sympathy(-10, char_key="siesta")
            $ tndl(80)
            voice "ch20.4_si_004"
            si "I see……. But it doesn't change that you came all the way here, Saito-san.{#ch20_4_055}"
            $ show_sprites("シエスタ 平常")
            voice "ch20.4_si_005"
            si "Could you wait a little? I'll finish tidying up here right away.{#ch20_4_056}"
            jump ch20_4_0246_join
        "I was bored, you know{#ch20_4_c06}":
            $ show_sprites("サイト ポーズＡ")
            voice "ch20.4_s_031"
            s "I was just free right now and came to pass the time.{#ch20_4_057}"
            $ show_sprites("シエスタ 平常")
            voice "ch20.4_si_006"
            si "I see……. Anyway, I'll finish tidying up here right away.{#ch20_4_058}"
            $ show_sprites("サイト ポーズＢ 悲しみ")
            voice "ch20.4_s_032"
            s "N-no, you don't have to hurry. I have something to do soon after this.{#ch20_4_059}"
            $ show_sprites("シエスタ 呆れ ポーズＢ")
            voice "ch20.4_si_007"
            si "Something to do……?{#ch20_4_060}"
            $ show_sprites("サイト 呆れ ポーズＢ" )
            th "Oops……. If I say I'm going to the royal palace now, Louise will be furious.{#ch20_4_t006}"
            th "Sorry, Siesta, but I'll keep quiet.{#ch20_4_t007}"
            $ show_sprites("シエスタ ポーズＡ")
            voice "ch20.4_si_008"
            si "What's wrong, Saito-san?{#ch20_4_061}"
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch20.4_s_033"
            s "N-no no no no. It's nothing.{#ch20_4_062}"
            voice "ch20.4_s_034"
            s "The errand is Louise's laundry. That's all.{#ch20_4_063}"
            $ show_sprites("シエスタ 疑念")
            voice "ch20.4_si_009"
            si "Muu, suspicious. Saito-san, are you hiding something from me?{#ch20_4_064}"
            $ show_sprites("サイト 笑い" )
            voice "ch20.4_s_035"
            s "No, I'm not? Really nothing.{#ch20_4_065}"
            $ show_sprites("シエスタ 怒り")
            voice "ch20.4_si_010"
            si "Suspicious. Definitely suspicious!{#ch20_4_066}"
            th "Whoa. Oops……{#ch20_4_t008}"
            th "She won't let me go until I tell the truth.{#ch20_4_t009}"
            voice "ch20.4_s_036"
            s "Ah, it's about time. Then Siesta, see you!{#ch20_4_067}"
            $ show_sprites(None)
            $ show_sprites("シエスタ 中央 ポーズＡ 悲しみ")
            voice "ch20.4_si_011"
            si "Ah, Saito-san! ……Geez.{#ch20_4_068}"

    label ch20_4_0246_join:
    th "・　・　・{#ch20_4_t010}"
    th "Phew…… somehow I escaped. For now, let's go somewhere else.{#ch20_4_t011}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    return  # sprite_choice target returns to the hub (scene 0246, M01)

    # ============================ SCENE 0247 ============================
    label scene0247_ch20_4:
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm07"
    $ show_sprites("サイト 基本服 平常 ポーズＡ 中央")
    th "Is that Tabitha over there? She's in the library as always, huh.{#ch20_4_t012}"
    voice "ch20.4_s_037"
    s "Hi, Tabitha.{#ch20_4_069}"
    $ fade_fx("ev69", type="cg")
    $ update_sympathy(10, char_key="tabitha")
    t "……"
    voice "ch20.4_s_038"
    s "You're reading as always. What are you reading today?{#ch20_4_070}"
    voice "ch20.4_t_001"
    t "……This.{#ch20_4_071}"
    voice "ch20.4_s_039"
    s "No, even if you show me the spine…… I can't read the letters.{#ch20_4_072}"
    voice "ch20.4_t_002"
    t "The Hero of Ivaldi.{#ch20_4_073}"
    voice "ch20.4_s_040"
    s "Heh, a hero story. Hm…… is that maybe a fairy tale?{#ch20_4_074}"
    voice "ch20.4_t_003"
    t "Yes.{#ch20_4_075}"
    $ show_sprites("タバサ 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 右")
    voice "ch20.4_s_041"
    s "So even Tabitha reads fairy tales. Somehow it's cute.{#ch20_4_076}"
    voice "ch20.4_t_004"
    t "……{#ch20_4_077}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch20.4_s_042"
    s "So, what's this 'Hero of Ivaldi' about?{#ch20_4_078}"
    $ show_sprites("タバサ 照れ")
    voice "ch20.4_t_005"
    t "……Secret.{#ch20_4_079}"
    $ show_sprites("サイト 呆れ")
    th "Why is she blushing? Is it that embarrassing a story?{#ch20_4_t013}"
    $ show_sprites("サイト 平常")
    voice "ch20.4_s_043"
    s "Then shall I guess?{#ch20_4_080}"

    menu:
        "A story where the princess saves the hero{#ch20_4_c07}":
            voice "ch20.4_s_044"
            s "Sharply, it's the story of a princess saving the hero! Maybe it's because it's unexpected.{#ch20_4_081}"
            $ show_sprites("タバサ 平常")
            $ update_sympathy(10, char_key="tabitha")
            $ tndl(-80)
            voice "ch20.4_t_006"
            t "Not at all.{#ch20_4_082}"
            jump ch20_4_0247_join
        "A story about a cheeky hero{#ch20_4_c08}":
            $ show_sprites("タバサ 呆れ")
            $ update_sympathy(-10, char_key="tabitha")
            $ tndl(80)
            voice "ch20.4_t_007"
            t "I don't get the meaning of the story, but not at all.{#ch20_4_083}"
            jump ch20_4_0247_join
        "A story without a hero{#ch20_4_c09}":
            $ show_sprites("タバサ 平常")
            voice "ch20.4_t_008"
            t "Too bad.{#ch20_4_084}"
            $ show_sprites("サイト 呆れ ポーズＢ")
            voice "ch20.4_s_045"
            s "Not it?…… Don't be mean, tell me.{#ch20_4_085}"
            $ show_sprites("タバサ 怒り")
            voice "ch20.4_t_009"
            t "No, absolutely not.{#ch20_4_086}"
            th "Tabitha is stubborn when it comes to this…… I'm curious, but I can't read the letters anyway……{#ch20_4_t014}"
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch20.4_s_046"
            s "Can't be helped, I'll give up. Sorry for disturbing you.{#ch20_4_087}"
            $ show_sprites("タバサ 平常")
            voice "ch20.4_t_010"
            t "……Nn.{#ch20_4_088}"
            $ show_sprites("サイト ポーズＢ")
            voice "ch20.4_s_047"
            s "Tell me when you feel like it. See you.{#ch20_4_089}"
    label ch20_4_0247_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    return  # sprite_choice target returns to the hub (scene 0247, M02)

    # ============================ SCENE 0248 ============================
    label scene0248_ch20_4:
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm09"
    $ show_sprites("モンモランシー 基本服 ポーズＡ 怒り 左")
    $ show_sprites("ギーシュ 基本服 ポーズＡ 悲しみ 右")
    voice "ch20.4_m_001"
    m "Really, why are you always like this? I don't want to know anymore!{#ch20_4_090}"
    voice "ch20.4_g_001"
    g "Please cheer up, Montmorency. It was my fault.{#ch20_4_091}"
    voice "ch20.4_m_002"
    m "You always say the same thing. Are you really looking at me?{#ch20_4_092}"
    $ show_sprites(None)
    $ show_sprites("サイト 基本服 平常 ポーズＡ 中央")
    voice "ch20.4_s_048"
    s "Oh, Montmon and Guiche. As always, you two get along.{#ch20_4_093}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー 怒り 左")
    $ show_sprites("サイト 右")
    voice "ch20.4_m_003"
    m "It's Montmorency! Really, why are there so many rude men.{#ch20_4_094}"
    $ show_sprites("ギーシュ 呆れ 右")
    voice "ch20.4_g_002"
    g "Him aside, I've never been rude to a girl.{#ch20_4_095}"
    $ show_sprites("サイト 悲しみ 右")
    voice "ch20.4_s_049"
    s "Good grief. So who were you hitting on this time?{#ch20_4_096}"
    $ show_sprites("モンモランシー 呆れ ポーズＢ")
    voice "ch20.4_m_004"
    m "Tiffania. Really, what's so good about her……{#ch20_4_097}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch20.4_s_050"
    s "That is……{#ch20_4_098}"

    menu:
        "Her big breasts{#ch20_4_c10}":
            $ show_sprites("サイト 照れ")
            voice "ch20.4_s_051"
            s "After all, her big breasts, I guess.{#ch20_4_099}"
            $ update_sympathy(-10, char_key="tiffania")
            $ tndl(60)
            $ show_sprites("ギーシュ 照れ 左")
            voice "ch20.4_g_003"
            g "It's not just that. That loveliness is also an irresistible charm.{#ch20_4_100}"
            jump ch20_4_0248_join
        "Her cute side{#ch20_4_c11}":
            $ show_sprites("サイト 笑い")
            voice "ch20.4_s_052"
            s "Tifa is cute, after all. Unlike Montmon, she doesn't get angry.{#ch20_4_101}"
            $ show_sprites("ギーシュ 平常 ポーズＢ 左")
            voice "ch20.4_g_004"
            g "That's true.{#ch20_4_102}"
            jump ch20_4_0248_join
        "All of it{#ch20_4_c12}":
            $ show_sprites("サイト 笑い")
            voice "ch20.4_s_053"
            s "All of it, frankly.{#ch20_4_103}"
            $ update_sympathy(10, char_key="tiffania")
            $ tndl(-100)
            $ show_sprites("ギーシュ 平常 左")
            voice "ch20.4_g_005"
            g "Hmm, that's quite a difficult problem. I don't deny she has many charms, but.{#ch20_4_104}"
            $ show_sprites("モンモランシー ポーズＡ 中央 怒り")
            voice "ch20.4_m_005"
            m "What did you say?{#ch20_4_105}"
            $ show_sprites("モンモランシー 左")
            $ show_sprites("ギーシュ ポーズＡ 悲しみ 右")
            voice "ch20.4_g_006"
            g "Th-that was just talking about Tiffania's charm, I wasn't saying you have none……{#ch20_4_106}"
            th "Idiot, that makes it worse!{#ch20_4_t015}"
            voice "ch20.4_m_006"
            m "You're saying I have no charm?{#ch20_4_107}"
            $ show_sprites("ギーシュ ポーズＢ")
            voice "ch20.4_g_007"
            g "Saito, did you come here to stir things up? You could help a little.{#ch20_4_108}"
            $ show_sprites("サイト 怒り ポーズＢ 左")
            voice "ch20.4_s_054"
            s "Don't drag me into this. That wasn't my fault, was it?{#ch20_4_109}"
            $ show_sprites("モンモランシー 怒り ポーズＢ 左")
            voice "ch20.4_m_007"
            m "Fu, fufufu…… if it's come to this, I'll thoroughly teach these pitiful men about my charm.{#ch20_4_110}"
            $ show_sprites("サイト ポーズＡ 呆れ 中央")
            th "Th-this calls for strategic retreat. Farewell, Guiche. I'll never forget you.{#ch20_4_t016}"
            $ show_sprites("モンモランシー ポーズＡ 左")
            $ show_sprites("ギーシュ ポーズＡ 悲しみ 右")
            voice "ch20.4_g_008"
            g "Ahh. Saito, where are you going, leaving me behind?{#ch20_4_111}"
            $ show_sprites("モンモランシー ポーズＢ 笑い")
            voice "ch20.4_m_008"
            m "Oh my, your companion seems clever. Now, Guiche. I'll teach you thoroughly, from one to ten.{#ch20_4_112}"
            $ fade_fx("BGA30A", type="cg")
            stop sound
            play sound "seb17"
            $ fade_fx("stage")
            $ shake_fx()
            $ fade_fx("stage")
            voice "ch20.4_g_009"
            g "Gyaa!!{#ch20_4_113}"
            th "……. What a death cry. Montmon is serious today……{#ch20_4_t017}"
            th "Can't be helped, I'll go somewhere else too.{#ch20_4_t018}"

    label ch20_4_0248_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    return  # sprite_choice target returns to the hub (scene 0248, M03)

    # ============================ SCENE 0249 ============================
    label scene0249_ch20_4:
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb21"
    $ show_sprites("サイト 基本服 ポーズＡ 中央 悲しみ")
    voice "ch20.4_s_055"
    s "Louise~ if you're here, answer me~?{#ch20_4_114}"
    th "Maybe she's hiding somewhere? If she's hiding……{#ch20_4_t019}"

    menu:
        "Behind the bookshelf{#ch20_4_c13}":
            $ show_sprites("サイト ポーズＢ")
            th "Hiding behind the bookshelf or something.{#ch20_4_t020}"
            $ show_sprites("サイト ポーズＡ 呆れ")
            th "There, Louise! ……No, she's not, is she……{#ch20_4_t021}"
            jump ch20_4_0249_join
        "Between the books{#ch20_4_c14}":
            $ show_sprites("サイト ポーズＢ")
            th "Stuck between books!{#ch20_4_t022}"
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-60)
            $ show_sprites("サイト ポーズＡ 呆れ")
            th "That can't be. Louise couldn't fit between books.{#ch20_4_t023}"
            jump ch20_4_0249_join
        "The ceiling{#ch20_4_c15}":
            $ show_sprites("サイト ポーズＢ")
            th "Sharply, she's sticking to the ceiling to surprise me!{#ch20_4_t024}"
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            $ show_sprites("サイト ポーズＡ 呆れ")
            th "Wait, why is Louise imitating a ninja.{#ch20_4_t025}"
            th "Seems she's not here. Let's go look elsewhere.{#ch20_4_t026}"

    label ch20_4_0249_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    return  # sprite_choice target returns to the hub (scene 0249, M04)

    # ============================ SCENE 0250 ============================
    label scene0250_ch20_4:
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb21"
    $ show_sprites("サイト 基本服 ポーズＡ 中央 悲しみ")
    th "I came up to the second floor, but…… I don't see her.{#ch20_4_t027}"
    $ show_sprites("サイト ポーズＢ")
    th "Could it be, that Louise……{#ch20_4_t028}"

    menu:
        "She's tired and sleeping{#ch20_4_c16}":
            th "Maybe she's tired and sleeping somewhere?{#ch20_4_t029}"
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            $ show_sprites("サイト 平常")
            voice "ch20.4_s_056"
            s "Hey~ Louise~. If you sleep around here you'll catch a cold~.{#ch20_4_115}"
            $ show_sprites("サイト ポーズＡ 悲しみ")
            th "No answer. I guess she's really not here.{#ch20_4_t030}"
            jump ch20_4_0250_join
        "She got angry and went home{#ch20_4_c17}":
            $ show_sprites("サイト 怒り ポーズＢ")
            th "Could she have gotten angry and gone back to the academy? If so, it makes sense she's not here!{#ch20_4_t031}"
            $ show_sprites("サイト ポーズＡ 呆れ")
            th "……No, that can't be.{#ch20_4_t032}"
            $ show_sprites("サイト 悲しみ")
            th "She was ordered by the Princess. Louise wouldn't just abandon it and go home.{#ch20_4_t033}"
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            jump ch20_4_0250_join
        "She's playing hide-and-seek{#ch20_4_c18}":
            $ show_sprites("サイト ポーズＢ")
            th "Could it be she thinks she's playing hide-and-seek?{#ch20_4_t034}"
            $ show_sprites("サイト ポーズＡ 悲しみ")
            th "No, that can't be. We're not here to play.{#ch20_4_t035}"
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-60)
            th "Hmm, she's not here either it seems. Let's look elsewhere.{#ch20_4_t036}"

    label ch20_4_0250_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    return  # sprite_choice target returns to the hub (scene 0250, M05; scenes 0251/0252 in script-ch20_5.rpy)
