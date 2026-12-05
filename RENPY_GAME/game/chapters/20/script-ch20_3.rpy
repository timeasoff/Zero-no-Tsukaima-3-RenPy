# ============================================================
# Chapter 20, part 3 — script-ch20_3.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_20_scenes0229-0252.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_20_scenes0229-0252.txt
# Part 3 = scenes 0240 + 0241 + 0242 + 0243 = 47+41+26+22 = 136 voices (+ thoughts + choices).
# label ch20_3; `jump ch20_4` (PROVISIONAL stub).
# Title repeats NOT ported (convention).
# Sympathy exact per events_full (clamps NOT separate, RECONCILE):
#   0240 menu: *sel1_1 riz+10+tndl+80; *sel1_2 riz-10+sie+10+tndl-80; *sel1_3 riz-10+sie-10+tndl-100.
#   0243 menu: *sel1_1 riz+10+tndl+80; *sel1_2 sie+10+tndl-80; *sel1_3 riz-10+sie-10+tndl-80.
# 【移動】0243 図書館１Ｆ/２Ｆ/外/控え室 -> scene 249/250/251/252 -> sprite_choice
#   (targets scene0249..0252_ch20_4/20_5 in later parts; moveinit/move NOT ported).
# Symbolic sprites/BG/CG/BGM/SE PROVISIONAL; service flags 出/消去 dropped, positions kept.
# ============================================================

label ch20_3:

    # ============================ SCENE 0240 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm18"
    $ show_sprites("サイト 基本服 ポーズＡ 中央 疑念")
    th "Good grief, we finally made it to the inn. I hope Louise isn't angry……{#ch20_3_t001}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    $ show_sprites(None)
    stop sound
    play sound "seb13"
    stop music fadeout 0.0
    play music "bgm28"
    $ show_sprites("シエスタ 基本服 平常 ポーズＡ 中央")
    voice "ch20.3_si_001"
    si "Welcome back, Saito-san!{#ch20_3_001}"
    voice "ch20.3_s_001"
    s "Whoa, Siesta!? And why are you here!?{#ch20_3_002}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 基本服 ポーズＡ 怒り 左")
    $ show_sprites("サイト 基本服 ポーズＡ 怒り 右")
    voice "ch20.3_l_001"
    l "Sa~i~to~. I told you to keep quiet about it, didn't I.{#ch20_3_003}"
    $ show_sprites("サイト 悲しみ")
    voice "ch20.3_s_002"
    s "No, wait! I didn't tell anyone I was going to the castle, did I?{#ch20_3_004}"
    $ show_sprites("シエスタ 左")
    voice "ch20.3_si_002"
    si "Yes, I heard nothing from Saito-san.{#ch20_3_005}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch20.3_s_003"
    s "See! It's not my fault, is it!{#ch20_3_006}"
    $ show_sprites("ルイズ 平常 右")
    voice "ch20.3_l_002"
    l "F-fine. But why is Siesta here too? What about your work?{#ch20_3_007}"
    voice "ch20.3_si_003"
    si "I came to see my cousin today. And then I happened to see Saito-san and came ahead.{#ch20_3_008}"
    $ show_sprites("ルイズ ポーズＢ 疑念")
    voice "ch20.3_l_003"
    l "Is that true?{#ch20_3_009}"
    $ show_sprites("シエスタ 笑い")
    voice "ch20.3_si_004"
    si "Yes, it's true. Coincidence. Coincidence.{#ch20_3_010}"
    $ show_sprites("サイト ポーズＡ 疑念 右")
    th "No, it's definitely not a coincidence. She must have sneaked into the carriage or followed us.{#ch20_3_t002}"
    $ show_sprites("シエスタ 平常")
    voice "ch20.3_si_005"
    si "Forgive me for intruding, but what on earth happened?{#ch20_3_011}"
    $ show_sprites("シエスタ 呆れ")
    voice "ch20.3_si_006"
    si "Saito-san and Miss Vallière going out together…{#ch20_3_012}"
    $ show_sprites("シエスタ 悲しみ")
    voice "ch20.3_si_007"
    si "It reminds me of that war, and I get worried.{#ch20_3_013}"
    $ show_sprites("ルイズ ポーズＡ 呆れ 右")
    voice "ch20.3_l_004"
    l "Hah……. It can't be helped. Fine, I'll tell you.{#ch20_3_014}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch20.3_l_005"
    l "But this stays between us. Promise me at least that.{#ch20_3_015}"
    $ show_sprites("シエスタ 平常")
    voice "ch20.3_si_008"
    si "Yes, understood.{#ch20_3_016}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    $ show_sprites(None)
    th "・　・　・{#ch20_3_t003}"
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm18"
    $ show_sprites("ルイズ 平常 ポーズＡ 左")
    $ show_sprites("シエスタ ポーズＡ 呆れ 右")
    voice "ch20.3_si_009"
    si "A ghost in the library……?{#ch20_3_017}"
    voice "ch20.3_l_006"
    l "Yes, a ghost. See, it's not such an important case, is it?{#ch20_3_018}"
    $ show_sprites("シエスタ 悲しみ")
    voice "ch20.3_si_010"
    si "Y-yes……. But a ghost……{#ch20_3_019}"
    voice "ch20.3_l_007"
    l "So, Siesta, you're going to see your cousin now, right? If you don't hurry, everyone will worry.{#ch20_3_020}"
    $ show_sprites("シエスタ 呆れ ポーズＢ")
    voice "ch20.3_si_011"
    si "Eh? Um…… that is……{#ch20_3_021}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch20.3_l_008"
    l "Surely you weren't lying, were you?{#ch20_3_022}"
    $ show_sprites("シエスタ ポーズＡ 呆れ")
    voice "ch20.3_si_012"
    si "Of course not. Actually, I went to my cousin's, but he had gone on a trip and I couldn't get in.{#ch20_3_023}"
    $ show_sprites("シエスタ 呆れ")
    voice "ch20.3_si_013"
    si "And so there's no inn to stay at tonight…… Please, could you let me stay here today?{#ch20_3_024}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch20.3_l_009"
    l "No.{#ch20_3_025}"
    $ show_sprites("シエスタ ポーズＢ 悲しみ")
    voice "ch20.3_si_014"
    si "Eeeh, no way!{#ch20_3_026}"
    voice "ch20.3_l_010"
    l "Why do I have to lend you a room? You can just go back to the academy.{#ch20_3_027}"
    $ show_sprites("サイト ポーズＡ 悲しみ 左")
    voice "ch20.3_s_004"
    s "That's really impossible, isn't it. It's already evening, you know?{#ch20_3_028}"
    $ show_sprites("ルイズ 怒り 右")
    voice "ch20.3_l_011"
    l "Then what am I supposed to do?{#ch20_3_029}"

    menu:
        "Sleep with Louise{#ch20_3_c01}":
            $ show_sprites("サイト ポーズＢ 笑い")
            voice "ch20.3_s_005"
            s "How about you just sleep together with Louise?{#ch20_3_030}"
            $ show_sprites("ルイズ 照れ ポーズＢ")
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch20.3_l_012"
            l "Wh-wh-wh…… why do I have to sleep with you!{#ch20_3_031}"
            $ show_sprites("サイト ポーズＡ 悲しみ")
            voice "ch20.3_s_006"
            s "Wait wait, I mean Louise and Siesta. There's no other option, is there.{#ch20_3_032}"
            jump ch20_3_0240_join
        "Sleep with me{#ch20_3_c02}":
            $ show_sprites("サイト ポーズＢ 笑い")
            voice "ch20.3_s_007"
            s "How about Siesta sleeps with me?{#ch20_3_033}"
            $ show_sprites("ルイズ 怒り ポーズＢ")
            $ update_sympathy(-10, char_key="louise")
            voice "ch20.3_l_013"
            l "No! Absolutely not!{#ch20_3_034}"
            $ show_sprites("シエスタ 照れ ポーズＢ 左")
            $ update_sympathy(10, char_key="siesta")
            $ tndl(-80)
            voice "ch20.3_si_015"
            si "I wouldn't mind that, you know? Rather, I'd be happy if you did… I think.{#ch20_3_035}"
            $ show_sprites("ルイズ ポーズＡ")
            voice "ch20.3_l_014"
            l "No. If that happened, who knows what this dog would do.{#ch20_3_036}"
            jump ch20_3_0240_join
        "All three together{#ch20_3_c03}":
            $ show_sprites("サイト ポーズＢ 笑い")
            voice "ch20.3_s_008"
            s "How about all three of us sleeping in one bed?{#ch20_3_037}"
            $ show_sprites("サイト 照れ")
            th "And so, is this the rumored harem development? Is it?{#ch20_3_t004}"
            $ show_sprites("ルイズ 疑念")
            $ update_sympathy(-10, char_key="louise")
            $ update_sympathy(-10, char_key="siesta")
            $ tndl(-100)
            voice "ch20.3_l_015"
            l "Saito. Things are leaking out of your mouth.{#ch20_3_038}"
            $ show_sprites("サイト ポーズＡ")
            voice "ch20.3_s_009"
            s "Eh, really?{#ch20_3_039}"
            $ show_sprites("ルイズ 怒り")
            voice "ch20.3_l_016"
            l "Of course that's not allowed, is it?{#ch20_3_040}"
            $ show_sprites("サイト ポーズＡ 悲しみ")
            voice "ch20.3_s_010"
            s "I knew it, no good……{#ch20_3_041}"

    label ch20_3_0240_join:
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 呆れ 中央")
    voice "ch20.3_l_017"
    l "Hah…… it can't be helped. Just for today, okay.{#ch20_3_042}"
    voice "ch20.3_l_018"
    l "Siesta, sleep with me. That's fine, right.{#ch20_3_043}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 左")
    $ show_sprites("サイト ポーズＡ 笑い 右")
    voice "ch20.3_s_011"
    s "Thanks, Louise! That's great, Siesta.{#ch20_3_044}"
    $ show_sprites("シエスタ 平常 ポーズＡ 左")
    voice "ch20.3_si_016"
    si "Thank you, Saito-san.{#ch20_3_045}"
    $ show_sprites("ルイズ 怒り ポーズＢ 左")
    voice "ch20.3_l_019"
    l "You dog there. Just so you know, only you sleep on the floor. And go out into the hallway when we change.{#ch20_3_046}"
    $ show_sprites("サイト ポーズＡ 中央 悲しみ")
    voice "ch20.3_s_012"
    s "Ah, I knew it?{#ch20_3_047}"
    th "Well, given the situation it can't be helped…… sigh.{#ch20_3_t005}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0241 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb26"
    $ show_sprites("ルイズ 基本服 呆れ ポーズＡ 左")
    $ show_sprites("シエスタ 基本服 平常 ポーズＡ 右")
    voice "ch20.3_l_020"
    l "……So why is Siesta coming along to the library?{#ch20_3_048}"
    voice "ch20.3_si_017"
    si "Since I'm being taken care of, I want to help Saito-san.{#ch20_3_049}"
    $ show_sprites("サイト 基本服 照れ ポーズＡ 左")
    voice "ch20.3_s_013"
    s "Siesta, you're a bit too close!{#ch20_3_050}"
    $ show_sprites("シエスタ ポーズＢ")
    voice "ch20.3_si_018"
    si "Is that so? I think this much is normal?{#ch20_3_051}"
    th "Her chest, Siesta's chest is touching me! How is any of this normal!{#ch20_3_t006}"
    $ show_sprites("サイト 疑念")
    th "Louise's gaze hurts. I have to peel her off somehow.{#ch20_3_t007}"
    $ show_sprites("サイト 照れ ポーズＢ")
    voice "ch20.3_s_014"
    s "Siesta, if you cling to me like that I can't move, okay?{#ch20_3_052}"
    $ show_sprites("シエスタ ポーズＢ 悲しみ")
    voice "ch20.3_si_019"
    si "Geez, Saito-san is so mean……{#ch20_3_053}"
    $ show_sprites("ルイズ 平常 左")
    voice "ch20.3_l_021"
    l "Really, you never let your guard down.{#ch20_3_054}"
    stop music fadeout 0.5
    $ show_sprites(None)
    $ show_sprites("リーヴル 基本服 平常 ポーズＡ 中央")
    stop music fadeout 0.0
    play music "bgmb17"
    voice "ch20.3_riv_001"
    riv "Everyone is here. My work is done, so I'll be going home.{#ch20_3_055}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 左")
    $ show_sprites("ルイズ 呆れ 右")
    voice "ch20.3_l_022"
    l "Wait a moment, you're really going home?{#ch20_3_056}"
    voice "ch20.3_riv_002"
    riv "It's fine. I'll go home together with Texte.{#ch20_3_057}"
    $ show_sprites("テクスト ポーズＡ 笑い 右")
    voice "ch20.3_tex_001"
    tex "That's right. Leave the escort to my master's house to me.{#ch20_3_058}"
    $ show_sprites("ルイズ 平常 ポーズＢ 右")
    voice "ch20.3_l_023"
    l "No, that's not what I mean. You're telling us to stay in the library alone?{#ch20_3_059}"
    voice "ch20.3_riv_003"
    riv "My job is only managing the library during working hours. Other times are outside the scope of work.{#ch20_3_060}"
    voice "ch20.3_riv_004"
    riv "As for overtime work, please apply through the country. Well then……{#ch20_3_061}"
    stop music fadeout 0.5
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 呆れ 中央")
    stop music fadeout 0.0
    play music "bgmb26"
    voice "ch20.3_l_024"
    l "Ah, wait a moment! ……She's gone.{#ch20_3_062}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 左")
    $ show_sprites("サイト 平常 ポーズＡ 右")
    voice "ch20.3_s_015"
    s "Can't be helped, let's just patrol by ourselves.{#ch20_3_063}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch20.3_l_025"
    l "Hah, can't be helped. The library seems big, so let's look around.{#ch20_3_064}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    $ show_sprites("シエスタ ポーズＡ 悲しみ 左")
    $ show_sprites("サイト ポーズＡ 呆れ 右")
    voice "ch20.3_si_020"
    si "Even so…… it's quiet, isn't it.{#ch20_3_065}"
    voice "ch20.3_s_016"
    s "Well, it's just us here.{#ch20_3_066}"
    $ show_sprites("シエスタ ポーズＢ")
    voice "ch20.3_si_021"
    si "That's true, but…… It's so quiet it's scary, you could say……{#ch20_3_067}"
    $ show_sprites("ルイズ 平常 ポーズＡ 右")
    voice "ch20.3_l_026"
    l "If you're that scared, you can go back to the inn first, you know?{#ch20_3_068}"
    voice "ch20.3_l_027"
    l "There's no need to be here on purpose.{#ch20_3_069}"
    $ show_sprites("サイト ポーズＢ 悲しみ 左")
    voice "ch20.3_s_017"
    s "Aren't you scared, Louise?{#ch20_3_070}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch20.3_l_028"
    l "Wh-what would I be scared of. There's nothing to be afraid of.{#ch20_3_071}"
    stop sound
    play sound "seb28"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    $ fade_fx("stage")
    $ shake_fx()
    $ fade_fx("stage")
    stop music fadeout 0.0
    play music "bgm28"
    voice "ch20.3_l_029"
    l "Kyaaa!{#ch20_3_072}"
    $ show_sprites("シエスタ ポーズＢ 悲しみ 左")
    voice "ch20.3_si_022"
    si "Kyaaa!{#ch20_3_073}"
    $ show_sprites(None)
    $ show_sprites("サイト 照れ 中央 ポーズＢ")
    th "Whoa, both of them clung to my arms! But the difference in the soft feeling against my arms is a little sad……{#ch20_3_t008}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch20.3_s_018"
    s "What, a book just fell, didn't it. You two don't need to be scared.{#ch20_3_074}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 平常 ポーズＡ 左")
    $ show_sprites("サイト 右")
    voice "ch20.3_si_023"
    si "What, thank goodness……. Wait, oh? Was Miss Vallière scared too?{#ch20_3_075}"
    $ show_sprites("ルイズ 照れ ポーズＢ 左")
    voice "ch20.3_l_030"
    l "I-I wasn't scared at all. I hugged you because I thought you'd be scared.{#ch20_3_076}"
    $ show_sprites("サイト 疑念")
    voice "ch20.3_s_019"
    s "Heeh.{#ch20_3_077}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch20.3_l_031"
    l "What, Saito? Are you saying master was scared?{#ch20_3_078}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch20.3_s_020"
    s "N-no, that's not it. Don't get so worked up.{#ch20_3_079}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch20.3_l_032"
    l "Worked up? What do you mean. There's no way I'm scared!{#ch20_3_080}"
    $ show_sprites("シエスタ ポーズＢ 笑い 左")
    voice "ch20.3_si_024"
    si "Saito-san. I'm really scared. Please hug me more!{#ch20_3_081}"
    $ show_sprites("サイト 照れ ポーズＡ")
    $ fade_fx("stage")
    $ shake_fx()
    $ fade_fx("stage")
    voice "ch20.3_s_021"
    s "Whoa!? Siesta, don't cling to me so much!{#ch20_3_082}"
    $ show_sprites("ルイズ 怒り ポーズＢ 右")
    voice "ch20.3_l_033"
    l "Th-this dog……. F-f-fine!!{#ch20_3_083}"
    voice "ch20.3_l_034"
    l "You can just go take care of the maids or something.{#ch20_3_084}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch20.3_l_035"
    l "I'll carry out the Princess's mission even alone! See you then.{#ch20_3_085}"
    $ show_sprites("サイト ポーズＡ 怒り 右")
    voice "ch20.3_s_022"
    s "Louise! Don't go alone, it's dangerous!{#ch20_3_086}"
    $ show_sprites("シエスタ ポーズＡ 悲しみ")
    voice "ch20.3_si_025"
    si "Ahh, she's gone, hasn't she.{#ch20_3_087}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch20.3_s_023"
    s "Really, I'm worried about what's ahead.{#ch20_3_088}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0242 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm18"
    th "After going around the library once, we decided to rest in the waiting room Rivel prepared for us.{#ch20_3_t009}"
    th "That Louise still shows no sign of coming back.{#ch20_3_t010}"
    $ fade_fx("flblack")
    $ show_sprites("サイト 基本服 ポーズＡ 中央 悲しみ")
    voice "ch20.3_s_024"
    s "Damn. Where did Louise go?{#ch20_3_089}"
    $ show_sprites(None)
    $ show_sprites("デルフリンガー 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 右")
    voice "ch20.3_df_001"
    df "This library is big, after all. That noble girl might be lost somewhere.{#ch20_3_090}"
    $ show_sprites("デルフリンガー 照れ")
    voice "ch20.3_df_002"
    df "Or maybe she's the type waiting for a man to come find her. Good grief, it's tough being popular……{#ch20_3_091}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch20.3_s_025"
    s "It's not like that. But she really is a troublesome one……{#ch20_3_092}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    stop music fadeout 0.0
    play music "bgm11"
    $ show_sprites("シエスタ 基本服 平常 ポーズＡ 中央")
    voice "ch20.3_si_026"
    si "Fufufu, this is a rare chance. While Miss Vallière is away, I'm alone with Saito-san!{#ch20_3_093}"
    $ show_sprites("シエスタ 照れ ポーズＢ")
    voice "ch20.3_si_027"
    si "Kyaa. What should I do!!{#ch20_3_094}"
    voice "ch20.3_si_028"
    si "Lately I rarely get a chance to be alone with Saito-san, so I can't help but get excited.{#ch20_3_095}"
    $ show_sprites("シエスタ 悲しみ")
    voice "ch20.3_si_029"
    si "……But isn't this a bit cowardly? If I push at a time like this, Saito-san might end up disliking me……{#ch20_3_096}"
    $ show_sprites("シエスタ 平常")
    voice "ch20.3_si_030"
    si "But but, my charm will definitely reach Saito-san.{#ch20_3_097}"
    $ show_sprites("シエスタ 照れ ポーズＡ")
    voice "ch20.3_si_031"
    si "After all, Saito-san is glued to my chest……{#ch20_3_098}"
    $ show_sprites("シエスタ 悲しみ")
    voice "ch20.3_si_032"
    si "But but……. I'm also worried about Miss Vallière……. What should I do?{#ch20_3_099}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    $ show_sprites("デルフリンガー 平常 左")
    $ show_sprites("サイト ポーズＢ 疑念 右")
    stop music fadeout 0.0
    play music "bgm18"
    voice "ch20.3_s_026"
    s "Hey, Derf. Siesta has been muttering over there for a while, is she okay?{#ch20_3_100}"
    voice "ch20.3_df_003"
    df "She's got a lot on her mind, probably. If you worry, you lose.{#ch20_3_101}"
    $ show_sprites("サイト 呆れ")
    voice "ch20.3_s_027"
    s "I wonder if that's how it is……{#ch20_3_102}"
    $ show_sprites("シエスタ ポーズＡ 怒り 左")
    voice "ch20.3_si_033"
    si "Saito-san!!{#ch20_3_103}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch20.3_s_028"
    s "Whoa. Y-yes!{#ch20_3_104}"
    $ show_sprites("シエスタ 笑い")
    voice "ch20.3_si_034"
    si "Until Miss Vallière comes back, shall we have tea?{#ch20_3_105}"
    $ show_sprites("サイト 平常")
    voice "ch20.3_s_029"
    s "Sure, but does the library have such facilities?{#ch20_3_106}"
    $ show_sprites("シエスタ 平常")
    voice "ch20.3_si_035"
    si "It seems this waiting room has simple cooking facilities. I think I can serve at least tea.{#ch20_3_107}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch20.3_s_030"
    s "I see. Then could you do that for me?{#ch20_3_108}"
    $ show_sprites("シエスタ ポーズＢ 笑い")
    voice "ch20.3_si_036"
    si "Yes! I'll brew you some exceptionally delicious tea.{#ch20_3_109}"
    $ show_sprites("デルフリンガー 左")
    voice "ch20.3_df_004"
    df "Hey, partner. Are you really not going to look for that noble girl?{#ch20_3_110}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch20.3_s_031"
    s "It's fine, really. Louise is the one who ran off on her own.{#ch20_3_111}"
    $ show_sprites("サイト 悲しみ")
    voice "ch20.3_s_032"
    s "Besides, I can't leave Siesta alone, can I?{#ch20_3_112}"
    $ show_sprites("デルフリンガー 笑い")
    voice "ch20.3_df_005"
    df "Oh, a popular guy says different things.{#ch20_3_113}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch20.3_s_033"
    s "That's not it. Louise will come back before long, right?{#ch20_3_114}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0243 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgma17"
    $ show_sprites("デルフリンガー 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 ポーズＡ 呆れ 右")
    voice "ch20.3_s_034"
    s "That Louise, she's late……{#ch20_3_115}"
    $ show_sprites("デルフリンガー 悲しみ")
    voice "ch20.3_df_006"
    df "Yeah, she sure is slow.{#ch20_3_116}"
    $ show_sprites("シエスタ 基本服 ポーズＢ 悲しみ 左")
    voice "ch20.3_si_037"
    si "That's right……. Could she really be lost somewhere?{#ch20_3_117}"
    $ show_sprites("デルフリンガー 平常 左")
    voice "ch20.3_df_007"
    df "At worst, she could be hurt somewhere and unable to move, you know?{#ch20_3_118}"
    $ show_sprites("サイト 怒り")
    voice "ch20.3_s_035"
    s "Derf, don't say scary things.{#ch20_3_119}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    th "But even so, she's way too late.{#ch20_3_t011}"

    menu:
        "Go look for her{#ch20_3_c04}":
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch20.3_s_036"
            s "I'm still worried. I'll go look for her.{#ch20_3_120}"
            jump ch20_3_0243_join
        "Don't go look for her{#ch20_3_c05}":
            $ update_sympathy(10, char_key="siesta")
            $ tndl(-80)
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch20.3_s_037"
            s "No, Siesta is here too, so I'll honestly wait.{#ch20_3_121}"
            $ show_sprites("シエスタ 平常 ポーズＡ 左")
            voice "ch20.3_si_038"
            si "Saito-san, I'm fine, so please go look for Miss Vallière.{#ch20_3_122}"
            $ show_sprites("サイト 呆れ ポーズＢ")
            voice "ch20.3_s_038"
            s "……Understood.{#ch20_3_123}"
            $ show_sprites("サイト 平常 ポーズＡ")
            jump ch20_3_0243_join
        "Wait a little longer{#ch20_3_c06}":
            $ update_sympathy(-10, char_key="louise")
            $ update_sympathy(-10, char_key="siesta")
            $ tndl(-80)
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch20.3_s_039"
            s "Let's wait a little longer.{#ch20_3_124}"
            $ show_sprites("デルフリンガー 悲しみ")
            voice "ch20.3_df_008"
            df "……Hey, partner.{#ch20_3_125}"
            voice "ch20.3_s_040"
            s "Hm, what is it, Derf.{#ch20_3_126}"
            $ show_sprites("デルフリンガー 平常")
            voice "ch20.3_df_009"
            df "If you can't settle down, why not just go look for her?{#ch20_3_127}"
            $ show_sprites("サイト 怒り ポーズＢ")
            voice "ch20.3_s_041"
            s "Me, not settled? That can't be.{#ch20_3_128}"
            $ show_sprites("シエスタ ポーズＡ 悲しみ 左")
            voice "ch20.3_si_039"
            si "Saito-san, you've been going around the same place for a while, you know?{#ch20_3_129}"
            $ show_sprites("サイト ポーズＡ 悲しみ")
            voice "ch20.3_s_042"
            s "Eh? Ah…….{#ch20_3_130}"
            th "I thought I was calm, but I wasn't calm at all……{#ch20_3_t012}"
            $ show_sprites("サイト 平常")
            voice "ch20.3_s_043"
            s "Sorry, Siesta. I'm going to look for Louise.{#ch20_3_131}"
            $ show_sprites("シエスタ 平常")
            voice "ch20.3_si_040"
            si "Understood. Please find Miss Vallière.{#ch20_3_132}"
            voice "ch20.3_s_044"
            s "Siesta, stay here. If Louise comes back, it's better if someone is here.{#ch20_3_133}"
            voice "ch20.3_si_041"
            si "Understood. Saito-san, please be careful.{#ch20_3_134}"
            voice "ch20.3_s_045"
            s "Yeah, got it. Derf, let's go!{#ch20_3_135}"
            $ show_sprites("デルフリンガー 笑い 左")
            voice "ch20.3_df_010"
            df "Yeah, leave it to me.{#ch20_3_136}"

    label ch20_3_0243_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    # 【移動】図書館１Ｆ/２Ｆ/外/控え室 -> scene 249/250/251/252 (later parts); moveinit/move NOT ported
    $ sprite_choice([
        {"text": "Library 1F", "target": "scene0249_ch20_4"},     # 図書館１Ｆ -> scene 249
        {"text": "Library 2F", "target": "scene0250_ch20_4"},     # 図書館２Ｆ -> scene 250
        {"text": "Outside the library", "target": "scene0251_ch20_5"},  # 図書館の外 -> scene 251
        {"text": "Waiting room", "target": "scene0252_ch20_5"},   # 控え室 -> scene 252
    ])
    jump ch20_4
