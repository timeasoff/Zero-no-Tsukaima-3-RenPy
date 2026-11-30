# RENPY_GAME/game/chapters/10/script-ch10_3.rpy
# Part 10_3: canonical JA source chapter_10_scenes0112-0125.txt lines 1305-1968
# (scenes 0121-0125 to end of chapter; 133 voices). EN base written from JA.
# JA/RU pairs live in tl/. Overlay K=121..125. End of chapter: jump ch11.
# PROVISIONAL by AGENTS 6: sprite tags from source SET tokens (tagname +
# true flags except 出/消去/左/右/中/中央); symbolic BGM/SE names, no invented tK.
# 【移動】 targets are real labels called from part 10_2; the flag skips a
# scene already played as a side trip so no voice is heard twice.

default ch10_move_state = None

label ch10_3:
label scene0121_ch10_3:
    call overlay_screen("title", "Even Without Magic…{ch10_3_s01}") from _call_overlay_screen_121
    $ fade_fx("flblack", new_music="bgmb24")
    $ show_sprites("ルイズ ポーズＡ 貴族服 悲しみ")
    th "If I spoke so badly about the prince, they'd be right to charge me for it… and yet he forgave me?{ch10_3_t001}"
    $ show_sprites("ルイズ 照れ")
    th "What a generous prince. Maybe he really is wonderful…{ch10_3_t002}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    th "But… once the spell that makes my dress look splendid wears off and everyone finds out I'm a commoner, it won't be like this at all.{ch10_3_t003}"
    th "At worst, I'll lose my head for insulting royalty…{ch10_3_t004}"
    th "I may have said too much, letting my irritation get the better of me.{ch10_3_t005}"
    $ show_sprites("ルイズ 悲しみ")
    th "…Th-that's right! She said the potion would last until twelve, didn't she?{ch10_3_t006}"
    th "Which means… the spell will wear off any moment now!{ch10_3_t007}"
    $ show_sprites("ルイズ ポーズＡ")
    th "I can't let this go on! If they find out I'm a commoner, I'll be beheaded!{ch10_3_t008}"
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites("サイト ポーズＡ 笑い 貴族服")
    voice "ch10.3_s_001"
    s "What's wrong? Come on, let's dance. Let me take your hand.{ch10_3_n001}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch10.3_l_001"
    l "N-no, it's, um…! I can't dance! Excuse me!{ch10_3_n002}"
    stop sound
    play sound seb36  # PROVISIONAL: JA SE seb36
    $ show_sprites(None)
    $ show_sprites("サイト 怒り")
    voice "ch10.3_s_002"
    s "Hey, Louise! Wait up!{ch10_3_n003}"
    stop sound
    play sound seb36  # PROVISIONAL: JA SE seb36
    $ show_sprites(None)
    $ fade_fx("flblack")
    $ show_sprites("ルイズ ポーズＡ 怒り")
    th "…Why is he following me?!{ch10_3_t009}"
    $ show_sprites(None)
    voice "ch10.3_l_002"
    l "Eek!{ch10_3_n004}"
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ fade_fx("stage")
    stop sound
    play sound seb28  # PROVISIONAL: JA SE seb28
    voice "ch10.3_l_003"
    l "Ow, ow, ow!{ch10_3_n005}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch10.3_s_003"
    s "You fell because you suddenly started running.{ch10_3_n006}"
    voice "ch10.3_l_004"
    l "Ugh…{ch10_3_n007}"
    stop sound
    play sound seb51  # PROVISIONAL: JA SE seb51
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch10.3_l_005"
    l "…Oh!{ch10_3_n008}"
    th "The b-bell… it already rang…{ch10_3_t010}"
    voice "ch10.3_l_006"
    l "…Is it a-already twelve?{ch10_3_n009}"
    $ show_sprites("サイト 悲しみ")
    voice "ch10.3_s_004"
    s "It is… so what?{ch10_3_n010}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10.3_l_007"
    l "Your Highness… um, how does my dress look?{ch10_3_n011}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch10.3_s_005"
    s "Louise's dress? Well… it's an ordinary dress, not exactly splendid.{ch10_3_n012}"
    th "Oh no, it's over…! Everyone's looking at me with disdain…{ch10_3_t011}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10.3_l_008"
    l "I-I'm sorry! I'm just a commoner! Please forgive my rudeness!{ch10_3_n013}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch10.3_s_006"
    s "N-no…{ch10_3_n014}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー 平常 ポーズＡ 貴族服")
    voice "ch10.3_m_001"
    m "There's no need to apologize.{ch10_3_n015}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10.3_l_009"
    l "Witch… what do you mean?{ch10_3_n016}"
    $ show_sprites("モンモランシー ポーズＢ 笑い")
    voice "ch10.3_m_002"
    m "It was His Highness who ordered you to come here.{ch10_3_n017}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch10.3_l_010"
    l "…Eh?{ch10_3_n018}"
    $ show_sprites("モンモランシー 平常")
    voice "ch10.3_m_003"
    m "He seems to have taken quite a liking to you, the commoner he saw in town.{ch10_3_n019}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 笑い")
    voice "ch10.3_s_007"
    s "Ahahahaha…{ch10_3_n020}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10.3_l_011"
    l "The prince liked me? No way…{ch10_3_n021}"
    $ show_sprites("サイト 平常")
    voice "ch10.3_s_008"
    s "I wanted to stage our meeting, so I had everyone at the palace play along. I'm sorry, Louise.{ch10_3_n022}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch10.3_l_012"
    l "…A little scene?{ch10_3_n023}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー 平常 ポーズＡ")
    voice "ch10.3_m_004"
    m "Um… that potion I had you drink was just a tonic.{ch10_3_n024}"
    voice "ch10.3_m_005"
    m "The palace staff were told to treat you as if you were wearing a lovely dress when you arrived.{ch10_3_n025}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch10.3_l_013"
    l "So… there was no spell at all, and everyone could see this dress as it really is?{ch10_3_n026}"
    voice "ch10.3_m_006"
    m "That's about it.{ch10_3_n027}"
    $ show_sprites("ルイズ 怒り")
    voice "ch10.3_l_014"
    l "You mean I was the only one in a shabby dress while everyone else wore gorgeous gowns!?{ch10_3_n028}"
    $ show_sprites("モンモランシー ポーズＢ 悲しみ")
    voice "ch10.3_m_007"
    m "…Y-yes, that's about it.{ch10_3_n029}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10.3_l_015"
    l "W-what!? How could you! Making me look like a fool! Don't you dare laugh at me!!{ch10_3_n030}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch10.3_s_009"
    s "I-I see… I hurt Louise, didn't I.{ch10_3_n031}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch10.3_l_016"
    l "……{ch10_3_n032}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch10.3_s_010"
    s "Louise, let me make it up to you.{ch10_3_n033}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch10.3_l_017"
    l "Make it up… how, exactly? Oh, I'll be too embarrassed to walk through town ever again!{ch10_3_n034}"
    $ show_sprites("サイト 平常")
    voice "ch10.3_s_011"
    s "Nobody's going to point fingers at you. I'll protect you.{ch10_3_n035}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch10.3_l_018"
    l "…Protect me?{ch10_3_n036}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch10.3_s_012"
    s "That's right. I'll protect you, so stay by my side.{ch10_3_n037}"
    $ show_sprites("サイト 照れ")
    voice "ch10.3_s_013"
    s "Which is to say, well…{ch10_3_n038}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch10.3_s_014"
    s "Hmph. Marry me, Louise.{ch10_3_n039}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch10.3_l_019"
    l "Hah!? S-suddenly saying something like that…! I'm a commoner!{ch10_3_n040}"
    $ show_sprites("サイト 怒り")
    voice "ch10.3_s_015"
    s "That doesn't matter, does it?{ch10_3_n041}"
    $ show_sprites("ルイズ 疑念")
    voice "ch10.3_l_020"
    l "……{ch10_3_n042}"
    $ show_sprites(None)
    $ show_sprites("シエスタ ポーズＡ 笑い 貴族服")
    voice "ch10.3_si_001"
    si "If the prince says so, then it can't be helped. Congratulations, Louise.{ch10_3_n043}"
    $ show_sprites(None)
    $ show_sprites("ティファニア ポーズＢ 笑い 貴族服")
    voice "ch10.3_tf_001"
    tf "Being chosen like that is amazing.{ch10_3_n044}"
    $ show_sprites(None)
    $ show_sprites("シルフィード ポーズＢ 笑い 貴族服")
    voice "ch10.3_il_001"
    il "I'm so glad for you. Kyuikui!{ch10_3_n045}"
    $ show_sprites(None)
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch10.3_s_016"
    s "Thanks for your blessings. Louise, you'll live at the palace with me, won't you?{ch10_3_n046}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 怒り")
    $ show_sprites("サイト")
    voice "ch10.3_l_021"
    l "D-don't touch me!{ch10_3_n047}"
    $ show_sprites("サイト 悲しみ")
    voice "ch10.3_s_017"
    s "Louise…{ch10_3_n048}"
    $ show_sprites("ルイズ 悲しみ")
    th "I'm happy… so why do I feel afraid?{ch10_3_t012}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー ポーズＢ 悲しみ")
    voice "ch10.3_m_008"
    m "You said you admired His Highness, didn't you? Once I saw the feeling was mutual, I gave it my all too.{ch10_3_n049}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10.3_l_022"
    l "B-but… I don't know anything about palace etiquette.{ch10_3_n050}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 平常 ポーズＢ")
    voice "ch10.3_si_002"
    si "I'll teach you all of that from the very beginning.{ch10_3_n051}"
    voice "ch10.3_l_023"
    l "But…{ch10_3_n052}"
    $ show_sprites(None)
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch10.3_s_018"
    s "I'll say it again: I'll protect you with everything I've got.{ch10_3_n053}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10.3_l_024"
    l "……{ch10_3_n054}"
    th "…He's gone this far for me. I can't stay frightened now.{ch10_3_t013}"
    th "I have to show him that even a commoner has pride…!{ch10_3_t014}"
    $ show_sprites("ルイズ 照れ")
    voice "ch10.3_l_025"
    l "O-okay. I accept your proposal.{ch10_3_n055}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch10.3_s_019"
    s "Really?{ch10_3_n056}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch10.3_l_026"
    l "I-It's true. But don't get the wrong idea!{ch10_3_n057}"
    voice "ch10.3_l_027"
    l "I did admire him — it's only natural for a commoner to admire a prince! It's not love or anything like that!{ch10_3_n058}"
    th "W-what am I saying!? I'm happy, and I'm saying this…!{ch10_3_t015}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch10.3_s_020"
    s "Then I'll work hard until you love me, Louise.{ch10_3_n059}"
    voice "ch10.3_l_028"
    l "……{ch10_3_n060}"
    $ show_sprites("ルイズ 照れ")
    voice "ch10.3_l_029"
    l "Y-yes. Do that.{ch10_3_n061}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10.3_l_030"
    l "Really work at it. Or I won't forgive you!{ch10_3_n062}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー ポーズＡ 笑い")
    voice "ch10.3_m_009"
    m "My, you're not honest at all… Ufufufufu.{ch10_3_n063}"
    $ fade_fx("flblack")
    th "And after backbreaking effort, she would go on to conquer noble society — but that's a different story…{ch10_3_t016}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
