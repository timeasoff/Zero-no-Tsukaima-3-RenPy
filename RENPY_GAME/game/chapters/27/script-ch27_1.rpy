# ============================================================
# Chapter 27, part 1 - script-ch27_1.rpy
# JA canon: chapter_27_scenes0292-0301.txt, scenes 0292-0293 = 117 voices.
# label ch27; jump ch27_2 (stub). JA verbatim from events_full.
# Naming per AGENTS.md §3: part 1 label `ch27`, voices `ch27_<spk>_<NNN>`
# (no dot); parts 2+ use `ch27.<M>_*`. Deviation of ch25/26 noted in log.
# LIKE evals at 0292 start: f.tundere=245 ported as zero_tundele (PROVISIONAL,
# precedent ch19_1:19); like_X resets NOT ported (PS2 0..255 vs project -100..+100).
# TITLE card per scene = chapter-title artifact (not ported, same as ch25/26).
# Sympathy: no changes in this part.
# ============================================================

label ch27:

    $ renpy.store.zero_tundele = 245
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb02"
    $ fade_fx("flblack")
    $ show_sprites("ルイズ_基本服_平常_poseA_left")
    $ show_sprites("アンリエッタ_基本服_平常_poseA_right")
    voice "ch27_h_001"
    h "It's a small room, but please make yourself at home.{#ch27_001}"
    voice "ch27_l_001"
    l "Thank you very much. To think you would prepare such a room just for me.{#ch27_002}"
    $ show_sprites("アンリエッタ_笑い")
    voice "ch27_h_002"
    h "Please do not mind. I am your friend, after all.{#ch27_003}"
    $ show_sprites("ルイズ_笑い")
    voice "ch27_l_002"
    l "What a kind thing to say. I'm truly touched!{#ch27_004}"
    $ show_sprites("ルイズ_平常")
    voice "ch27_l_003"
    l "But what about the others? It seems there's only this one room.{#ch27_005}"
    $ show_sprites("アンリエッタ hide")
    $ show_sprites("エレオノール_基本服_平常_poseA_right")
    voice "ch27_e_001"
    e "It's fine. We're returning to the academy from here.{#ch27_006}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("サイト_基本服_悲しみ_poseA_left")
    voice "ch27_s_001"
    s "Huh? Is that so?{#ch27_007}"
    $ show_sprites("エレオノール hide")
    $ show_sprites("キュルケ_基本服_平常_poseA_right")
    voice "ch27_k_001"
    k "That's right. We'll be heading back to the academy for now, too. Besides, we have to report to the headmaster.{#ch27_008}"
    $ show_sprites("キュルケ hide")
    $ show_sprites("タバサ_基本服_平常_poseA_right")
    voice "ch27_t_001"
    t "I have to make up for the classes I missed too.{#ch27_009}"
    $ show_sprites("サイト_平常")
    voice "ch27_s_002"
    s "I see, you're right. Thanks for all your help up to now, everyone.{#ch27_010}"
    $ show_sprites("タバサ hide")
    $ show_sprites("キュルケ_笑い_poseB_right")
    voice "ch27_k_002"
    k "Darling, what are you saying? How stuffy of you.{#ch27_011}"
    $ show_sprites("サイト hide")
    $ show_sprites("ティファニア_基本服_平常_poseB_left")
    voice "ch27_tf_001"
    tf "That's right. We all came together for a dear friend.{#ch27_012}"
    $ show_sprites("ティファニア_笑い")
    voice "ch27_tf_002"
    tf "Please don't mind.{#ch27_013}"
    $ show_sprites("キュルケ hide")
    $ show_sprites("ルイズ_poseB_right")
    voice "ch27_l_004"
    l "Thank you all so much.{#ch27_014}"
    $ show_sprites("ティファニア hide")
    $ show_sprites("カトレア_基本服_平常_poseA_left")
    voice "ch27_c_001"
    c "Do take this opportunity to rest well and recover, now.{#ch27_015}"
    $ show_sprites("カトレア hide")
    $ show_sprites("エレオノール_left")
    voice "ch27_e_002"
    e "Yes. You're exhausted in both body and mind, so you should get some rest.{#ch27_016}"
    voice "ch27_l_005"
    l "Very well. I'll gratefully accept your kind offer.{#ch27_017}"
    $ show_sprites("エレオノール_悲しみ_poseB")
    voice "ch27_e_003"
    e "……Tsk. I have preparations to make for the journey home, so I'll leave it at this. Now then, excuse me for leaving first.{#ch27_018}"
    $ show_sprites("allchar hide")
    $ show_sprites("ルイズ_悲しみ_poseA_center")
    voice "ch27_l_006"
    l "Um…… Did I perhaps do something to offend her?{#ch27_019}"
    $ show_sprites("allchar hide")
    $ show_sprites("ルイズ_悲しみ_poseA_right")
    $ show_sprites("カトレア_poseB_left")
    voice "ch27_c_002"
    c "You don't need to worry about it. My sister is always like that.{#ch27_020}"
    $ show_sprites("カトレア hide")
    $ show_sprites("サイト_悲しみ_poseA_left")
    th "Little sister must be so irritated by all this coldness.{#ch27_t001}"
    th "But I can't blame Louise either. Is that what's showing in my expression?{#ch27_t002}"
    th "Everyone says she'll heal slowly, but I still want her to recover as soon as possible.{#ch27_t003}"
    $ show_sprites("ルイズ_呆れ_poseB")
    voice "ch27_l_007"
    l "Um, Saito-san? Is something the matter?{#ch27_021}"
    $ show_sprites("サイト_平常")
    voice "ch27_s_003"
    s "Huh? Was I making a weird face?{#ch27_022}"
    voice "ch27_l_008"
    l "Your face looked a bit stern…… If I was rude, I'm sorry.{#ch27_023}"
    voice "ch27_s_004"
    s "Don't worry about it. Louise didn't do anything wrong.{#ch27_024}"
    $ show_sprites("ルイズ_poseA")
    voice "ch27_l_009"
    l "Yes……{#ch27_025}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    th "・　・　・{#ch27_t900}"
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb03"
    $ fade_fx("flblack")
    $ show_sprites("デルフリンガー_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch27_df_001"
    df "When someone who's been so noisy all of a sudden disappears, it feels kind of lonely……{#ch27_026}"
    $ show_sprites("サイト_呆れ")
    voice "ch27_s_005"
    s "Would you get lonely?{#ch27_027}"
    voice "ch27_df_002"
    df "Like hell I would.{#ch27_028}"
    $ show_sprites("デルフリンガー hide")
    $ show_sprites("ルイズ_悲しみ_poseB_left")
    voice "ch27_l_010"
    l "Ah…… I'm fine, really.{#ch27_029}"
    $ show_sprites("サイト hide")
    $ show_sprites("キュルケ_平常_poseA_right")
    voice "ch27_k_003"
    k "Call on me right away if anything happens. I'll come running anytime.{#ch27_030}"
    $ show_sprites("ルイズ_笑い")
    voice "ch27_l_011"
    l "Yes, thank you very much.{#ch27_031}"
    $ show_sprites("キュルケ hide")
    $ show_sprites("タバサ_right")
    voice "ch27_t_002"
    t "We should be going soon.{#ch27_032}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("ティファニア_平常_poseA_left")
    voice "ch27_tf_003"
    tf "Saito-san, please take good care of Louise.{#ch27_033}"
    $ show_sprites("タバサ hide")
    $ show_sprites("サイト_平常_poseB_right")
    voice "ch27_s_006"
    s "Oh, I know.{#ch27_034}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_基本服_平常_poseA_right")
    voice "ch27_si_001"
    si "I'll attend to Miss Vallière too. So please rest easy.{#ch27_035}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("アンリエッタ_平常_poseB_right")
    voice "ch27_h_003"
    h "If you're within the castle walls, I can visit here when I get the chance as well.{#ch27_036}"
    $ show_sprites("アンリエッタ hide")
    $ show_sprites("サイト_right")
    voice "ch27_s_007"
    s "That's settled then. There's no problem at all.{#ch27_037}"
    $ show_sprites("ティファニア hide")
    $ show_sprites("ルイズ_平常_poseB_left")
    voice "ch27_l_012"
    l "R-right…… Thank you all for your concern.{#ch27_038}"
    $ show_sprites("サイト hide")
    $ show_sprites("タバサ_right")
    voice "ch27_t_003"
    t "Well then.{#ch27_039}"
    $ show_sprites("タバサ hide")
    $ show_sprites("キュルケ_right")
    voice "ch27_k_004"
    k "See you later. I hope we can meet again at the academy.{#ch27_040}"
    $ show_sprites("キュルケ hide")
    $ show_sprites("ティファニア_poseB_right")
    voice "ch27_tf_004"
    tf "Goodbye.{#ch27_041}"
    $ show_sprites("ティファニア hide")
    $ show_sprites("カトレア_right")
    voice "ch27_c_003"
    c "See you later, Louise.{#ch27_042}"
    $ show_sprites("ルイズ_笑い")
    voice "ch27_l_013"
    l "Yes, thank you all so much. Let's meet again soon.{#ch27_043}"
    $ show_sprites("allchar hide")
    $ show_sprites("シエスタ_平常_left")
    $ show_sprites("サイト_平常_poseA_right")
    voice "ch27_si_002"
    si "They've gone, haven't they.{#ch27_044}"
    voice "ch27_s_008"
    s "Oh, yes.{#ch27_045}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("アンリエッタ_平常_poseA_left")
    voice "ch27_h_004"
    h "Now then, I shall return to my duties shortly. If anything happens, please call upon the guards.{#ch27_046}"
    $ show_sprites("サイト hide")
    $ show_sprites("ルイズ_平常_poseA_right")
    voice "ch27_l_014"
    l "Yes, thank you very much. Your Majesty.{#ch27_047}"
    voice "ch27_h_005"
    h "Familiar-san, I'm leaving Louise in your care.{#ch27_048}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("サイト_笑い_poseB_right")
    voice "ch27_s_009"
    s "Of course.{#ch27_049}"
    voice "ch27_h_006"
    h "Well then.{#ch27_050}"
    $ show_sprites("アンリエッタ hide")
    $ show_sprites("ルイズ_呆れ_poseB_left")
    voice "ch27_l_015"
    l "……Haa.{#ch27_051}"
    $ show_sprites("サイト_呆れ")
    voice "ch27_s_010"
    s "What's wrong? You look tired.{#ch27_052}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch27_l_016"
    l "I suppose I was a little tense. Being in front of everyone after all……{#ch27_053}"
    $ show_sprites("サイト_悲しみ_poseA")
    voice "ch27_s_011"
    s "I see. There were a lot of people.{#ch27_054}"
    th "From Louise's perspective, they're all strangers. If so many strangers were right in front of her, it's no wonder she'd be nervous.{#ch27_t004}"
    th "I thought she might be used to them by now, but she really hasn't opened up to them yet.{#ch27_t005}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("デルフリンガー_left")
    voice "ch27_df_003"
    df "The girl has turned out more obedient than expected, it seems. Partner, you'd better be a little more careful, hm?{#ch27_055}"
    $ show_sprites("サイト_平常")
    voice "ch27_s_012"
    s "Yeah, I know.{#ch27_056}"
    th "No matter how long it takes, I'll bring the old Louise back.{#ch27_t006}"
    $ show_sprites("デルフリンガー hide")
    $ show_sprites("ルイズ_悲しみ_poseA_left")
    voice "ch27_l_017"
    l "Saito-san, Siesta-san, I'm sorry.{#ch27_057}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_平常_poseA_right")
    voice "ch27_si_003"
    si "Eh, what's wrong suddenly?{#ch27_058}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_平常_poseA_right")
    voice "ch27_s_013"
    s "I told you, there's nothing to apologize for.{#ch27_059}"
    $ show_sprites("ルイズ_poseB")
    voice "ch27_l_018"
    l "But everyone is pained by the fact that my memories won't come back.{#ch27_060}"
    $ show_sprites("ルイズ_呆れ")
    voice "ch27_l_019"
    l "And yet, I'm glad you're all so kind to me.{#ch27_061}"
    voice "ch27_l_020"
    l "But I want to become my real self soon. I don't want to see your suffering faces.{#ch27_062}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_笑い_right")
    voice "ch27_si_004"
    si "There's no need to rush your recovery. Hurrying can sometimes backfire.{#ch27_063}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_平常_right")
    voice "ch27_s_014"
    s "It's the same as falling ill. Even if you try hard on your own, it won't heal right away.{#ch27_064}"
    voice "ch27_s_015"
    s "But I'm sure you'll heal properly, so for now, think about taking your time with it.{#ch27_065}"
    $ show_sprites("ルイズ_平常_poseA")
    voice "ch27_l_021"
    l "Yes, you're right. Thank goodness you two are so kind.{#ch27_066}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_照れ_poseA_right")
    voice "ch27_si_005"
    si "Not at all. I'm only doing what's natural.{#ch27_067}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_right")
    voice "ch27_s_016"
    s "I feel the same. I'm only doing this because I want to.{#ch27_068}"
    voice "ch27_l_022"
    l "I want to get better soon too. So I'll do my best.{#ch27_069}"
    $ show_sprites("ルイズ_笑い_poseB")
    voice "ch27_l_023"
    l "Oh, I wasn't supposed to try too hard, was I? Fufu, this is complicated.{#ch27_070}"
    $ fade_fx("flblack")
    th "Talking with her like this, she looks like such a cute girl.{#ch27_t007}"
    th "But the Louise right now isn't the Louise I know……{#ch27_t008}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb15"
    $ fade_fx("flblack")
    $ show_sprites("デルフリンガー_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch27_s_017"
    s "But just waiting for recovery to happen would only waste time.{#ch27_071}"
    voice "ch27_df_004"
    df "This isn't like an illness. Maybe we should do something to find a trigger, just in case.{#ch27_072}"
    $ show_sprites("デルフリンガー hide")
    $ show_sprites("ルイズ_基本服_悲しみ_poseA_left")
    voice "ch27_l_024"
    l "A trigger…… is it……{#ch27_073}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("シエスタ_基本服_笑い_poseA_left")
    voice "ch27_si_006"
    si "Oh, I have an idea — how about going out into town?{#ch27_074}"
    $ show_sprites("サイト_呆れ")
    voice "ch27_s_018"
    s "Into town?{#ch27_075}"
    $ show_sprites("シエスタ_平常")
    voice "ch27_si_007"
    si "Yes. Going out into town provides all sorts of stimulation.{#ch27_076}"
    voice "ch27_si_008"
    si "Perhaps among it all, there might be a hint that helps you recover your memories.{#ch27_077}"
    $ show_sprites("サイト_平常")
    voice "ch27_s_019"
    s "Oh, yes, that's certainly possible. And staying in the castle would just be boring anyway. Louise, want to go check it out?{#ch27_078}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_悲しみ_poseB_left")
    voice "ch27_l_025"
    l "Um, would I be going alone?{#ch27_079}"
    voice "ch27_s_020"
    s "Of course I'll come along. Siesta, you're going with us too, right?{#ch27_080}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("シエスタ_left")
    voice "ch27_si_009"
    si "No, it's fine. Please, you two go.{#ch27_081}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27_s_021"
    s "Why aren't you coming with us?{#ch27_082}"
    menu:
        "Because you have other work?{#ch27_e01}":
            $ show_sprites("サイト_呆れ")
            voice "ch27_s_022"
            s "Do you have other work to do?{#ch27_083}"
            $ show_sprites("シエスタ_笑い")
            voice "ch27_si_010"
            si "Yes, since I'm staying here as well, I have other things to do.{#ch27_084}"
            $ show_sprites("サイト_平常")
            voice "ch27_s_023"
            s "I see, in that case it can't be helped.{#ch27_085}"
            $ show_sprites("シエスタ_疑念")
            voice "ch27_si_011"
            si "……Actually, I'm entrusted with nothing besides caring for Miss Vallière, you know.{#ch27_086}"
            $ show_sprites("サイト_悲しみ")
            voice "ch27_s_024"
            s "Eh, what did you say?{#ch27_087}"
            $ show_sprites("シエスタ_笑い")
            voice "ch27_si_012"
            si "No, nothing at all.{#ch27_088}"
            jump ch27_0293_join
        "Are you being considerate?{#ch27_e02}":
            $ show_sprites("サイト_呆れ")
            voice "ch27_s_025"
            s "Maybe you're just being thoughtful out of kindness?{#ch27_089}"
            $ show_sprites("シエスタ_平常_poseB")
            voice "ch27_si_013"
            si "I'm not doing anything that requires such consideration. It's just that recovering Miss Vallière's memories is the top priority right now.{#ch27_090}"
            $ show_sprites("シエスタ_poseA")
            voice "ch27_si_014"
            si "So I'm simply lending Saito-san to you for a short while.{#ch27_091}"
            $ show_sprites("サイト_疑念")
            voice "ch27_s_026"
            s "Since when did I become one of Siesta's belongings……{#ch27_092}"
            voice "ch27_si_015"
            si "Saito-san. You shouldn't dwell on such things.{#ch27_093}"
            jump ch27_0293_join
        "Because it's a hassle?{#ch27_e03}":
            $ show_sprites("サイト_呆れ")
            voice "ch27_s_027"
            s "Or do you just find it a hassle?{#ch27_094}"
            $ show_sprites("シエスタ_怒り")
            voice "ch27_si_016"
            si "That's not it! Saito-san, were you looking at me like that?{#ch27_095}"
            $ show_sprites("シエスタ hide")
            $ show_sprites("ルイズ_怒り_left")
            voice "ch27_l_026"
            l "Siesta-san, that's not fair.{#ch27_096}"
            $ show_sprites("サイト_怒り")
            voice "ch27_s_028"
            s "Wait wait, it was just a joke!{#ch27_097}"
            $ show_sprites("ルイズ hide")
            $ show_sprites("シエスタ_平常_left")
            voice "ch27_si_017"
            si "Indeed, then it's all fine.{#ch27_098}"
            $ show_sprites("サイト_poseB")
            voice "ch27_s_029"
            s "Come on, snap out of it!{#ch27_099}"
            voice "ch27_si_018"
            si "I have other things to do, and besides, I think it's more convenient for the two of you.{#ch27_100}"
            $ show_sprites("サイト_平常_poseA")
            voice "ch27_s_030"
            s "I see…… If Siesta puts it that way, the two of us will go.{#ch27_101}"
            voice "ch27_si_019"
            si "Yes, please do.{#ch27_102}"
    label ch27_0293_join:
    $ show_sprites("サイト_平常_poseB")
    voice "ch27_s_031"
    s "Louise, would it be alright if just the two of us went out?{#ch27_103}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_平常_poseB_left")
    voice "ch27_l_027"
    l "Yes, I don't mind. Though really, I'd be grateful if Siesta-san came too.{#ch27_104}"
    voice "ch27_l_028"
    l "But since she has other work, I won't complain.{#ch27_105}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_悲しみ_right")
    voice "ch27_si_020"
    si "Why would it be better for me to come along as well?{#ch27_106}"
    $ show_sprites("ルイズ_照れ")
    voice "ch27_l_029"
    l "Well, going out one-on-one with a man, it feels rather like a date, doesn't it……{#ch27_107}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_照れ_poseA_right")
    voice "ch27_s_032"
    s "Buh!?{#ch27_108}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_笑い_right")
    voice "ch27_si_021"
    si "R-right. B-but, this is strictly for recovering your memories.{#ch27_109}"
    $ show_sprites("シエスタ_平常_poseA")
    voice "ch27_si_022"
    si "Such improper feelings would be rude to Saito-san, you know?{#ch27_110}"
    $ show_sprites("ルイズ_平常_poseA")
    voice "ch27_l_030"
    l "You're right. Saito-san, I'm sorry.{#ch27_111}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_平常_poseA_right")
    voice "ch27_s_033"
    s "There's nothing to apologize for. I'm happy too that I get to go out with a girl.{#ch27_112}"
    $ show_sprites("ルイズ_笑い_poseB")
    voice "ch27_l_031"
    l "R-right? Hearing you say that makes me happy too.{#ch27_113}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("シエスタ_left")
    voice "ch27_si_023"
    si "Well then, this interloper shall take her leave. Saito-san, do your best.{#ch27_114}"
    voice "ch27_s_034"
    s "Ah, yeah.{#ch27_115}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_left")
    voice "ch27_s_035"
    s "Well then, let's get ready and head out.{#ch27_116}"
    $ show_sprites("ルイズ_平常")
    voice "ch27_l_032"
    l "Yes!{#ch27_117}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    jump ch27_2