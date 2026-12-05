# ============================================================
# Chapter 18, part 3 — script-ch18_3.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_18_scenes0216-0227.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_18_scenes0216-0227.txt
# Part 3 = scenes 0223 + 0224 + 0225 + 0226 + 0227 = 34+26+27+24+19 = 130 voices (+ thoughts + choices).
# 18_1 = 0216-0218 (123), 18_2 = 0219-0222 (139), 18_3 = 0223-0227 (130); 123+139+130 = 392.
# label ch18_3. END CHAPTER 18 -> `return` PROVISIONAL (no scene 0228 / no `jump ch19`; E7-safe).
# Sympathy exact per events_full (clamps NOT separate, RECONCILE):
#   0224 start riz+10; menu: *sel1_1 riz+10+tndl+80; *sel1_2 riz-10+tndl-80; *sel1_3 none.
#   0225 start sie+10; menu: *sel1_1 sie+10+tndl-80; *sel1_2 none; *sel1_3 sie-10+tndl+80.
#   0226 start anl+10; menu: *sel1_1 none; *sel1_2 anl-10+tndl+80; *sel1_3 anl+10+tndl-80.
#   0227 menu: *sel1_1 none; *sel1_2 tndl-60; *sel1_3 tndl+60.
# Symbolic sprites/BG/CG/BGM/SE PROVISIONAL; service flags 出/消去 dropped, positions kept.
# `→ next scene` inside a scene = goto *sel_join / source order, not a part boundary.
# ============================================================