label scene0122_ch10_3:
    if ch10_move_state == "done0":
        jump scene0123_ch10_3
    call overlay_screen("title", "Even Without Magic…{ch10_3_s02}") from _call_overlay_screen_122
    $ fade_fx("flblack", new_music="bgm09")
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    th "Wow… amazing. The palace is splendid everywhere you look.{ch10_3_t017}"
    th "Now… I wonder if there's anyone I know here?{ch10_3_t018}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10.3_l_031"
    l "…Hm?{ch10_3_n064}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー 平常 ポーズＡ 貴族服")
    voice "ch10.3_m_010"
    m "……{ch10_3_n065}"
    th "The witch over there is the one who came to our house.{ch10_3_t019}"
    th "So it's true that she's the court mage. I suppose I should thank her…{ch10_3_t020}"
    voice "ch10.3_unk_001"
    unk "Monmon!{ch10_3_n066}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch10.3_l_032"
    l "—!?{ch10_3_n067}"
    $ show_sprites("ルイズ 呆れ")
    th "I was so startled I hid without thinking…{ch10_3_t021}"
    th "A-And that was the prince, wasn't it!?{ch10_3_t022}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー 怒り ポーズＢ")
    $ show_sprites("サイト 平常 ポーズＡ 貴族服")
    voice "ch10.3_m_011"
    m "It's not 'Monmon'. I'm Montmorency the witch, Your Highness.{ch10_3_n068}"
    $ show_sprites("サイト 笑い")
    voice "ch10.3_s_021"
    s "Haha, sorry about that, Monmon.{ch10_3_n069}"
    $ show_sprites("モンモランシー 疑念")
    voice "ch10.3_m_012"
    m "……{ch10_3_n070}"
    $ show_sprites("モンモランシー 平常 ポーズＡ")
    voice "ch10.3_m_013"
    m "W-well, never mind. But our promise…{ch10_3_n071}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch10.3_s_022"
    s "Shh. Don't say that so loudly. It's our little secret, isn't it?{ch10_3_n072}"
    voice "ch10.3_m_014"
    m "That's right…{ch10_3_n073}"
    voice "ch10.3_m_015"
    m "…So… which means… that is…{ch10_3_n074}"
    voice "ch10.3_s_023"
    s "…I know… so…{ch10_3_n075}"
    $ show_sprites("モンモランシー ポーズＢ 悲しみ")
    voice "ch10.3_m_016"
    m "Make sure you follow the script, won't you?{ch10_3_n076}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch10.3_s_024"
    s "Ah, yeah, I'll do my best…{ch10_3_n077}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 怒り ポーズＢ")
    th "W-what's this!? Whispering to each other like that… and they look happy about it…!{ch10_3_t023}"
    th "Surely the witch isn't coming on to the prince!?{ch10_3_t024}"
    $ show_sprites("ルイズ ポーズＡ")
    th "Hmph, a witch has some nerve!!{ch10_3_t025}"
    voice "ch10.3_l_033"
    l "……{ch10_3_n078}"
    $ show_sprites("ルイズ 悲しみ")
    th "Should I go out there and do something?{ch10_3_t026}"
    $ choice_result = None
    menu:
        "I'll warn them!{ch10_3_c01}":
            $ choice_result = "c1"
        "No, I'll stay quiet{ch10_3_c02}":
            $ choice_result = "c2"
        "He's the prince, so it can't be helped{ch10_3_c03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("ルイズ 怒り")
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        th "I'll warn them!{ch10_3_t027}"
        voice "ch10.3_l_034"
        l "……{ch10_3_n079}"
        $ show_sprites("ルイズ 呆れ ポーズＢ")
        th "But what should I say?{ch10_3_t028}"
        jump sel_join_0122_ch10_3
    elif choice_result == "c2":
        $ show_sprites("ルイズ 悲しみ")
        th "No, I'll stay quiet…{ch10_3_t029}"
        th "If a strange commoner came out, the prince would be surprised too…{ch10_3_t030}"
        $ show_sprites("ルイズ ポーズＢ")
        th "……{ch10_3_t031}"
        jump sel_join_0122_ch10_3
    else:
        $ show_sprites("ルイズ 悲しみ")
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        th "He's such a wonderful prince, so it can't be helped…{ch10_3_t032}"
        th "I'd like to get closer to him, but it's hopeless…{ch10_3_t033}"
        $ show_sprites("ルイズ ポーズＢ")
        th "……{ch10_3_t034}"
