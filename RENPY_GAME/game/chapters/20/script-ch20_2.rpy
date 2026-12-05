# ============================================================
# Chapter 20, part 2 — script-ch20_2.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_20_scenes0229-0252.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_20_scenes0229-0252.txt
# Part 2 = scenes 0234 + 0235 + 0236 + 0237 + 0238 + 0239 = 0+8+35+24+36+10 = 113 voices.
# label ch20_2; `jump ch20_3` (PROVISIONAL stub).
# Title repeats NOT ported (convention). 0234 has no voices (transition thoughts only).
# Sympathy exact per events_full (clamps NOT separate, RECONCILE):
#   0238 menu: *sel1_1 (agree with Rivel) riz-10+tndl-80; *sel1_2 (agree with Louise) riz+10+tndl+80;
#   *sel1_3 (don't know) none.
# New speakers: riv=リーヴル (Rivel), tex=テクスト (Texte, penguin familiar) — PROVISIONAL romanization.
#   0236 `？？？：はい。 [voice 4990]` is Rivel's hidden name -> unk display, voice ch20.2_unk_001.
#   0236 Henrietta voices have small PS2 ids 0..11 (STV VOICE_ID.BIN_00000000.STV ...).
# Symbolic sprites/BG/CG/BGM/SE PROVISIONAL; service flags 出/消去 dropped, positions kept.
# ============================================================

