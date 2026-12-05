# ============================================================
# Chapter 20, part 1 — script-ch20_1.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_20_scenes0229-0252.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_20_scenes0229-0252.txt
# Chapter 20 = source chapter_20 (scenes 0229..0252, 24 scenes, 517 voices total).
# Part 1 = scenes 0229 + 0230 + 0231 + 0232 + 0233 = 15+26+42+22+16 = 121 voices.
# 20_1 = 0229-0233 (121), 20_2 = 0234-0239 (113), 20_3 = 0240-0243 (136),
# 20_4 = 0244-0250 (115), 20_5 = 0251-0252 (32); 121+113+136+115+32 = 517.
# label ch20_1; `jump ch20_2` (PROVISIONAL).
# K=171 title overlay 『おわりのはじまり』 -> "The End of the Beginning" PROVISIONAL; repeats not ported.
# Sympathy exact per events_full (clamps NOT separate, RECONCILE):
#   0229 start `f.tundere=245` direct SET -> renpy.store.zero_tundele = 245 (PROVISIONAL).
#   0231 menu: *sel1_1 riz+10+tndl+80; *sel1_2 none; *sel1_3 riz-10+tndl-80.
#   【条件分岐】sf.clear_game == 1 && sf.tundere_system == 1 -> PROVISIONAL menu with the
#   10-voice ツンデレシステム explanation (both branches preserved; flags unported).
# Moves/speakers: df=Derflinger, co=Colbert, os=Osmond (registered, names per dictionary).
# 【移動】0233 ルイズの部屋/食堂/図書室/中庭 -> scene 245/246/247/248 -> sprite_choice
#   (targets scene0245..0248_ch20_4 in later part; moveinit/move NOT ported).
# [MOVIE movie(0)] 0229 not ported (no video file). Symbolic sprites/BG/CG/BGM/SE PROVISIONAL.
# ============================================================