label sel_join_0122_ch10_3:
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch10.3_l_035"
    l "Huh? They're gone before I know it…{ch10_3_n080}"
    voice "ch10.3_l_036"
    l "Sigh… I'll go somewhere else…{ch10_3_n081}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
label scene0123_ch10_3:
    if ch10_move_state == 0:
        return
    if ch10_move_state == "done1":
        jump scene0124_ch10_3
    call overlay_screen("title", "Even Without Magic…{ch10_3_s03}") from _call_overlay_screen_123
    $ fade_fx("flblack", new_music="bgm05")
    $ show_sprites("ルイズ 平常 ポーズＢ 貴族服")
    th "The dance party doesn't seem to have started yet…{ch10_3_t035}"
    voice "ch10.3_l_037"
    l "…Ah.{ch10_3_n082}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 平常 ポーズＢ 貴族服")
    $ update_sympathy(10, char_key="siesta")
    voice "ch10.3_si_003"
    si "……{ch10_3_n083}"
    th "T-That's my stepmother…!{ch10_3_t036}"
    th "I was told to stay behind, so being here is bad, isn't it…{ch10_3_t037}"
    th "…I have to hide and wait it out.{ch10_3_t038}"
    th "Um… behind that pillar there.{ch10_3_t039}"
    th "Yes, they won't find me here.{ch10_3_t040}"
    $ show_sprites("シエスタ 悲しみ")
    voice "ch10.3_si_004"
    si "Sigh…{ch10_3_n084}"
    th "Stepmother's sighing. I wonder what's wrong?{ch10_3_t041}"
    $ show_sprites("シエスタ ポーズＢ")
    voice "ch10.3_si_005"
    si "…Are you all right on your own?{ch10_3_n085}"
    th "…On my own?{ch10_3_t042}"
    voice "ch10.3_si_006"
    si "I'm worried about Louise. I wonder if she's eating properly.{ch10_3_n086}"
    th "About me…?{ch10_3_t043}"
    $ choice_result = None
    menu:
        "Really?{ch10_3_c04}":
            $ choice_result = "c1"
        "You left me behind, and now you say that?{ch10_3_c05}":
            $ choice_result = "c2"
        "I'm glad you're worried about me{ch10_3_c06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        th "Really?{ch10_3_t044}"
        jump sel_join_0123_ch10_3
    elif choice_result == "c2":
        $ update_sympathy(-10, char_key="siesta")
        $ tndl(80)
        th "She left me behind and says that?{ch10_3_t045}"
        jump sel_join_0123_ch10_3
    else:
        $ update_sympathy(10, char_key="siesta")
        $ tndl(-80)
        th "I'm glad she's worried about me.{ch10_3_t046}"
        th "But if she's going to worry, she might as well have taken me with her…{ch10_3_t047}"