label ch20_2:

    # ============================ SCENE 0234 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm29"
    th "After meeting up with Louise, who had finished preparing, we set off for the capital right away.{#ch20_2_t001}"
    th "Several hours rocking in the carriage. At last the castle of Tristain came into view.{#ch20_2_t002}"
    th "That's the castle where the Princess is.{#ch20_2_t003}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0235 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm19"
    $ show_sprites("デルフリンガー 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 平常 ポーズＡ 右")
    voice "ch20.2_s_001"
    s "It's been a while since I've been to the castle.{#ch20_2_001}"
    voice "ch20.2_df_001"
    df "Well, it's not a place you come to all the time.{#ch20_2_002}"
    $ show_sprites("ルイズ 基本服 平常 ポーズＡ 左")
    voice "ch20.2_l_001"
    l "Saito, what are you doing? Let's go!{#ch20_2_003}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch20.2_s_002"
    s "Yeah yeah. But maybe the situation isn't as serious as you feared?{#ch20_2_004}"
    $ show_sprites("デルフリンガー 左")
    voice "ch20.2_df_002"
    df "Certainly the town looked peaceful. But things might be moving behind the scenes, you know?{#ch20_2_005}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch20.2_s_003"
    s "True, let's stay on guard for now.{#ch20_2_006}"
    $ show_sprites("ルイズ 怒り ポーズＢ 左")
    voice "ch20.2_l_002"
    l "What are you saying, of course. If you're rude in front of the Princess, I won't forgive you.{#ch20_2_007}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch20.2_s_004"
    s "I know. Then let's go see the Princess.{#ch20_2_008}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0236 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm08"
    $ show_sprites("アンリエッタ 基本服 ポーズＡ 中央 笑い")
    voice "ch20.2_h_001"
    h "Thank you for coming, Louise Françoise. And Familiar-san.{#ch20_2_009}"
    voice "ch20.2_l_003"
    l "Princess, I hope you are well.{#ch20_2_010}"
    th "This is the Queen of this country, Henrietta.{#ch20_2_t004}"
    th "The country is stable now, but the situation with neighboring countries is delicate, so she always seems busy.{#ch20_2_t005}"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ 左")
    $ show_sprites("ルイズ 基本服 ポーズＡ 悲しみ 右")
    voice "ch20.2_l_004"
    l "Princess, if you called for me and Saito, does that mean you need the power of Void again……?{#ch20_2_011}"
    th "Louise couldn't use ordinary magic at all — she was known as Louise the Zero.{#ch20_2_t006}"
    th "But somehow she became able to use the legendary power, Void.{#ch20_2_t007}"
    th "That power was immense, and she played such a big part in the last war that one wonders what would have happened without her……{#ch20_2_t008}"
    th "But because it was too powerful, the Princess told her to keep it secret……{#ch20_2_t009}"
    $ show_sprites("アンリエッタ 平常")
    voice "ch20.2_h_002"
    h "That's not it. But I have a favor to ask of you two.{#ch20_2_012}"
    $ show_sprites("ルイズ 平常")
    voice "ch20.2_l_005"
    l "A favor, you say…… How generous. Please command me in whatever way you wish!{#ch20_2_013}"
    voice "ch20.2_h_003"
    h "Hearing that puts me at ease. First, there is someone I want you to meet.{#ch20_2_014}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch20.2_l_006"
    l "Someone you want us to meet……?{#ch20_2_015}"
    voice "ch20.2_h_004"
    h "Yes. Please come in.{#ch20_2_016}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 基本服 平常 ポーズＡ 左")
    $ show_sprites("テクスト 基本服 ポーズＡ 笑い 右")
    voice "ch20.2_unk_001"
    unk "Yes.{#ch20_2_017}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 ポーズＢ 悲しみ 右")
    voice "ch20.2_s_005"
    s "A penguin!?{#ch20_2_018}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch20.2_l_007"
    l "Saito! Be quiet!{#ch20_2_019}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch20.2_s_006"
    s "Sorry……{#ch20_2_020}"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ 平常 中央")
    voice "ch20.2_h_005"
    h "Let me introduce them. She is Rivel. And he is the familiar Texte.{#ch20_2_021}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 左")
    $ show_sprites("テクスト 右")
    voice "ch20.2_riv_001"
    riv "Nice to meet you.{#ch20_2_022}"
    voice "ch20.2_tex_001"
    tex "Nice to meet you. Cute young lady.{#ch20_2_023}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 悲しみ 左")
    $ show_sprites("サイト 怒り 右")
    voice "ch20.2_s_007"
    s "Whoa, the penguin talked!{#ch20_2_024}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch20.2_l_008"
    l "Really, how shameful. He's a familiar, so of course he talks sometimes? Calm down.{#ch20_2_025}"
    $ show_sprites("サイト ポーズＢ 疑念")
    th "Damn it. You fantasy inhabitants…… As if a penguin would talk.{#ch20_2_t010}"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ 中央")
    voice "ch20.2_h_006"
    h "She manages the library run by the country.{#ch20_2_026}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 平常 ポーズＡ 中央")
    voice "ch20.2_l_009"
    l "So something happened at the library?{#ch20_2_027}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 中央")
    voice "ch20.2_riv_002"
    riv "I'll explain from here. Recently there have been reports of ghost sightings at night.{#ch20_2_028}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 左")
    $ show_sprites("サイト ポーズＢ 笑い 右")
    voice "ch20.2_s_008"
    s "A ghost? Isn't it just a mistake?{#ch20_2_029}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch20.2_l_010"
    l "Saito, you be quiet for a bit.{#ch20_2_030}"
    $ show_sprites("サイト ポーズＡ 疑念")
    voice "ch20.2_s_009"
    s "Yeah yeah.{#ch20_2_031}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 中央 悲しみ")
    voice "ch20.2_riv_003"
    riv "Of course, there is also the possibility of thieves after important documents, or just a prankster.{#ch20_2_032}"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ 中央 悲しみ")
    voice "ch20.2_h_007"
    h "Thank you, Rivel. As you heard, it seems something is happening at the library now.{#ch20_2_033}"
    voice "ch20.2_h_008"
    h "As it is the country's library, I bear responsibility in times of trouble.{#ch20_2_034}"
    $ show_sprites("アンリエッタ 呆れ")
    voice "ch20.2_h_009"
    h "But given the chaotic state of the country's affairs, I have no room to spare soldiers.{#ch20_2_035}"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ 左")
    $ show_sprites("ルイズ 平常 ポーズＡ 右")
    voice "ch20.2_l_011"
    l "In other words, I was called to solve the library's ghost commotion.{#ch20_2_036}"
    $ show_sprites("アンリエッタ ポーズＢ")
    voice "ch20.2_h_010"
    h "Exactly. Confidential documents are stored in the library too. Will you accept this important mission?{#ch20_2_037}"
    voice "ch20.2_l_012"
    l "Please rest assured. If it is your command, Princess, I will carry it out whatever it may be.{#ch20_2_038}"
    $ show_sprites("アンリエッタ 平常")
    voice "ch20.2_h_011"
    h "Thank you for those reassuring words, Louise. Familiar-san, can I ask you as well?{#ch20_2_039}"
    $ show_sprites("ルイズ 右")
    voice "ch20.2_s_010"
    s "Yes, no problem.{#ch20_2_040}"
    voice "ch20.2_h_012"
    h "Thank you, both of you. Then please follow Rivel's instructions and head to the library at once.{#ch20_2_041}"
    $ show_sprites("ルイズ 右")
    voice "ch20.2_l_013"
    l "Understood. Please take care of us.{#ch20_2_042}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 中央")
    voice "ch20.2_riv_004"
    riv "Likewise, please take care of me.{#ch20_2_043}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0237 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm17"
    $ show_sprites("リーヴル 基本服 ポーズＡ 悲しみ 左")
    $ show_sprites("ルイズ 基本服 呆れ ポーズＢ 右")
    voice "ch20.2_riv_005"
    riv "……………………………….{#ch20_2_044}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch20.2_l_014"
    l "Hey, are you really all right?{#ch20_2_045}"
    voice "ch20.2_riv_006"
    riv "I-I'm fine.{#ch20_2_046}"
    $ show_sprites("サイト 基本服 平常 ポーズＡ 右")
    voice "ch20.2_s_011"
    s "Hey, if you're feeling unwell, why not rest a little?{#ch20_2_047}"
    $ show_sprites("リーヴル 左画面外")
    voice "ch20.2_riv_007"
    riv "Hii!?{#ch20_2_048}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch20.2_s_012"
    s "Wh-what? Why are you running away?{#ch20_2_049}"
    $ show_sprites("ルイズ 怒り 戦闘用 左")
    voice "ch20.2_l_015"
    l "Sa~i~to~? You're going after even that girl with glasses?{#ch20_2_050}"
    $ show_sprites("サイト 怒り")
    voice "ch20.2_s_013"
    s "Wait a moment! I haven't done anything yet!{#ch20_2_051}"
    voice "ch20.2_riv_008"
    riv "Um…… I'm sorry……{#ch20_2_052}"
    $ show_sprites("ルイズ 平常")
    voice "ch20.2_l_016"
    l "It's fine, you be quiet. This is a matter between master and familiar.{#ch20_2_053}"
    voice "ch20.2_riv_009"
    riv "No…… well, Saito-san isn't at fault.{#ch20_2_054}"
    $ show_sprites(None)
    $ show_sprites("テクスト 基本服 平常 ポーズＡ 右")
    voice "ch20.2_tex_002"
    tex "My master is extremely shy. Especially with men, she can't talk properly.{#ch20_2_055}"
    $ show_sprites("ルイズ ポーズＡ 笑い")
    voice "ch20.2_l_017"
    l "Oh, is that so? Then that's perfect.{#ch20_2_056}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch20.2_l_018"
    l "Saito calls out to any girl he sees.{#ch20_2_057}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 悲しみ 左")
    voice "ch20.2_s_014"
    s "Th-that's not true? ……Probably.{#ch20_2_058}"
    $ show_sprites("テクスト 笑い")
    voice "ch20.2_tex_003"
    tex "He's quite a peculiar familiar. Well, as for looks, I don't think he's a match for me.{#ch20_2_059}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch20.2_s_015"
    s "What did you say? I don't feel like losing to a penguin.{#ch20_2_060}"
    voice "ch20.2_tex_004"
    tex "Hohou, you're saying you want to challenge me?{#ch20_2_061}"
    $ show_sprites("ルイズ 怒り ポーズＢ 左")
    voice "ch20.2_riv_010"
    riv "Stop it, Texte! This isn't the time for that, is it?{#ch20_2_062}"
    $ show_sprites("テクスト 平常")
    voice "ch20.2_tex_005"
    tex "Oops, right. I nearly forgot the main topic.{#ch20_2_063}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 平常 ポーズＡ 左")
    $ show_sprites("サイト ポーズＢ 疑念 右")
    voice "ch20.2_s_016"
    s "Somehow I can't get into the rhythm……{#ch20_2_064}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch20.2_l_019"
    l "What are you saying. Our goal is to reveal the library ghost's true identity and relieve the Princess's worries!{#ch20_2_065}"
    $ show_sprites("サイト ポーズＡ")
    th "Good grief, Louise gets so fired up when it comes to the Princess.{#ch20_2_t011}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 悲しみ 右")
    voice "ch20.2_riv_011"
    riv "F-for now, I'll guide you to the library.{#ch20_2_066}"
    voice "ch20.2_l_020"
    l "Yes, let's go quickly.{#ch20_2_067}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0238 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb26"
    $ show_sprites("リーヴル 基本服 平常 ポーズＡ 左")
    $ show_sprites("ルイズ 基本服 ポーズＡ 笑い 右")
    voice "ch20.2_l_021"
    l "Amazing, I never thought the library would be this big.{#ch20_2_068}"
    $ show_sprites("リーヴル 笑い")
    voice "ch20.2_riv_012"
    riv "That's right. Human wisdom is gathered here.{#ch20_2_069}"
    voice "ch20.2_riv_013"
    riv "Even the books stored here alone are worth as much as an entire world, you know?{#ch20_2_070}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch20.2_l_022"
    l "Isn't that a bit much? Saying it's worth an entire world is arrogant.{#ch20_2_071}"
    $ show_sprites("リーヴル 悲しみ")
    voice "ch20.2_riv_014"
    riv "I see, a typical noble reaction. Was it Saito-san? Could you tell me your opinion?{#ch20_2_072}"

    menu:
        "Agree with Rivel{#ch20_2_c01}":
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            voice "ch20.2_s_017"
            s "I mostly agree with Rivel. An entire world may be too much, but there's no doubt it's worth a great deal.{#ch20_2_073}"
            $ show_sprites("ルイズ 怒り ポーズＢ")
            voice "ch20.2_l_023"
            l "What, are you saying you take her side?{#ch20_2_074}"
            $ show_sprites("サイト ポーズＢ")
            voice "ch20.2_s_018"
            s "It's not like that. That's just what I thought.{#ch20_2_075}"
            jump ch20_2_0238_join
        "Agree with Louise{#ch20_2_c02}":
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch20.2_s_019"
            s "Hmm, I admit it has value, but isn't that really too much?{#ch20_2_076}"
            $ show_sprites("ルイズ ポーズＡ 笑い")
            voice "ch20.2_l_024"
            l "See, even Saito thinks so.{#ch20_2_077}"
            jump ch20_2_0238_join
        "I don't know{#ch20_2_c03}":
            $ show_sprites("サイト ポーズＡ 呆れ 左")
            voice "ch20.2_s_020"
            s "How would I know whether it's worth an entire world?{#ch20_2_078}"
            $ show_sprites("ルイズ ポーズＡ 呆れ")
            voice "ch20.2_l_025"
            l "What's that. Then you could just say you agree with me.{#ch20_2_079}"
            $ show_sprites("サイト ポーズＢ")
            voice "ch20.2_s_021"
            s "It means I don't know the value of this world. Hey, speaking so grandly means it's worth that much, right?{#ch20_2_080}"

    label ch20_2_0238_join:
    $ show_sprites(None)
    $ show_sprites("リーヴル 平常 中央")
    voice "ch20.2_riv_015"
    riv "Then I'll explain. Information is the crystallization of people's trial and error.{#ch20_2_081}"
    voice "ch20.2_riv_016"
    riv "Books are that information put together. In other words, books are like jewels born from people's trial and error.{#ch20_2_082}"
    voice "ch20.2_riv_017"
    riv "Their value ranges widely, from things rooted in our daily lives to things with almost no use.{#ch20_2_083}"
    voice "ch20.2_riv_018"
    riv "This place where they are gathered cannot be compared by such a boring unit as a country.{#ch20_2_084}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 左")
    $ show_sprites("ルイズ ポーズＡ 呆れ 右")
    voice "ch20.2_l_026"
    l "Hm, somehow it sounds like you're saying this library's books are more important than the country.{#ch20_2_085}"
    voice "ch20.2_riv_019"
    riv "It's humanity's treasure. Speaking in terms of countries is a poor idea.{#ch20_2_086}"
    $ show_sprites("ルイズ 怒り")
    voice "ch20.2_l_027"
    l "What did you say?{#ch20_2_087}"
    voice "ch20.2_riv_020"
    riv "For example, information about what can and cannot be eaten has been accumulated through many corpses.{#ch20_2_088}"
    voice "ch20.2_riv_021"
    riv "What you can't eat is what someone ate out of curiosity and lost their life to.{#ch20_2_089}"
    voice "ch20.2_riv_022"
    riv "What you can eat is what someone ate out of curiosity and did not lose their life to.{#ch20_2_090}"
    $ show_sprites("リーヴル 呆れ")
    voice "ch20.2_riv_023"
    riv "Naturally, some things show symptoms immediately, while others take years before death.{#ch20_2_091}"
    $ show_sprites("リーヴル 平常")
    voice "ch20.2_riv_024"
    riv "Even for one food, it's precious information obtained at the cost of thousands, no, tens of thousands of lives.{#ch20_2_092}"
    voice "ch20.2_riv_025"
    riv "There's no way its value is inferior to a country.{#ch20_2_093}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch20.2_l_028"
    l "Well, that's true, but…… I don't like the way you put it, as if it's more important than the country.{#ch20_2_094}"
    $ show_sprites("サイト ポーズＡ 呆れ 左")
    voice "ch20.2_s_022"
    s "Now now, both of you calm down. Something isn't matching up in this talk, you know?{#ch20_2_095}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch20.2_l_029"
    l "Saito, be quiet. She's insulting the country…… and by extension the Princess?{#ch20_2_096}"
    $ show_sprites("リーヴル 平常 左")
    voice "ch20.2_riv_026"
    riv "I'm not insulting Her Majesty. I just want to say that the wonder of information is immeasurable.{#ch20_2_097}"
    $ show_sprites("サイト ポーズＡ 呆れ 左")
    voice "ch20.2_s_023"
    s "Our goal is ghost-hunting, you know. There's no point in us fighting here, right?{#ch20_2_098}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch20.2_l_030"
    l "……I understand. Does the ghost only appear at night?{#ch20_2_099}"
    $ show_sprites("リーヴル 平常 左")
    voice "ch20.2_riv_027"
    riv "Yes, for now.{#ch20_2_100}"
    voice "ch20.2_l_031"
    l "I see. Then let's go back to the inn and rest for today.{#ch20_2_101}"
    voice "ch20.2_l_032"
    l "We'll come again when night falls.{#ch20_2_102}"
    voice "ch20.2_riv_028"
    riv "Yes, please take care of us.{#ch20_2_103}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0239 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm17"
    $ show_sprites("ルイズ 基本服 ポーズＡ 怒り 左")
    $ show_sprites("サイト 基本服 平常 ポーズＡ 右")
    voice "ch20.2_l_033"
    l "What's with her, isn't what she says a total mess!{#ch20_2_104}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch20.2_s_024"
    s "Hey Louise, why are you so angry? You've been like that ever since we parted with Rivel.{#ch20_2_105}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch20.2_l_034"
    l "Of course! How could the library's value be greater than the country's!{#ch20_2_106}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch20.2_s_025"
    s "Ah, I see. Well, I feel like I can understand what Rivel was saying too……{#ch20_2_107}"
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch20.2_l_035"
    l "What, are you going to make fun of the Princess and the country too, Saito?{#ch20_2_108}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch20.2_s_026"
    s "It's not like that. It's not something to overreact so much about, is it?{#ch20_2_109}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch20.2_l_036"
    l "Mumumu……. Enough already!{#ch20_2_110}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 中央 怒り")
    voice "ch20.2_s_027"
    s "Ah, hey! Where are you going!{#ch20_2_111}"
    voice "ch20.2_l_037"
    l "To the inn, of course! I'm going to sleep to prepare for the night!{#ch20_2_112}"
    $ show_sprites("サイト ポーズＢ 疑念")
    voice "ch20.2_s_028"
    s "Yeah yeah. ……Really, what is she angry about.{#ch20_2_113}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    # scene 0239 end -> next scene 0240; part boundary: jump ch20_3.
    jump ch20_3
