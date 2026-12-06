# ============================================================
# Chapter 21, part 2 — script-ch21_2.rpy
# JA canon: chapter_21_scenes0253-0261.txt, scenes 0256+0257 = 70+33 = 103 voices.
# label ch21_2; jump ch21_3 (PROVISIONAL stub). Symbolic assets PROVISIONAL.
# ============================================================

label ch21_2:

    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm18"
    $ fade_fx("ev00", type="cg")
    voice "ch21.2_l_001"
    l "‥‥‥‥。{#ch21_2_001}"
    $ fade_fx("flblack")
    stop sound
    play sound "seb13"
    $ show_sprites("デルフリンガー 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 ポーズＡ 悲しみ 右")
    voice "ch21.2_s_001"
    s "Hang in there, Louise. I'll get your heart back from inside the book soon.{#ch21_2_002}"
    $ show_sprites("デルフリンガー 悲しみ")
    voice "ch21.2_df_001"
    df "You sure talked big back there, partner. Are you really going alone? That's impossible.{#ch21_2_003}"
    $ show_sprites("サイト 呆れ")
    voice "ch21.2_s_002"
    s "‥‥‥‥。{#ch21_2_004}"
    $ show_sprites("デルフリンガー 平常")
    voice "ch21.2_df_002"
    df "Partner?{#ch21_2_005}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch21.2_s_003"
    s "No matter the situation, there are things you have to do.{#ch21_2_006}"
    voice "ch21.2_s_004"
    s "Besides, I'm not alone. Right, Derf?{#ch21_2_007}"
    $ show_sprites("デルフリンガー 悲しみ")
    voice "ch21.2_df_003"
    df "M-me?{#ch21_2_008}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch21.2_s_005"
    s "I'm counting on you.{#ch21_2_009}"
    voice "ch21.2_df_004"
    df "‥‥‥‥。{#ch21_2_010}"
    $ show_sprites("デルフリンガー 笑い")
    voice "ch21.2_df_005"
    df "You're impossible, partner! I can't do anything without me around, can you!{#ch21_2_011}"
    $ show_sprites("デルフリンガー 照れ")
    voice "ch21.2_df_006"
    df "I-it's not like I said that because you praised me. It just slipped out.{#ch21_2_012}"
    $ show_sprites("サイト 笑い")
    voice "ch21.2_s_006"
    s "Thanks.{#ch21_2_013}"
    $ show_sprites("デルフリンガー 平常")
    voice "ch21.2_df_007"
    df "But, you see.{#ch21_2_014}"
    voice "ch21.2_s_007"
    s "Hm?{#ch21_2_015}"
    voice "ch21.2_df_008"
    df "Well, I was wondering—if we go into a romance novel and you end up kissing me, what then?{#ch21_2_016}"
    $ show_sprites("サイト 呆れ")
    voice "ch21.2_s_008"
    s "Ugh. Spare me that, please.{#ch21_2_017}"
    voice "ch21.2_k_001"
    k "My, if you want a kiss, wouldn't I be better than that dirty old sword?{#ch21_2_018}"
    $ show_sprites("サイト 悲しみ")
    voice "ch21.2_s_009"
    s "Eh?{#ch21_2_019}"
    stop music fadeout 0.5
    $ show_sprites(None)
    $ show_sprites("タバサ 基本服 平常 ポーズＡ 左")
    $ show_sprites("キュルケ 基本服 平常 ポーズＢ 右")
    play music "bgmb02"
    voice "ch21.2_t_001"
    t "I heard the story.{#ch21_2_020}"
    voice "ch21.2_k_002"
    k "Louise, the only serious one among us, was absent, so I came to check on her……{#ch21_2_021}"
    $ show_sprites("キュルケ 笑い")
    voice "ch21.2_k_003"
    k "Looks like you got mixed up in something interesting again.{#ch21_2_022}"
    voice "ch21.2_s_010"
    s "Tabitha! Kirche!?{#ch21_2_023}"
    $ show_sprites(None)
    $ show_sprites("ティファニア 基本服 ポーズＢ 悲しみ 中央")
    voice "ch21.2_tf_001"
    tf "What happened? Is something wrong with Louise?{#ch21_2_024}"
    voice "ch21.2_s_011"
    s "Tiffania!{#ch21_2_025}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー 基本服 ポーズＡ 呆れ 左")
    $ show_sprites("ギーシュ 基本服 ポーズＡ 笑い 右")
    voice "ch21.2_g_001"
    g "Hah hah hah! I don't know what happened, but now that I'm here, you can relax!{#ch21_2_026}"
    voice "ch21.2_m_001"
    m "You two are causing trouble as always, I see.{#ch21_2_027}"
    voice "ch21.2_s_012"
    s "Montmon!! So everyone came……{#ch21_2_028}"
    $ show_sprites("ギーシュ ポーズＢ 悲しみ")
    voice "ch21.2_g_002"
    g "I-I'm here too, you know?{#ch21_2_029}"
    voice "ch21.2_s_013"
    s "We shouldn't talk here. Come inside, everyone.{#ch21_2_030}"
    $ fade_fx("flblack")
    stop sound
    play sound "seb13"
    $ show_sprites("タバサ 出 左")
    $ show_sprites("キュルケ 出 平常 ポーズＡ 右")
    voice "ch21.2_k_004"
    k "Mm, pardon the intrusion.{#ch21_2_031}"
    $ fade_fx("flblack")
    $ fade_fx("ev00", type="cg")
    voice "ch21.2_t_002"
    t "Sleeping.{#ch21_2_032}"
    voice "ch21.2_l_002"
    l "‥‥‥‥。{#ch21_2_033}"
    voice "ch21.2_s_014"
    s "Right. She just keeps sleeping.{#ch21_2_034}"
    voice "ch21.2_k_005"
    k "I see. A sleeping beauty, then.{#ch21_2_035}"
    voice "ch21.2_m_002"
    m "Move aside a moment. I'll look at her water spirit power.{#ch21_2_036}"
    voice "ch21.2_m_003"
    m "……No anomaly in the water spirit power circulating in her body. A curse, perhaps?{#ch21_2_037}"
    voice "ch21.2_t_003"
    t "No. She's lost her…… heart.{#ch21_2_038}"
    voice "ch21.2_m_004"
    m "Heart? How can you tell?{#ch21_2_039}"
    $ fade_fx("flblack")
    $ show_sprites("サイト 出 ポーズＢ 悲しみ 左")
    $ show_sprites("ギーシュ 出 悲しみ 右")
    voice "ch21.2_s_015"
    s "Tabitha heard what I said earlier. It's the library's Old Books.{#ch21_2_040}"
    voice "ch21.2_g_003"
    g "Old Books?{#ch21_2_041}"
    voice "ch21.2_s_016"
    s "Actually……{#ch21_2_042}"
    th "・　・　・{#ch21_2_t001}"
    $ fade_fx("flblack")
    $ show_sprites("モンモランシー 出 悲しみ 左")
    $ show_sprites("ティファニア 出 ポーズＡ 悲しみ 右")
    voice "ch21.2_m_005"
    m "Hmm. To think such a thing could really happen. Like a fairy tale.{#ch21_2_043}"
    voice "ch21.2_tf_002"
    tf "How can we save Louise?{#ch21_2_044}"
    $ show_sprites("ティファニア hide")
    $ show_sprites("サイト 出 ポーズＡ 悲しみ 右")
    voice "ch21.2_s_017"
    s "They say if I enter the book's world and finish the story, I can get Louise's power back……{#ch21_2_045}"
    $ show_sprites("モンモランシー 呆れ")
    voice "ch21.2_m_006"
    m "Enter the book's world? You mean becoming a character in the story?{#ch21_2_046}"
    $ show_sprites("サイト 呆れ")
    voice "ch21.2_s_018"
    s "Yeah.{#ch21_2_047}"
    $ show_sprites(None)
    $ show_sprites("タバサ 出 左")
    $ show_sprites("キュルケ 出 ポーズＢ 笑い 右")
    voice "ch21.2_k_006"
    k "That sounds fun! Fufu, becoming lovers with my darling……{#ch21_2_048}"
    $ show_sprites("タバサ 悲しみ")
    voice "ch21.2_t_004"
    t "Wicked scheme.{#ch21_2_049}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー 出 左")
    $ show_sprites("ギーシュ 出 照れ ポーズＡ 右")
    voice "ch21.2_g_004"
    g "Ah, so it's possible for me and Montmorency to be married too.{#ch21_2_050}"
    $ show_sprites("モンモランシー 照れ")
    voice "ch21.2_m_007"
    m "What are you saying? Would you be satisfied being married only inside a book?{#ch21_2_051}"
    $ show_sprites("ギーシュ ポーズＢ 悲しみ")
    voice "ch21.2_g_005"
    g "T-that's……{#ch21_2_052}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 ポーズＡ 中央 笑い")
    voice "ch21.2_s_019"
    s "……So you'll all lend me a hand?{#ch21_2_053}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 左")
    $ show_sprites("ティファニア 出 ポーズＢ 笑い 右")
    voice "ch21.2_tf_003"
    tf "Of course. We're friends, after all.{#ch21_2_054}"
    $ show_sprites("サイト 呆れ")
    voice "ch21.2_s_020"
    s "But it sounds really dangerous……{#ch21_2_055}"
    $ show_sprites("ティファニア hide")
    $ show_sprites("キュルケ 出 ポーズＢ 笑い 右")
    voice "ch21.2_k_007"
    k "As long as I'm with my darling, any danger sounds like a sweet, passionate love song.{#ch21_2_056}"
    $ show_sprites("サイト hide")
    $ show_sprites("タバサ 出 平常 左")
    voice "ch21.2_t_005"
    t "……It's fine.{#ch21_2_057}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ 出 中央 ポーズＢ 笑い")
    voice "ch21.2_g_006"
    g "Hah hah hah! A classmate is in trouble. Why would I hesitate!{#ch21_2_058}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 ポーズＡ 中央 笑い")
    voice "ch21.2_s_021"
    s "Kirche…… Tabitha…… Tifa…… Montmon…… Thank you, everyone……!{#ch21_2_059}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 左")
    $ show_sprites("ギーシュ 出 ポーズＡ 悲しみ 右")
    voice "ch21.2_g_007"
    g "Say, Saito? I-I'm here too?{#ch21_2_060}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 基本服 ポーズＡ 中央 怒り")
    voice "ch21.2_si_001"
    si "P-please take me with you!{#ch21_2_061}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 出 左")
    $ show_sprites("サイト 出 怒り 右")
    voice "ch21.2_s_022"
    s "Siesta!?{#ch21_2_062}"
    $ show_sprites("シエスタ 悲しみ")
    voice "ch21.2_si_002"
    si "I-I'm sorry! I didn't mean to eavesdrop, but……{#ch21_2_063}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch21.2_s_023"
    s "No, Siesta. I appreciate it, but it's too dangerous.{#ch21_2_064}"
    $ show_sprites("シエスタ 怒り")
    voice "ch21.2_si_003"
    si "Please! I want to be useful to Saito-san too!{#ch21_2_065}"
    $ show_sprites("シエスタ 呆れ")
    voice "ch21.2_si_004"
    si "Besides, you don't know what's in the book, do you?{#ch21_2_066}"
    $ show_sprites("シエスタ 平常")
    voice "ch21.2_si_005"
    si "If it's a cookbook, I'm sure I could help!{#ch21_2_067}"
    $ show_sprites("サイト ポーズＡ 笑い")
    voice "ch21.2_s_024"
    s "That's true…… Then, can I count on you, Siesta?{#ch21_2_068}"
    $ show_sprites("シエスタ 笑い")
    voice "ch21.2_si_006"
    si "Yes!{#ch21_2_069}"
    $ fade_fx("flblack")
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    voice "ch21.2_s_025"
    s "All right, with everyone here I think we can manage. Let's go to the library!{#ch21_2_070}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm29"
    th "We split into two carriages and hurried to the library.{#ch21_2_t002}"
    $ fade_fx("flblack")
    $ show_sprites("キュルケ 基本服 平常 ポーズＡ 悲しみ 右")
    $ show_sprites("サイト 基本服 平常 ポーズＡ 左")
    voice "ch21.2_k_008"
    k "Even so—books with magical power. Could such a thing really be true?{#ch21_2_071}"
    voice "ch21.2_s_026"
    s "Rivel said so, but……{#ch21_2_072}"
    $ show_sprites("キュルケ hide")
    $ show_sprites("シエスタ 基本服 平常 ポーズＢ 右")
    voice "ch21.2_si_007"
    si "I heard from my grandfather. They say everything in this world has a soul.{#ch21_2_073}"
    voice "ch21.2_si_008"
    si "So nothing should ever be wasted, he said.{#ch21_2_074}"
    th "Siesta's grandfather was like me—someone who came to this world from Japan. It's a Japanese way of thinking.{#ch21_2_t003}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("キュルケ 基本服 平常 ポーズＡ 右")
    voice "ch21.2_k_009"
    k "Hmm…… Your grandfather had an interesting way of thinking.{#ch21_2_075}"
    voice "ch21.2_k_010"
    k "There is spirit power, after all. Perhaps you could say souls dwell in things.{#ch21_2_076}"
    voice "ch21.2_s_027"
    s "It started with a rumor about a ghost in the library. I never thought it would turn into this……{#ch21_2_077}"
    $ show_sprites("キュルケ hide")
    $ show_sprites("タバサ 基本服 ポーズＢ 疑念 右")
    voice "ch21.2_t_006"
    t "A-aa.{#ch21_2_078}"
    voice "ch21.2_s_028"
    s "Tabitha? W-what's wrong?{#ch21_2_079}"
    voice "ch21.2_t_007"
    t "……Nothing.{#ch21_2_080}"
    voice "ch21.2_s_029"
    s "Really? Then it's fine……{#ch21_2_081}"
    $ show_sprites("タバサ hide")
    $ show_sprites("シエスタ 基本服 ポーズＢ 悲しみ 右")
    voice "ch21.2_si_009"
    si "Saito-san, I couldn't hear earlier—what was that about something in the library?{#ch21_2_082}"
    voice "ch21.2_s_030"
    s "Well……{#ch21_2_083}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("タバサ 基本服 ポーズＢ 疑念 右")
    voice "ch21.2_t_008"
    t "A-aa-aa-aa.{#ch21_2_084}"
    voice "ch21.2_s_031"
    s "Ta-Tabitha?{#ch21_2_085}"
    voice "ch21.2_t_009"
    t "Nothing.{#ch21_2_086}"
    $ show_sprites("サイト hide")
    $ show_sprites("キュルケ 基本服 ポーズＢ 笑い 左")
    voice "ch21.2_k_011"
    k "Hmm? Oh my—Tabitha, could you by any chance……?{#ch21_2_087}"
    voice "ch21.2_t_010"
    t "No. Absolutely not.{#ch21_2_088}"
    voice "ch21.2_k_012"
    k "Mm-hmm, so that's how it is. That's unexpected.{#ch21_2_089}"
    voice "ch21.2_t_011"
    t "No. Absolutely not.{#ch21_2_090}"
    $ show_sprites("キュルケ hide")
    $ show_sprites("サイト 基本服 ポーズＢ 笑い 左")
    voice "ch21.2_s_032"
    s "What? What's unexpected?{#ch21_2_091}"
    $ show_sprites("タバサ hide")
    $ show_sprites("シエスタ 基本服 ポーズＡ 笑い 右")
    voice "ch21.2_si_010"
    si "Ah, I get it! Miss Tabitha is scared of ghosts, isn't she!?{#ch21_2_092}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("タバサ 基本服 ポーズＡ 悲しみ 右")
    voice "ch21.2_t_012"
    t "No.{#ch21_2_093}"
    $ show_sprites("サイト 笑い")
    voice "ch21.2_s_033"
    s "Hahaha, so that's it! You have a cute side, Tabitha!{#ch21_2_094}"
    $ show_sprites("タバサ 怒り")
    voice "ch21.2_t_013"
    t "‥‥‥‥。{#ch21_2_095}"
    $ show_sprites("サイト 悲しみ")
    voice "ch21.2_s_034"
    s "Whoa, you're angry!? Don't hold your staff in the carriage!{#ch21_2_096}"
    $ show_sprites("サイト hide")
    $ show_sprites("キュルケ 基本服 ポーズＢ 笑い 左")
    voice "ch21.2_k_013"
    k "That's right, Tabitha. I thought there was nothing you feared, but being cute suits you.{#ch21_2_097}"
    $ show_sprites("タバサ 疑念")
    voice "ch21.2_t_014"
    t "I'm not afraid. Ghosts don't exist.{#ch21_2_098}"
    th "If you think they don't exist, you shouldn't be scared of them……{#ch21_2_t004}"
    $ fade_fx("flblack")
    $ show_sprites(None)
    voice "ch21.2_si_011"
    si "Speaking of ghosts, there's a forest in my hometown village where a great battle took place long ago.{#ch21_2_099}"
    th "(Twitch.){#ch21_2_t005}"
    voice "ch21.2_si_012"
    si "And if you go into that forest alone late at night, you hear the voices of knights from nowhere……{#ch21_2_100}"
    voice "ch21.2_t_015"
    t "A-aa.{#ch21_2_101}"
    voice "ch21.2_si_013"
    si "And then, and then!{#ch21_2_102}"
    voice "ch21.2_t_016"
    t "A-aa.{#ch21_2_103}"
    th "Siesta's ghost story continued until we reached the library. She knew exactly what she was doing……{#ch21_2_t006}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    jump ch21_3
