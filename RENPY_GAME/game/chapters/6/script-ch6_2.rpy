# RENPY_GAME/game/chapters/6/script-ch6_2.rpy
# Part 6_2: canonical JA source chapter_06_scenes0058-0069.txt lines 531-992
# (scenes 0063-0064 + continuation, 127 voices). EN base written from JA;
# JA/RU pairs live in tl/. Exact arguments: events_full chapter_06_scenes0058-0069.txt
# (events 1784-3367). Overlay K=64..65 (max was 63).
# PROVISIONAL by AGENTS §6: symbolic sprite tags from [SPRITE]/SET (tagname + true
# flags, except 出/消去/左/右/中/中央); symbolic BGM/SE names, no invented tK;
# id-to-asset mapping unproven (image_id_map.csv filenames empty).
# End of part: jump ch6_3 (STUB script-ch6_3.rpy is explicitly marked).

label ch6_2:

    call overlay_screen("title", "Say Hello to the Student Council President!{#ch6_2_s64}") from _call_overlay_screen_64
    $ fade_fx("flblack")
    stop music
    play music bgma15
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ",))
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 ポーズＢ 悲しみ"))
    voice "ch6.2_l_001"
    l "…{#ch6_2_n001}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_s_001"
    s "Ugh….{#ch6_2_n002}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_l_002"
    l "W-what? You came here because you needed something from me, didn't you? Then say it already!{#ch6_2_n003}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch6.2_s_002"
    s "No, but… you're… crying….{#ch6_2_n004}"
    $ show_sprites(("ルイズ 学生服 怒り ポーズＢ", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch6.2_l_003"
    l "It's just the setting sun. I'm not crying. Why would I have to cry!{#ch6_2_n005}"
    $ show_sprites(("ルイズ 学生服 怒り ポーズＢ", "サイト ポーズＡ"))
    voice "ch6.2_s_003"
    s "Hey, now…{#ch6_2_n006}"
    $ choice_result = None
    menu:
        "You don't have to put on a brave front.{#ch6_2_c01}":
            $ choice_result = "brave"
        "What happened?{#ch6_2_c02}":
            $ choice_result = "what"
        "If that's how you want it, fine.{#ch6_2_c03}":
            $ choice_result = "fine"
    if choice_result == "brave":
        $ show_sprites(("ルイズ 学生服 怒り ポーズＢ", "サイト 学生服 平常 ポーズＡ"))
        voice "ch6.2_s_004"
        s "Look, you don't have to put on a brave front.{#ch6_2_n007}"
        voice "ch6.2_s_005"
        s "There's nobody here but me.{#ch6_2_n008}"
        $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 平常 ポーズＡ"))
        voice "ch6.2_l_004"
        l "…What are you talking about? I'm not putting on a brave face… I don't deserve to be told that.{#ch6_2_n009}"
        $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 平常 ポーズＢ"))
        voice "ch6.2_s_006"
        s "I see.{#ch6_2_n010}"
        $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 平常 ポーズＢ"))
        voice "ch6.2_l_005"
        l "…That's right.{#ch6_2_n011}"
        $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 ポーズＡ 笑い"))
        voice "ch6.2_s_007"
        s "If you want to complain, I'll listen all you want.{#ch6_2_n012}"
        $ show_sprites(("ルイズ 学生服 照れ ポーズＢ", "サイト 学生服 ポーズＡ 笑い"))
        voice "ch6.2_l_006"
        l "Don't get all high-and-mighty, Saito.{#ch6_2_n013}"
        $ show_sprites(("ルイズ 学生服 照れ ポーズＢ", "サイト 学生服 ポーズＡ 悲しみ"))
        voice "ch6.2_s_008"
        s "Sorry. It's the only way I can say it.{#ch6_2_n014}"
        $ show_sprites(("ルイズ 学生服 照れ ポーズＡ", "サイト 学生服 ポーズＡ 悲しみ"))
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        voice "ch6.2_l_007"
        l "…Idiot.{#ch6_2_n015}"
    elif choice_result == "what":
        $ show_sprites(("ルイズ 学生服 照れ ポーズＡ", "サイト 学生服 平常 ポーズＡ"))
        voice "ch6.2_s_009"
        s "So what happened, anyway? Something isn't going right, is it?{#ch6_2_n016}"
        $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "サイト 学生服 平常 ポーズＡ"))
        voice "ch6.2_l_008"
        l "Mm….{#ch6_2_n017}"
        $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 平常 ポーズＡ"))
        voice "ch6.2_l_009"
        l "What good would telling you do?{#ch6_2_n018}"
        $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 ポーズＢ 笑い"))
        voice "ch6.2_s_010"
        s "Tell me. I might be able to do something.{#ch6_2_n019}"
        $ show_sprites(("ルイズ 学生服 照れ ポーズＡ", "サイト 学生服 ポーズＢ 笑い"))
        voice "ch6.2_l_010"
        l "I don't know!{#ch6_2_n020}"
    elif choice_result == "fine":
        $ show_sprites(("ルイズ 学生服 照れ ポーズＡ", "サイト 学生服 ポーズＡ 呆れ"))
        voice "ch6.2_s_011"
        s "I see. Well, if that's how you want it, fine.{#ch6_2_n021}"
        $ show_sprites(("ルイズ 学生服 怒り ポーズＢ", "サイト 学生服 ポーズＡ 呆れ"))
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        voice "ch6.2_l_011"
        l "What did you say?!{#ch6_2_n022}"
        $ show_sprites(("ルイズ ポーズＡ", "サイト 学生服 ポーズＡ 呆れ"))
        voice "ch6.2_l_012"
        l "I'm worried sick and you act like that?!{#ch6_2_n023}"
        $ show_sprites(("ルイズ ポーズＡ", "サイト 学生服 呆れ ポーズＢ"))
        voice "ch6.2_s_012"
        s "If you won't tell me, there's nothing I can do, is there?{#ch6_2_n024}"
        $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 呆れ ポーズＢ"))
        voice "ch6.2_l_013"
        l "That's… true, but… Still, aren't you being cold? That's mean!{#ch6_2_n025}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch6.2_s_013"
    s "Yeah, yeah.{#ch6_2_n026}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_s_014"
    s "…I couldn't help overhearing. What's wrong with the preview night?{#ch6_2_n027}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_l_014"
    l "Yes. The student council planned the preview night, and we'd been getting it ready…{#ch6_2_n028}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＢ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_l_015"
    l "Making it optional was a mistake. Nobody's signing up.{#ch6_2_n029}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_l_016"
    l "I called a few people to ask why they weren't coming, and they all said it was too much trouble!{#ch6_2_n030}"
    $ show_sprites(("ルイズ 学生服 呆れ ポーズＢ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_l_017"
    l "How can they dismiss it as “a pain” so easily?{#ch6_2_n031}"
    $ show_sprites(("ルイズ 学生服 怒り ポーズＢ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_l_018"
    l "Then maybe we should just scrap the whole school festival — clean and simple!?{#ch6_2_n032}"
    $ show_sprites(("ルイズ 学生服 怒り ポーズＢ", "サイト 学生服 平常 ポーズＢ"))
    voice "ch6.2_s_015"
    s "Hey, now. Don't get so worked up.{#ch6_2_n033}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "サイト 学生服 平常 ポーズＢ"))
    voice "ch6.2_l_019"
    l "Uuuugh…{#ch6_2_n034}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 平常 ポーズＢ"))
    voice "ch6.2_l_020"
    l "…Why did it turn out like this…?{#ch6_2_n035}"
    voice "ch6.2_l_021"
    l "I was too strict, wasn't I? So formal, always nagging.{#ch6_2_n036}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch6.2_s_016"
    s "You knew it, did you…{#ch6_2_n037}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch6.2_l_022"
    l "Of course I did.{#ch6_2_n038}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＢ", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch6.2_l_023"
    l "For a big event like the school festival, someone has to be the nag and be disliked, or it won't run smoothly.{#ch6_2_n039}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch6.2_l_024"
    l "I thought it was fine if that brought everyone together and they had fun…{#ch6_2_n040}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_s_017"
    s "Louise…{#ch6_2_n041}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "サイト 学生服 ポーズＢ"))
    th "So that's what it was…{#ch6_2_t01}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 ポーズＢ"))
    voice "ch6.2_l_025"
    l "I thought if I was hard on them and made them do it, everything would go well…{#ch6_2_n042}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 平常 ポーズＢ"))
    voice "ch6.2_s_018"
    s "It's not easy, is it.{#ch6_2_n043}"
    voice "ch6.2_l_026"
    l "Yes…{#ch6_2_n044}"
    voice "ch6.2_l_027"
    l "…Sniff.{#ch6_2_n045}"
    $ show_sprites(("ルイズ 学生服 照れ ポーズＢ", "サイト 学生服 平常 ポーズＢ"))
    voice "ch6.2_l_028"
    l "A-and that was the sunset too! I'm n-not crying or anything!{#ch6_2_n046}"
    $ show_sprites(("ルイズ 学生服 照れ ポーズＢ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_s_019"
    s "I know, I know.{#ch6_2_n047}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_l_029"
    l "You don't!{#ch6_2_n048}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "サイト 学生服 ポーズＡ 疑念"))
    th "Oh, for crying out loud… She's exactly why I can't leave her alone.{#ch6_2_t02}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_s_020"
    s "…Look, Louise.{#ch6_2_n049}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_l_030"
    l "Huh?{#ch6_2_n050}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch6.2_s_021"
    s "Huuuh… Basically, nobody hates a bit of festival fun.{#ch6_2_n051}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_s_022"
    s "So it's all in how you do it, and how you get the word out.{#ch6_2_n052}"
    $ show_sprites(("ルイズ 学生服 呆れ ポーズＢ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_l_031"
    l "Publicity?{#ch6_2_n053}"
    $ show_sprites(("ルイズ 学生服 呆れ ポーズＢ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_s_023"
    s "Honestly, nobody knows about the preview night. I didn't know about it until just now, either.{#ch6_2_n054}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_l_032"
    l "…{#ch6_2_n055}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 ポーズＡ 笑い"))
    voice "ch6.2_s_024"
    s "But look at it the other way — I think that's a chance.{#ch6_2_n056}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＢ", "サイト 学生服 ポーズＡ 笑い"))
    voice "ch6.2_l_033"
    l "A chance?{#ch6_2_n057}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＢ", "サイト 学生服 ポーズＢ 笑い"))
    voice "ch6.2_s_025"
    s "Yeah, that's right.{#ch6_2_n058}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＢ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_s_026"
    s "Getting people who already know about it and thought it was a pain to want to join again is hard, though…{#ch6_2_n059}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＢ", "サイト 学生服 ポーズＡ 笑い"))
    voice "ch6.2_s_027"
    s "but getting people who don't know yet to think it sounds fun isn't that hard. It all depends on what the preview night actually is.{#ch6_2_n060}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＡ 笑い"))
    voice "ch6.2_l_034"
    l "Depends on what it is…?{#ch6_2_n061}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_s_028"
    s "Exactly!{#ch6_2_n062}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_l_035"
    l "But I've suggested all sorts of things already…{#ch6_2_n063}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch6.2_s_029"
    s "Were they things you came up with while scowling and making that serious face?{#ch6_2_n064}"
    $ show_sprites(("ルイズ ポーズＡ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch6.2_l_036"
    l "That's not…{#ch6_2_n065}"
    $ show_sprites(("ルイズ ポーズＡ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_s_030"
    s "If you want everyone to have fun, it has to be something you can enjoy yourself, right?{#ch6_2_n066}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_l_037"
    l "What's supposed to be fun for me, exactly?{#ch6_2_n067}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ 悲しみ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_s_031"
    s "Mm…{#ch6_2_n068}"
    $ show_sprites(("ルイズ 学生服 怒り ポーズＢ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_l_038"
    l "Oh, come on. You bring it up and then can't think of anything?{#ch6_2_n069}"
    $ show_sprites(("ルイズ 学生服 怒り ポーズＢ", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch6.2_s_032"
    s "It can't be helped — ideas like this don't come just because you try to think of them.{#ch6_2_n070}"
    $ fade_fx("flblack")
    voice "ch6.2_s_033"
    s "Right… This is exactly what they mean by “two heads are better than one”.{#ch6_2_n071}"
    th "So I hurried and called everyone together again.{#ch6_2_t03}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Say Hello to the Student Council President!{#ch6_2_s65}") from _call_overlay_screen_65
    $ fade_fx("flblack")
    stop music
    play music bgmb06
    $ fade_fx("flblack")
    $ show_sprites(("サイト 学生服 平常 ポーズＡ",))
    voice "ch6.2_s_034"
    s "— So, I want to pick everyone's brains here.{#ch6_2_n072}"
    $ show_sprites(None)
    $ show_sprites(("サイト",))
    $ show_sprites(("サイト", "ティファニア 学生服 ポーズＢ 笑い"))
    voice "ch6.2_tf_001"
    tf "If that's the case, I'd be happy to.{#ch6_2_n073}"
    $ show_sprites(("サイト",))
    $ show_sprites(("サイト", "ギーシュ 学生服 平常 ポーズＢ"))
    voice "ch6.2_g_001"
    g "Well, it can't be helped. If the student council president asks this much, Guiche here will gladly help.{#ch6_2_n074}"
    $ show_sprites(("サイト",))
    $ show_sprites(("サイト", "シルフィード 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_il_001"
    il "Basketball… Kyu.{#ch6_2_n075}"
    $ show_sprites(("サイト 悲しみ", "シルフィード 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_s_035"
    s "Sorry. You were having fun playing.{#ch6_2_n076}"
    $ show_sprites(("シルフィード 学生服 ポーズＡ 悲しみ",))
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ", "シルフィード 学生服 ポーズＡ 悲しみ"))
    voice "ch6.2_t_001"
    t "If we finish quickly, we can play again.{#ch6_2_n077}"
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ", "シルフィード 学生服 ポーズＢ 笑い"))
    voice "ch6.2_il_002"
    il "Oh, right! Of course! Big sister is so clever!{#ch6_2_n078}"
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ", "シルフィード 学生服 平常 ポーズＢ"))
    voice "ch6.2_il_003"
    il "Once we decide, we decide fast! Kyuikyu! …So, what are we deciding?{#ch6_2_n079}"
    $ show_sprites(("シルフィード 学生服 平常 ポーズＢ",))
    $ show_sprites(("サイト 学生服 ポーズＡ 呆れ", "シルフィード 学生服 平常 ポーズＢ"))
    voice "ch6.2_s_036"
    s "You really don't get it, do you…{#ch6_2_n080}"
    $ show_sprites(("シルフィード 学生服 平常 ポーズＢ",))
    $ show_sprites(("ティファニア 学生服 平常 ポーズＡ", "シルフィード 学生服 平常 ポーズＢ"))
    tf "We're thinking about what to do for the preview night, Irukukuu.{#ch6_2_nv01}"
    $ show_sprites(("ティファニア 学生服 平常 ポーズＡ", "シルフィード 学生服 ポーズＡ 笑い"))
    voice "ch6.2_il_004"
    il "I hate vegetables. Meat is better!{#ch6_2_n081}"
    $ show_sprites(("シルフィード 学生服 ポーズＡ 笑い",))
    $ show_sprites(("サイト 学生服 ポーズＡ 疑念", "シルフィード 学生服 ポーズＡ 笑い"))
    voice "ch6.2_s_037"
    s "Not that kind of vegetable…{#ch6_2_n082}"
    $ show_sprites(("シルフィード 学生服 ポーズＡ 笑い",))
    $ show_sprites(("タバサ 学生服 ポーズＡ 疑念", "シルフィード 学生服 ポーズＡ 笑い"))
    voice "ch6.2_t_002"
    t "Nor an appetizer.{#ch6_2_n083}"
    $ show_sprites(("タバサ 学生服 ポーズＡ 疑念", "シルフィード 学生服 平常 ポーズＡ"))
    voice "ch6.2_il_005"
    il "Huh?{#ch6_2_n084}"
    $ show_sprites(("シルフィード 学生服 平常 ポーズＡ",))
    $ show_sprites(("ティファニア 学生服 平常 ポーズＢ", "シルフィード 学生服 平常 ポーズＡ"))
    voice "ch6.2_tf_002"
    tf "Um…{#ch6_2_n085}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ 学生服 ポーズＡ 疑念",))
    voice "ch6.2_l_039"
    l "…{#ch6_2_n086}"
    $ show_sprites(("ルイズ 学生服 怒り ポーズＢ",))
    voice "ch6.2_l_040"
    l "In any case! Now that I've gathered you all here, the preview night has to be a success, no matter what!{#ch6_2_n087}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ",))
    $ show_sprites(("ルイズ", "ギーシュ 学生服 平常 ポーズＡ"))
    voice "ch6.2_g_002"
    g "If it's ideas for the preview night you want, leave it to me.{#ch6_2_n088}"
    $ show_sprites(("ギーシュ 学生服 平常 ポーズＡ",))
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ", "ギーシュ 学生服 平常 ポーズＡ"))
    voice "ch6.2_t_003"
    t "Anything too flashy is out. It's a preview — there's no point in outshining the real thing.{#ch6_2_n089}"
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ", "ギーシュ 呆れ ポーズＢ"))
    voice "ch6.2_g_003"
    g "Mm… But unless we liven things up, we won't build any momentum for the main event.{#ch6_2_n090}"
    $ show_sprites(("ギーシュ 呆れ ポーズＢ",))
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "ギーシュ 呆れ ポーズＢ"))
    voice "ch6.2_l_041"
    l "Wait! Don't decide things on your own!{#ch6_2_n091}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ", "ギーシュ 呆れ ポーズＢ"))
    voice "ch6.2_l_042"
    l "It's not like I haven't thought about anything, you know!{#ch6_2_n092}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ",))
    $ show_sprites(("ルイズ 学生服 ポーズＢ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_s_038"
    s "Louise, you had something you were trying to do, didn't you?{#ch6_2_n093}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ", "サイト 学生服 ポーズＡ 笑い"))
    voice "ch6.2_s_039"
    s "Let's hear it first, before we improve it or come up with something else.{#ch6_2_n094}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ",))
    $ show_sprites(("ルイズ 学生服 ポーズＢ", "タバサ 学生服 平常 ポーズＡ"))
    voice "ch6.2_t_004"
    t "Agreed.{#ch6_2_n095}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ",))
    $ show_sprites(("ルイズ 学生服 ポーズＢ", "ティファニア 学生服 平常 ポーズＢ"))
    voice "ch6.2_tf_003"
    tf "What did you have in mind, Louise?{#ch6_2_n096}"
    $ show_sprites(("ルイズ 平常 ポーズＢ", "ティファニア 学生服 平常 ポーズＢ"))
    voice "ch6.2_l_043"
    l "…I'd have the three student representatives announce their hopes for the festival, then show slides of past festivals…{#ch6_2_n097}"
    $ show_sprites(("ルイズ ポーズＡ", "ティファニア 学生服 平常 ポーズＢ"))
    voice "ch6.2_l_044"
    l "A speech by the guest of honor, presentations from the festival committee, a cheer from everyone…{#ch6_2_n098}"
    $ show_sprites(("ルイズ ポーズＡ",))
    $ show_sprites(("ルイズ ポーズＡ", "サイト 学生服 ポーズＡ 疑念"))
    voice "ch6.2_s_040"
    s "…{#ch6_2_n099}"
    $ show_sprites(("ルイズ ポーズＡ",))
    $ show_sprites(("ルイズ ポーズＡ", "シルフィード 学生服 ポーズＢ 悲しみ"))
    voice "ch6.2_il_006"
    il "Boring! It's so stiff I'll fall asleep!{#ch6_2_n100}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "シルフィード 学生服 ポーズＢ 悲しみ"))
    voice "ch6.2_l_045"
    l "Uu… no… I thought so hard about it…!{#ch6_2_n101}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ",))
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch6.2_s_041"
    s "I see that, though.{#ch6_2_n102}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ",))
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "ギーシュ 学生服 怒り ポーズＢ"))
    voice "ch6.2_g_004"
    g "It lacks flair, I tell you, flair! The festival is about to begin and there's nothing to get anyone excited!{#ch6_2_n103}"
    th "Mm. He's right, though. Once in a while Guiche actually says something good.{#ch6_2_t04}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "ギーシュ 学生服 平常 ポーズＡ"))
    voice "ch6.2_g_005"
    g "So I propose a dance party!{#ch6_2_n104}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "ギーシュ 学生服 平常 ポーズＢ"))
    voice "ch6.2_g_006"
    g "Ask beautiful girls to dance, whisper sweet nothings, and find a partner to enjoy the festival with!{#ch6_2_n105}"
    th "No good, after all. I'll tell Montmorency about this later…{#ch6_2_t05}"
    $ show_sprites(("ギーシュ 学生服 平常 ポーズＢ",))
    $ show_sprites(("ティファニア 学生服 ポーズＢ 疑念", "ギーシュ 学生服 平常 ポーズＢ"))
    voice "ch6.2_tf_004"
    tf "Um… I mean, it's not certain that everyone will find a partner…{#ch6_2_n106}"
    $ show_sprites(("ティファニア 学生服 ポーズＢ 疑念", "ギーシュ 学生服 ポーズＡ 笑い"))
    voice "ch6.2_g_007"
    g "Relax — left to yourself, Tiffania, boys would line up for you!{#ch6_2_n107}"
    $ show_sprites(("ティファニア 学生服 ポーズＡ 悲しみ", "ギーシュ 学生服 ポーズＡ 笑い"))
    voice "ch6.2_tf_005"
    tf "That's a problem too…{#ch6_2_n108}"
    $ show_sprites(("ティファニア 学生服 ポーズＡ 悲しみ",))
    $ show_sprites(("ティファニア 学生服 ポーズＡ 悲しみ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch6.2_s_042"
    s "No, the problem isn't Tiffa's popularity.{#ch6_2_n109}"
    $ show_sprites(("サイト 学生服 ポーズＡ 呆れ",))
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch6.2_t_005"
    t "At this school, the boy-to-girl ratio is 51.7 to 48.2 — more boys.{#ch6_2_n110}"
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ", "サイト 学生服 平常 ポーズＢ"))
    voice "ch6.2_s_043"
    s "Right, that's it. Someone will be left out.{#ch6_2_n111}"
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.2_s_044"
    s "Not everyone can find a partner… Hmm?{#ch6_2_n112}"
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ", "サイト 呆れ"))
    voice "ch6.2_s_045"
    s "Even allowing for rounding… it doesn't add up to 100, Tabitha?{#ch6_2_n113}"
    $ show_sprites(("タバサ 学生服 ポーズＡ", "サイト 呆れ"))
    voice "ch6.2_t_006"
    t "The ratio is exactly as I said.{#ch6_2_n114}"
    $ show_sprites(("タバサ 学生服 ポーズＡ", "サイト ポーズＢ 悲しみ"))
    voice "ch6.2_s_046"
    s "Wait, wait a second — where's the missing 0.1?{#ch6_2_n115}"
    $ show_sprites(("タバサ 学生服 ポーズＢ 笑い", "サイト ポーズＢ 悲しみ"))
    voice "ch6.2_t_007"
    t "The world is wide. Mystery is close at hand.{#ch6_2_n116}"
    $ show_sprites(("タバサ 学生服 ポーズＢ 笑い", "サイト 疑念"))
    voice "ch6.2_s_047"
    s "This school is a mystery…{#ch6_2_n117}"
    $ show_sprites(("サイト 疑念",))
    $ show_sprites(("ギーシュ 学生服 ポーズＡ 呆れ", "サイト 疑念"))
    voice "ch6.2_g_008"
    g "Why not just leave those left to their own devices?{#ch6_2_n118}"
    $ show_sprites(("ギーシュ 学生服 ポーズＡ 呆れ", "サイト 平常 ポーズＡ"))
    voice "ch6.2_s_048"
    s "No, that won't do.{#ch6_2_n119}"
    $ show_sprites(("サイト 平常 ポーズＡ",))
    $ show_sprites(("ルイズ 学生服 照れ ポーズＢ", "サイト 平常 ポーズＡ"))
    voice "ch6.2_l_046"
    l "U-um, Saito… If we do have that party… who would you ask?{#ch6_2_n120}"
    $ show_sprites(("サイト 平常 ポーズＡ",))
    $ show_sprites(("ティファニア 学生服 照れ ポーズＢ", "サイト 平常 ポーズＡ"))
    voice "ch6.2_tf_006"
    tf "Saito-san, could boys really… line up for me like that?{#ch6_2_n121}"
    $ show_sprites(("ティファニア 学生服 照れ ポーズＢ", "サイト 呆れ ポーズＢ"))
    voice "ch6.2_s_049"
    s "Well, that…{#ch6_2_n122}"
    $ show_sprites(("ティファニア 学生服 照れ ポーズＢ",))
    $ show_sprites(("ティファニア 学生服 照れ ポーズＢ", "タバサ 学生服 平常 ポーズＢ"))
    voice "ch6.2_t_008"
    t "Setting aside the details, the idea of a dance party isn't bad.{#ch6_2_n123}"
    $ show_sprites(("ティファニア 学生服 ポーズＢ 笑い", "タバサ 学生服 平常 ポーズＢ"))
    voice "ch6.2_tf_007"
    tf "Yes. It might be just the thing to get everyone in the mood for the festival.{#ch6_2_n124}"
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ",))
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "タバサ 学生服 平常 ポーズＢ"))
    voice "ch6.2_l_047"
    l "R-really? Then for the party…{#ch6_2_n125}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ",))
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "ギーシュ 学生服 ポーズＢ 笑い"))
    voice "ch6.2_g_009"
    g "I see — the moment my refined opinion is finally recognized has come.{#ch6_2_n126}"
    $ show_sprites(("ギーシュ 学生服 ポーズＢ 笑い",))
    $ show_sprites(("サイト 学生服 ポーズＡ 呆れ", "ギーシュ 学生服 ポーズＢ 笑い"))
    voice "ch6.2_s_050"
    s "I'm telling you, we're not looking for partners.{#ch6_2_n127}"
    $ fade_fx("flblack")
    th "And so everyone traded ideas — and before I knew it, quite a lot of time had passed.{#ch6_2_t06}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump ch6_3
    return
