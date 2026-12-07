# ============================================================
# Chapter 25, part 2 - script-ch25_2.rpy
# JA canon: chapter_25_scenes0278-0285.txt, scenes 0281-0285 = 34+9+1+26+29 = 99 voices.
# label ch25_2; return (end of chapter). JA verbatim from events_full.
# Sympathy: 0285 sel1_1 riz+10+tndl+80, sel1_2 riz-10+tndl-80, sel1_3 none.

label ch25_2:

    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb18"
    $ show_sprites("сайт_base_sad_poseA_center")
    voice "ch25.2_s_001"
    s "Ah, but if so, I'll have to borrow another blanket......{#ch25_2_001}"
    $ fade_fx("flblack")
    stop sound
    play sound "seb13"
    $ show_sprites("сиеста_anger_poseA_center")
    play music "bgm28"
    voice "ch25.2_si_001"
    si "Sai~to~sa~n!{#ch25_2_002}"
    $ show_sprites("сиеста_left")
    $ show_sprites("сайт_right")
    voice "ch25.2_s_002"
    s "Uwah! Siesta!?{#ch25_2_003}"
    voice "ch25.2_si_002"
    si "What's the meaning of this? Today I heard Miss Tabitha will sleep in Saito's room with him......{#ch25_2_004}"
    voice "ch25.2_s_003"
    s "Wh-where did you get that information......{#ch25_2_005}"
    $ show_sprites("сиеста_hide")
    $ show_sprites("кирке_poseA_left")
    voice "ch25.2_k_001"
    k "Just now, Irukukuu there was in such high spirits, so I caught her and asked.{#ch25_2_006}"
    $ show_sprites("кирке_laugh_poseB")
    voice "ch25.2_k_002"
    k "Ufuhn. Even between friends, jumping ahead is unforgivable.{#ch25_2_007}"
    th "That ever-smiling little Irukukuu girl......{#ch25_2_t001}"
    $ show_sprites("кирке_hide")
    $ show_sprites("сиеста_left")
    voice "ch25.2_si_003"
    si "Saito!{#ch25_2_008}"
    $ show_sprites("сайт_smile")
    voice "ch25.2_s_004"
    s "Yes!{#ch25_2_009}"
    $ show_sprites("сиеста_smile")
    voice "ch25.2_si_004"
    si "Actually, due to circumstances, we've ended up with no place to sleep.{#ch25_2_010}"
    $ show_sprites("сайт_dumbfound")
    voice "ch25.2_s_005"
    s "Huh?{#ch25_2_011}"
    $ show_sprites("сиеста_anger")
    voice "ch25.2_si_005"
    si "So tonight, please let us stay here!{#ch25_2_012}"
    $ show_sprites("сиеста_hide")
    $ show_sprites("кирке_shy_poseB_left")
    voice "ch25.2_k_003"
    k "Me too—the bed is hard and I can't sleep! Won't you lend me your darling's bed?{#ch25_2_013}"
    $ show_sprites("сайт_anger_poseB")
    voice "ch25.2_s_006"
    s "Huh!?{#ch25_2_014}"
    voice "ch25.2_s_007"
    s "Ah, b-but, you're guests! Just a moment—yes, coming!{#ch25_2_015}"
    stop sound
    play sound "seb12"
    $ show_sprites("сиеста_hide")
    $ show_sprites("кирке_hide")
    $ show_sprites("тифания_sad_poseA_center")
    voice "ch25.2_tf_001"
    tf "Um, I'm sorry.{#ch25_2_016}"
    $ show_sprites("тифания_left")
    $ show_sprites("сайт_sad_poseA_right")
    voice "ch25.2_s_008"
    s "Tifa? What's wrong?{#ch25_2_017}"
    $ show_sprites("тифания_poseB")
    voice "ch25.2_tf_002"
    tf "Um…… I was supposed to share a room with Siesta today, but……{#ch25_2_018}"
    $ show_sprites("тифания_sad")
    voice "ch25.2_tf_003"
    tf "When I entered the room, it had been shockingly destroyed……{#ch25_2_019}"
    $ show_sprites("сайт_dumbfound")
    voice "ch25.2_s_009"
    s "Destroyed?{#ch25_2_020}"
    $ show_sprites("тифания_hide")
    $ show_sprites("сиеста_smile_left")
    voice "ch25.2_si_006"
    si "What on earth could have happened, I wonder?{#ch25_2_021}"
    $ show_sprites("сайт_suspicious_poseA")
    th "……This maid is serious! What a terrifying maid!{#ch25_2_t002}"
    $ show_sprites("сайт_hide")
    $ show_sprites("кирке_smile_poseA_right")
    voice "ch25.2_k_004"
    k "Hmm. You're good.{#ch25_2_022}"
    $ show_sprites("сиеста_poseB")
    voice "ch25.2_si_007"
    si "Yes, since I'm crossing swords with everyone, I can't remain just a maid.{#ch25_2_023}"
    $ show_sprites("кирке_hide")
    $ show_sprites("табита_suspicious_right")
    voice "ch25.2_t_001"
    t "……{#ch25_2_024}"
    $ show_sprites("табита_hide")
    $ show_sprites("сиеста_suspicious")
    voice "ch25.2_si_008"
    si "……{#ch25_2_025}"
    $ show_sprites("сиеста_smile_poseA")
    voice "ch25.2_si_009"
    si "Let's settle it in a cooking contest!{#ch25_2_026}"
    th "A midnight snack time, right now!{#ch25_2_t003}"
    $ show_sprites("сиеста_hide")
    $ show_sprites("тифания_dumbfound_poseA_left")
    voice "ch25.2_tf_004"
    tf "At least by drawing lots……{#ch25_2_027}"
    $ show_sprites("тифания_hide")
    $ show_sprites("кирке_smile_poseB_right")
    voice "ch25.2_k_005"
    k "How naive. Love is war, you know?{#ch25_2_028}"
    $ show_sprites("кирке_hide")
    $ show_sprites("сайт_sad_poseB_left")
    voice "ch25.2_s_010"
    s "H-hey, everyone, it's about bedtime…… you know?{#ch25_2_029}"
    $ show_sprites("кирке_hide")
    $ show_sprites("сиеста_anger_poseA_right")
    voice "ch25.2_si_010"
    si "Saito, be quiet! This is a woman's battle!{#ch25_2_030}"
    $ show_sprites("сайт_anger_poseA")
    voice "ch25.2_s_011"
    s "Y-yes!{#ch25_2_031}"
    $ fade_fx("flblack")
    th "・　・　・{#ch25_2_t900}"
    $ fade_fx("flblack", hide=True)
    $ show_sprites("сильфид_dumbfound_poseA_center")
    voice "ch25.2_il_001"
    il "……Mmm, right.{#ch25_2_032}"
    $ show_sprites("сильфид_anger_poseB")
    voice "ch25.2_il_002"
    il "Big sister has so many rivals! Irukukuu has to do something about this!{#ch25_2_033}"
    $ show_sprites("сильфид_laugh")
    voice "ch25.2_il_003"
    il "Kyui-kyui!{#ch25_2_034}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb27"
    $ fade_fx("flblack")
    th "So that's how it went—somehow the talk settled down, but yesterday was quite the ordeal......{#ch25_2_t004}"
    th "I nearly ended up doing the backstroke in the River Styx......{#ch25_2_t005}"
    $ show_sprites("ривел_poseB_left")
    $ show_sprites("сайт_sad_poseA_right")
    voice "ch25.2_riv_001"
    riv "Are you ready?{#ch25_2_035}"
    $ show_sprites("сайт_dumbfound")
    voice "ch25.2_s_012"
    s "......Yeah.{#ch25_2_036}"
    th "Rivel's always calm. I can't figure out what she's thinking at all......{#ch25_2_t006}"
    $ show_sprites("ривел_poseA_left")
    $ show_sprites("сайт_hide")
    $ show_sprites("ルイザ_poseA_center")
    voice "ch25.2_riv_002"
    riv "Then choose a book......{#ch25_2_037}"
    voice "ch25.2_l_001"
    l "Ah, um!{#ch25_2_038}"
    $ show_sprites("ルイザ_left")
    $ show_sprites("сайт_sad_poseA_right")
    voice "ch25.2_s_013"
    s "Louise! Shouldn't you be resting!?{#ch25_2_039}"
    $ show_sprites("ルイザ_sad")
    voice "ch25.2_l_002"
    l "I just wanted to see you all off. Everyone—please return safely.{#ch25_2_040}"
    th "(Louise......){#ch25_2_t007}"
    $ show_sprites("сайт_smile")
    voice "ch25.2_s_014"
    s "Leave it to me! I'll definitely bring you back to your old self!{#ch25_2_041}"
    $ show_sprites("ルイザ_hide")
    $ show_sprites("ривел_poseA_left")
    voice "ch25.2_riv_003"
    riv "……Then, are you ready? Please choose a book.{#ch25_2_042}"
    $ show_sprites("сайт_smile")
    voice "ch25.2_s_015"
    s "Yeah.{#ch25_2_043}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb02"
    $ fade_fx("flblack")
    $ show_sprites("ривел_poseA_center")
    voice "ch25.2_riv_004"
    riv "I see, so this time it's this book. Understood. Then everyone, have a good journey tonight......{#ch25_2_044}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb19"
    $ fade_fx("flblack")
    $ show_sprites("сайт_dumbfound_poseA_center")
    voice "ch25.2_s_016"
    s "Phew......{#ch25_2_045}"
    $ show_sprites("сайт_hide")
    $ show_sprites("текстес_laugh_poseA_left")
    $ show_sprites("сайт_right")
    voice "ch25.2_tex_001"
    tex "Good work.{#ch25_2_046}"
    voice "ch25.2_s_017"
    s "Ah, Texte…… Well, we got through again this time.{#ch25_2_047}"
    $ show_sprites("текстес_sad")
    voice "ch25.2_tex_002"
    tex "Already the fifth book. I think it's about time for some change.{#ch25_2_048}"
    $ show_sprites("сайт_anger_poseA")
    voice "ch25.2_s_018"
    s "!!{#ch25_2_049}"
    $ show_sprites("текстес_dumbfound")
    voice "ch25.2_tex_003"
    tex "N-no, I was just speaking of possibilities...... Goodness, what an impatient man......{#ch25_2_050}"
    th "Even just a little…… If Louise remembered me at all......!{#ch25_2_t008}"
    $ fade_fx("flblack")
    stop sound
    play sound "seb13"
    $ show_sprites("сайт_poseA_center")
    voice "ch25.2_s_019"
    s "Louise!{#ch25_2_051}"
    $ show_sprites("сайт_hide")
    $ show_sprites("данприм_poseA_left")
    $ show_sprites("сайт_right")
    voice "ch25.2_unk_001"
    unk "Oh my.{#ch25_2_052}"
    $ show_sprites("сайт_sad_poseB")
    th "What is this guy?!{#ch25_2_t009}"
    $ show_sprites("сайт_anger_poseA")
    voice "ch25.2_s_020"
    s "Who are you?!{#ch25_2_053}"
    $ show_sprites("данприм_laugh")
    voice "ch25.2_unk_002"
    unk "You're back already? That was earlier than I thought.{#ch25_2_054}"
    $ show_sprites("данприм_sad")
    voice "ch25.2_unk_003"
    unk "I wanted to watch Louise's sleeping face a little longer...... What a pity.{#ch25_2_055}"
    $ show_sprites("сайт_anger_poseA")
    stop music fadeout 0.5
    play music "bgm25"
    voice "ch25.2_s_021"
    s "Gh!{#ch25_2_056}"
    $ show_sprites("данприм_smile")
    voice "ch25.2_unk_004"
    unk "Oh, as expected—quick. To close to point-blank in the blink of an eye.{#ch25_2_057}"
    voice "ch25.2_unk_005"
    unk "The name Gandálv isn't for show, it seems.{#ch25_2_058}"
    voice "ch25.2_s_022"
    s "I don't really get it, but—get away from Louise! Right now!{#ch25_2_059}"
    $ show_sprites("данприм_sad")
    voice "ch25.2_unk_006"
    unk "Don't look so frightening. I won't do anything to Louise now.{#ch25_2_060}"
    voice "ch25.2_unk_007"
    unk "Well…… I can only guarantee that much, here and now.{#ch25_2_061}"
    $ show_sprites("сайт_sad")
    voice "ch25.2_s_023"
    s "Who are you……!? Why do you know Louise.{#ch25_2_062}"
    $ show_sprites("данприм_smile")
    voice "ch25.2_unk_008"
    unk "My, my—forgive me. I hadn't introduced myself yet.{#ch25_2_063}"
    voice "ch25.2_unk_009"
    unk "My name is Dampierre. Pleased to make your acquaintance......{#ch25_2_064}"
    $ show_sprites("данприм_hide")
    $ show_sprites("дерфлингер_normal")
    voice "ch25.2_df_001"
    df "Partner…… this guy's no ordinary one! Don't let your guard down! The moment you leave an opening, you're done for!{#ch25_2_065}"
    $ show_sprites("дерфлингер_hide")
    $ show_sprites("данприм_laugh")
    voice "ch25.2_unk_010"
    unk "Hmm. As expected of the legendary intelligence sword. You can tell the difference in power.{#ch25_2_066}"
    voice "ch25.2_unk_011"
    unk "But won't you put your sword away soon? Really, today I just came to observe.{#ch25_2_067}"
    $ show_sprites("данприм_hide")
    $ show_sprites("сайт_anger_poseA")
    voice "ch25.2_s_024"
    s "Don't move!{#ch25_2_068}"
    $ show_sprites("сайт_hide")
    $ show_sprites("данприм_laugh")
    voice "ch25.2_unk_012"
    unk "Well, it seems I've been interrupted, so I'll take my leave for today.{#ch25_2_069}"
    $ show_sprites("данприм_hide")
    stop sound
    play sound "seb13"
    $ show_sprites("сайт_anger_poseA")
    voice "ch25.2_s_025"
    s "Wait!{#ch25_2_070}"
    $ show_sprites("сайт_hide")
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm25"
    $ fade_fx("flblack")
    $ show_sprites("сайт_anger_poseA_center_sword")
    th "Damn it, where did he go?!{#ch25_2_t010}"
    $ show_sprites("сайт_hide")
    $ show_sprites("текстес_laugh_poseA_left")
    $ show_sprites("сайт_right")
    voice "ch25.2_tex_004"
    tex "What's wrong, Saito? You look frightened……{#ch25_2_071}"
    voice "ch25.2_tex_005"
    tex "Weren't you having a sweet time with Lady Louise?{#ch25_2_072}"
    $ show_sprites("сайт_smile")
    voice "ch25.2_s_026"
    s "Did anyone come this way!?{#ch25_2_073}"
    $ show_sprites("текстес_sad")
    voice "ch25.2_tex_006"
    tex "Anyone? I haven't seen anyone but you. Did something happen?{#ch25_2_074}"
    $ show_sprites("сайт_smile")
    voice "ch25.2_s_027"
    s "Yeah. When I went to my room, there was a boy named Dampierre beside Louise.{#ch25_2_075}"
    $ show_sprites("текстес_dumbfound")
    voice "ch25.2_tex_007"
    tex "……Dampierre?{#ch25_2_076}"
    $ show_sprites("сайт_smile")
    voice "ch25.2_s_028"
    s "That's right.{#ch25_2_077}"
    $ show_sprites("текстес_sad")
    voice "ch25.2_tex_008"
    tex "A boy……?{#ch25_2_078}"
    $ show_sprites("сайт_poseB")
    voice "ch25.2_s_029"
    s "Yeah. And he seems to have considerable power. Derf told me so.{#ch25_2_079}"
    $ show_sprites("текстес_smile")
    voice "ch25.2_tex_009"
    tex "That's suspicious. Incidents caused by the Old Books, the master's suspicious behavior, and the appearance of a mysterious boy.{#ch25_2_080}"
    $ show_sprites("сайт_sad_poseA")
    voice "ch25.2_tex_010"
    tex "Could he be the cause of Louise losing her memories?{#ch25_2_081}"
    $ show_sprites("текстес_sad")
    voice "ch25.2_s_030"
    s "Well, with a full course like this, there's nothing to do but suspect.{#ch25_2_082}"
    $ show_sprites("сайт_anger")
    voice "ch25.2_tex_011"
    tex "Damn it, what do we do!?{#ch25_2_083}"
    menu:
        "Search the whole library right now{#ch25_2_c01}":
            $ show_sprites("сайт_anger")
            voice "ch25.2_s_031"
            s "We have to call everyone and search the whole library!{#ch25_2_084}"
            $ show_sprites("текстес_smile")
            voice "ch25.2_s_032"
            s "Stop. Better not to move carelessly.{#ch25_2_085}"
            $ show_sprites("сайт_anger")
            voice "ch25.2_tex_012"
            tex "But!{#ch25_2_086}"
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
        "Back to Louise's side{#ch25_2_c02}":
            $ show_sprites("сайт_anger")
            voice "ch25.2_s_033"
            s "He's going back to Louise's side, isn't he!?{#ch25_2_087}"
            $ show_sprites("текстес_smile")
            voice "ch25.2_s_034"
            s "Today he only came to greet her, didn't he? He seems like a confident sort—I doubt he'd do that.{#ch25_2_088}"
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
        "Who is he?{#ch25_2_c03}":
            $ show_sprites("сайт_anger")
            voice "ch25.2_tex_013"
            tex "Who on earth is he!?{#ch25_2_089}"
            $ show_sprites("текстес_smile")
            voice "ch25.2_s_035"
            s "Who knows.{#ch25_2_090}"
            voice "ch25.2_tex_014"
            tex "Anyway, don't move now. Moving when you don't know your opponent is the most dangerous.{#ch25_2_091}"
            $ show_sprites("сайт_sad")
            voice "ch25.2_tex_015"
            tex "That's true, but!{#ch25_2_092}"
            $ show_sprites("текстес_smile")
            voice "ch25.2_s_036"
            s "I'll look after Lady Louise myself. If we advance the release of the Old Books, there should be movement again.{#ch25_2_093}"
            voice "ch25.2_tex_016"
            tex "For now, information gathering. That's all we can do.{#ch25_2_094}"
            $ show_sprites("сайт_sad")
            voice "ch25.2_tex_017"
            tex "……{#ch25_2_095}"
            voice "ch25.2_s_037"
            s "Anyway, I'll do what I can on my end. Bear with it for a while.{#ch25_2_096}"
            $ show_sprites("сайт_hide")
            $ show_sprites("сайт_dumbfound_poseB_center")
            voice "ch25.2_tex_018"
            tex "……Yeah.{#ch25_2_097}"
            $ show_sprites("сайт_anger")
            voice "ch25.2_s_038"
            s "But I know that, damn it!{#ch25_2_098}"
            $ show_sprites("сайт_hide")
            $ show_sprites("дерфлингер_normal")
            voice "ch25.2_df_002"
            df "I agree with the penguin fellow too. Rather than moving rashly now and missing everything, it's better to prioritize carefully surveying your surroundings.{#ch25_2_099}"
            $ show_sprites("дерфлингер_hide")
            stop music fadeout 1.0
            $ fade_fx("flblack")
    th "I know, but…… damn it!{#ch25_2_t011}"
    $ fade_fx("flblack", hide=True)
    $ fade_fx("flblack")
    $ fade_fx("flblack", hide=True)
    play music "bgmb18"
    $ show_sprites("сайт_sad_poseA_center")
    th "What the hell is going on, damn it!{#ch25_2_t012}"
    $ pause(1.0)
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    return
    label ch25_2_0285_join:
