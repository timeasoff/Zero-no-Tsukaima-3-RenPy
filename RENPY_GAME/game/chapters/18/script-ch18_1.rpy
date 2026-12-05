# ============================================================
# Chapter 18, part 1 — script-ch18_1.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_18_scenes0216-0227.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_18_scenes0216-0227.txt
# Chapter 18 = source chapter_18 (scenes 0216..0227, 12 scenes, 392 voices total).
# Part 1 = scenes 0216 + 0217 + 0218 = 30+39+54 = 123 voices (+ thoughts + choices + title).
# 18_1 = 0216-0218 (123), 18_2 = 0219-0222 (139), 18_3 = 0223-0227 (130); 123+139+130 = 392.
# label ch18_1; `jump ch18_2` (PROVISIONAL stub). K=169 (title overlay once).
# [TITLE 『メイドなメイド』] -> overlay title PROVISIONAL "Maidly Maid"; repeats not ported.
# Sympathy exact per events_full: 0217 anl+10 -> henrietta; 0218 start sie+10 -> siesta;
#   menu 0218: *sel1_1 none; *sel1_2 riz-10+tndl-80+anl-10+sie-10; *sel1_3 riz+10+tndl+80.
#   Clamps inside update_sympathy are NOT separate calls (RECONCILE, as in ch17).
# Symbolic sprites/BG/BGM/SE PROVISIONAL; service flags 出/消去 dropped, positions kept.
# `→ next scene` inside a scene = goto *sel_join / source order, not a part boundary.
# scene 0218 `→ next scene ?` (end of book chapter) -> scene 0219 in part 18_2.
# ============================================================

label ch18_1:
    call overlay_screen("title", "Maidly Maid{#ch18_1_title}") from _call_overlay_screen_169

    # ============================ SCENE 0216 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm19"
    $ show_sprites("サイト 上着なし ポーズＡ 呆れ 中央")
    voice "ch18_s_001"
    s "Hm… where am I?{#ch18_1_001}"
    th "This room is awfully fancy. It feels like a royal's private chamber.{#ch18_1_t001}"
    th "I just can't settle down. Maybe I'll look around a bit…{#ch18_1_t002}"
    stop sound
    play sound "seb11"
    stop sound
    play sound "seb12"
    $ show_sprites(None)
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ 左")
    $ show_sprites("サイト 上着なし 平常 ポーズＡ 右")
    voice "ch18_l_001"
    l "Excuse me. Are you awake?{#ch18_1_002}"
    voice "ch18_s_002"
    s "Louise!? Did you just say something weird?{#ch18_1_003}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 悲しみ")
    voice "ch18_l_002"
    l "M-my master, I'm so sorry! That was very rude of me.{#ch18_1_004}"
    $ show_sprites("サイト 上着なし ポーズＡ 呆れ")
    voice "ch18_s_003"
    s "Huh? No, I don't think you were rude.{#ch18_1_005}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＢ")
    voice "ch18_l_003"
    l "Is that so? Phew, thank goodness…{#ch18_1_006}"
    voice "ch18_s_004"
    s "Hey, what's with you, Louise? And what's with that outfit?{#ch18_1_007}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ")
    voice "ch18_l_004"
    l "Yes? Is something odd about it?{#ch18_1_008}"
    $ show_sprites("サイト 上着なし 呆れ ポーズＢ")
    voice "ch18_s_005"
    s "Odd? What happened to your usual clothes?{#ch18_1_009}"
    voice "ch18_l_005"
    l "My usual clothes? I always wear this. Or would you prefer different clothes today?{#ch18_1_010}"
    $ show_sprites("サイト 上着なし 照れ ポーズＡ")
    voice "ch18_s_006"
    s "Ah, no… I mean, that's… fine too…{#ch18_1_011}"
    $ show_sprites("ルイズ メイド服 ポーズＢ 悲しみ")
    voice "ch18_l_006"
    l "I see. Then that's fine…{#ch18_1_012}"
    $ show_sprites("サイト 上着なし ポーズＡ 呆れ")
    th "In this book, Louise is dressed as a maid. But isn't something still off?{#ch18_1_t003}"
    th "Right, the way she talks. Why is she so polite?{#ch18_1_t004}"
    $ show_sprites("ルイズ メイド服 照れ ポーズＡ")
    voice "ch18_l_007"
    l "What is it, master? You're staring at me… Do you need something?{#ch18_1_013}"
    $ show_sprites("サイト 上着なし 呆れ ポーズＢ")
    th "What's going on? I have no idea what story this is supposed to be?{#ch18_1_t005}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＢ")
    voice "ch18_l_008"
    l "Master, is something wrong? You don't look well.{#ch18_1_014}"
    voice "ch18_s_007"
    s "It's not that I'm unwell. I just can't quite grasp the situation.{#ch18_1_015}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 呆れ")
    voice "ch18_l_009"
    l "Could it be that you're still dreaming?{#ch18_1_016}"
    $ show_sprites("サイト 上着なし ポーズＡ 笑い")
    voice "ch18_s_008"
    s "No no no, I wake up fine, and I'm not dreaming.{#ch18_1_017}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＢ")
    voice "ch18_l_010"
    l "I see. …What a strange master. Then shall we get you changed?{#ch18_1_018}"
    $ show_sprites("サイト 上着なし ポーズＡ 呆れ")
    voice "ch18_s_009"
    s "…Huh? Changed?{#ch18_1_019}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ")
    voice "ch18_l_011"
    l "I'll change your clothes, master.{#ch18_1_020}"
    $ show_sprites("サイト 上着なし ポーズＡ 怒り")
    voice "ch18_s_010"
    s "No, that's weird! Isn't that backwards from usual!?{#ch18_1_021}"
    $ show_sprites("ルイズ メイド服 呆れ ポーズＢ")
    voice "ch18_l_012"
    l "Um… Even if you say that…{#ch18_1_022}"
    $ show_sprites("サイト 上着なし 平常 ポーズＢ")
    voice "ch18_s_011"
    s "I can change by myself, so leave the room for a bit, Louise.{#ch18_1_023}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ")
    voice "ch18_l_013"
    l "That won't do. Come now, let's change quickly.{#ch18_1_024}"
    $ show_sprites("サイト 上着なし ポーズＡ 怒り")
    voice "ch18_s_012"
    s "I said I can change by myself!{#ch18_1_025}"
    $ show_sprites("ルイズ メイド服 怒り ポーズＢ")
    voice "ch18_l_014"
    l "No. This is my job. I can't let you change yourself, master!{#ch18_1_026}"
    $ show_sprites("サイト 上着なし 呆れ ポーズＢ")
    th "Anyway, Louise seems to be my maid. But I can't let her change me! For now…{#ch18_1_t006}"
    $ show_sprites("サイト 上着なし ポーズＡ 笑い")
    voice "ch18_s_013"
    s "Ah, a mambo fish is swimming on its back!{#ch18_1_027}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 笑い")
    voice "ch18_l_015"
    l "What, where?{#ch18_1_028}"
    $ show_sprites("サイト 上着なし ポーズＡ 怒り")
    voice "ch18_s_014"
    s "Now!{#ch18_1_029}"
    stop sound
    play sound "seb05"
    $ show_sprites(None)
    $ show_sprites("ルイズ メイド服 中央 怒り ポーズＢ")
    voice "ch18_l_016"
    l "Ah! Please wait, master~!{#ch18_1_030}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0217 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb07"
    $ show_sprites("サイト 上着なし ポーズＡ 怒り 中央")
    voice "ch18_s_015"
    s "Hah, hah… What the hell. What kind of book is this?{#ch18_1_031}"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＡ 左")
    $ show_sprites("サイト 上着なし ポーズＡ 呆れ 右")
    $ update_sympathy(10, char_key="henrietta")
    voice "ch18_h_001"
    h "Familiar-san, what's wrong?{#ch18_1_032}"
    voice "ch18_s_016"
    s "Princess!? Why are you dressed like that?{#ch18_1_033}"
    voice "ch18_l_017"
    l "Master~! Where did you go~!{#ch18_1_034}"
    $ show_sprites("サイト 上着なし 平常 ポーズＡ")
    voice "ch18_s_017"
    s "Whoa, she already caught up!{#ch18_1_035}"
    $ show_sprites("アンリエッタ メイド服 ポーズＢ 笑い")
    voice "ch18_h_002"
    h "Familiar-san, over here.{#ch18_1_036}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＢ 左")
    $ show_sprites("サイト 上着なし 平常 ポーズＡ 右")
    voice "ch18_h_003"
    h "Please hide for a moment.{#ch18_1_037}"
    voice "ch18_s_018"
    s "Ah, okay.{#ch18_1_038}"
    $ show_sprites(None)
    stop sound
    play sound "seb11"
    stop sound
    play sound "seb12"
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ 左")
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＢ 右")
    voice "ch18_l_018"
    l "Excuse me. Has my master come this way?{#ch18_1_039}"
    voice "ch18_h_004"
    h "No, I haven't seen him today.{#ch18_1_040}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 呆れ")
    voice "ch18_l_019"
    l "I see, thank you. Where could master have gone…{#ch18_1_041}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 笑い")
    voice "ch18_l_020"
    l "I'll search elsewhere. Excuse me.{#ch18_1_042}"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＢ 左")
    $ show_sprites("サイト 上着なし 平常 ポーズＡ 右")
    voice "ch18_s_019"
    s "…Did she leave?{#ch18_1_043}"
    voice "ch18_h_005"
    h "Yes, it seems we're safe now.{#ch18_1_044}"
    $ show_sprites("サイト 上着なし ポーズＡ 笑い")
    voice "ch18_s_020"
    s "Phew. Thank you, Princess. You saved me.{#ch18_1_045}"
    $ show_sprites("アンリエッタ メイド服 ポーズＡ 笑い")
    voice "ch18_h_006"
    h "You're welcome. Fufu, you seem confused by Louise.{#ch18_1_046}"
    $ show_sprites("サイト 上着なし 平常 ポーズＡ")
    voice "ch18_s_021"
    s "Yeah, of course I'm surprised. What kind of story is this book, anyway?{#ch18_1_047}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＡ")
    voice "ch18_h_007"
    h "It seems Louise has become the head maid. And I and the others seem to be playing the role of maids.{#ch18_1_048}"
    $ show_sprites("サイト 上着なし ポーズＡ 笑い")
    voice "ch18_s_022"
    s "What, the Princess is a maid!? Ah, I see. That's why you're dressed like that.{#ch18_1_049}"
    $ show_sprites("アンリエッタ メイド服 ポーズＢ 悲しみ")
    voice "ch18_h_008"
    h "About this outfit, is there anything strange about it?{#ch18_1_050}"
    $ show_sprites("サイト 上着なし 平常 ポーズＡ")
    voice "ch18_s_023"
    s "Nothing strange at all. If anything, I'm happy to see the Princess in a different light.{#ch18_1_051}"
    $ show_sprites("アンリエッタ メイド服 照れ ポーズＢ")
    voice "ch18_h_009"
    h "My, Familiar-san is good at flattery.{#ch18_1_052}"
    voice "ch18_s_024"
    s "It's not flattery. I really think you look cute.{#ch18_1_053}"
    voice "ch18_s_025"
    s "Oops, we got off topic. So what role am I playing?{#ch18_1_054}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＡ")
    voice "ch18_h_010"
    h "Haven't you already guessed?{#ch18_1_055}"
    $ show_sprites("サイト 上着なし 照れ ポーズＡ")
    voice "ch18_s_026"
    s "W-well, if Louise is a maid, I suppose I'm something like the master.{#ch18_1_056}"
    $ show_sprites("アンリエッタ メイド服 ポーズＢ 笑い")
    voice "ch18_h_011"
    h "You're more than just a master. Familiar-san… no, Saito-sama is the prince of this country!{#ch18_1_057}"
    $ show_sprites("サイト 上着なし ポーズＡ 呆れ")
    voice "ch18_s_027"
    s "What, a prince!? That doesn't suit me at all…{#ch18_1_058}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＡ")
    voice "ch18_h_012"
    h "It's inside a story, so I don't think you need to worry so much.{#ch18_1_059}"
    voice "ch18_s_028"
    s "W-well, that's true, but…{#ch18_1_060}"
    $ show_sprites("アンリエッタ メイド服 ポーズＡ 笑い")
    voice "ch18_h_013"
    h "Everyone is serving Saito-sama, so please act with that in mind.{#ch18_1_061}"
    voice "ch18_s_029"
    s "I-I understand. But is this really okay? Having the Princess serve me.{#ch18_1_062}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＢ")
    voice "ch18_h_014"
    h "This is inside a story, so it's fine. Besides, I was interested in the life of the common people.{#ch18_1_063}"
    voice "ch18_s_030"
    s "I-is that so? Then please take care of me.{#ch18_1_064}"
    stop sound
    play sound "seb12"
    $ show_sprites(None)
    $ show_sprites("ルイズ メイド服 怒り ポーズＢ 左")
    voice "ch18_l_021"
    l "Master! I found you!{#ch18_1_065}"
    $ show_sprites("サイト 上着なし ポーズＡ 怒り")
    voice "ch18_s_031"
    s "Dammit! Did I talk too loud?{#ch18_1_066}"
    voice "ch18_l_022"
    l "I won't let you escape now. Henrietta-san, please catch master.{#ch18_1_067}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＢ 左")
    voice "ch18_h_015"
    h "Understood. That being the case, master, please give up.{#ch18_1_068}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch18_s_032"
    s "O-okay. I'll obey obediently.{#ch18_1_069}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0218 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm19"
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ 左")
    $ show_sprites("サイト 上着なし ポーズＡ 呆れ 右")
    voice "ch18_l_023"
    l "Everyone, I've brought master.{#ch18_1_070}"
    voice "ch18_s_033"
    s "Hah… Why did this happen…{#ch18_1_071}"
    $ show_sprites("キュルケ メイド服 平常 ポーズＡ 左")
    voice "ch18_k_001"
    k "Oh my, master! Where have you been?{#ch18_1_072}"
    $ show_sprites("シエスタ 基本服 平常 ポーズＡ 左")
    $ update_sympathy(10, char_key="siesta")
    voice "ch18_si_001"
    si "Good morning, master.{#ch18_1_073}"
    $ show_sprites("サイト 上着なし 平常 ポーズＡ")
    voice "ch18_s_034"
    s "Eh, Kirche and Siesta too!? Why are you both dressed as maids… though Siesta doesn't feel out of place.{#ch18_1_074}"
    $ show_sprites("キュルケ メイド服 ポーズＡ 笑い 左")
    voice "ch18_k_002"
    k "Oh, stop it, master. My body and soul all belong to you, you know?{#ch18_1_075}"
    $ show_sprites("シエスタ 基本服 照れ ポーズＡ 右")
    voice "ch18_si_002"
    si "M-Miss Zerbst!! Wh-what are you saying?!{#ch18_1_076}"
    $ show_sprites("キュルケ メイド服 平常 ポーズＢ")
    voice "ch18_k_003"
    k "Ohh? Then shall we compare right here who can make master feel the best?{#ch18_1_077}"
    voice "ch18_si_003"
    si "Th-that won't be necessary.{#ch18_1_078}"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ メイド服 ポーズＡ 怒り 中")
    voice "ch18_h_016"
    h "Both of you, stop. We're in front of master.{#ch18_1_079}"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ メイド服 ポーズＡ 怒り 左")
    $ show_sprites("キュルケ メイド服 平常 ポーズＡ 右")
    voice "ch18_k_004"
    k "Understood.{#ch18_1_080}"
    $ show_sprites("シエスタ 基本服 ポーズＡ 悲しみ 左")
    voice "ch18_si_004"
    si "I'm sorry, master.{#ch18_1_081}"
    $ show_sprites("サイト 上着なし ポーズＡ 悲しみ 右")
    voice "ch18_s_035"
    s "Ah, no, it's nothing you need to apologize for…{#ch18_1_082}"
    $ show_sprites("サイト 照れ ポーズＡ")
    th "Besides, everyone fighting over me feels like a harem, which is nice.{#ch18_1_t007}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 怒り 左")
    voice "ch18_l_024"
    l "Master? What did you just say?{#ch18_1_083}"
    $ show_sprites("サイト 上着なし ポーズＢ 悲しみ")
    voice "ch18_s_036"
    s "No, I didn't say anything? Yeah, nothing.{#ch18_1_084}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 呆れ")
    voice "ch18_l_025"
    l "I see. Then that's fine.{#ch18_1_085}"
    $ show_sprites("サイト 上着なし ポーズＡ 疑念")
    th "That look from Louise just now was scary… Even in a maid outfit, Louise's angry face is terrifying.{#ch18_1_t008}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 悲しみ")
    voice "ch18_l_026"
    l "Master, the maids were rude earlier.{#ch18_1_086}"
    $ show_sprites("サイト 上着なし 平常 ポーズＡ")
    voice "ch18_s_037"
    s "No, you don't need to apologize, Louise.{#ch18_1_087}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＢ")
    voice "ch18_l_027"
    l "That won't do. I am the head maid who oversees the maids.{#ch18_1_088}"
    voice "ch18_l_028"
    l "If you can't bear it, master, please punish me.{#ch18_1_089}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch18_s_038"
    s "What, punishment!?{#ch18_1_090}"
    voice "ch18_l_029"
    l "Yes, please punish me.{#ch18_1_091}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch18_s_039"
    s "P-punishment, you say~!{#ch18_1_092}"

    menu:
        "A flick to the forehead{#ch18_1_c01}":
            voice "ch18_s_040"
            s "I guess I'll go with a flick to the forehead. Somehow it feels like it won't settle otherwise.{#ch18_1_093}"
            voice "ch18_l_030"
            l "Yes, please punish me.{#ch18_1_094}"
            th "Ugh, now that it comes to punishing Louise, I feel nervous.{#ch18_1_t009}"
            voice "ch18_s_041"
            s "O-on second thought, let's not.{#ch18_1_095}"
            voice "ch18_l_031"
            l "I see… Understood.{#ch18_1_096}"
            jump ch18_1_0218_join
        "A whipping{#ch18_1_c02}":
            voice "ch18_s_042"
            s "Th-this calls for a whipping, after all!{#ch18_1_097}"
            th "I'm always the one getting whipped, so this is my chance to strike back…{#ch18_1_t010}"
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            $ update_sympathy(-10, char_key="henrietta")
            $ update_sympathy(-10, char_key="siesta")
            voice "ch18_h_017"
            h "…………{#ch18_1_098}"
            k "…………"
            voice "ch18_si_005"
            si "…………{#ch18_1_099}"
            th "E-everyone's stares are scary. Maybe I got carried away.{#ch18_1_t011}"
            voice "ch18_s_043"
            s "Th-that was a joke. Let's call off the punishment.{#ch18_1_100}"
            voice "ch18_l_032"
            l "Understood, if that's what you wish, master.{#ch18_1_101}"
            jump ch18_1_0218_join
        "No, let's not{#ch18_1_c03}":
            voice "ch18_s_044"
            s "Why do I have to punish Louise? Isn't that weird?{#ch18_1_102}"
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch18_l_033"
            l "No, the maids' misdeeds are my failure to educate them. In other words, it's my responsibility.{#ch18_1_103}"
            voice "ch18_s_045"
            s "Misdeeds or not, they didn't really do anything wrong. You're overthinking it.{#ch18_1_104}"
            voice "ch18_l_034"
            l "Master… Thank you for your consideration.{#ch18_1_105}"
            th "I feel like I was misunderstood, but oh well.{#ch18_1_t012}"

    label ch18_1_0218_join:
    voice "ch18_l_035"
    l "Then, master, allow me to change your clothes.{#ch18_1_106}"
    stop music fadeout 0.5
    stop music fadeout 0.0
    play music "bgma20"
    voice "ch18_s_046"
    s "Ugh, now that you mention it, you did say that. It's fine, I can do it alone.{#ch18_1_107}"
    $ show_sprites("キュルケ メイド服 照れ ポーズＡ 左")
    voice "ch18_k_005"
    k "Oh my, master. The head maid is right.{#ch18_1_108}"
    $ show_sprites("シエスタ 基本服 照れ ポーズＡ 左")
    voice "ch18_si_006"
    si "That's right. Come, don't be shy. We'll be gentle.{#ch18_1_109}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch18_s_047"
    s "You two, your eyes look weird! And those hand movements…{#ch18_1_110}"
    $ show_sprites("シエスタ 照れ ポーズＢ")
    voice "ch18_si_007"
    si "There's nothing weird, is there?{#ch18_1_111}"
    $ show_sprites("キュルケ メイド服 照れ ポーズＢ 左")
    voice "ch18_k_006"
    k "Yes, nothing at all. Hohoho.{#ch18_1_112}"
    $ show_sprites("サイト 上着なし ポーズＡ 怒り")
    voice "ch18_s_048"
    s "No way! I'll change by myself!{#ch18_1_113}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 悲しみ 左")
    voice "ch18_l_036"
    l "Master, please don't be selfish.{#ch18_1_114}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch18_s_049"
    s "It's not selfish! Having a bunch of girls gang up to change me…{#ch18_1_115}"
    $ show_sprites("アンリエッタ メイド服 照れ ポーズＡ 左")
    voice "ch18_h_018"
    h "Fufu, please give up, master.{#ch18_1_116}"
    $ show_sprites("サイト 上着なし ポーズＡ 悲しみ")
    voice "ch18_s_050"
    s "Aaah, my last hope… If it's come to this, I'll run!{#ch18_1_117}"
    $ show_sprites("ルイズ メイド服 怒り ポーズＢ 左")
    voice "ch18_l_037"
    l "You won't get away!{#ch18_1_118}"
    $ show_sprites("キュルケ メイド服 ポーズＡ 笑い 右")
    $ fade_fx("stage")
    $ shake_fx()
    $ fade_fx("stage")
    voice "ch18_k_007"
    k "Master, caught you.{#ch18_1_119}"
    $ show_sprites("シエスタ 基本服 ポーズＡ 怒り 左")
    $ fade_fx("stage")
    $ shake_fx()
    $ fade_fx("stage")
    voice "ch18_si_008"
    si "I was first.{#ch18_1_120}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＡ 右")
    $ fade_fx("stage")
    $ shake_fx()
    $ fade_fx("stage")
    voice "ch18_h_019"
    h "Master belongs to everyone. He belongs to no one person.{#ch18_1_121}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ 左")
    voice "ch18_l_038"
    l "That's right. Let's all change master together, amicably.{#ch18_1_122}"
    $ fade_fx("flblack")
    voice "ch18_s_051"
    s "S-stop, stop iiit!{#ch18_1_123}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # scene 0218 end -> next book chapter; part boundary: jump ch18_2.
    jump ch18_2
