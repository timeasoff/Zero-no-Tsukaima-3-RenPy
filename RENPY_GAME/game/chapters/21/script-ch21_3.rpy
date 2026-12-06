# ============================================================
# Chapter 21, part 3 — script-ch21_3.rpy (FINAL part of chapter 21)
# JA canon: chapter_21_scenes0253-0261.txt, scenes 0258+0259+0260+0261 = 46+58+6+0 = 110 voices.
# label ch21_3; menu in 0259 with exact sympathy per events_full; END -> return PROVISIONAL.
# [COFFEE] -> $ pause(1.0); [MOVIE movie(3)] not ported. Symbolic assets PROVISIONAL.
# ============================================================

label ch21_3:

    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb27"
    $ show_sprites("サイト 基本服 平常 ポーズＡ 中央")
    th "It really is a huge building. I wonder how many books are crammed in here.{#ch21_3_t001}"
    $ show_sprites(None)
    $ show_sprites("タバサ 基本服 平常 ポーズＡ 左")
    $ show_sprites("キュルケ 基本服 平常 ポーズＡ 右")
    voice "ch21.3_k_001"
    k "Tabitha, even for you, reading every book in this place would be hard, wouldn't it?{#ch21_3_001}"
    voice "ch21.3_t_001"
    t "Mm. Hard.{#ch21_3_002}"
    $ show_sprites("キュルケ hide")
    $ show_sprites("サイト 基本服 平常 ポーズＡ 右")
    voice "ch21.3_s_001"
    s "Right. No matter how much she loves books, to read every book in this building……{#ch21_3_003}"
    $ show_sprites("タバサ 笑い")
    voice "ch21.3_t_002"
    t "Three months.{#ch21_3_004}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch21.3_s_002"
    s "Even that little? Is that so……{#ch21_3_005}"
    stop music fadeout 0.5
    $ show_sprites(None)
    $ show_sprites("リーヴル 基本服 平常 中央 ポーズＢ")
    play music "bgmb18"
    voice "ch21.3_riv_001"
    riv "You were quicker than I expected……{#ch21_3_006}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 出 左")
    $ show_sprites("サイト 出 平常 ポーズＡ 右")
    voice "ch21.3_s_003"
    s "Ah, Rivel, the librarian here.{#ch21_3_007}"
    $ show_sprites("リーヴル ポーズＡ 笑い")
    voice "ch21.3_riv_002"
    riv "Nice to meet you. Are these people here to help?{#ch21_3_008}"
    voice "ch21.3_s_004"
    s "Ah.{#ch21_3_009}"
    $ show_sprites(None)
    $ show_sprites("テクスト 基本服 ポーズＡ 笑い 左")
    voice "ch21.3_tex_001"
    tex "Oh, what a lovely gathering of ladies. It's like standing in a flower garden.{#ch21_3_010}"
    $ show_sprites(None)
    $ show_sprites("キュルケ 基本服 ポーズＢ 悲しみ 右")
    voice "ch21.3_k_002"
    k "……A bird just talked.{#ch21_3_011}"
    th "It's fantasy, after all.{#ch21_3_t002}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー 基本服 ポーズＢ 笑い 左")
    $ show_sprites("ギーシュ 基本服 ポーズＢ 悲しみ 右")
    voice "ch21.3_m_001"
    m "What a line. He could give Guiche a run for his money.{#ch21_3_012}"
    voice "ch21.3_g_001"
    g "That's rude, Montmorency.{#ch21_3_013}"
    th "It's fantasy, after all.{#ch21_3_t003}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 平常 中央")
    voice "ch21.3_tex_002"
    tex "I am Texte, familiar to Rivel, the librarian of this library present here. Please remember the name……{#ch21_3_014}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 左")
    $ show_sprites("タバサ 出 平常 右")
    th "(Peck peck.){#ch21_3_t004}"
    $ show_sprites("テクスト 笑い")
    voice "ch21.3_tex_003"
    tex "My, this little lady seems quite interested in my beautiful feathers.{#ch21_3_015}"
    $ show_sprites("テクスト 平常")
    voice "ch21.3_tex_004"
    tex "So, may this familiar have the honor of taking your hand?{#ch21_3_016}"
    th "A handshake with a penguin. Still fantasy as ever.{#ch21_3_t005}"
    voice "ch21.3_t_003"
    t "Mm.{#ch21_3_017}"
    voice "ch21.3_tex_005"
    tex "My pleasure, Lady.{#ch21_3_018}"
    th "‥‥‥‥。{#ch21_3_t006}"
    $ show_sprites("テクスト 悲しみ")
    voice "ch21.3_tex_006"
    tex "L-Lady? I think it's about time you let go of my hand, don't you?{#ch21_3_019}"
    th "‥‥‥‥。{#ch21_3_t007}"
    voice "ch21.3_tex_007"
    tex "L-Lady?{#ch21_3_020}"
    $ show_sprites("タバサ 笑い")
    voice "ch21.3_t_004"
    t "Chicken wing……{#ch21_3_021}"
    th "You've got to be kidding! Is she for real!? Even in fantasy, appetite comes first!{#ch21_3_t008}"
    $ show_sprites("テクスト 笑い")
    voice "ch21.3_tex_008"
    tex "Hah hah hah! What a witty lady! Playful and adorable!{#ch21_3_022}"
    th "She's definitely after you. Fly away now. This is no time for winking.{#ch21_3_t009}"
    voice "ch21.3_t_005"
    t "Chicken wing……{#ch21_3_023}"
    voice "ch21.3_il_001"
    il "Kyuikui! Big sister, eating birds raw will upset your stomach. If you eat it, roast it properly!{#ch21_3_024}"
    stop music fadeout 0.5
    $ show_sprites(None)
    $ show_sprites("サイト 基本服 平常 中央 戦闘用")
    play music "bgm26"
    voice "ch21.3_s_005"
    s "Who's there!?{#ch21_3_025}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 左")
    $ show_sprites("シルフィード 基本服 ポーズＡ 悲しみ 右")
    voice "ch21.3_il_002"
    il "Scary! When you point a sword at me suddenly, I'll faint!{#ch21_3_026}"
    voice "ch21.3_t_006"
    t "You can lower your sword. She's someone I called.{#ch21_3_027}"
    voice "ch21.3_s_006"
    s "Tabitha did?{#ch21_3_028}"
    $ show_sprites(None)
    $ show_sprites("タバサ 出 平常 左")
    voice "ch21.3_t_007"
    t "Self-introduction.{#ch21_3_029}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    $ fade_fx("ev02", type="cg")
    play music "bgmb13"
    voice "ch21.3_il_003"
    il "Yes, big sister! Irukukuu is my name! I'm big sister's little sister.{#ch21_3_030}"
    $ fade_fx("ev02b", type="cg")
    voice "ch21.3_il_004"
    il "Irukukuu will help you, so be grateful! Kyuikui!{#ch21_3_031}"
    $ fade_fx("ev02a", type="cg")
    voice "ch21.3_s_007"
    s "Help…… wait, who is this person?{#ch21_3_032}"
    voice "ch21.3_t_008"
    t "Mm. My little sister.{#ch21_3_033}"
    voice "ch21.3_k_003"
    k "You have a little sister? News to me!{#ch21_3_034}"
    voice "ch21.3_t_009"
    t "Someone sister-like.{#ch21_3_035}"
    voice "ch21.3_s_008"
    s "What's \"sister-like\" supposed to mean?{#ch21_3_036}"
    $ fade_fx("ev02b", type="cg")
    voice "ch21.3_il_005"
    il "Ugh, big sister, you're mean! You called me, yet you talk to me like that! I was going to say the ghost was sc……{#ch21_3_037}"
    $ fade_fx("ev02a", type="cg")
    voice "ch21.3_t_010"
    t "One more word and no dinner.{#ch21_3_038}"
    $ fade_fx("ev02b", type="cg")
    voice "ch21.3_il_006"
    il "Yes, big sister!{#ch21_3_039}"
    $ fade_fx("flblack")
    $ show_sprites("サイト 出 平常 ポーズＡ 左")
    $ show_sprites("シルフィード 出 ポーズＡ 笑い 右")
    voice "ch21.3_s_009"
    s "Well, if she's a friend of Tabitha's, I guess it's fine.{#ch21_3_040}"
    voice "ch21.3_s_010"
    s "The more people we have, the better. Nice to meet you, Irukukuu.{#ch21_3_041}"
    voice "ch21.3_il_007"
    il "Leave it to me! You can relax as if riding a dragon!{#ch21_3_042}"
    stop sound
    play sound "seb20"
    $ show_sprites("シルフィード 悲しみ")
    $ shake_fx()
    voice "ch21.3_il_008"
    il "Ouch!{#ch21_3_043}"
    $ show_sprites("サイト hide")
    $ show_sprites("タバサ 出 呆れ 左")
    voice "ch21.3_t_011"
    t "You talk too much.{#ch21_3_044}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 平常 ポーズＡ 左")
    $ show_sprites("リーヴル 出 平常 右")
    voice "ch21.3_s_011"
    s "Let's go inside first. I want Rivel to explain everything to everyone.{#ch21_3_045}"
    voice "ch21.3_riv_003"
    riv "Very well. This way.{#ch21_3_046}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb27"
    $ show_sprites("テクスト 基本服 平常 ポーズＡ 中央")
    voice "ch21.3_tex_009"
    tex "Well then, let me explain first.{#ch21_3_047}"
    voice "ch21.3_tex_010"
    tex "Lady Louise being asleep like this is the work of the Old Books.{#ch21_3_048}"
    voice "ch21.3_tex_011"
    tex "Among the Old Books are those that never reached an ending and remained unfinished……{#ch21_3_049}"
    voice "ch21.3_tex_012"
    tex "They gain wills of their own, absorb the reader's magic, and try to complete themselves.{#ch21_3_050}"
    voice "ch21.3_tex_013"
    tex "Those absorbed end up in the same state as if they'd used a huge amount of magic—they lose their hearts.{#ch21_3_051}"
    $ show_sprites(None)
    $ show_sprites("キュルケ 基本服 ポーズＡ 中央 悲しみ")
    voice "ch21.3_k_004"
    k "I understand that, but how do we get inside a book?{#ch21_3_052}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 中央 笑い")
    voice "ch21.3_tex_014"
    tex "That's where the master comes in.{#ch21_3_053}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 左")
    $ show_sprites("リーヴル 基本服 平常 ポーズＢ 右")
    voice "ch21.3_riv_004"
    riv "Yes……{#ch21_3_054}"
    $ show_sprites("テクスト 平常")
    voice "ch21.3_tex_015"
    tex "The master's family served as librarians of the royal library for generations, skilled in all manner of book-related trouble.{#ch21_3_055}"
    voice "ch21.3_tex_016"
    tex "Using the magic passed down in his family, he can enter the world inside a book.{#ch21_3_056}"
    voice "ch21.3_tex_017"
    tex "There, by each playing their assigned role, you guide the book to its conclusion.{#ch21_3_057}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー 基本服 平常 ポーズＡ 中央")
    voice "ch21.3_m_002"
    m "Can you tell who takes which role?{#ch21_3_058}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 中央 悲しみ")
    voice "ch21.3_tex_018"
    tex "That depends on the story. But it's likely Louise already has an important role assigned inside the book.{#ch21_3_059}"
    $ show_sprites("テクスト 呆れ")
    voice "ch21.3_tex_019"
    tex "The book is desperate to end its own story, after all.{#ch21_3_060}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ 基本服 怒り ポーズＢ 左")
    $ show_sprites("モンモランシー 出 右")
    voice "ch21.3_g_002"
    g "What!? Then I'll only get a minor role!{#ch21_3_061}"
    $ show_sprites("モンモランシー 怒り")
    voice "ch21.3_m_003"
    m "If you were the hero, the story would never reach an ending, would it?{#ch21_3_062}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 悲しみ")
    voice "ch21.3_tex_020"
    tex "That's what you should watch out for. Even with a fixed story, your wills remain your own.{#ch21_3_063}"
    voice "ch21.3_tex_021"
    tex "But if you alter the story too much, the plot can break and the world may close in on you. Be careful.{#ch21_3_064}"
    voice "ch21.3_tex_022"
    tex "You may also die. Death inside the book is linked to death in reality. Mind that too.{#ch21_3_065}"
    $ show_sprites(None)
    $ show_sprites("タバサ 基本服 ポーズＡ 悲しみ 左")
    $ show_sprites("ティファニア 基本服 ポーズＢ 悲しみ 右")
    voice "ch21.3_t_012"
    t "Harsh.{#ch21_3_066}"
    voice "ch21.3_tf_001"
    tf "I'm getting a little scared……{#ch21_3_067}"
    stop sound
    play sound "seb12"
    stop sound
    play sound "seb13"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ 基本服 平常 ポーズＡ 中央")
    play music "bgm19"
    voice "ch21.3_h_001"
    h "There is nothing to fear.{#ch21_3_068}"
    voice "ch21.3_s_012"
    s "Oh, Your Highness!? Why are you here!?{#ch21_3_069}"
    $ show_sprites("アンリエッタ 悲しみ")
    voice "ch21.3_h_002"
    h "I heard everything from Rivel. Her responsibility is the country's—and therefore mine.{#ch21_3_070}"
    $ show_sprites("アンリエッタ 平常 ポーズＢ")
    voice "ch21.3_h_003"
    h "Besides, the headmaster has sent me strong allies too. Come in.{#ch21_3_071}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 基本服 平常 ポーズＡ 左")
    $ show_sprites("カトレア 基本服 平常 ポーズＢ 右")
    voice "ch21.3_e_001"
    e "Excuse us, Your Majesty.{#ch21_3_072}"
    voice "ch21.3_c_001"
    c "Good evening, Your Majesty.{#ch21_3_073}"
    voice "ch21.3_s_013"
    s "Éléonore! Cattleya!{#ch21_3_074}"
    voice "ch21.3_e_002"
    e "Well, familiar.{#ch21_3_075}"
    voice "ch21.3_s_014"
    s "Y-yes!{#ch21_3_076}"
    $ fade_fx("EV04", type="cg")
    voice "ch21.3_e_003"
    e "What were you doing as her familiar!? Driving your sister into this state! You're no familiar at all!{#ch21_3_077}"
    voice "ch21.3_s_015"
    s "Gah.{#ch21_3_078}"
    voice "ch21.3_c_002"
    c "Big sister, don't be so angry? It must have been beyond his control.{#ch21_3_079}"
    voice "ch21.3_c_003"
    c "Besides, he gathered everyone here to try to save Louise, didn't he?{#ch21_3_080}"
    $ fade_fx("EV04A", type="cg")
    th "My second sister, Cattleya, is kind. I wish Louise could be like that too.{#ch21_3_t010}"
    $ fade_fx("EV04B", type="cg")
    voice "ch21.3_e_004"
    e "……Well, fine. I expect you to make up for this blunder.{#ch21_3_081}"
    voice "ch21.3_s_016"
    s "I-I'll do my best!{#ch21_3_082}"
    $ fade_fx("EV04", type="cg", hide=True)
    $ show_sprites("エレオノール 出 平常 ポーズＡ 右")
    $ show_sprites("アンリエッタ 出 平常 ポーズＡ 左")
    voice "ch21.3_e_005"
    e "Then, Your Majesty. We will take responsibility for my sister's mistake. Please rest easy.{#ch21_3_083}"
    voice "ch21.3_h_004"
    h "Oh, what are you saying? Of course I'm coming too. Into the book.{#ch21_3_084}"
    $ show_sprites("エレオノール hide")
    $ show_sprites("サイト 出 怒り ポーズＢ 右")
    voice "ch21.3_s_017"
    s "Eh!?{#ch21_3_085}"
    $ show_sprites("サイト hide")
    $ show_sprites("エレオノール 出 怒り 右")
    voice "ch21.3_e_006"
    e "No, Your Majesty. It's far too dangerous. Besides, we don't know what will happen.{#ch21_3_086}"
    voice "ch21.3_h_005"
    h "It's fine. I can protect myself.{#ch21_3_087}"
    $ show_sprites("エレオノール 呆れ")
    voice "ch21.3_e_007"
    e "Think of your position. You are not alone in this body. Return to the castle at once.{#ch21_3_088}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 呆れ 中央 ポーズＢ")
    th "The princess said something outrageous!?{#ch21_3_t011}"
    menu:
        "It's dangerous{#ch21_3_c004}":
            voice "ch21.3_s_018"
            s "That's right. It's dangerous! We don't know what will happen!{#ch21_3_089}"
            $ update_sympathy(20, char_key="henrietta")
            $ tndl(-80)
            $ show_sprites(None)
            $ show_sprites("アンリエッタ 出 中央 怒り")
            voice "ch21.3_h_006"
            h "No. Please let me go.{#ch21_3_090}"
            voice "ch21.3_h_007"
            h "Whatever dangers await, if I run away here, I can no longer call myself a queen!{#ch21_3_091}"
            $ show_sprites("アンリエッタ ポーズＢ 悲しみ")
            voice "ch21.3_h_008"
            h "What kind of queen am I if I can't save even one precious friend!?{#ch21_3_092}"
            jump ch21_3_0259_join
        "Queen's duty{#ch21_3_c005}":
            $ show_sprites(None)
            $ show_sprites("サイト 出 怒り")
            voice "ch21.3_s_019"
            s "What are you saying!? You're this country's queen! You don't have time for……{#ch21_3_093}"
            $ update_sympathy(-20, char_key="henrietta")
            $ tndl(80)
            $ show_sprites(None)
            $ show_sprites("アンリエッタ 出 平常 中央")
            voice "ch21.3_h_009"
            h "I, too, have free time at night, you know.{#ch21_3_094}"
            $ show_sprites("アンリエッタ 悲しみ")
            voice "ch21.3_h_010"
            h "And Louise Françoise losing her heart is…… my fault.{#ch21_3_095}"
            $ show_sprites("アンリエッタ 怒り ポーズＢ")
            voice "ch21.3_h_011"
            h "Please, let me help too!{#ch21_3_096}"
            jump ch21_3_0259_join
        "Give up{#ch21_3_c006}":
            th "Hah. Once she sets her mind on something, she won't listen. Can't be helped.{#ch21_3_t012}"
            $ show_sprites("サイト ポーズＡ 呆れ")
            voice "ch21.3_s_020"
            s "……Fine. But please don't overdo it. You're important to this country.{#ch21_3_097}"
            $ update_sympathy(10, char_key="henrietta")
            $ show_sprites(None)
            $ show_sprites("サイト 出 左")
            $ show_sprites("アンリエッタ 出 笑い 右")
            voice "ch21.3_h_012"
            h "Thank you, Saito!{#ch21_3_098}"
            jump ch21_3_0259_join
    label ch21_3_0259_join:
    $ show_sprites(None)
    $ show_sprites("エレオノール 出 怒り 左")
    voice "ch21.3_e_008"
    e "Saito!{#ch21_3_099}"
    $ show_sprites("アンリエッタ ポーズＡ 悲しみ")
    voice "ch21.3_h_013"
    h "Please, forgive her for now. At this rate, I won't be able to sleep from worry.{#ch21_3_100}"
    $ show_sprites("エレオノール 平常")
    voice "ch21.3_e_009"
    e "Very well. I, Éléonore, will protect Lady Henrietta.{#ch21_3_101}"
    $ show_sprites(None)
    $ show_sprites("テクスト 出 平常 左")
    $ show_sprites("リーヴル 出 平常 右")
    voice "ch21.3_tex_023"
    tex "It seems the whole cast is assembled. Shall we begin, then?{#ch21_3_102}"
    voice "ch21.3_riv_005"
    riv "……I examined the library after that and detected Louise's magic in several books.{#ch21_3_103}"
    voice "ch21.3_riv_006"
    riv "Please choose from among these.{#ch21_3_104}"
    th "Louise's magic…… in these?{#ch21_3_t013}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb01"
    $ show_sprites("サイト 基本服 ポーズＡ 中央 怒り")
    voice "ch21.3_s_021"
    s "All right, this one!{#ch21_3_105}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 左")
    $ show_sprites("リーヴル 基本服 平常 ポーズＡ 右")
    voice "ch21.3_riv_007"
    riv "……That book?{#ch21_3_106}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch21.3_s_022"
    s "Eh? Is there something wrong with it?{#ch21_3_107}"
    $ show_sprites("リーヴル ポーズＢ 悲しみ")
    voice "ch21.3_riv_008"
    riv "No, I don't know. I've never read it myself.{#ch21_3_108}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    th "Then I wish you hadn't reacted so suggestively……{#ch21_3_t014}"
    $ show_sprites("リーヴル 平常 ポーズＡ")
    voice "ch21.3_riv_009"
    riv "Then, into a world of dizzying imagination, threat, and despair……{#ch21_3_109}"
    voice "ch21.3_riv_010"
    riv "Have a good journey, everyone……{#ch21_3_110}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    # [MOVIE movie(3)] not ported (no video file)
    # scene 0261: title card + [COFFEE] -> $ pause(1.0), PROVISIONAL
    $ pause(1.0)
    th "・　・　・{#ch21_3_t015}"
    return  # END CHAPTER 21 — PROVISIONAL (no entry for ch22 defined)