label sel_join_0123_ch10_3:
    $ show_sprites(None)
    $ show_sprites("シエスタ ポーズＡ 呆れ")
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch10.3_si_007"
    si "Eh? Louise? What are you doing here…?{ch10_3_n087}"
    $ show_sprites("ルイズ 怒り")
    th "Oh no! She's found me! I-I've got to run!{ch10_3_t048}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch10.3_l_038"
    l "Y-You've got the wrong person!{ch10_3_n088}"
    stop sound
    play sound seb36  # PROVISIONAL: JA SE seb36
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
label scene0124_ch10_3:
    if ch10_move_state == 1:
        return
    if ch10_move_state == "done2":
        jump scene0125_ch10_3
    call overlay_screen("title", "Even Without Magic…{ch10_3_s04}") from _call_overlay_screen_124
    $ fade_fx("flblack", new_music="bgmb12")
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    th "It's just an antechamber, but it's so grand. The palace really is something.{ch10_3_t049}"
    $ show_sprites(None)
    $ show_sprites("ティファニア ポーズＢ 貴族服 悲しみ")
    $ update_sympathy(10, char_key="tiffania")
    voice "ch10.3_tf_002"
    tf "…This is a problem. Oh, this is really a problem.{ch10_3_n089}"
    th "That's… Tiffania, my stepsister?{ch10_3_t050}"
    th "I'm supposed to be minding the house, so being here would look suspicious…{ch10_3_t051}"
    th "…I'd better not be seen.{ch10_3_t052}"
    $ show_sprites("ティファニア ポーズＡ")
    voice "ch10.3_tf_003"
    tf "Ah, you there.{ch10_3_n090}"
    voice "ch10.3_l_039"
    l "—!?{ch10_3_n091}"
    voice "ch10.3_tf_004"
    tf "I mean you, with your back turned.{ch10_3_n092}"
    voice "ch10.3_l_040"
    l "M-Me!?{ch10_3_n093}"
    voice "ch10.3_tf_005"
    tf "Yes. Could you hand me that cup?{ch10_3_n094}"
    th "…It's not like I noticed her on purpose.{ch10_3_t053}"
    th "Then I'll keep my back turned, take the cup, and change my voice…{ch10_3_t054}"
    voice "ch10.3_l_041"
    l "Y-Yes. Here you are.{ch10_3_n095}"
    $ show_sprites("ティファニア 平常")
    voice "ch10.3_tf_006"
    tf "Thank you.{ch10_3_n096}"
    voice "ch10.3_tf_007"
    tf "Mm, mm, mm… Hah. Mm, mmm.{ch10_3_n097}"
    $ show_sprites("ティファニア ポーズＢ 悲しみ")
    voice "ch10.3_tf_008"
    tf "Sigh… I'm not relieved at all. What should I do…{ch10_3_n098}"
    th "My stepsister looks like she's in pain…{ch10_3_t055}"
    voice "ch10.3_l_042"
    l "U-Um… are you all right?{ch10_3_n099}"
    $ show_sprites("ティファニア ポーズＡ")
    voice "ch10.3_tf_009"
    tf "Ah, yes. The dress doesn't fit, and… my chest feels a little tight.{ch10_3_n100}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    th "She said she had her stepmother's dress remade…{ch10_3_t056}"
    $ show_sprites("ルイズ 疑念")
    th "And even so it didn't help!?{ch10_3_t057}"
    $ show_sprites("ルイズ ポーズＡ")
    th "Stepmother's chest is big too… just how big is it!?{ch10_3_t058}"
    th "Th-That's a challenge to me, isn't it! I've never once been squeezed like that!{ch10_3_t059}"
    th "This is my chance. I couldn't ask about that big chest of hers face to face, but now I can.{ch10_3_t060}"
    $ show_sprites(None)
    $ show_sprites("ティファニア")
    voice "ch10.3_l_043"
    l "Mine isn't very big, so I wouldn't know…{ch10_3_n101}"
    $ show_sprites("ティファニア ポーズＢ 悲しみ")
    voice "ch10.3_tf_010"
    tf "I-Is that so? Then… I'm sorry.{ch10_3_n102}"
    voice "ch10.3_l_044"
    l "Um… this isn't an apology or anything, but there's one thing I'd like to ask…{ch10_3_n103}"
    voice "ch10.3_tf_011"
    tf "Yes?{ch10_3_n104}"
    $ choice_result = None
    menu:
        "How do I make my chest bigger?{ch10_3_c07}":
            $ choice_result = "c1"
        "How did you make yours bigger?{ch10_3_c08}":
            $ choice_result = "c2"
        "Could I make my chest bigger too?{ch10_3_c09}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch10.3_l_045"
        l "How do I make my chest bigger?{ch10_3_n105}"
        $ show_sprites("ティファニア 平常")
        voice "ch10.3_tf_012"
        tf "There's no need to rush. It'll grow in a few years.{ch10_3_n106}"
        th "Some comfort that is…{ch10_3_t061}"
        th "People who have it never understand how those who don't feel…{ch10_3_t062}"
        jump sel_join_0124_ch10_3
    elif choice_result == "c2":
        voice "ch10.3_l_046"
        l "How did you make yours bigger?{ch10_3_n107}"
        $ show_sprites("ティファニア 平常")
        $ update_sympathy(-10, char_key="tiffania")
        $ tndl(80)
        voice "ch10.3_tf_013"
        tf "I didn't do anything special.{ch10_3_n108}"
        voice "ch10.3_l_047"
        l "……{ch10_3_n109}"
        jump sel_join_0124_ch10_3
    else:
        voice "ch10.3_l_048"
        l "Could I make my chest bigger too?{ch10_3_n110}"
        $ show_sprites("ティファニア 平常")
        $ update_sympathy(10, char_key="tiffania")
        $ tndl(-80)
        voice "ch10.3_tf_014"
        tf "There's no need to force it to grow.{ch10_3_n111}"
        voice "ch10.3_l_049"
        l "……{ch10_3_n112}"
        voice "ch10.3_l_050"
        l "I… see?{ch10_3_n113}"
