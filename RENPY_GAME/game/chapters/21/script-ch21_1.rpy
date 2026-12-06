# ============================================================
# Chapter 21, part 1 — script-ch21_1.rpy
# JA canon: chapter_21_scenes0253-0261.txt, scenes 0253+0254+0255 = 26+61+20 = 107 voices.
# label ch21_1; jump ch21_2 (PROVISIONAL stub). Symbolic assets PROVISIONAL.
# Sympathy: none in these scenes. `f.tundere=245` at chapter start -> PROVISIONAL/RECONCILE.
# ============================================================

label ch21_1:

    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb27"
    $ fade_fx("ev00", type="cg")
    $ show_sprites("サイト 基本服 ポーズＡ 中央 怒り")
    th "I put Louise, who had collapsed in the library, to bed in the waiting room. Of course, Siesta changed her clothes too.{#ch21_1_t001}"
    th "And even though morning had come, Louise showed no sign of waking. She just kept sleeping.{#ch21_1_t002}"
    voice "ch21.1_s_001"
    s "Hey, Derf, don't you know anything!? Louise has been asleep ever since!{#ch21_1_001}"
    $ show_sprites(None)
    $ show_sprites("デルフリンガー 基本服 ポーズＡ 悲しみ 左")
    $ show_sprites("サイト 出 右")
    voice "ch21.1_df_001"
    df "Don't ask me.{#ch21_1_002}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch21.1_s_002"
    s "You're useless! You're a legend, aren't you!? Don't you have any wisdom or knowledge?{#ch21_1_003}"
    $ show_sprites("デルフリンガー 怒り")
    voice "ch21.1_df_002"
    df "Even so!? Sorry, yeah, I'm a legend, but that doesn't mean I know everything!{#ch21_1_004}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch21.1_s_003"
    s "What a useless legend.{#ch21_1_005}"
    $ show_sprites("デルフリンガー 平常")
    voice "ch21.1_df_003"
    df "That's a nasty way to put it! But I'll forgive you. And……{#ch21_1_006}"
    $ show_sprites("サイト 呆れ")
    voice "ch21.1_s_004"
    s "And what, exactly?{#ch21_1_007}"
    voice "ch21.1_df_004"
    df "After all, no matter what you say, you're still worried about that girl, aren't you?{#ch21_1_008}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch21.1_s_005"
    s "That's not it at all!{#ch21_1_009}"
    $ show_sprites("サイト 呆れ")
    voice "ch21.1_s_006"
    s "I'm just…… yeah, as her familiar, I'm just worried about her. R-really, that's all!{#ch21_1_010}"
    $ show_sprites("デルフリンガー 笑い")
    voice "ch21.1_df_005"
    df "Heh heh, is that so? You two really are alike, partner.{#ch21_1_011}"
    $ show_sprites("サイト 怒り")
    voice "ch21.1_s_007"
    s "N-not true!{#ch21_1_012}"
    $ flash_fx("flwhite")
    $ show_sprites(None)
    $ fade_fx("ev01a", type="cg")
    $ flash_fx("flwhite", hide=True)
    voice "ch21.1_l_001"
    l "Mm…… Who are you?{#ch21_1_013}"
    voice "ch21.1_l_002"
    l "Who are you? And…… who am I?{#ch21_1_014}"
    $ flash_fx("flwhite")
    $ show_sprites("デルフリンガー 出 平常 左")
    $ show_sprites("サイト 出 ポーズＡ 呆れ 右")
    $ flash_fx("flwhite", hide=True)
    th "I mean, this is an abnormal situation. Anyone would be worried, right?{#ch21_1_t003}"
    $ show_sprites("サイト 悲しみ")
    voice "ch21.1_s_008"
    s "But really, what's the cause?{#ch21_1_015}"
    voice "ch21.1_df_006"
    df "Nn, nn!? Now that you mention it, I remember something.{#ch21_1_016}"
    $ show_sprites("サイト 平常")
    voice "ch21.1_s_009"
    s "You remembered!? You really are the legendary sword!{#ch21_1_017}"
    $ show_sprites("デルフリンガー 悲しみ")
    voice "ch21.1_df_007"
    df "Well, I thought I did for a moment…… but no, I must have been imagining it.{#ch21_1_018}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch21.1_s_010"
    s "……You.{#ch21_1_019}"
    $ show_sprites(None)
    $ show_sprites("テクスト 基本服 平常 ポーズＡ 左")
    voice "ch21.1_tex_001"
    tex "My, my, quarreling is hardly proper!{#ch21_1_020}"
    $ show_sprites("サイト 平常")
    voice "ch21.1_s_011"
    s "Texte!{#ch21_1_021}"
    stop music fadeout 0.5
    $ show_sprites(None)
    $ show_sprites("リーヴル 基本服 平常 ポーズＡ 左")
    play music "bgmb17"
    voice "ch21.1_riv_001"
    riv "I'm here as well.{#ch21_1_022}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch21.1_s_012"
    s "Uh, Rivel?{#ch21_1_023}"
    voice "ch21.1_riv_002"
    riv "I have something to tell you.{#ch21_1_024}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch21.1_s_013"
    s "It's about Louise, isn't it?{#ch21_1_025}"
    voice "ch21.1_riv_003"
    riv "Yes. It's about Louise.{#ch21_1_026}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb21"
    $ fade_fx("ev00", type="cg")
    voice "ch21.1_l_003"
    l "Mm…… mmm……{#ch21_1_027}"
    voice "ch21.1_riv_004"
    riv "‥‥‥‥。{#ch21_1_028}"
    voice "ch21.1_tex_002"
    tex "So? Any idea, Master?{#ch21_1_029}"
    voice "ch21.1_riv_005"
    riv "There's no doubt……{#ch21_1_030}"
    $ fade_fx("flblack")
    $ show_sprites("リーヴル 基本服 ポーズＡ 悲しみ 左")
    $ show_sprites("サイト 基本服 平常 ポーズＡ 右")
    voice "ch21.1_s_014"
    s "Did you find something!?{#ch21_1_031}"
    $ show_sprites(None)
    $ show_sprites("テクスト 基本服 ポーズＡ 悲しみ 左")
    voice "ch21.1_tex_003"
    tex "Ah. I have no idea at all what's happening here.{#ch21_1_032}"
    $ show_sprites("サイト 怒り")
    voice "ch21.1_s_015"
    s "What would I do with that!? I'm asking you, Rivel!{#ch21_1_033}"
    $ show_sprites("テクスト 笑い")
    voice "ch21.1_tex_004"
    tex "Now, now, don't glare so. It's a little joke to lighten the mood, a Tristain joke.{#ch21_1_034}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 出 平常 ポーズＢ 左")
    voice "ch21.1_riv_006"
    riv "……This is the work of the 'Old Books'.{#ch21_1_035}"
    $ show_sprites("サイト 呆れ")
    voice "ch21.1_s_016"
    s "'Old Books'?{#ch21_1_036}"
    voice "ch21.1_riv_007"
    riv "This library stores books from thousands of years ago.{#ch21_1_037}"
    $ show_sprites("リーヴル ポーズＡ")
    voice "ch21.1_riv_008"
    riv "Collectively, those books are called 'Old Books'.{#ch21_1_038}"
    $ show_sprites("サイト 怒り")
    voice "ch21.1_s_017"
    s "Thousands of years!?{#ch21_1_039}"
    voice "ch21.1_riv_009"
    riv "Roughly two thousand years. Naturally, no one can read the writing or understand the contents.{#ch21_1_040}"
    $ show_sprites("サイト 悲しみ")
    voice "ch21.1_s_018"
    s "T-two thousand years!? But what does that have to do with Louise?{#ch21_1_041}"
    $ show_sprites("リーヴル ポーズＢ 悲しみ")
    voice "ch21.1_riv_010"
    riv "There's a word for it—an unfinished work. When an author dies or circumstances intervene, a book ends incomplete.{#ch21_1_042}"
    $ show_sprites("サイト 怒り")
    voice "ch21.1_s_019"
    s "So what does that have to do with Louise!?{#ch21_1_043}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 平常 左")
    voice "ch21.1_tex_005"
    tex "Hold on. The main point starts here. Since we're talking about books, this is the main point.{#ch21_1_044}"
    $ show_sprites("サイト ポーズＢ 疑念")
    voice "ch21.1_s_020"
    s "‥‥‥‥。{#ch21_1_045}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 出 平常 ポーズＡ 左")
    voice "ch21.1_riv_011"
    riv "Among unfinished books, some have gained magical power from a strong desire to be completed.{#ch21_1_046}"
    voice "ch21.1_riv_012"
    riv "It's safe to assume Louise had her magical power drained by those books.{#ch21_1_047}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 平常 左")
    voice "ch21.1_tex_006"
    tex "Magic consumes mental strength. Having your power drained is the same as having your heart taken.{#ch21_1_048}"
    $ show_sprites("テクスト 悲しみ")
    voice "ch21.1_tex_007"
    tex "Which is exactly the lady's current state.{#ch21_1_049}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch21.1_s_021"
    s "C-could that really happen?{#ch21_1_050}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 出 平常 左")
    voice "ch21.1_riv_013"
    riv "It's happening right in front of us. Historically, there's only one known case, a thousand years ago.{#ch21_1_051}"
    th "A thousand years ago? That's no help at all.{#ch21_1_t004}"
    voice "ch21.1_riv_014"
    riv "Louise seems to possess considerable magical power. It seems that's what they were after……{#ch21_1_052}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch21.1_s_022"
    s "Considerable power? So it's the power of nothingness……{#ch21_1_053}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 呆れ 左")
    voice "ch21.1_tex_008"
    tex "Nothingness?{#ch21_1_054}"
    $ show_sprites("サイト 笑い")
    voice "ch21.1_s_023"
    s "Ah, ah, no, it's nothing!{#ch21_1_055}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    th "Close one. I mustn't tell anyone about the nothingness.{#ch21_1_t005}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch21.1_s_024"
    s "S-so. Can Louise be cured?{#ch21_1_056}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 出 平常 左")
    voice "ch21.1_riv_015"
    riv "There is a way. But the decision isn't mine to make.{#ch21_1_057}"
    $ show_sprites("サイト 悲しみ")
    voice "ch21.1_s_025"
    s "W-what do you mean?{#ch21_1_058}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 笑い 左")
    voice "ch21.1_tex_009"
    tex "I see. If she bears a grudge, you just need to resolve it, eh?{#ch21_1_059}"
    $ show_sprites("サイト 平常")
    voice "ch21.1_s_026"
    s "So I just need to finish the story!?{#ch21_1_060}"
    $ show_sprites("テクスト 平常")
    voice "ch21.1_tex_010"
    tex "Exactly.{#ch21_1_061}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch21.1_s_027"
    s "But I'm no writer…… I don't know if I can do it well.{#ch21_1_062}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 出 ポーズＢ 疑念 左")
    voice "ch21.1_riv_016"
    riv "It would be futile. Old Books accept no pen but their author's.{#ch21_1_063}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch21.1_s_028"
    s "But if I can't write, I can't finish it! What am I supposed to do!?{#ch21_1_064}"
    $ show_sprites("リーヴル 平常")
    voice "ch21.1_riv_017"
    riv "You should enter the book.{#ch21_1_065}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch21.1_s_029"
    s "Ah, that's the trick! But how do I get inside!?{#ch21_1_066}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 平常 左")
    voice "ch21.1_tex_011"
    tex "The master's family has passed down a spell for entering books. Use it.{#ch21_1_067}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch21.1_s_030"
    s "Inside a book?{#ch21_1_068}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 出 ポーズＡ 左")
    voice "ch21.1_riv_018"
    riv "Yes. Into the world unfolding within the book.{#ch21_1_069}"
    voice "ch21.1_riv_019"
    riv "Those who enter take the place of characters according to the story, advancing it to a conclusion.{#ch21_1_070}"
    $ show_sprites("リーヴル ポーズＢ 悲しみ")
    voice "ch21.1_riv_020"
    riv "But it's very dangerous. An injury inside the book also wounds the real body. Death is real death.{#ch21_1_071}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch21.1_s_031"
    s "Ugh. It's a fantasy, isn't it? Isn't there any mercy?{#ch21_1_072}"
    voice "ch21.1_riv_021"
    riv "Play your cards right, and you can finish the story and return. Fail, and it's death or life inside the book forever.{#ch21_1_073}"
    $ show_sprites("リーヴル 平常 ポーズＡ")
    voice "ch21.1_riv_022"
    riv "What will you do?{#ch21_1_074}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch21.1_s_032"
    s "……It's decided. I'm Louise's familiar.{#ch21_1_075}"
    $ show_sprites("サイト 怒り")
    voice "ch21.1_s_033"
    s "Sure, she's flat-chested and selfish and punishes me instantly—but I can't just abandon her!{#ch21_1_076}"
    voice "ch21.1_s_034"
    s "I'll save Louise, I promise!{#ch21_1_077}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 呆れ 左")
    voice "ch21.1_tex_012"
    tex "Just because Lady Louise is unconscious doesn't mean you can say whatever you like. Precipice, gentle slope, the horizon of the female form……{#ch21_1_078}"
    $ show_sprites("サイト 疑念")
    voice "ch21.1_s_035"
    s "I didn't say all that.{#ch21_1_079}"
    $ show_sprites("テクスト 笑い")
    voice "ch21.1_tex_013"
    tex "But your spirit came through loud and clear. You're the man I picked, after all!{#ch21_1_080}"
    $ show_sprites(None)
    $ show_sprites("デルフリンガー 基本服 ポーズＡ 笑い 左")
    voice "ch21.1_df_008"
    df "No, no, you really are something, partner. Risking your life for a girl—even I'm impressed.{#ch21_1_081}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    th "Why is it always non-humans who praise me……?{#ch21_1_t006}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 出 平常 左")
    voice "ch21.1_riv_023"
    riv "Very well. If you're resolved, I'll help as well. But……{#ch21_1_082}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch21.1_s_036"
    s "But what?{#ch21_1_083}"
    voice "ch21.1_riv_024"
    riv "You can't do it alone. Most books have several characters. One person can't drive a book's world alone.{#ch21_1_084}"
    $ show_sprites("サイト 呆れ")
    voice "ch21.1_s_037"
    s "Ah. Right. That makes sense.{#ch21_1_085}"
    $ show_sprites(None)
    $ show_sprites("デルフリンガー 出 平常 左")
    voice "ch21.1_df_009"
    df "What now, partner?{#ch21_1_086}"
    $ show_sprites("サイト 平常")
    voice "ch21.1_s_038"
    s "Let's go back to the academy first. The headmaster should listen to us.{#ch21_1_087}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm30"
    voice "ch21.1_os_001"
    os "I see. So that's how it came about.{#ch21_1_088}"
    voice "ch21.1_s_039"
    s "Yes.{#ch21_1_089}"
    $ fade_fx("flblack")
    $ show_sprites("オスマン 基本服 呆れ 左")
    $ show_sprites("サイト 基本服 悲しみ 右")
    voice "ch21.1_os_002"
    os "Hoh. Old Books, eh? This has become quite a bother.{#ch21_1_090}"
    $ show_sprites(None)
    $ show_sprites("コルベール 基本服 悲しみ 右")
    voice "ch21.1_co_001"
    co "Recently the treasury has been short due to the war, so library management has become lax.{#ch21_1_091}"
    $ show_sprites("オスマン 平常")
    voice "ch21.1_os_003"
    os "You can't tell by looking which books hold power. Troubling.{#ch21_1_092}"
    $ show_sprites("コルベール 平常")
    voice "ch21.1_co_002"
    co "For now, I'll ban students from the library immediately. We can't let the damage grow.{#ch21_1_093}"
    voice "ch21.1_os_004"
    os "Indeed. Please do so.{#ch21_1_094}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 ポーズＢ 悲しみ 右")
    voice "ch21.1_s_040"
    s "U-um…… about Louise……{#ch21_1_095}"
    voice "ch21.1_s_041"
    s "They say if I enter the book through Rivel's magic and finish the story, I can save Louise.{#ch21_1_096}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch21.1_s_042"
    s "But I can't do it alone……{#ch21_1_097}"
    $ show_sprites(None)
    $ show_sprites("コルベール 出 呆れ 左")
    voice "ch21.1_co_003"
    co "Indeed. From what you say, one person would be difficult.{#ch21_1_098}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch21.1_s_043"
    s "Exactly. So I was hoping the teachers could help……{#ch21_1_099}"
    $ show_sprites(None)
    $ show_sprites("オスマン 出 悲しみ 左")
    voice "ch21.1_os_005"
    os "Hmm, that's difficult. We can't stop the academy's business for one student.{#ch21_1_100}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch21.1_s_044"
    s "What!? Are you saying you don't care what happens to Louise!?{#ch21_1_101}"
    $ show_sprites("オスマン 呆れ")
    voice "ch21.1_os_006"
    os "I'm not saying that. But not immediately. I'm saying we need time to prepare.{#ch21_1_102}"
    voice "ch21.1_s_045"
    s "We don't have that kind of time!{#ch21_1_103}"
    voice "ch21.1_s_046"
    s "……Fine. I'll handle Louise myself! Excuse me!{#ch21_1_104}"
    $ show_sprites(None)
    $ show_sprites("コルベール 出 怒り 右")
    voice "ch21.1_co_004"
    co "Ah, Saito! Wait!{#ch21_1_105}"
    stop sound
    play sound "seb12"
    stop sound
    play sound "seb13"
    $ show_sprites("コルベール 悲しみ")
    voice "ch21.1_co_005"
    co "Old Osmond……{#ch21_1_106}"
    $ show_sprites("オスマン 悲しみ")
    voice "ch21.1_os_007"
    os "Mmm……{#ch21_1_107}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    jump ch21_2
