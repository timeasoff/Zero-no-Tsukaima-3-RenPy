# ============================================================
# Chapter 23, part 1 — script-ch23_1.rpy
# JA canon: chapter_23_scenes0267-0272.txt, scenes 0267+0268 = 21+69 = 90 voices.
# label ch23_1; jump ch23_2 (PROVISIONAL stub). JA taken verbatim from events_full.
# Sympathy 0268: sel1_1 ere+10+tndl-80; sel1_2 ere-10+tndl+80; sel1_3 none.
# ============================================================

label ch23_1:

    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb02"
    $ fade_fx("ev00", type="cg")
    th "‥‥‥‥。{#ch23_1_t001}"
    th "Louise still hadn't woken up.{#ch23_1_t002}"
    th "Louise, wake up already…… At this rate, I'm like the sleeping beauty from the fairy tale.{#ch23_1_t003}"
    th "Ah! Now, how did the sleeping beauty wake up……?{#ch23_1_t004}"
    th "If I recall…… with a kiss, yes. Which means……?{#ch23_1_t005}"
    th "No, no, no, no! Surely not! It's just a story!{#ch23_1_t006}"
    th "Honestly, what am I thinking? Hah hah hah!{#ch23_1_t007}"
    th "‥‥‥‥。{#ch23_1_t008}"
    th "……Could it be? This is a fantasy world, a fairy-tale world, right?{#ch23_1_t009}"
    th "N-no harm in trying! She's asleep, so kissing her won't make things worse, will it?{#ch23_1_t010}"
    th "Yes, this is purely a medical procedure. Not desire.{#ch23_1_t011}"
    th "There's no such desire whatsoever. Really.{#ch23_1_t012}"
    voice "ch23.1_s_001"
    s "So, here we go…… Itadakimuaaah!{#ch23_1_001}"
    stop music fadeout 0.5
    stop sound
    play sound "seb12"
    voice "ch23.1_e_001"
    e "Little Louise! Still asleep—!{#ch23_1_002}"
    $ fade_fx("flblack")
    play music "bgm28"
    $ show_sprites("サイト 基本服 ポーズＡ 中央 怒り")
    voice "ch23.1_s_002"
    s "Whoa!?{#ch23_1_003}"
    $ show_sprites(None)
    $ show_sprites("カトレア 基本服 照れ ポーズＢ 左")
    $ show_sprites("エレオノール 基本服 ポーズＡ 怒り 右")
    voice "ch23.1_c_001"
    c "My, my. Did I interrupt something?{#ch23_1_004}"
    voice "ch23.1_e_002"
    e "Cattleya! This isn't an interruption—you came at just the right time!{#ch23_1_005}"
    voice "ch23.1_e_003"
    e "To my cute little sister…… No, never mind that. To do something improper to a lady without consciousness!{#ch23_1_006}"
    $ show_sprites("カトレア hide")
    $ show_sprites("サイト 出 ポーズＢ 悲しみ 左")
    voice "ch23.1_s_003"
    s "L-ladies! This isn't what it looks like! It's just a medical procedure!{#ch23_1_007}"
    $ show_sprites("エレオノール 呆れ")
    voice "ch23.1_e_004"
    e "……Cheeky.{#ch23_1_008}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch23.1_s_004"
    s "Eh?{#ch23_1_009}"
    $ fade_fx("flblack")
    $ fade_fx("ev85", type="cg")
    voice "ch23.1_e_005"
    e "Didn't you hear me? Kneel there.{#ch23_1_010}"
    voice "ch23.1_s_005"
    s "Y-yes.{#ch23_1_011}"
    th "Ugh—this overwhelming power, even stripping away any will to resist!{#ch23_1_t013}"
    th "Surely it's pressure surpassing even Louise!?{#ch23_1_t014}"
    voice "ch23.1_e_006"
    e "You said \"medical procedure\" just now, didn't you?{#ch23_1_012}"
    voice "ch23.1_s_006"
    s "Y-yes.{#ch23_1_013}"
    voice "ch23.1_e_007"
    e "So you claim you can play doctor, do you? Is that it?{#ch23_1_014}"
    voice "ch23.1_s_007"
    s "Eh? Ah, no, that's……{#ch23_1_015}"
    voice "ch23.1_e_008"
    e "I'm relieved. If you have that knowledge, healing your own injuries should be easy.{#ch23_1_016}"
    voice "ch23.1_s_008"
    s "Ah, um, sister? What do you mean……?{#ch23_1_017}"
    voice "ch23.1_e_009"
    e "……I mean this.{#ch23_1_018}"
    stop sound
    play sound "seb16"
    $ shake_fx()
    stop sound
    play sound "seb20"
    $ shake_fx()
    stop sound
    play sound "seb16"
    $ shake_fx()
    voice "ch23.1_s_009"
    s "Gyaaaah!{#ch23_1_019}"
    voice "ch23.1_e_010"
    e "And I should treat your magic too, don't you think?{#ch23_1_020}"
    stop sound
    play sound "seb21"
    $ fade_fx("flblack")
    $ fade_fx("BGA30A", type="cg")
    stop sound
    play sound "seb17"
    $ shake_fx()
    voice "ch23.1_s_010"
    s "Gyaaaah!{#ch23_1_021}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb11"
    $ fade_fx("ev04", type="cg")
    voice "ch23.1_s_011"
    s "Aah…… gh……{#ch23_1_022}"
    voice "ch23.1_e_011"
    e "I'll leave it at that for today.{#ch23_1_023}"
    voice "ch23.1_s_012"
    s "A, ugh……{#ch23_1_024}"
    voice "ch23.1_e_012"
    e "Thank you very much, was it?{#ch23_1_025}"
    voice "ch23.1_s_013"
    s "A, thank you very much……{#ch23_1_026}"
    $ fade_fx("flblack")
    $ show_sprites("サイト 基本服 中央 ポーズＢ 悲しみ")
    th "As expected of Louise's sister…… That was no ordinary punishment.{#ch23_1_t015}"
    th "I nearly breaststroked across the River Styx and just kept going.{#ch23_1_t016}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 出 ポーズＡ 怒り 左")
    $ show_sprites("カトレア 基本服 ポーズＢ 悲しみ 右")
    voice "ch23.1_e_013"
    e "Honestly! Commoners are never to be trusted for a moment!{#ch23_1_027}"
    voice "ch23.1_c_002"
    c "My, my, sister. Isn't that a bit too much?{#ch23_1_028}"
    th "That's what I thought—stop at the first one, sister.{#ch23_1_t017}"
    $ show_sprites("エレオノール ポーズＢ")
    voice "ch23.1_e_014"
    e "For a commoner to behave lewdly toward a Vallière…… That's a grave sin not even death could atone for!?{#ch23_1_029}"
    voice "ch23.1_e_015"
    e "You should be grateful I let you off this lightly.{#ch23_1_030}"
    $ show_sprites("カトレア 平常 ポーズＡ")
    voice "ch23.1_c_003"
    c "Saito, are you all right?{#ch23_1_031}"
    stop music fadeout 0.5
    $ show_sprites("エレオノール hide")
    $ show_sprites("サイト 出 照れ ポーズＢ 左")
    play music "bgmb10"
    voice "ch23.1_s_014"
    s "A, yes…… You're kind.{#ch23_1_032}"
    $ show_sprites("カトレア 照れ ポーズＢ")
    voice "ch23.1_c_004"
    c "Oh, not at all.{#ch23_1_033}"
    $ fade_fx("flblack")
    $ fade_fx("ev85", type="cg")
    voice "ch23.1_e_016"
    e "Hoh. Now you're thinking of putting your hands on Cattleya? Just like Louise said—you really are like a dog.{#ch23_1_034}"
    voice "ch23.1_s_015"
    s "N-nothing could be further from my mind! So put that whip away!{#ch23_1_035}"
    voice "ch23.1_e_017"
    e "Hmph.{#ch23_1_036}"
    stop music fadeout 0.5
    stop sound
    play sound "seb11"
    voice "ch23.1_k_001"
    k "Darling, I'm coming in!{#ch23_1_037}"
    voice "ch23.1_s_016"
    s "K-Kirche?{#ch23_1_038}"
    stop sound
    play sound "seb12"
    $ fade_fx("flblack")
    play music "bgmb27"
    $ show_sprites("タバサ 基本服 平常 ポーズＡ 左")
    $ show_sprites("キュルケ 基本服 ポーズＡ 呆れ 右")
    voice "ch23.1_k_002"
    k "Oh? What happened? You're in such a state.{#ch23_1_039}"
    $ show_sprites("キュルケ 笑い")
    voice "ch23.1_k_003"
    k "Darling, you like being punished whether Louise is around or not—that hasn't changed, has it?{#ch23_1_040}"
    $ show_sprites("タバサ 呆れ")
    voice "ch23.1_t_001"
    t "Karma.{#ch23_1_041}"
    $ show_sprites("タバサ hide")
    $ show_sprites("サイト 出 ポーズＢ 悲しみ 左")
    voice "ch23.1_s_017"
    s "I have no argument. So—what are you two doing here?{#ch23_1_042}"
    $ show_sprites("サイト 呆れ")
    voice "ch23.1_s_018"
    s "And what's that bag Kirche is carrying? It's pretty big.{#ch23_1_043}"
    $ show_sprites("キュルケ 平常")
    voice "ch23.1_k_004"
    k "I'll open it now.{#ch23_1_044}"
    th "When Kirche opened the bag and turned it upside down, what came out was……{#ch23_1_t018}"
    stop music fadeout 0.5
    $ show_sprites(None)
    stop sound
    play sound "seb26"
    $ show_sprites("テクスト 基本服 ポーズＡ 中央 悲しみ")
    play music "bgm28"
    voice "ch23.1_tex_001"
    tex "Phew. What a bother.{#ch23_1_045}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 左")
    $ show_sprites("サイト 出 ポーズＡ 呆れ 右")
    voice "ch23.1_s_019"
    s "Texte!?{#ch23_1_046}"
    $ show_sprites("テクスト 笑い")
    voice "ch23.1_tex_002"
    tex "Hah hah hah, a bit rough, aren't you, ladies? I've seen many forms of love, but being kidnapped like this is a first.{#ch23_1_047}"
    $ show_sprites("テクスト 呆れ")
    voice "ch23.1_tex_003"
    tex "Oh? If it isn't Saito. Sadly, I'm not starving for love from men.{#ch23_1_048}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch23.1_s_020"
    s "……What's with this?{#ch23_1_049}"
    $ show_sprites("テクスト hide")
    $ show_sprites("タバサ 出 平常 左")
    voice "ch23.1_t_002"
    t "Prey.{#ch23_1_050}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch23.1_s_021"
    s "What kind of hunter is that?{#ch23_1_051}"
    $ show_sprites("テクスト hide 出 笑い 左")
    voice "ch23.1_tex_004"
    tex "I see. So the little lady is a hunter of love!{#ch23_1_052}"
    $ show_sprites("サイト 疑念")
    th "That misunderstanding is abnormal. He'll lose his life before long.{#ch23_1_t019}"
    $ show_sprites("サイト hide")
    $ show_sprites("キュルケ 出 ポーズＡ 呆れ 右")
    $ show_sprites("テクスト 平常")
    voice "ch23.1_k_005"
    k "If you can't ask him directly, you'll have to approach from the sides, right?{#ch23_1_053}"
    voice "ch23.1_tex_005"
    tex "By your look, the ladies want to ask me something, do they?{#ch23_1_054}"
    voice "ch23.1_tex_006"
    tex "Very well. Right here, I'll teach you my secret, never-before-shared love techniques!{#ch23_1_055}"
    $ show_sprites("キュルケ hide")
    $ show_sprites("サイト 出 呆れ ポーズＢ 右")
    voice "ch23.1_s_022"
    s "I don't need that. And it's for birds only, right? Definitely.{#ch23_1_056}"
    $ show_sprites("テクスト 笑い")
    voice "ch23.1_tex_007"
    tex "Hah hah hah! Modesty is fine at times, but it won't satisfy a lady, Saito!{#ch23_1_057}"
    $ show_sprites("サイト hide")
    $ show_sprites("エレオノール 出 呆れ ポーズＢ 右")
    voice "ch23.1_e_018"
    e "I don't quite follow, but could you get on with it?{#ch23_1_058}"
    $ show_sprites("エレオノール hide")
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch23.1_s_023"
    s "Well, yes. We have no idea when the preparations to enter the book will be done.{#ch23_1_059}"
    $ show_sprites("テクスト hide")
    $ show_sprites("タバサ 出 ポーズＡ 悲しみ 左")
    voice "ch23.1_t_003"
    t "Take too long and the freshness drops.{#ch23_1_060}"
    $ show_sprites("サイト 疑念")
    voice "ch23.1_s_024"
    s "It doesn't drop! What freshness!?{#ch23_1_061}"
    $ show_sprites("タバサ hide")
    $ show_sprites("テクスト 出 呆れ 左")
    voice "ch23.1_tex_008"
    tex "Good grief. What do you want, boy?{#ch23_1_062}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch23.1_s_025"
    s "Ah, right, sorry. Well then……{#ch23_1_063}"
    $ show_sprites("サイト ポーズＡ")
    stop music fadeout 0.5
    play music "bgm26"
    menu:
        "About Rivel{#ch23_1_c01}":
            $ show_sprites("サイト ポーズＡ")
            voice "ch23.1_s_026"
            s "No point hiding it, so I'll ask plainly. Is Rivel keeping anything about this incident from us?{#ch23_1_064}"
            $ update_sympathy(10, char_key="eleonore")
            $ tndl(-80)
            $ show_sprites("テクスト 照れ")
            voice "ch23.1_tex_009"
            tex "‥‥‥‥。{#ch23_1_065}"
            $ show_sprites("サイト 疑念")
            voice "ch23.1_s_027"
            s "Looking up with teary eyes won't help. Besides, you're a male, aren't you?{#ch23_1_066}"
            $ show_sprites("テクスト 平常")
            voice "ch23.1_tex_010"
            tex "Good grief. A man without composure isn't liked, you know?{#ch23_1_067}"
            $ show_sprites("サイト 怒り")
            voice "ch23.1_s_028"
            s "I'm in no position to be composed!{#ch23_1_068}"
            $ show_sprites("テクスト 笑い")
            jump ch23_1_0268_join
    menu:
        "About courtship{#ch23_1_c02}":
            $ show_sprites("サイト 笑い")
            th "Since we're asking something so serious, Texte won't spill it immediately.{#ch23_1_t020}"
            th "Maybe I should talk about something unrelated to lower his guard……{#ch23_1_t021}"
            voice "ch23.1_s_029"
            s "Um, when do penguins grow their baby feathers?{#ch23_1_069}"
            $ show_sprites("テクスト 悲しみ")
            voice "ch23.1_tex_011"
            tex "Baby feathers, hm…… That was when I……{#ch23_1_070}"
            $ show_sprites("テクスト hide")
            $ show_sprites("エレオノール 出 ポーズＡ 怒り 左")
            $ update_sympathy(-10, char_key="eleonore")
            $ tndl(80)
            voice "ch23.1_e_019"
            e "Oh, for goodness' sake! That's not what we're talking about! Be serious, be serious!{#ch23_1_071}"
            $ show_sprites("サイト ポーズＡ 怒り")
            voice "ch23.1_s_030"
            s "I'm being serious! I'm Louise's familiar, after all!{#ch23_1_072}"
            stop music fadeout 0.5
            $ show_sprites("エレオノール hide")
            $ show_sprites("テクスト 笑い")
            play music "bgm26"
            jump ch23_1_0268_join
    menu:
        "Who are you really?{#ch23_1_c03}":
            stop music fadeout 0.5
            $ show_sprites("サイト ポーズＡ")
            play music "bgm26"
            voice "ch23.1_s_031"
            s "I've wondered for a while—you're no ordinary penguin, are you? What are you really?{#ch23_1_073}"
            $ show_sprites("テクスト 平常")
            voice "ch23.1_tex_012"
            tex "Heh. I'm just a penguin. Though being the master's familiar did change me, that's certain.{#ch23_1_074}"
            $ show_sprites("サイト hide")
            $ show_sprites("タバサ 出 平常 右")
            voice "ch23.1_t_004"
            t "And prey.{#ch23_1_075}"
            $ show_sprites("テクスト 平常")
            voice "ch23.1_tex_013"
            tex "So I'm caught in the little lady's food chain—a pitiful prey, am I? My pleasure, Lady.{#ch23_1_076}"
            $ show_sprites("タバサ hide")
            $ show_sprites("サイト ポーズＢ 悲しみ")
            voice "ch23.1_s_032"
            s "Do you know something, really? Please tell me. I can't stand seeing Louise like this.{#ch23_1_077}"
            $ show_sprites("テクスト 笑い")
            voice "ch23.1_tex_014"
            tex "Heh, for love, then. Very well—anything I know, I'll tell you.{#ch23_1_078}"
            $ show_sprites("テクスト 平常")
            voice "ch23.1_tex_015"
            tex "That said, I don't fully grasp what the master is thinking myself.{#ch23_1_079}"
            $ show_sprites("サイト hide")
            $ show_sprites("キュルケ 出 呆れ ポーズＢ 右")
            voice "ch23.1_k_006"
            k "Isn't that being a failure of a familiar?{#ch23_1_080}"
            $ show_sprites("テクスト 悲しみ")
            voice "ch23.1_tex_016"
            tex "That stings. But I'm a familiar—I want to believe in the master to the end.{#ch23_1_081}"
            voice "ch23.1_tex_017"
            tex "But I know I can't let you all be bothered by it. If anything happens, I'll tell you at once.{#ch23_1_082}"
            $ show_sprites("キュルケ hide")
            $ show_sprites("タバサ 出 平常 右")
            voice "ch23.1_t_005"
            t "Is that all right?{#ch23_1_083}"
            voice "ch23.1_tex_018"
            tex "If the master is choosing the wrong path, it's a familiar's job to pull him back, isn't it?{#ch23_1_084}"
            $ show_sprites("タバサ hide")
            $ show_sprites("サイト ポーズＡ 悲しみ")
            voice "ch23.1_s_033"
            s "……Yes, I suppose so.{#ch23_1_085}"
            voice "ch23.1_tex_019"
            tex "I'm sorry I'm useless right now. But eventually, let me uncover the master's intent and tell you all.{#ch23_1_086}"
            jump ch23_1_0268_join
    label ch23_1_0268_join:
    stop sound
    play sound "seb12"
    voice "ch23.1_si_001"
    si "Ah, everyone—so this is where you were.{#ch23_1_087}"
    voice "ch23.1_s_034"
    s "Siesta?{#ch23_1_088}"
    $ show_sprites("テクスト hide")
    $ show_sprites("シエスタ 基本服 平常 ポーズＡ 左")
    voice "ch23.1_si_002"
    si "Miss Rivel says she's finished the preparations to enter the book.{#ch23_1_089}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch23.1_s_035"
    s "I see. Thank you. Well then…… shall we go?{#ch23_1_090}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    jump ch23_2