label sel_join_0124_ch10_3:
    $ show_sprites("ティファニア ポーズＡ 悲しみ")
    voice "ch10.3_tf_015"
    tf "Huh? That voice…{ch10_3_n114}"
    th "I forgot to disguise my voice! I have to run!{ch10_3_t063}"
    voice "ch10.3_l_051"
    l "G-Goodbye!{ch10_3_n115}"
    stop sound
    play sound seb36  # PROVISIONAL: JA SE seb36
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
label scene0125_ch10_3:
    # int 2 is the live side-trip state of waiting_room: stop after scene 0124,
    # so 0125 has not played yet and must still play on the main line.
    if ch10_move_state == 2:
        return
    # "done3" means dance_hall_2 already played 0125 as a side trip.
    if ch10_move_state == "done3":
        jump scene0125_end_ch10_3
    call overlay_screen("title", "Even Without Magic…{ch10_3_s05}") from _call_overlay_screen_125
    $ fade_fx("flblack", new_music="bgmb13")
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    th "…It hasn't started yet.{ch10_3_t064}"
    th "The food seems to be ready, though…{ch10_3_t065}"
    voice "ch10.3_l_052"
    l "Isn't there anyone here…?{ch10_3_n116}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 悲しみ")
    $ show_sprites("シルフィード ポーズＢ 貴族服 悲しみ")
    stop sound
    play sound seb28  # PROVISIONAL: JA SE seb28
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    voice "ch10.3_l_053"
    l "Eek!{ch10_3_n117}"
    $ update_sympathy(10, char_key="sylphid")
    voice "ch10.3_il_002"
    il "Ow ow ow! What do you think you're doing!{ch10_3_n118}"
    th "They ran into me… Ah!{ch10_3_t066}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch10.3_l_054"
    l "Irukukuu, my stepsister!{ch10_3_n119}"
    $ show_sprites("シルフィード 平常")
    voice "ch10.3_il_003"
    il "Huh? Louise? So you came too?{ch10_3_n120}"
    $ show_sprites("ルイズ 悲しみ")
    th "I was told to stay behind, so I shouldn't be here…{ch10_3_t067}"
    $ choice_result = None
    menu:
        "Don't tell anyone{ch10_3_c10}":
            $ choice_result = "c1"
        "You didn't see anything{ch10_3_c11}":
            $ choice_result = "c2"
        "I'm not Louise{ch10_3_c12}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch10.3_l_055"
        l "Don't tell anyone.{ch10_3_n121}"
        $ show_sprites("シルフィード ポーズＡ")
        $ update_sympathy(10, char_key="sylphid")
        $ tndl(-80)
        voice "ch10.3_il_004"
        il "You mean don't tell your stepmother and the others?{ch10_3_n122}"
        $ show_sprites("ルイズ ポーズＢ")
        voice "ch10.3_l_056"
        l "Yes.{ch10_3_n123}"
        jump sel_join_0125_ch10_3
    elif choice_result == "c2":
        voice "ch10.3_l_057"
        l "You didn't see anything.{ch10_3_n124}"
        $ show_sprites("シルフィード ポーズＡ 悲しみ")
        voice "ch10.3_il_005"
        il "…I didn't see? So I should just pretend I didn't?{ch10_3_n125}"
        $ show_sprites("ルイズ ポーズＢ")
        voice "ch10.3_l_058"
        l "Yes.{ch10_3_n126}"
        jump sel_join_0125_ch10_3
    else:
        $ show_sprites("ルイズ 呆れ")
        voice "ch10.3_l_059"
        l "I-I'm not Louise.{ch10_3_n127}"
        $ show_sprites("シルフィード ポーズＡ 怒り")
        $ update_sympathy(-10, char_key="sylphid")
        $ tndl(80)
        voice "ch10.3_il_006"
        il "…Are you making fun of Irukukuu?{ch10_3_n128}"
        voice "ch10.3_il_007"
        il "Louise is Louise. Don't get her mixed up with anyone else! Kyuikui.{ch10_3_n129}"
        $ show_sprites("ルイズ ポーズＢ")
        voice "ch10.3_l_060"
        l "That's not what I meant…{ch10_3_n130}"
        voice "ch10.3_l_061"
        l "I mean… if my stepmother and the others found out I'm here, it would cause all sorts of trouble. That's why I want you to keep quiet.{ch10_3_n131}"