label ch20_1:
    call overlay_screen("title", "The End of the Beginning{#ch20_1_title}") from _call_overlay_screen_171

    # ============================ SCENE 0229 ============================
    $ renpy.store.zero_tundele = 245  # [eval exp="f.tundere=245"]: direct SET (PROVISIONAL)
    $ fade_fx("flblack", hide=True)
    stop sound
    play sound "seb17"
    $ fade_fx("stage")
    $ shake_fx()
    $ fade_fx("stage")
    stop music fadeout 0.0
    play music "bgm28"
    voice "ch20.1_l_001"
    l "You, a mere familiar, were flirting with the maid again, weren't you? I was watching from the window!{#ch20_1_001}"
    $ fade_fx("ev51", type="cg")
    voice "ch20.1_s_001"
    s "N-no, wait. I was just being taught how to do laundry by Siesta.{#ch20_1_002}"
    voice "ch20.1_s_002"
    s "Look, that fabric is really easy to damage, right?{#ch20_1_003}"
    voice "ch20.1_s_003"
    s "So while I was worrying about it, Siesta taught me how to hand-wash it. See, it's just ordinary work talk, right?{#ch20_1_004}"
    voice "ch20.1_l_002"
    l "Yes, that would have been fine, wouldn't it. So why were you and Siesta holding hands the whole time?{#ch20_1_005}"
    voice "ch20.1_s_004"
    s "Eh, no, I mean, because Siesta said 'please touch my hands' so she could teach me the feel of hand-washing.{#ch20_1_006}"
    voice "ch20.1_l_003"
    l "Hmm.{#ch20_1_007}"
    voice "ch20.1_s_005"
    s "Ah, no, look, it's in the scope of work.{#ch20_1_008}"
    $ dissolve_fx("ev51a", type="cg")
    voice "ch20.1_l_004"
    l "So you were holding hands the whole time between laundry, and even gazing into each other's eyes.{#ch20_1_009}"
    voice "ch20.1_l_005"
    l "You managed to flirt that much right in front of your master.{#ch20_1_010}"
    voice "ch20.1_s_006"
    s "No, you really watched that closely… I mean, that's also in the scope of work……{#ch20_1_011}"
    $ fade_fx("ev51", type="cg")
    voice "ch20.1_l_006"
    l "Are you prepared!{#ch20_1_012}"
    voice "ch20.1_s_007"
    s "W-wait a moment. Listen to me! Don't you think suddenly using magic is weird!!{#ch20_1_013}"
    voice "ch20.1_l_007"
    l "No arguments. Accept your punishment! Y-y-you stupid doggggg!{#ch20_1_014}"
    $ fade_fx("BGA30A", type="cg")
    stop sound
    play sound "seb17"
    $ fade_fx("stage")
    $ shake_fx()
    $ fade_fx("stage")
    voice "ch20.1_s_008"
    s "Gyahhhhh!{#ch20_1_015}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    # [MOVIE movie(0)] not ported (no video file) — PROVISIONAL, see report.

    # ============================ SCENE 0230 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb02"
    $ show_sprites("ルイズ 基本服 平常 ポーズＡ 呆れ 左")
    $ show_sprites("サイト 基本服 呆れ ポーズＢ 右")
    voice "ch20.1_l_008"
    l "Really, you never let your guard down.{#ch20_1_016}"
    voice "ch20.1_s_009"
    s "That's why I'm saying it's a misunderstanding……{#ch20_1_017}"
    $ show_sprites(None)
    $ show_sprites("デルフリンガー 基本服 平常 ポーズＡ 中央")
    voice "ch20.1_df_001"
    df "Partner, give it up. It's always like this, isn't it. I don't really get the situation though.{#ch20_1_018}"
    stop sound
    play sound "seb35"
    $ show_sprites(None)
    $ show_sprites("キュルケ 基本服 平常 ポーズＡ 中央")
    voice "ch20.1_k_001"
    k "Darling! You got done in by Louise again?{#ch20_1_019}"
    $ show_sprites("キュルケ 照れ ポーズＢ")
    voice "ch20.1_k_002"
    k "Aahn, I want to heal you right now.{#ch20_1_020}"
    $ show_sprites(None)
    $ show_sprites("キュルケ 左")
    $ show_sprites("タバサ 基本服 平常 ポーズＡ 右")
    voice "ch20.1_t_001"
    t "You reap what you sow.{#ch20_1_021}"
    $ show_sprites("ギーシュ 基本服 ポーズＡ 呆れ 左")
    voice "ch20.1_g_001"
    g "Good grief, another commotion? As always, I can't bear to look at your pathetic state.{#ch20_1_022}"
    $ show_sprites("モンモランシー 基本服 ポーズＡ 呆れ 右")
    voice "ch20.1_m_001"
    m "Really, you two never get boring, every day.{#ch20_1_023}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 基本服 中央 ポーズＢ 悲しみ")
    voice "ch20.1_si_001"
    si "Saito-san!? My, what a terrible state you're in……{#ch20_1_024}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 左")
    $ show_sprites("ルイズ 怒り ポーズＢ 右")
    voice "ch20.1_l_009"
    l "Hey! Don't cling to someone's familiar in the confusion!{#ch20_1_025}"
    voice "ch20.1_l_010"
    l "First of all, you were messing with my familiar earlier too!{#ch20_1_026}"
    $ show_sprites("シエスタ ポーズＡ 怒り")
    voice "ch20.1_si_002"
    si "That's not true. Besides, I'm only nursing Saito-san right now.{#ch20_1_027}"
    $ fade_fx("EX_EX00", type="cg")
    th "Ah, this soft feeling is Siesta's chest……{#ch20_1_t001}"
    voice "ch20.1_si_003"
    si "Please look, Miss Vallière. Saito-san really does prefer big breasts.{#ch20_1_028}"
    $ fade_fx("flblack")
    $ show_sprites("シエスタ 照れ ポーズＢ 左")
    $ show_sprites("ルイズ 戦闘用 右")
    voice "ch20.1_l_011"
    l "Heeh…… you've got some nerve. Just scolded, and now angering master even more……{#ch20_1_029}"
    th "Uh-oh! Two in a row today! Am I spinning out!{#ch20_1_t002}"
    $ show_sprites("キュルケ ポーズＡ 呆れ 左")
    voice "ch20.1_k_003"
    k "Oh, Louise, calm down. Darling is just being honest with his heart.{#ch20_1_030}"
    $ fade_fx("ev78", type="cg")
    voice "ch20.1_k_004"
    k "Liking big breasts is only natural for a normal boy.{#ch20_1_031}"
    voice "ch20.1_k_005"
    k "Of course, there seem to be people with the special taste of liking small ones, though……{#ch20_1_032}"
    $ fade_fx("flblack")
    $ show_sprites("キュルケ ポーズＢ 笑い 左")
    $ show_sprites("ルイズ ポーズＢ 右")
    voice "ch20.1_l_012"
    l "Uguuuuu…{#ch20_1_033}"
    th "Please don't anger Louise any more. Once we're back in the room, I'll vanish into nothing.{#ch20_1_t003}"
    $ show_sprites(None)
    $ show_sprites("コルベール 基本服 ポーズＡ 中央 怒り")
    voice "ch20.1_co_001"
    co "Miss Vallière. Put away your wand. Everyone gathered, what's the commotion this time?{#ch20_1_034}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 悲しみ 右")
    $ show_sprites("キュルケ 悲しみ 左")
    voice "ch20.1_l_013"
    l "Ah, Mr. Colbert! That is, um……{#ch20_1_035}"
    th "As expected of Professor Colbert! He shows up at just the right moment.{#ch20_1_t004}"
    $ show_sprites("コルベール 左")
    voice "ch20.1_co_002"
    co "I won't ask for the reason. If you wave your wand so easily, you'll become someone who just brandishes power.{#ch20_1_036}"
    voice "ch20.1_l_014"
    l "Yes……{#ch20_1_037}"
    $ show_sprites("コルベール 平常")
    voice "ch20.1_co_003"
    co "Well, if you understand, that's fine. More importantly, Miss Vallière, and Saito-kun.{#ch20_1_038}"
    voice "ch20.1_co_004"
    co "The headmaster is calling for you. Please come to the headmaster's office with me right now.{#ch20_1_039}"
    $ show_sprites("サイト ポーズＡ 悲しみ 左")
    voice "ch20.1_l_015"
    l "You mean me and Saito? I wonder what it's about……{#ch20_1_040}"
    voice "ch20.1_s_010"
    s "What could it be? Let's just go for now.{#ch20_1_041}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0231 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm17"
    $ show_sprites("ルイズ 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 ポーズＡ 悲しみ 右")
    th "Louise, Professor Colbert and I decided to head for the headmaster's office.{#ch20_1_t005}"
    voice "ch20.1_s_011"
    s "Could it be about that explosion earlier?{#ch20_1_042}"
    $ show_sprites("コルベール 基本服 ポーズＡ 笑い 左")
    voice "ch20.1_co_005"
    co "Hahaha, I wonder about that? I was only ordered by the headmaster to call for Miss Vallière.{#ch20_1_043}"
    $ show_sprites("コルベール 平常")
    voice "ch20.1_co_006"
    co "Besides, the explosion happened after I was given that order. I think it's probably a different matter.{#ch20_1_044}"
    $ show_sprites("サイト 平常")
    voice "ch20.1_s_012"
    s "I see……. That's a bit of a relief.{#ch20_1_045}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch20.1_s_013"
    s "Ah, but maybe I just don't know yet, and I'll still get scolded…….{#ch20_1_046}"
    $ show_sprites("ルイズ 怒り ポーズＢ 左")
    voice "ch20.1_l_016"
    l "Hey, what's with that look? It's as if I'm the one at fault.{#ch20_1_047}"
    voice "ch20.1_e_001"
    e "Then who exactly is at fault, I wonder? Little Louise.{#ch20_1_048}"
    stop music fadeout 0.5
    $ show_sprites(None)
    $ show_sprites("エレオノール 基本服 平常 ポーズＡ 右")
    $ show_sprites("カトレア 基本服 平常 ポーズＡ 左")
    stop music fadeout 0.0
    play music "bgmb11"
    voice "ch20.1_l_017"
    l "That voice is, no way, big sis…… ow ow ow ow!{#ch20_1_049}"
    voice "ch20.1_s_014"
    s "Louise's big sister!?{#ch20_1_050}"
    voice "ch20.1_c_001"
    c "My, hello, Saito-san.{#ch20_1_051}"
    voice "ch20.1_s_015"
    s "Ah, um…… hello.{#ch20_1_052}"
    th "Cattleya-san and Éléonore-san are Louise's big sisters.{#ch20_1_t006}"
    th "They're here as special lecturers at this magic academy.{#ch20_1_t007}"
    th "Cattleya-san is as easygoing as ever. Compared to her, Éléonore-san is……{#ch20_1_t008}"
    $ fade_fx("ev05b", type="cg")
    voice "ch20.1_e_002"
    e "Causing an explosion in the dormitory, and then saying you're not at fault — is that what this mouth is for?{#ch20_1_053}"
    $ dissolve_fx("ev05a", type="cg")
    voice "ch20.1_l_018"
    l "Ow ow ow! I'm shorry! Forgive me~!{#ch20_1_054}"
    $ fade_fx("ev05", type="cg")
    th "Whoa, that looks painful. What should I do, should I help her?{#ch20_1_t009}"

    menu:
        "Try to help her, just in case{#ch20_1_c01}":
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch20.1_s_016"
            s "Um, big sister? Could you let it go at that?{#ch20_1_055}"
            $ fade_fx("ev05b", type="cg")
            voice "ch20.1_e_003"
            e "Saito. It seems our Louise has punished you quite a lot……{#ch20_1_056}"
            voice "ch20.1_e_004"
            e "On my sister's behalf, I'll ask: how much more punishment until you'll listen……{#ch20_1_057}"
            th "It's no use. If I butt in any more, I'll be the one done for!!{#ch20_1_t010}"
            jump ch20_1_0231_join
        "Actually, let's not{#ch20_1_c02}":
            th "I knew it, let's not. She's not the kind of big sister who'd listen to me.{#ch20_1_t011}"
            th "For now, hang in there, Louise!{#ch20_1_t012}"
            jump ch20_1_0231_join
        "Let's watch a bit longer{#ch20_1_c03}":
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            th "There's no way she'd listen to me. Maybe she'll calm down if I wait a bit longer……{#ch20_1_t013}"
            th "For now, endure it, Louise!{#ch20_1_t014}"

    label ch20_1_0231_join:
    # 【条件分岐】sf.clear_game == 1 && sf.tundere_system == 1 -> scene 231
    # PROVISIONAL: the two PS2 system flags are not ported; both branches are offered as a menu
    # (like ch16_3's conditional menu) so the canonical explanation stays reachable.
    th "『Tsundere System 3rd STRIKE』 explanation. Do you want to hear it?{#ch20_1_tsun_q}"
    menu:
        "Yes{#ch20_1_tsun_yes}":
            $ flash_fx()
            $ fade_fx("BGB08a", new_music="bgmb30", hide=True)
            $ show_sprites("ルイズ 学生服 平常 ポーズＡ 右")
            voice "ch20.1_l_019"
            l "I'll explain the Tsundere System.{#ch20_1_058}"
            $ show_sprites("ルイズ ポーズＡ 悲しみ")
            voice "ch20.1_l_020"
            l "If you anger me or flirt with other girls, the tsundere meter goes down.{#ch20_1_059}"
            $ show_sprites("ルイズ 平常 ポーズＢ")
            voice "ch20.1_l_021"
            l "On the contrary, if you please me, I'll forgive you a little. But cheating is absolutely unforgivable.{#ch20_1_060}"
            $ show_sprites("ルイズ 呆れ ポーズＢ")
            voice "ch20.1_l_022"
            l "The ranks are four levels: human, dog, mole, microbe. W-well, it's a fitting rank for a familiar like you!{#ch20_1_061}"
            voice "ch20.1_l_023"
            l "And when a chapter ends and you're at microbe rank……{#ch20_1_062}"
            $ show_sprites("ルイズ 怒り ポーズＢ")
            voice "ch20.1_l_024"
            l "W-well…… master herself will punish you, so prepare yourself!{#ch20_1_063}"
            $ show_sprites("ルイズ ポーズＡ 怒り")
            voice "ch20.1_l_025"
            l "Naturally, the more times you're punished, the more disadvantages will occur, so don't anger me!{#ch20_1_064}"
            $ show_sprites("ルイズ 照れ ポーズＡ")
            voice "ch20.1_l_026"
            l "I-it's not like I need to get angry no matter what Saito does, though……{#ch20_1_065}"
            $ show_sprites("ルイズ 照れ ポーズＢ")
            voice "ch20.1_l_027"
            l "That's right! The punishment to discipline an unserious familiar, yes, it's punishment!{#ch20_1_066}"
            $ show_sprites("ルイズ 怒り ポーズＢ")
            voice "ch20.1_l_028"
            l "So just look properly at your master! Understood!{#ch20_1_067}"
            $ flash_fx()
            $ fade_fx("flblack", hide=True)
            # source `sf.tundere_system = 1` not ported (system does not exist in remaster) PROVISIONAL
        "No{#ch20_1_tsun_no}":
            pass

    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb11"
    $ show_sprites("コルベール 基本服 ポーズＡ 笑い 右")
    $ show_sprites("カトレア 基本服 平常 ポーズＡ 左")
    voice "ch20.1_co_007"
    co "Well, well, Miss Éléonore. How about leaving it at that for today?{#ch20_1_068}"
    voice "ch20.1_c_002"
    c "Big sister. Louise seems to be reflecting too. Right?{#ch20_1_069}"
    $ show_sprites("エレオノール 平常 右")
    voice "ch20.1_e_005"
    e "Honestly, it can't be helped. You two are too soft.{#ch20_1_070}"
    voice "ch20.1_e_006"
    e "Listen, Louise. If you do it again…… you know what I mean?{#ch20_1_071}"
    $ show_sprites("ルイズ 基本服 平常 ポーズＡ 左")
    voice "ch20.1_l_029"
    l "Y-yes, big sister!{#ch20_1_072}"
    th "In front of her big sister, even Louise is obedient. If only she were always this quiet.{#ch20_1_t015}"
    $ show_sprites("コルベール 平常 左")
    voice "ch20.1_co_008"
    co "Then, Miss Éléonore, Miss Cattleya.{#ch20_1_073}"
    voice "ch20.1_co_009"
    co "We've been called by the headmaster, so we'll excuse ourselves.{#ch20_1_074}"
    $ show_sprites("エレオノール 呆れ")
    voice "ch20.1_e_007"
    e "By the headmaster? Is Louise in some trouble again?{#ch20_1_075}"
    voice "ch20.1_co_010"
    co "Who knows……. I haven't heard the details, so I can't say.{#ch20_1_076}"
    $ show_sprites("カトレア 左")
    voice "ch20.1_c_003"
    c "We'll find out if we ask the headmaster later. Then let's go, big sister.{#ch20_1_077}"
    voice "ch20.1_e_008"
    e "Yes. Then excuse us.{#ch20_1_078}"
    stop music fadeout 0.5
    $ show_sprites(None)
    $ show_sprites("コルベール 左")
    $ show_sprites("サイト 呆れ ポーズＢ 右")
    stop music fadeout 0.0
    play music "bgm17"
    voice "ch20.1_s_017"
    s "Uheh……. As scary as ever.{#ch20_1_079}"
    voice "ch20.1_co_011"
    co "Saito-kun, it's not good to talk that way about women.{#ch20_1_080}"
    $ show_sprites("サイト 悲しみ")
    voice "ch20.1_s_018"
    s "Y-yes. Sorry.{#ch20_1_081}"
    voice "ch20.1_co_012"
    co "Now, let's pull ourselves together and head to the headmaster's room.{#ch20_1_082}"
    $ show_sprites("ルイズ 平常 ポーズＡ 右")
    voice "ch20.1_l_030"
    l "Yes. Mr. Colbert.{#ch20_1_083}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0232 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm30"
    stop sound
    play sound "seb11"
    stop sound
    play sound "seb12"
    stop sound
    play sound "seb13"
    $ show_sprites("ルイズ 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 平常 ポーズＡ 右")
    voice "ch20.1_l_031"
    l "Excuse me.{#ch20_1_084}"
    voice "ch20.1_s_019"
    s "Excuse me.{#ch20_1_085}"
    $ show_sprites(None)
    $ show_sprites("オスマン 基本服 平常 ポーズＡ 左")
    $ show_sprites("コルベール 基本服 平常 ポーズＡ 右")
    voice "ch20.1_os_001"
    os "Ho ho ho, you two have come. Mr. Colbert, sorry to send you running as a messenger.{#ch20_1_086}"
    voice "ch20.1_co_013"
    co "No, please don't worry about it.{#ch20_1_087}"
    th "The man with this beard is Headmaster Osmond. He's the most important person in this academy.{#ch20_1_t016}"
    $ show_sprites("オスマン 笑い")
    voice "ch20.1_os_002"
    os "It's not that I'm hard of hearing, you know. From now on, it's fine if you don't cause such a big explosion, alright?{#ch20_1_088}"
    $ show_sprites("ルイズ 呆れ 右")
    voice "ch20.1_l_032"
    l "Y-yes! ……I'm sorry……{#ch20_1_089}"
    $ show_sprites("オスマン 平常")
    voice "ch20.1_os_003"
    os "Repairing the dormitory isn't easy either. Please moderate it somewhat.{#ch20_1_090}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch20.1_l_033"
    l "I'm terribly sorry…… I'll be careful from now on.{#ch20_1_091}"
    $ show_sprites("サイト ポーズＢ 悲しみ 右")
    voice "ch20.1_s_020"
    s "Um…… could it be that you called us here just to say that?{#ch20_1_092}"
    $ show_sprites("オスマン 笑い")
    voice "ch20.1_os_004"
    os "Ho ho ho ho ho. As if I'd call you over for an everyday sight.{#ch20_1_093}"
    $ show_sprites("ルイズ 平常 ポーズＢ 右")
    voice "ch20.1_l_034"
    l "So there's a different main topic?{#ch20_1_094}"
    $ show_sprites("オスマン 平常")
    voice "ch20.1_os_005"
    os "Of course. Actually, there was a message from Her Majesty the Queen. She wants the two of you to go to the capital.{#ch20_1_095}"
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch20.1_l_035"
    l "From Her Majesty? Could it be another war……{#ch20_1_096}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 中央 疑念")
    th "I'm glad I can meet the Princess, but honestly I'm not happy to get dragged into trouble.{#ch20_1_t017}"
    th "But Louise will gladly go, I'm sure.{#ch20_1_t018}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 右")
    $ show_sprites("オスマン 呆れ 左")
    voice "ch20.1_os_006"
    os "Hmm, I wonder about that. Anyway, it seems an urgent matter. Could you prepare at once and head to the capital?{#ch20_1_097}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch20.1_l_036"
    l "Understood. If Her Majesty desires my power, I have no reason to refuse.{#ch20_1_098}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch20.1_l_037"
    l "I'll head there at once.{#ch20_1_099}"
    voice "ch20.1_os_007"
    os "Mm, please do.{#ch20_1_100}"
    $ show_sprites("コルベール 平常 左")
    voice "ch20.1_co_014"
    co "Saito-kun, please take care of Miss Vallière.{#ch20_1_101}"
    $ show_sprites("サイト ポーズＢ 笑い 右")
    voice "ch20.1_s_021"
    s "I know. I'll definitely protect Louise.{#ch20_1_102}"
    $ show_sprites("オスマン 笑い 左")
    voice "ch20.1_os_008"
    os "Mm, good. The carriage will be prepared by the academy. Please wait in the courtyard.{#ch20_1_103}"
    $ show_sprites("ルイズ 平常 右")
    voice "ch20.1_l_038"
    l "Understood. Then we'll excuse ourselves.{#ch20_1_104}"
    $ show_sprites("オスマン 平常")
    voice "ch20.1_os_009"
    os "Mm, I'm counting on you.{#ch20_1_105}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0233 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm17"
    $ show_sprites("ルイズ 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 平常 ポーズＡ 右")
    voice "ch20.1_l_039"
    l "Then, everyone, gather in the courtyard when you're ready. Is that fine?{#ch20_1_106}"
    voice "ch20.1_s_022"
    s "Got it. I just have to bring Derf, after all.{#ch20_1_107}"
    $ show_sprites("デルフリンガー 基本服 ポーズＡ 笑い 左")
    voice "ch20.1_df_002"
    df "Yeah.{#ch20_1_108}"
    $ show_sprites("ルイズ ポーズＢ 左")
    voice "ch20.1_l_040"
    l "I see. Then go to the courtyard first. I'll get my change of clothes ready.{#ch20_1_109}"
    voice "ch20.1_s_023"
    s "I'll do that. Leave it to me.{#ch20_1_110}"
    $ show_sprites("ルイズ 照れ")
    voice "ch20.1_l_041"
    l "I-it's fine! I can do that much alone!{#ch20_1_111}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch20.1_s_024"
    s "Huh? Why are you angry?{#ch20_1_112}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch20.1_l_042"
    l "I'm not angry! Just hurry up and get out!{#ch20_1_113}"
    stop sound
    play sound "seb12"
    $ fade_fx("flblack")
    $ show_sprites(None)
    stop sound
    play sound "seb13"
    $ show_sprites("デルフリンガー 平常 左")
    $ show_sprites("サイト ポーズＡ 悲しみ 右")
    voice "ch20.1_s_025"
    s "Whoa! What's going on……{#ch20_1_114}"
    voice "ch20.1_df_003"
    df "Maybe she's embarrassed about you seeing her underwear or something?{#ch20_1_115}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch20.1_s_026"
    s "Why would that be. I always do her laundry, don't I…… pff!{#ch20_1_116}"
    stop sound
    play sound "seb28"
    voice "ch20.1_l_043"
    l "Shut up! Stay somewhere else until I'm ready!{#ch20_1_117}"
    voice "ch20.1_l_044"
    l "Also, don't blab about it elsewhere. It's the Princess's business, so we're going in secret! Understood!!{#ch20_1_118}"
    $ show_sprites("サイト ポーズＡ 疑念")
    voice "ch20.1_s_027"
    s "Yeah yeah……{#ch20_1_119}"
    $ show_sprites("デルフリンガー 悲しみ")
    voice "ch20.1_df_004"
    df "Good grief, she's in quite a foul mood.{#ch20_1_120}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch20.1_s_028"
    s "Preparations will take a while, after all. Let me wander around a bit.{#ch20_1_121}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    # 【移動】ルイズの部屋/食堂/図書室/中庭 -> scene 245/246/247/248 (later part); moveinit/move NOT ported
    $ sprite_choice([
        {"text": "Louise's room", "target": "scene0245_ch20_4"},  # ルイズの部屋 -> scene 245
        {"text": "Dining hall", "target": "scene0246_ch20_4"},    # 食堂 -> scene 246
        {"text": "Library", "target": "scene0247_ch20_4"},        # 図書室 -> scene 247
        {"text": "Courtyard", "target": "scene0248_ch20_4"},      # 中庭 -> scene 248
    ])
    jump ch20_2