label ch18_3:

    # ============================ SCENE 0223 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgma09"
    $ show_sprites("ルイズ メイド服 照れ ポーズＡ 中央")
    voice "ch18.3_l_001"
    l "M-master… I-I am…{#ch18_3_001}"
    voice "ch18.3_s_001"
    s "Yeah, what is it? Try saying it honestly?{#ch18_3_002}"
    th "Our eyes meet. Louise's blushing face comes closer and closer. This is…{#ch18_3_t001}"
    voice "ch18.3_si_001"
    si "N-no, not that!{#ch18_3_003}"
    voice "ch18.3_s_002"
    s "Eh?{#ch18_3_004}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    $ show_sprites(None)
    stop music fadeout 0.0
    play music "bgm28"
    $ fade_fx("stage")
    $ shake_fx()
    $ fade_fx("stage")
    voice "ch18.3_s_003"
    s "Hot hot hot hot!{#ch18_3_005}"
    $ show_sprites("シエスタ 基本服 ポーズＢ 笑い 左")
    $ show_sprites("サイト 貴族服 怒り ポーズＢ 右")
    voice "ch18.3_si_002"
    si "Ah, I spilled soup on master's clothes!{#ch18_3_006}"
    $ show_sprites("シエスタ 基本服 照れ ポーズＡ")
    voice "ch18.3_si_003"
    si "I'm terribly sorry. But now I need punishment too, right!{#ch18_3_007}"
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("ev34", type="cg")
    voice "ch18.3_s_004"
    s "Whoa, Siesta!? Why are you clinging to me!{#ch18_3_008}"
    voice "ch18.3_k_001"
    k "Hey, sneaking ahead is not allowed. Master, punish me too~.{#ch18_3_009}"
    stop sound
    play sound "seb15"
    voice "ch18.3_s_005"
    s "Whoa, Kirche! Your chest, your chest is hitting my face!{#ch18_3_010}"
    voice "ch18.3_si_004"
    si "Mumu, I won't lose either! Saito-sama, if you don't punish me, I won't let go!{#ch18_3_011}"
    $ dissolve_fx("ev34a", type="cg")
    stop sound
    play sound "seb15"
    voice "ch18.3_k_002"
    k "Oh my, I won't let go either, you know? Come on, if you don't punish me quickly, won't you drown in my chest?{#ch18_3_012}"
    $ dissolve_fx("ev34b", type="cg")
    stop sound
    play sound "seb15"
    voice "ch18.3_h_001"
    h "Oh my, that won't do. I must join in too.{#ch18_3_013}"
    stop sound
    play sound "seb15"
    voice "ch18.3_s_006"
    s "Wh-what, even the Princess!? Uwoh, the Princess's chest from the right! And Kirche's chest pressing from the left!{#ch18_3_014}"
    voice "ch18.3_h_002"
    h "Such indecent maids need punishment. Master, will you punish me?{#ch18_3_015}"
    voice "ch18.3_s_007"
    s "There's no way I could punish the Princess!{#ch18_3_016}"
    voice "ch18.3_h_003"
    h "It's all right. In this place that isn't Halkeginia, I won't hold it against you.{#ch18_3_017}"
    voice "ch18.3_h_004"
    h "Besides, I am curious about what punishment from master would be like, you know?{#ch18_3_018}"
    voice "ch18.3_s_008"
    s "Even if you say that…{#ch18_3_019}"
    $ fade_fx("ev34", type="cg")
    voice "ch18.3_si_005"
    si "I-I want master to punish me too! Master, aren't we close?{#ch18_3_020}"
    voice "ch18.3_s_009"
    s "What do you mean close, Siesta! You're a servant and I'm a familiar, we have nothing to do with each other!{#ch18_3_021}"
    $ dissolve_fx("ev34a", type="cg")
    voice "ch18.3_k_003"
    k "Oh my, in that sense I'm perfectly set. After all, we're boyfriend and girlfriend.{#ch18_3_022}"
    voice "ch18.3_s_010"
    s "No, wait. That just now was casually a bombshell statement.{#ch18_3_023}"
    voice "ch18.3_s_011"
    s "Ah, whatever! Louise, help me!{#ch18_3_024}"
    $ dissolve_fx("ev34C", type="cg")
    voice "ch18.3_l_002"
    l "Yes, understood! If it is master's command, I will surely accomplish it!{#ch18_3_025}"
    voice "ch18.3_l_003"
    l "Everyone, let go of master!{#ch18_3_026}"
    $ fade_fx("ev34", type="cg")
    voice "ch18.3_si_006"
    si "No, I won't let go!{#ch18_3_027}"
    $ dissolve_fx("ev34A", type="cg")
    voice "ch18.3_k_004"
    k "I won't let go so easily, you know?{#ch18_3_028}"
    $ dissolve_fx("ev34b", type="cg")
    voice "ch18.3_h_005"
    h "Come now, master. Please punish me quickly.{#ch18_3_029}"
    $ dissolve_fx("ev34C", type="cg")
    voice "ch18.3_l_004"
    l "Really, I understand that everyone loves master.{#ch18_3_030}"
    voice "ch18.3_l_005"
    l "But begging for punishment is something to be ashamed of. Step back!{#ch18_3_031}"
    $ fade_fx("ev34", type="cg")
    voice "ch18.3_k_005"
    k "What, you were the one saying 'please punish me' too.{#ch18_3_032}"
    voice "ch18.3_si_007"
    si "You shouldn't say that about others.{#ch18_3_033}"
    voice "ch18.3_l_006"
    l "Th-that's true, but… it's fine, I have a master-servant relationship with master!{#ch18_3_034}"
    th "Everyone is manhandling me and I feel like I'm falling apart, but I'm glad Louise is back to her old self.{#ch18_3_t002}"
    $ fade_fx("flblack")
    $ show_sprites(None)
    th "If I could, I'd like to enjoy this time a little longer…{#ch18_3_t003}"
    th "And my master-servant relationship with Louise will continue a while longer…{#ch18_3_t004}"
    th "That, I suppose, is another story…{#ch18_3_t005}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0224 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm04"
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ 左")
    $ show_sprites("サイト 貴族服 平常 ポーズＡ 右")
    voice "ch18.3_s_012"
    s "Hm? Isn't that Louise?{#ch18_3_035}"
    $ show_sprites("ルイズ ポーズＡ 笑い")
    $ update_sympathy(10, char_key="louise")
    voice "ch18.3_l_007"
    l "Ah, master! Do you need something?{#ch18_3_036}"
    voice "ch18.3_s_013"
    s "No, not really. I just saw you while walking. That's all.{#ch18_3_037}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch18.3_l_008"
    l "I see. If you need anything, please ask me anything.{#ch18_3_038}"
    $ show_sprites("サイト 貴族服 ポーズＡ 呆れ")
    voice "ch18.3_s_014"
    s "Ah, yes…{#ch18_3_039}"
    th "It feels like our positions are reversed, and I just can't settle down.{#ch18_3_t006}"
    $ show_sprites("サイト 貴族服 平常 ポーズＡ")
    voice "ch18.3_s_015"
    s "By the way, what are you doing here, Louise?{#ch18_3_040}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＢ")
    voice "ch18.3_l_009"
    l "Yes, I've been tasked with cleaning the windows.{#ch18_3_041}"
    $ show_sprites("サイト 貴族服 ポーズＡ 呆れ")
    voice "ch18.3_s_016"
    s "Louise cleaning windows!?{#ch18_3_042}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 悲しみ")
    voice "ch18.3_l_010"
    l "Um… Is there some problem?{#ch18_3_043}"
    $ show_sprites("サイト 貴族服 平常 ポーズＡ")
    voice "ch18.3_s_017"
    s "Ah, right. No, it's nothing. You can go on.{#ch18_3_044}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ")
    voice "ch18.3_l_011"
    l "Yes, then…{#ch18_3_045}"
    th "Louise cleaning windows… it really feels off.{#ch18_3_t007}"
    $ show_sprites("サイト 貴族服 ポーズＡ 笑い")
    th "But seeing her work so diligently is kind of cute.{#ch18_3_t008}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 悲しみ")
    voice "ch18.3_l_012"
    l "Um, master…?{#ch18_3_046}"
    $ show_sprites("サイト 貴族服 ポーズＡ 怒り")
    voice "ch18.3_s_018"
    s "Y-yes, what is it!{#ch18_3_047}"
    voice "ch18.3_l_013"
    l "When you stare so much, I can't concentrate on my work… Do you need something?{#ch18_3_048}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch18.3_s_019"
    s "Ah, no, that's…{#ch18_3_049}"

    menu:
        "Because you're cute, I was staring{#ch18_3_c01}":
            $ show_sprites("サイト 貴族服 ポーズＡ 笑い")
            voice "ch18.3_s_020"
            s "I was staring because you're cute, Louise. …Just kidding.{#ch18_3_050}"
            $ show_sprites("ルイズ メイド服 照れ ポーズＡ")
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch18.3_l_014"
            l "E-eh, th-that… Please don't tease me!{#ch18_3_051}"
            $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ")
            voice "ch18.3_s_021"
            s "No, I'm not really teasing you.{#ch18_3_052}"
            jump ch18_3_0224_join
        "Don't slack off over something like that{#ch18_3_c02}":
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch18.3_s_022"
            s "I shouldn't slack off just because you're watching.{#ch18_3_053}"
            $ show_sprites("ルイズ メイド服 ポーズＡ 悲しみ")
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            voice "ch18.3_l_015"
            l "I-I'm sorry!{#ch18_3_054}"
            th "Ah, I meant it as a joke, but she took it seriously.{#ch18_3_t009}"
            voice "ch18.3_s_023"
            s "You don't have to be so formal. Just work normally.{#ch18_3_055}"
            voice "ch18.3_l_016"
            l "Yes, understood. I'll do my best…{#ch18_3_056}"
            $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ")
            th "Hmm, I feel like I made her feel down.{#ch18_3_t010}"
            jump ch18_3_0224_join
        "I was impressed by how you work{#ch18_3_c03}":
            $ show_sprites("サイト 貴族服 ポーズＡ 笑い")
            voice "ch18.3_s_024"
            s "I was impressed because you were working so diligently. I'm sorry if that bothered you.{#ch18_3_057}"
            $ show_sprites("ルイズ ポーズＡ 怒り")
            voice "ch18.3_l_017"
            l "There is no need for master to apologize! It's just that I'm inexperienced.{#ch18_3_058}"
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            th "If you say obedient Louise is cute, she is cute, but it still feels off.{#ch18_3_t011}"
            $ show_sprites("ルイズ メイド服 平常 ポーズＡ")
            voice "ch18.3_l_018"
            l "Then I'll get back to work.{#ch18_3_059}"
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            voice "ch18.3_s_025"
            s "Yeah, do your best. I'll go somewhere else so I don't get in the way.{#ch18_3_060}"

    label ch18_3_0224_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0225 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm05"
    $ show_sprites("シエスタ 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 貴族服 平常 ポーズＡ 右")
    voice "ch18.3_s_026"
    s "Oh, Siesta. So you were here.{#ch18_3_061}"
    $ show_sprites("シエスタ 基本服 ポーズＡ 笑い")
    $ update_sympathy(10, char_key="siesta")
    voice "ch18.3_si_008"
    si "Ah, Saito-san! You came all this way to see me!{#ch18_3_062}"
    $ show_sprites("サイト 貴族服 ポーズＡ 呆れ")
    voice "ch18.3_s_027"
    s "No, it's not really like that.{#ch18_3_063}"
    $ show_sprites("シエスタ 基本服 照れ ポーズＢ")
    voice "ch18.3_si_009"
    si "Oh, you don't have to hide it, you know? There's only you and me here.{#ch18_3_064}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch18.3_s_028"
    s "That's not the issue either…{#ch18_3_065}"
    $ show_sprites("シエスタ 基本服 平常 ポーズＡ")
    voice "ch18.3_si_010"
    si "So, what's the matter?{#ch18_3_066}"
    $ show_sprites("サイト 貴族服 平常 ポーズＡ")
    voice "ch18.3_s_029"
    s "No, I thought I'd walk around and see what this story is about.{#ch18_3_067}"
    voice "ch18.3_si_011"
    si "I see. Actually, I don't really understand it either. Only that it's a story about maids…{#ch18_3_068}"
    voice "ch18.3_s_030"
    s "Right…{#ch18_3_069}"
    $ show_sprites("シエスタ 基本服 ポーズＢ 悲しみ")
    voice "ch18.3_si_012"
    si "I never thought I'd become a maid even inside a book…{#ch18_3_070}"
    th "Siesta looks a bit down. Let me cheer her up.{#ch18_3_t012}"

    menu:
        "That outfit suits you{#ch18_3_c04}":
            $ show_sprites("サイト 貴族服 ポーズＡ 笑い")
            voice "ch18.3_s_031"
            s "But you know, I think a maid outfit really suits you, Siesta.{#ch18_3_071}"
            $ show_sprites("シエスタ 基本服 照れ ポーズＡ")
            $ update_sympathy(10, char_key="siesta")
            $ tndl(-80)
            voice "ch18.3_si_013"
            si "Eh, really? Oh my, I got praised by Saito-san.{#ch18_3_072}"
            jump ch18_3_0225_join
        "It can't be helped{#ch18_3_c05}":
            $ show_sprites("サイト 平常 ポーズＢ")
            voice "ch18.3_s_032"
            s "It can't be helped. Think of it as helping Louise, and bear with it.{#ch18_3_073}"
            $ show_sprites("シエスタ 基本服 平常 ポーズＡ")
            voice "ch18.3_si_014"
            si "You're right. It's for Miss Vallière's sake, after all.{#ch18_3_074}"
            jump ch18_3_0225_join
        "Isn't it your best skill?{#ch18_3_c06}":
            $ show_sprites("サイト 貴族服 ポーズＡ 笑い")
            voice "ch18.3_s_033"
            s "Isn't being a maid your best skill, Siesta?{#ch18_3_075}"
            $ show_sprites("シエスタ 基本服 ポーズＡ 悲しみ")
            $ update_sympathy(-10, char_key="siesta")
            $ tndl(80)
            voice "ch18.3_si_015"
            si "That's true, but… since it's come to this, I wanted to try other jobs too.{#ch18_3_076}"
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            voice "ch18.3_s_034"
            s "For example?{#ch18_3_077}"
            $ show_sprites("シエスタ 基本服 照れ ポーズＡ")
            voice "ch18.3_si_016"
            si "Let me see… A princess rescued by a dashing prince, maybe.{#ch18_3_078}"
            $ show_sprites("サイト 平常 ポーズＢ")
            voice "ch18.3_s_035"
            s "I see, that sounds nice… But first we have to escape this book…{#ch18_3_079}"
            $ show_sprites("シエスタ 基本服 平常 ポーズＢ")
            voice "ch18.3_si_017"
            si "Th-that's right.{#ch18_3_080}"
            $ show_sprites("シエスタ 基本服 ポーズＡ 笑い")
            voice "ch18.3_si_018"
            si "Oh right, Saito-san! Shall we have tea together now?{#ch18_3_081}"
            voice "ch18.3_s_036"
            s "Sorry. I was thinking of looking around a few more places.{#ch18_3_082}"
            $ show_sprites("シエスタ 基本服 ポーズＢ 悲しみ")
            voice "ch18.3_si_019"
            si "I see, that's a shame.{#ch18_3_083}"
            $ show_sprites("サイト 貴族服 ポーズＡ 笑い")
            voice "ch18.3_s_037"
            s "When we're back in Halkeginia, treat me again.{#ch18_3_084}"
            $ show_sprites("シエスタ 基本服 平常 ポーズＡ")
            voice "ch18.3_si_020"
            si "Yes, understood. Well then, do your best.{#ch18_3_085}"
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            voice "ch18.3_s_038"
            s "Yeah, see you.{#ch18_3_086}"
            $ show_sprites(None)
            $ show_sprites("シエスタ 基本服 ポーズＡ 中央 悲しみ")
            voice "ch18.3_si_021"
            si "…Oh, and I thought this was my chance too.{#ch18_3_087}"

    label ch18_3_0225_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0226 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm08"
    $ show_sprites("アンリエッタ メイド服 ポーズＡ 笑い 左")
    $ show_sprites("サイト 貴族服 平常 ポーズＡ 右")
    $ update_sympathy(10, char_key="henrietta")
    voice "ch18.3_h_006"
    h "Oh my, master, what's wrong?{#ch18_3_088}"
    voice "ch18.3_s_039"
    s "It's fine to call me as usual when Louise isn't around.{#ch18_3_089}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＢ")
    voice "ch18.3_h_007"
    h "I see. Understood, Familiar-san.{#ch18_3_090}"
    voice "ch18.3_s_040"
    s "By the way, what are you doing, Princess?{#ch18_3_091}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＡ")
    voice "ch18.3_h_008"
    h "Me? Actually, I'm doing bed-making.{#ch18_3_092}"
    $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ")
    voice "ch18.3_s_041"
    s "I see, bed-making… Wait, the Princess making beds? That feels a bit awe-inspiring…{#ch18_3_093}"
    voice "ch18.3_h_009"
    h "Indeed. Nobles and royalty don't do such things, after all.{#ch18_3_094}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＢ")
    voice "ch18.3_h_010"
    h "Even so, it's surprisingly hard. Though I think it's partly because I'm not used to it.{#ch18_3_095}"

    menu:
        "Why not try it yourself sometime?{#ch18_3_c07}":
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            voice "ch18.3_s_042"
            s "Why don't you try doing it yourself sometime?{#ch18_3_096}"
            $ show_sprites("アンリエッタ メイド服 ポーズＡ 呆れ")
            voice "ch18.3_h_011"
            h "My, Familiar-san. Everyone would be surprised.{#ch18_3_097}"
            voice "ch18.3_s_043"
            s "Everyone might be surprised, you know.{#ch18_3_098}"
            $ show_sprites("アンリエッタ メイド服 ポーズＢ 悲しみ")
            voice "ch18.3_h_012"
            h "Unfortunately, I have no time to spare for taking care of my daily needs…{#ch18_3_099}"
            voice "ch18.3_h_013"
            h "As one who governs a country, I have many important duties.{#ch18_3_100}"
            th "That's true. The Princess has lots of work only the Princess can do.{#ch18_3_t013}"
            jump ch18_3_0226_join
        "It really doesn't suit you{#ch18_3_c08}":
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            voice "ch18.3_s_044"
            s "It really doesn't suit you. Why not leave it to someone else?{#ch18_3_101}"
            $ show_sprites("アンリエッタ メイド服 ポーズＡ 呆れ")
            $ update_sympathy(-10, char_key="henrietta")
            $ tndl(80)
            voice "ch18.3_h_014"
            h "It's not a question of whether it suits me or not.{#ch18_3_102}"
            voice "ch18.3_h_015"
            h "Work is something someone must do.{#ch18_3_103}"
            $ show_sprites("アンリエッタ メイド服 ポーズＢ 悲しみ")
            voice "ch18.3_h_016"
            h "It's not a hobby or a game, so please don't misunderstand.{#ch18_3_104}"
            $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ")
            voice "ch18.3_s_045"
            s "Yes, I'm sorry.{#ch18_3_105}"
            $ show_sprites("アンリエッタ メイド服 平常 ポーズＡ")
            voice "ch18.3_h_017"
            h "Yes, if you understand, that's enough.{#ch18_3_106}"
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            th "The Princess is serious even at a time like this.{#ch18_3_t014}"
            jump ch18_3_0226_join
        "Wasn't it a good experience?{#ch18_3_c09}":
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            voice "ch18.3_s_046"
            s "Wasn't it a good experience? After all, people around you would never let you do this.{#ch18_3_107}"
            $ show_sprites("アンリエッタ メイド服 平常 ポーズＡ")
            $ update_sympathy(10, char_key="henrietta")
            $ tndl(-80)
            voice "ch18.3_h_018"
            h "That's true. Usually I can't move because of all the country's work.{#ch18_3_108}"
            $ show_sprites("アンリエッタ メイド服 平常 ポーズＢ")
            voice "ch18.3_h_019"
            h "I don't think I'll ever do it again, but I think it was a good experience.{#ch18_3_109}"
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            voice "ch18.3_s_047"
            s "Then I'll go around elsewhere too. Do your best, Princess.{#ch18_3_110}"
            $ show_sprites("アンリエッタ メイド服 ポーズＢ 笑い")
            voice "ch18.3_h_020"
            h "Yes, take care too, Familiar-san.{#ch18_3_111}"

    label ch18_3_0226_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0227 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm06"
    $ show_sprites("キュルケ メイド服 中央 悲しみ ポーズＡ")
    voice "ch18.3_k_006"
    k "Hah… When will this end?{#ch18_3_112}"
    voice "ch18.3_s_048"
    s "Huh? Isn't that Kirche? What are you doing here?{#ch18_3_113}"
    $ show_sprites(None)
    $ show_sprites("キュルケ メイド服 平常 ポーズＡ 左")
    $ show_sprites("サイト 貴族服 平常 ポーズＡ 右")
    voice "ch18.3_k_007"
    k "Ah, listen to this, darling. Louise told me to clean this whole hall by myself, you know?{#ch18_3_114}"
    $ show_sprites("キュルケ メイド服 呆れ ポーズＢ")
    voice "ch18.3_k_008"
    k "Geez, I'm so done with this.{#ch18_3_115}"

    menu:
        "That's rough{#ch18_3_c10}":
            $ show_sprites("サイト ポーズＢ 悲しみ")
            voice "ch18.3_s_049"
            s "That's rough… But you have to do it, right?{#ch18_3_116}"
            $ show_sprites("キュルケ メイド服 平常 ポーズＡ")
            voice "ch18.3_k_009"
            k "Yeah. It's a pain, but I have no choice but to do my best.{#ch18_3_117}"
            jump ch18_3_0227_join
        "Want me to help?{#ch18_3_c11}":
            $ show_sprites("サイト 貴族服 ポーズＡ 笑い")
            voice "ch18.3_s_050"
            s "Then want me to help?{#ch18_3_118}"
            $ show_sprites("キュルケ メイド服 照れ ポーズＡ")
            $ tndl(-60)
            voice "ch18.3_k_010"
            k "My, how wonderful! That's my darling.{#ch18_3_119}"
            stop sound
            play sound "seb15"
            $ show_sprites("サイト 貴族服 照れ ポーズＡ")
            voice "ch18.3_s_051"
            s "Whoa, don't cling to me! S-something soft on my face… mmph.{#ch18_3_120}"
            $ show_sprites("キュルケ メイド服 ポーズＢ 笑い")
            voice "ch18.3_k_011"
            k "But I'll just accept the thought.{#ch18_3_121}"
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            voice "ch18.3_s_052"
            s "Wouldn't it finish faster if the two of us did it?{#ch18_3_122}"
            $ show_sprites("キュルケ メイド服 平常 ポーズＡ")
            voice "ch18.3_k_012"
            k "That's true, but if Louise finds out, she'll get angry, right? And that's a real pain.{#ch18_3_123}"
            jump ch18_3_0227_join
        "Just slack off a bit?{#ch18_3_c12}":
            $ show_sprites("サイト 平常 ポーズＢ")
            voice "ch18.3_s_053"
            s "Why not just slack off a bit? It's inside a book anyway, I feel like doing it just for show would fool her.{#ch18_3_124}"
            $ show_sprites("キュルケ メイド服 呆れ ポーズＢ")
            $ tndl(60)
            voice "ch18.3_k_013"
            k "Oh my, darling. Do you think I can't handle something like this?{#ch18_3_125}"
            $ show_sprites("サイト ポーズＡ 悲しみ")
            voice "ch18.3_s_054"
            s "No, I'm not saying that much.{#ch18_3_126}"
            $ show_sprites("キュルケ 平常 ポーズＡ")
            voice "ch18.3_k_014"
            k "It's a pain, but it's not like I can't do it, you know?{#ch18_3_127}"
            $ show_sprites("キュルケ メイド服 平常 ポーズＢ")
            voice "ch18.3_k_015"
            k "Besides, I don't want Louise getting angry at me later either. I'll do my best somehow.{#ch18_3_128}"
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            voice "ch18.3_s_055"
            s "I see. Then I'll go somewhere else so I don't get in the way.{#ch18_3_129}"
            $ show_sprites("キュルケ メイド服 ポーズＡ 笑い")
            voice "ch18.3_k_016"
            k "Yeah, then see you later.{#ch18_3_130}"

    label ch18_3_0227_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    # END CHAPTER 18 -> `return` PROVISIONAL (no scene 0228 / no `jump ch19`; E7-safe).
    return