label sel_join_0125_ch10_3:
    $ show_sprites("シルフィード 平常 ポーズＢ")
    voice "ch10.3_il_008"
    il "Hmm… Well, all right.{ch10_3_n132}"
    $ show_sprites("シルフィード 笑い")
    voice "ch10.3_il_009"
    il "There's plenty of food now, so I won't fuss over little things.{ch10_3_n133}"
    $ show_sprites("ルイズ ポーズＡ")
    th "Right, let's go somewhere else while we can!{ch10_3_t068}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
label scene0125_end_ch10_3:
    if ch10_move_state == 3:
        return
    jump ch11

# 【移動】 targets from part 10_2 (PROVISIONAL names agreed in the STUB).
# Each target plays its scene as a side trip, then skips it on the main line.
label corridor_ch10_3:
    $ ch10_move_state = 0
    call ch10_move_00 from _call_ch10_3_move_00
    return

label dance_hall_ch10_3:
    $ ch10_move_state = 1
    call ch10_move_01 from _call_ch10_3_move_01
    return

label waiting_room_ch10_3:
    $ ch10_move_state = 2
    call ch10_move_02 from _call_ch10_3_move_02
    return

label dance_hall_2_ch10_3:
    $ ch10_move_state = 3
    call ch10_move_03 from _call_ch10_3_move_03
    return

label ch10_move_00:
    call scene0122_ch10_3 from _call_ch10_3_move_00_scene
    $ ch10_move_state = "done0"
    return

label ch10_move_01:
    call scene0123_ch10_3 from _call_ch10_3_move_01_scene
    $ ch10_move_state = "done1"
    return

label ch10_move_02:
    call scene0124_ch10_3 from _call_ch10_3_move_02_scene
    $ ch10_move_state = "done2"
    return

label ch10_move_03:
    call scene0125_ch10_3 from _call_ch10_3_move_03_scene
    $ ch10_move_state = "done3"
    return
