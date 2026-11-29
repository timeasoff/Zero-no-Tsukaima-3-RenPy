# RENPY_GAME/game/chapters/6/script-ch6_3.rpy
# Part 6_3: canonical JA source chapter_06_scenes0058-0069.txt lines 993-1373
# (scenes 0065-0067, 102 voices). EN base written from JA; JA/RU pairs in tl/.
# Exact arguments: events_full chapter_06_scenes0058-0069.txt (events 3368-4700).
# Overlay K=66..68 (max was 65). Voice names: ch6.3_<spk>_<NNN> (continuation of 6_2).
# PROVISIONAL by AGENTS §6: symbolic sprite tags from [SPRITE]/SET (tagname + true
# flags except 出/消去/左/右/中/中央); symbolic BGM/SE names, no invented tK;
# id-to-asset mapping unproven (image_id_map.csv filenames empty).
# End of part: jump ch6_4 (explicitly marked STUB script-ch6_4.rpy).

label ch6_3:

    call overlay_screen("title", "Say Hello to the Student Council President!{#ch6_3_s01}") from _call_overlay_screen_66
    $ fade_fx("flblack")
    stop music
    play music bgma15
    $ fade_fx("flblack")
    voice "ch6.3_s_001"
    s "It's getting pretty late, isn't it?{#ch6_3_n001}"
    voice "ch6.3_l_001"
    l "Ah, yes… It's dark out.{#ch6_3_n002}"
    $ show_sprites(("ギーシュ 学生服 怒り ポーズＢ",))
    $ show_sprites(("ギーシュ 学生服 怒り ポーズＢ", "シルフィード 学生服 ポーズＡ 怒り"))
    voice "ch6.3_g_001"
    g "That's why! How can you not understand this? The beauty of the moment when you hold a shy lady's hand!{#ch6_3_n003}"
    $ show_sprites(("ギーシュ 学生服 怒り ポーズＢ", "シルフィード 学生服 怒り ポーズＢ"))
    voice "ch6.3_il_001"
    il "Irukukuu wants a party where you can eat all the meat you like!{#ch6_3_n004}"
    $ show_sprites(("ギーシュ 学生服 怒り ポーズＢ", "シルフィード 学生服 照れ ポーズＢ"))
    voice "ch6.3_il_002"
    il "Cow, pig, sheep — a whole one is the best!{#ch6_3_n005}"
    $ show_sprites(("ギーシュ 学生服 怒り ポーズＢ", "シルフィード 学生服 ポーズＢ 笑い"))
    voice "ch6.3_il_003"
    il "Build a huge bonfire in the middle of the grounds and have everyone dance around it until the meat is done — it's fun and you get your fill. The best!{#ch6_3_n006}"
    $ show_sprites(None)
    $ show_sprites(("サイト 学生服 ポーズＡ 疑念",))
    $ show_sprites(("サイト 学生服 ポーズＡ 疑念", "タバサ 学生服 平常 ポーズＢ"))
    voice "ch6.3_s_002"
    s "What kind of caveman is that…?{#ch6_3_n007}"
    voice "ch6.3_t_001"
    t "I'm a little curious.{#ch6_3_n008}"
    $ show_sprites(("サイト 学生服 怒り ポーズＢ", "タバサ 学生服 平常 ポーズＢ"))
    voice "ch6.3_s_003"
    s "You are?!{#ch6_3_n009}"
    $ show_sprites(("タバサ 学生服 平常 ポーズＢ",))
    $ show_sprites(("ティファニア 学生服 ポーズＢ 悲しみ", "タバサ 学生服 平常 ポーズＢ"))
    voice "ch6.3_tf_001"
    tf "I, um, that is, it's a bit… barbaric, or maybe wild, a little too intense…{#ch6_3_n010}"
    $ show_sprites(("ティファニア 学生服 ポーズＢ 悲しみ",))
    $ show_sprites(("ティファニア 学生服 ポーズＢ 悲しみ", "ギーシュ 学生服 ポーズＡ 怒り"))
    voice "ch6.3_g_002"
    g "Then what am I supposed to do?!{#ch6_3_n011}"
    $ show_sprites(("ギーシュ 学生服 ポーズＡ 怒り",))
    $ show_sprites(("サイト 学生服 平常 ポーズＢ", "ギーシュ 学生服 ポーズＡ 怒り"))
    voice "ch6.3_s_004"
    s "Now, now.{#ch6_3_n012}"
    $ show_sprites(("サイト 学生服 平常 ポーズＢ",))
    $ show_sprites(("サイト 学生服 平常 ポーズＢ", "ルイズ 学生服 平常 ポーズＢ"))
    voice "ch6.3_l_002"
    l "…You're all amazing.{#ch6_3_n013}"
    $ show_sprites(("サイト 学生服 ポーズＢ", "ルイズ 学生服 平常 ポーズＢ"))
    voice "ch6.3_s_005"
    s "It just means there's a lot you want to do.{#ch6_3_n014}"
    $ show_sprites(("サイト 学生服 ポーズＢ", "ルイズ 学生服 ポーズＢ 悲しみ"))
    voice "ch6.3_l_003"
    l "That's… how it is, isn't it.{#ch6_3_n015}"
    $ show_sprites(("サイト 学生服 ポーズＢ", "ルイズ ポーズＡ"))
    voice "ch6.3_l_004"
    l "……{#ch6_3_n016}"
    $ show_sprites(("サイト 学生服 ポーズＡ 悲しみ", "ルイズ ポーズＡ"))
    voice "ch6.3_s_006"
    s "What's wrong, lost in thought?{#ch6_3_n017}"
    $ show_sprites(("サイト 学生服 ポーズＡ 悲しみ", "ルイズ 学生服 ポーズＢ 悲しみ"))
    voice "ch6.3_l_005"
    l "Mm… I've been thinking about a lot of things.{#ch6_3_n018}"
    voice "ch6.3_l_006"
    l "I didn't know what any of you wanted, and I just decided on my own that this would make you happy.{#ch6_3_n019}"
    $ show_sprites(("サイト 学生服 ポーズＡ 悲しみ", "ルイズ 学生服 ポーズＡ 悲しみ"))
    voice "ch6.3_l_007"
    l "That's not it… What one person finds fun isn't the same for another… And being serious isn't everything.{#ch6_3_n020}"
    $ show_sprites(("サイト 学生服 ポーズＢ", "ルイズ 学生服 ポーズＡ 悲しみ"))
    voice "ch6.3_s_007"
    s "…I see.{#ch6_3_n021}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ",))
    voice "ch6.3_l_008"
    l "Everyone!{#ch6_3_n022}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ",))
    $ show_sprites(("ルイズ", "ギーシュ 学生服 ポーズＡ 悲しみ"))
    voice "ch6.3_g_003"
    g "Whoa!?{#ch6_3_n023}"
    $ show_sprites(("ルイズ",))
    $ show_sprites(("ルイズ", "シルフィード 学生服 ポーズＡ 怒り"))
    voice "ch6.3_il_004"
    il "This is the good part! What is it! Kyuikyu!{#ch6_3_n024}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ", "シルフィード 学生服 ポーズＡ 怒り"))
    voice "ch6.3_l_009"
    l "It's dark outside, so let's call it a day. Thank you for telling me what you really think. I'm sorry for all the trouble I've caused you.{#ch6_3_n025}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ",))
    $ show_sprites(("ルイズ 学生服 ポーズＢ", "ギーシュ 学生服 ポーズＢ 悲しみ"))
    voice "ch6.3_g_004"
    g "No… Having you thank me like that…{#ch6_3_n026}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ",))
    $ show_sprites(("ルイズ 学生服 ポーズＢ", "ティファニア 学生服 平常 ポーズＢ"))
    voice "ch6.3_tf_002"
    tf "……{#ch6_3_n027}"
    th "I've never seen Louise act so humble before…{#ch6_3_t01}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ", "ティファニア 学生服 平常 ポーズＢ"))
    voice "ch6.3_l_010"
    l "I can't decide right away. But after hearing all of you, I think I've got a rough idea of where to go.{#ch6_3_n028}"
    voice "ch6.3_l_011"
    l "Let's leave it here for today. I'll think about it some more, and then ask for your opinions again.{#ch6_3_n029}"
    $ show_sprites(("ルイズ ポーズＢ", "ティファニア 学生服 平常 ポーズＢ"))
    voice "ch6.3_l_012"
    l "It's not something we have to decide this very moment… So, what do you say?{#ch6_3_n030}"
    $ show_sprites(("ルイズ ポーズＢ", "ティファニア ポーズＢ"))
    voice "ch6.3_tf_003"
    tf "Understood.{#ch6_3_n031}"
    $ show_sprites(("ルイズ ポーズＢ",))
    $ show_sprites(("ルイズ ポーズＢ", "ギーシュ 学生服 平常 ポーズＢ"))
    voice "ch6.3_g_005"
    g "Well, if the president says so.{#ch6_3_n032}"
    $ show_sprites(("ルイズ ポーズＢ",))
    $ show_sprites(("ルイズ ポーズＢ", "タバサ 学生服 平常 ポーズＢ"))
    voice "ch6.3_t_002"
    t "Reasonable.{#ch6_3_n033}"
    $ show_sprites(("ルイズ ポーズＢ",))
    $ show_sprites(("ルイズ ポーズＢ", "シルフィード 学生服 平常 ポーズＢ"))
    voice "ch6.3_il_005"
    il "Meeeat~{#ch6_3_n034}"
    th "No way — Louise being this understanding… It's almost as if she grew up in this very moment…{#ch6_3_t02}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 学生服 ポーズＡ 笑い",))
    voice "ch6.3_tf_004"
    tf "Maybe this is the moment that brought the book to its close.{#ch6_3_n035}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア",))
    $ show_sprites(("ティファニア", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.3_s_008"
    s "Hm? You think so?{#ch6_3_n036}"
    $ show_sprites(("ティファニア 学生服 ポーズＢ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.3_tf_005"
    tf "Yes. Saito-san's efforts moved Louise.{#ch6_3_n037}"
    $ show_sprites(("ティファニア 学生服 平常 ポーズＡ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.3_tf_006"
    tf "I'm sure the school festival will be a success.{#ch6_3_n038}"
    $ show_sprites(("ティファニア 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＢ"))
    voice "ch6.3_s_009"
    s "Y-You think so? But in the end, we're still stuck with it until the festival, aren't we?{#ch6_3_n039}"
    $ show_sprites(("ティファニア 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＢ 笑い"))
    voice "ch6.3_s_010"
    s "We should enjoy it too, right? I'm sure the story wants that as well.{#ch6_3_n040}"
    $ show_sprites(("ティファニア 学生服 ポーズＢ 笑い", "サイト 学生服 ポーズＢ 笑い"))
    voice "ch6.3_tf_007"
    tf "Yes. Surely.{#ch6_3_n041}"
    $ show_sprites(("ティファニア 学生服 ポーズＢ 笑い", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.3_s_011"
    s "I have a feeling the really hard part is still ahead of us.{#ch6_3_n042}"
    $ fade_fx("flblack")
    voice "ch6.3_l_013"
    l "Saito! Why are you grinning like that?{#ch6_3_n043}"
    voice "ch6.3_s_012"
    s "I'm not!{#ch6_3_n044}"
    voice "ch6.3_tf_008"
    tf "Hehe.{#ch6_3_n045}"
    th "After that came the preview night and the festival. There were more twists and turns, but that's a story for later.{#ch6_3_t03}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Say Hello to the Student Council President!{#ch6_3_s02}") from _call_overlay_screen_67
    $ fade_fx("flblack")
    stop music
    play music bgm09
    $ fade_fx("flblack")
    $ show_sprites(("サイト 学生服 平常 ポーズＢ",))
    voice "ch6.3_s_013"
    s "Um, this is… Let me see.{#ch6_3_n046}"
    $ show_sprites(None)
    $ show_sprites(("ギーシュ 学生服 ポーズＡ 怒り",))
    voice "ch6.3_g_006"
    g "Oh, for goodness' sake, will you quit it!{#ch6_3_n047}"
    $ show_sprites(None)
    $ show_sprites(("ギーシュ",))
    $ show_sprites(("ギーシュ", "サイト 学生服 平常 ポーズＢ"))
    voice "ch6.3_s_014"
    s "Guiche. What's wrong?{#ch6_3_n048}"
    $ show_sprites(("ギーシュ 平常", "サイト 学生服 平常 ポーズＢ"))
    voice "ch6.3_g_007"
    g "Mm… Saito.{#ch6_3_n049}"
    $ show_sprites(("ギーシュ 平常", "サイト ポーズＡ"))
    voice "ch6.3_s_015"
    s "What's the matter, Guiche?{#ch6_3_n050}"
    $ show_sprites(("ギーシュ 呆れ ポーズＢ", "サイト ポーズＡ"))
    voice "ch6.3_g_008"
    g "I told them what the president said, and now they're all asking the same thing: what exactly are we supposed to do?{#ch6_3_n051}"
    $ show_sprites(("ギーシュ 呆れ ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch6.3_s_016"
    s "Well, I suppose so. 'Do your best,' 'hurry up and finish' — and no plan at all. That's why.{#ch6_3_n052}"
    $ show_sprites(("ギーシュ 悲しみ", "サイト ポーズＡ 呆れ"))
    voice "ch6.3_g_009"
    g "Honestly, I'm exhausted. This isn't a nobleman's work at all. Really, isn't there some way out of this?{#ch6_3_n053}"
    $ show_sprites(("ギーシュ 悲しみ", "サイト 平常 ポーズＡ"))
    voice "ch6.3_s_017"
    s "Yeah…{#ch6_3_n054}"
    $ choice_result = None
    menu:
        "Keep at it like a nobleman{#ch6_3_c01}":
            $ choice_result = "noble"
        "I'm ordinary, so I don't get it{#ch6_3_c02}":
            $ choice_result = "ordinary"
        "Let someone else do it{#ch6_3_c03}":
            $ choice_result = "delegate"
    if choice_result == "noble":
        $ show_sprites(("ギーシュ 悲しみ", "サイト 平常 ポーズＢ"))
        voice "ch6.3_s_018"
        s "Well, willingly doing the things nobody else wants to — that's a nobleman's duty, isn't it? That's how you earn respect.{#ch6_3_n055}"
        $ tndl(60)
        th "Oh, maybe I said something good there.{#ch6_3_t04}"
        $ show_sprites(("ギーシュ ポーズＡ 呆れ", "サイト 平常 ポーズＢ"))
        voice "ch6.3_g_010"
        g "Mm… that's certainly…{#ch6_3_n056}"
        $ show_sprites(("ギーシュ ポーズＡ 呆れ", "サイト 平常 ポーズＡ"))
        voice "ch6.3_s_019"
        s "Go for it, Guiche, the noblest of nobles!{#ch6_3_n057}"
        $ show_sprites(("ギーシュ ポーズＢ 笑い", "サイト 平常 ポーズＡ"))
        voice "ch6.3_g_011"
        g "Leave it to me!{#ch6_3_n058}"
        $ show_sprites(("ギーシュ ポーズＢ 笑い", "サイト ポーズＡ 疑念"))
        th "Good grief. Simple-minded, or something…{#ch6_3_t05}"
    elif choice_result == "ordinary":
        $ show_sprites(("ギーシュ ポーズＢ 笑い", "サイト 平常 ポーズＢ"))
        voice "ch6.3_s_020"
        s "Sorry, but I'm just ordinary — I don't really understand a nobleman's worries.{#ch6_3_n059}"
        $ tndl(-60)
        voice "ch6.3_g_012"
        g "Uu… Please don't say that…{#ch6_3_n060}"
        $ show_sprites(("ギーシュ ポーズＢ 笑い", "サイト 平常 ポーズＡ"))
        voice "ch6.3_s_021"
        s "Well, don't take it so hard — just do a decent job and that's fine.{#ch6_3_n061}"
        $ show_sprites(("ギーシュ ポーズＡ 呆れ", "サイト 平常 ポーズＡ"))
        voice "ch6.3_g_013"
        g "I guess so… 'Just do a decent job,' huh…{#ch6_3_n062}"
    elif choice_result == "delegate":
        $ show_sprites(("ギーシュ ポーズＡ 呆れ", "サイト 呆れ ポーズＢ"))
        voice "ch6.3_s_022"
        s "What, you don't have a single subordinate?{#ch6_3_n063}"
        $ show_sprites(("ギーシュ ポーズＡ 呆れ", "サイト 呆れ ポーズＢ"))
        voice "ch6.3_g_014"
        g "A-a subordinate?{#ch6_3_n064}"
        $ show_sprites(("ギーシュ ポーズＡ 呆れ", "サイト 平常 ポーズＢ"))
        voice "ch6.3_s_023"
        s "You don't have to go out of your way to do all the troublesome work yourself.{#ch6_3_n065}"
        voice "ch6.3_s_024"
        s "Tell someone, and have that someone pass it on to someone else.{#ch6_3_n066}"
        $ show_sprites(("ギーシュ ポーズＡ 呆れ", "サイト 平常 ポーズＡ"))
        voice "ch6.3_s_025"
        s "That's how a clever nobleman does things, don't you think?{#ch6_3_n067}"
        $ show_sprites(("ギーシュ 平常 ポーズＡ", "サイト 平常 ポーズＡ"))
        voice "ch6.3_g_015"
        g "I see! That certainly is…!{#ch6_3_n068}"
        $ show_sprites(("ギーシュ ポーズＡ 悲しみ", "サイト 平常 ポーズＡ"))
        voice "ch6.3_g_016"
        g "But here's the problem. I don't have a capable subordinate to do all that for me!{#ch6_3_n069}"
        $ show_sprites(("ギーシュ ポーズＡ 悲しみ", "サイト ポーズＡ 疑念"))
        voice "ch6.3_s_026"
        s "Don't brag about that!{#ch6_3_n070}"
    $ show_sprites(("ギーシュ ポーズＡ 悲しみ", "サイト 平常 ポーズＡ"))
    voice "ch6.3_s_027"
    s "Anyway, hang in there.{#ch6_3_n071}"
    voice "ch6.3_s_028"
    s "I'm worrying too, about how to pull my own class together.{#ch6_3_n072}"
    $ show_sprites(("ギーシュ ポーズＡ 呆れ", "サイト 平常 ポーズＡ"))
    g "Same everywhere, huh…{#ch6_3_nv01}"
    $ show_sprites(("ギーシュ ポーズＡ 呆れ", "サイト ポーズＡ 呆れ"))
    voice "ch6.3_s_029"
    s "We both have our troubles, huh… Well, for now, let's just do what we can.{#ch6_3_n073}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Say Hello to the Student Council President!{#ch6_3_s03}") from _call_overlay_screen_68
    $ fade_fx("flblack")
    stop music
    play music bgmb12
    $ fade_fx("flblack")
    $ show_sprites(("サイト 学生服 平常 ポーズＢ",))
    voice "ch6.3_s_030"
    s "Um, and over here…{#ch6_3_n074}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 学生服 平常 ポーズＢ",))
    $ show_sprites(("ティファニア 学生服 平常 ポーズＢ", "サイト"))
    $ update_sympathy(10, char_key="tiffania")
    voice "ch6.3_tf_009"
    tf "Ah, Saito-san.{#ch6_3_n075}"
    voice "ch6.3_s_031"
    s "Tiffa? What's wrong?{#ch6_3_n076}"
    $ show_sprites(("ティファニア 学生服 ポーズＡ 呆れ", "サイト"))
    voice "ch6.3_tf_010"
    tf "No, it's just…{#ch6_3_n077}"
    $ show_sprites(("ティファニア 学生服 ポーズＡ 呆れ", "サイト 学生服 ポーズＡ"))
    voice "ch6.3_s_032"
    s "Is something not going well in class?{#ch6_3_n078}"
    $ show_sprites(("ティファニア 学生服 平常 ポーズＢ", "サイト 学生服 ポーズＡ"))
    voice "ch6.3_tf_011"
    tf "No, everyone's working as one and so eagerly that there's hardly anything left for me to do.{#ch6_3_n079}"
    $ show_sprites(("ティファニア 学生服 平常 ポーズＢ", "サイト 学生服 ポーズＡ 笑い"))
    voice "ch6.3_s_033"
    s "Isn't that great?{#ch6_3_n080}"
    $ show_sprites(("ティファニア 学生服 ポーズＢ 笑い", "サイト 学生服 ポーズＡ 笑い"))
    voice "ch6.3_tf_012"
    tf "Yes. I almost wish Louise could see it.{#ch6_3_n081}"
    $ show_sprites(("ティファニア 学生服 ポーズＢ 笑い", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.3_s_034"
    s "Then why the long face?{#ch6_3_n082}"
    $ show_sprites(("ティファニア 学生服 ポーズＡ 呆れ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.3_tf_013"
    tf "Well… you see…{#ch6_3_n083}"
    voice "ch6.3_tf_014"
    tf "Every day after class, I stay behind and work on all sorts of things with everyone…{#ch6_3_n084}"
    $ show_sprites(("ティファニア 学生服 ポーズＡ 悲しみ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch6.3_tf_015"
    tf "Everyone, um…{#ch6_3_n085}"
    $ show_sprites(("ティファニア 学生服 ポーズＡ 悲しみ", "サイト 照れ"))
    th "Whoa, please don't emphasize a chest that huge. My primal instincts are waking up…{#ch6_3_t06}"
    $ show_sprites(("ティファニア 学生服 ポーズＢ 悲しみ", "サイト 照れ"))
    voice "ch6.3_tf_016"
    tf "They look… at this… at my chest…{#ch6_3_n086}"
    $ show_sprites(("ティファニア 学生服 ポーズＢ 悲しみ", "サイト ポーズＢ"))
    voice "ch6.3_s_035"
    s "Ugh… th-that's…{#ch6_3_n087}"
    $ show_sprites(("ティファニア 学生服 ポーズＡ 悲しみ", "サイト ポーズＢ"))
    voice "ch6.3_tf_017"
    tf "It's not just the boys. Even girls will suddenly grab my chest from behind!{#ch6_3_n088}"
    $ show_sprites(("ティファニア 学生服 ポーズＡ 悲しみ", "サイト ポーズＡ"))
    voice "ch6.3_s_036"
    s "G-grab!?{#ch6_3_n089}"
    $ show_sprites(("ティファニア 学生服 ポーズＢ 悲しみ", "サイト ポーズＡ"))
    voice "ch6.3_tf_018"
    tf "Saito-san. You'll tell me, won't you? Is there something strange about my chest?{#ch6_3_n090}"
    voice "ch6.3_s_037"
    s "That's…!{#ch6_3_n091}"
    $ choice_result = None
    menu:
        "No, there's nothing wrong with it{#ch6_3_c04}":
            $ choice_result = "normal"
        "It's wonderful{#ch6_3_c05}":
            $ choice_result = "great"
        "Me too…{#ch6_3_c06}":
            $ choice_result = "me"
    if choice_result == "normal":
        $ show_sprites(("ティファニア 学生服 ポーズＢ 悲しみ", "サイト 平常 ポーズＡ"))
        voice "ch6.3_s_038"
        s "I-I don't think there's anything wrong with it, no.{#ch6_3_n092}"
        $ show_sprites(("ティファニア 学生服 平常 ポーズＢ", "サイト 平常 ポーズＡ"))
        $ tndl(80)
        voice "ch6.3_tf_019"
        tf "Is that so?{#ch6_3_n093}"
        $ show_sprites(("ティファニア 学生服 平常 ポーズＢ", "サイト 照れ ポーズＡ"))
        voice "ch6.3_s_039"
        s "Well, you see… it is a bit bigger than everyone else's, I suppose.{#ch6_3_n094}"
        $ show_sprites(("ティファニア 学生服 ポーズＡ 呆れ", "サイト 照れ ポーズＡ"))
        voice "ch6.3_tf_020"
        tf "I can understand that… But why do you stare at it so…?{#ch6_3_n095}"
        $ show_sprites(("ティファニア 学生服 ポーズＡ 呆れ", "サイト 照れ ポーズＢ"))
        voice "ch6.3_s_040"
        s "Well, from a man's point of view, it's devastating, or a weapon, or a presence beyond all reason…{#ch6_3_n096}"
        $ show_sprites(("ティファニア 学生服 ポーズＡ 悲しみ", "サイト 照れ ポーズＢ"))
        voice "ch6.3_tf_021"
        tf "I don't understand at all.{#ch6_3_n097}"
        jump ch6_4
    elif choice_result == "great":
        $ show_sprites(("ティファニア 学生服 ポーズＡ 悲しみ", "サイト 平常 ポーズＡ"))
        voice "ch6.3_s_041"
        s "No, no, it's wonderful — you could even call it a treasure of mankind.{#ch6_3_n098}"
        $ show_sprites(("ティファニア 学生服 ポーズＡ 呆れ", "サイト 平常 ポーズＡ"))
        $ update_sympathy(10, char_key="tiffania")
        voice "ch6.3_tf_022"
        tf "A treasure?{#ch6_3_n099}"
        $ show_sprites(("ティファニア 学生服 ポーズＡ 呆れ", "サイト 照れ ポーズＡ"))
        voice "ch6.3_s_042"
        s "That's right, a treasure! There's nothing to worry about — you should be proud of it!{#ch6_3_n100}"
        $ show_sprites(("ティファニア 学生服 ポーズＡ 呆れ", "サイト ポーズＡ 怒り"))
        voice "ch6.3_s_043"
        s "I want to shout it! Tiffa is here! The goal all of mankind should strive for is right here!!{#ch6_3_n101}"
        $ show_sprites(("ティファニア 学生服 ポーズＡ 疑念", "サイト ポーズＡ 怒り"))
        voice "ch6.3_tf_023"
        tf "…Um~~{#ch6_3_n102}"
        jump ch6_4
    elif choice_result == "me":
        jump ch6_4
    jump ch6_4
    return
