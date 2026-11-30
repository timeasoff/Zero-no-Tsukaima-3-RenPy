# RENPY_GAME/game/chapters/7/script-ch7_1.rpy
# Part 7_1: canonical JA source chapter_07_scenes0070-0081.txt lines 1-585
# (scenes 0070-0073 up to the first 【選択肢】 branch end; 119 voices).
# EN base written from JA. JA/RU pairs live in tl/. Overlay K=71..74.
# PROVISIONAL by AGENTS §6: symbolic sprite tags from SET events (tagname +
# true flags except 出/消去/左/右/中/中央); symbolic BGM/SE names, no invented tK.
# script-ch7_2.rpy is a STUB to be replaced by part 7_2 (source lines 586+).

label ch7:

    $ tndl(None)

    call overlay_screen("title", "Looking for a Shooting Star{ch7_1_s01}") from _call_overlay_screen_71
    $ fade_fx("flblack", new_music="bgma12")
    th "Mm… mumble-mumble… If only there were a cute girl here too…{ch7_1_t001}"
    voice "ch7_unk_001"
    unk "Hey!!{ch7_1_n001}"
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    voice "ch7_s_001"
    s "Whoa!?{ch7_1_n002}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り"))
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch7_unk_002"
    unk "How long are you going to keep sleeping?! We're in the middle of something important, you know!{ch7_1_n003}"
    voice "ch7_s_002"
    s "Eh… Er… Was I asleep?{ch7_1_n004}"
    voice "ch7_l_001"
    l "Yes, sound asleep!{ch7_1_n005}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "サイト 学生服 ポーズＡ"))
    voice "ch7_s_003"
    s "Haah…{ch7_1_n006}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り"))
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "シエスタ 学生服 平常 ポーズＢ"))
    voice "ch7_si_001"
    si "Saito-san, you see…{ch7_1_n007}"
    $ show_sprites(("ルイズ ポーズＢ", "シエスタ 学生服 平常 ポーズＢ"))
    voice "ch7_l_002"
    l "You, be quiet!{ch7_1_n008}"
    voice "ch7_l_003"
    l "Lecturing a useless member is the job of the president—that is, me!{ch7_1_n009}"
    $ show_sprites(("ルイズ ポーズＢ"))
    $ show_sprites(("ルイズ ポーズＢ", "サイト 学生服 ポーズＡ 疑念"))
    th "Member? President?{ch7_1_t002}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト 学生服 平常 ポーズＡ"))
    th "Ah, right… That's right. This is a school, and we're in the Astronomy Club—that's the setup.{ch7_1_t003}"
    th "Incidentally, the Astronomy Club has four members. You could call it a pretty tiny club.{ch7_1_t004}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＢ"))
    th "Me and Siesta. Tabitha, reading over there, is a member. And Louise here is the president.{ch7_1_t005}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＢ"))
    voice "ch7_l_004"
    l "Then I'll explain it one more time, just for you.{ch7_1_n010}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＡ 疑念"))
    voice "ch7_s_004"
    s "Yeees?{ch7_1_n011}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Looking for a Shooting Star{ch7_1_s02}") from _call_overlay_screen_72
    $ fade_fx("flblack", new_music="bgmb06")
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "サイト ポーズＡ 疑念"))
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＡ 呆れ"))
    th "But Louise being president feels a little off…{ch7_1_t006}"
    th "She's stubborn, sure, but I don't remember her being the type to take charge like that…{ch7_1_t007}"
    th "So this is what a book's world is like…{ch7_1_t008}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch7_l_005"
    l "Saito. You're spacing out again!{ch7_1_n012}"
    voice "ch7_l_006"
    l "You're always wearing that blank look, so at least be serious at a time like this!{ch7_1_n013}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト 悲しみ"))
    voice "ch7_s_005"
    s "That's a lousy thing to say…{ch7_1_n014}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト 悲しみ"))
    voice "ch7_l_007"
    l "Your dopey face is nothing new. More importantly—tonight.{ch7_1_n015}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト 平常 ポーズＢ"))
    voice "ch7_s_006"
    s "Tonight? Something happening tonight?{ch7_1_n016}"
    $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト 平常 ポーズＢ"))
    voice "ch7_l_008"
    l "I saaaid it! You were fast asleep while I was telling you something important!{ch7_1_n017}"
    $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト 呆れ"))
    voice "ch7_s_007"
    s "Well, I do feel bad about that.{ch7_1_n018}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト 呆れ"))
    voice "ch7_l_009"
    l "Magellan's comet!{ch7_1_n019}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＡ"))
    voice "ch7_s_008"
    s "Mazellan's comet?{ch7_1_n020}"
    $ show_sprites(("サイト ポーズＡ"))
    $ show_sprites(("サイト ポーズＡ", "タバサ 学生服 平常 ポーズＡ"))
    $ update_sympathy(10, char_key="tabitha")
    voice "ch7_t_001"
    t "A comet with a 200-year cycle. This year it makes its closest approach.{ch7_1_n021}"
    $ show_sprites(("サイト ポーズＡ"))
    $ show_sprites(("サイト ポーズＡ", "ルイズ 学生服 平常 ポーズＢ"))
    voice "ch7_l_010"
    l "Yes, that 200-year comet. Unlike a certain someone, Tabitha has it all figured out, doesn't she?{ch7_1_n022}"
    $ show_sprites(("サイト 怒り ポーズＢ", "ルイズ 学生服 平常 ポーズＢ"))
    voice "ch7_s_009"
    s "Sorry, then.{ch7_1_n023}"
    $ show_sprites(("サイト 呆れ", "ルイズ 学生服 平常 ポーズＢ"))
    th "Wait, when did Tabitha pick up all that knowledge? It's only our second day inside the book, isn't it?{ch7_1_t009}"
    $ show_sprites(("サイト 呆れ"))
    $ show_sprites(("サイト 呆れ", "タバサ 学生服 平常 ポーズＡ"))
    voice "ch7_t_002"
    t "I read all the books in this place in one day.{ch7_1_n024}"
    $ show_sprites(("サイト ポーズＡ 怒り", "タバサ 学生服 平常 ポーズＡ"))
    voice "ch7_s_010"
    s "No way!—Hey, don't read my mind.{ch7_1_n025}"
    $ show_sprites(("サイト ポーズＡ 怒り", "タバサ ポーズＢ"))
    voice "ch7_t_003"
    t "That much is obvious.{ch7_1_n026}"
    $ show_sprites(("サイト 呆れ", "タバサ ポーズＢ"))
    voice "ch7_s_011"
    s "Heh-heh. Sorry about that. I'm just not well-read enough…{ch7_1_n027}"
    $ show_sprites(("サイト 呆れ"))
    $ show_sprites(("サイト 呆れ", "ルイズ 学生服 ポーズＡ 呆れ"))
    voice "ch7_l_011"
    l "What are you blathering about? Anyway, tonight is the best night to observe that Magellan comet!{ch7_1_n028}"
    $ show_sprites(("サイト 呆れ", "ルイズ 平常"))
    voice "ch7_l_012"
    l "Besides, it's a new moon tonight, and it only rained yesterday, so the air is clear. At dawn it'll show a long tail.{ch7_1_n029}"
    $ show_sprites(("サイト ポーズＢ", "ルイズ 平常"))
    th "I don't really get it, but apparently it's the perfect timing…{ch7_1_t010}"
    $ show_sprites(("サイト 笑い", "ルイズ 平常"))
    th "I've never seen a comet, but if Louise is that insistent, it must be beautiful.{ch7_1_t011}"
    $ show_sprites(("サイト 笑い", "ルイズ ポーズＢ"))
    voice "ch7_l_013"
    l "So, the Astronomy Club will hold an observation session until dawn!{ch7_1_n030}"
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ ポーズＢ"))
    voice "ch7_s_012"
    s "An observation session. Very astronomy-club of them. Wait a minute.{ch7_1_n031}"
    $ show_sprites(("サイト 呆れ", "ルイズ ポーズＢ"))
    voice "ch7_s_013"
    s "Didn't you just say 'until dawn'? Louise, where are we doing this?{ch7_1_n032}"
    $ show_sprites(("サイト 呆れ", "ルイズ ポーズＡ 笑い"))
    voice "ch7_l_014"
    l "Here.{ch7_1_n033}"
    $ show_sprites(("サイト ポーズＢ", "ルイズ ポーズＡ 笑い"))
    voice "ch7_s_014"
    s "The ceiling?{ch7_1_n034}"
    $ show_sprites(("サイト ポーズＢ", "ルイズ 怒り"))
    voice "ch7_l_015"
    l "The roof, of course! This school is the tallest building around here.{ch7_1_n035}"
    $ show_sprites(("サイト ポーズＡ 悲しみ", "ルイズ 怒り"))
    voice "ch7_s_015"
    s "W-Wait a second. You mean we're staying overnight on the roof?{ch7_1_n036}"
    $ show_sprites(("サイト ポーズＡ 悲しみ", "ルイズ 平常 ポーズＢ"))
    voice "ch7_l_016"
    l "Of course. We'll record the comet's appearance—its size, color, and shape, of course—{ch7_1_n037}"
    voice "ch7_l_017"
    l "We have to log the time and position and confirm that it moves differently from ordinary stars. You didn't think we'd just stare at the sky, did you?{ch7_1_n038}"
    $ show_sprites(("サイト ポーズＡ 悲しみ"))
    $ show_sprites(("サイト ポーズＡ 悲しみ", "シエスタ 学生服 ポーズＢ 笑い"))
    $ update_sympathy(10, char_key="siesta")
    voice "ch7_si_002"
    si "Wow, that sounds like fun!{ch7_1_n039}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "シエスタ 学生服 ポーズＢ 笑い"))
    voice "ch7_s_016"
    s "I-Is it?{ch7_1_n040}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "シエスタ ポーズＡ"))
    voice "ch7_si_003"
    si "Because we're all staying together! And on the roof, watching the stars, no less!{ch7_1_n041}"
    voice "ch7_si_004"
    si "How wonderful! Saito-san, the tent is for two, of course?{ch7_1_n042}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "シエスタ 照れ ポーズＢ"))
    voice "ch7_si_005"
    si "Ah, wonderful… Just the two of us with Saito-san under the starry sky, seeing the night through…{ch7_1_n043}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "シエスタ 照れ ポーズＢ"))
    voice "ch7_s_017"
    s "Hey, Siesta.{ch7_1_n044}"
    voice "ch7_si_006"
    si "The glittering stars, the pale Milky Way… shoulder to shoulder, watching the meteors that now and then streak across the sky…{ch7_1_n045}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "シエスタ ポーズＡ"))
    voice "ch7_si_007"
    si "'It's beautiful, isn't it, Saito-san?'{ch7_1_n046}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "シエスタ 平常 ポーズＢ"))
    voice "ch7_si_008"
    si "'No, your eyes are more beautiful, Siesta.'{ch7_1_n047}"
    voice "ch7_si_009"
    si "'Look, stars glittering in your eyes… how beautiful, let me see them closer…'{ch7_1_n048}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "シエスタ 照れ ポーズＡ"))
    voice "ch7_si_010"
    si "…And that's what I end up saying! Eek!{ch7_1_n049}"
    $ show_sprites(("サイト 疑念", "シエスタ 照れ ポーズＡ"))
    voice "ch7_s_018"
    s "……{ch7_1_n050}"
    $ show_sprites(("サイト 疑念"))
    $ show_sprites(("サイト 疑念", "ルイズ 学生服 ポーズＡ 呆れ"))
    voice "ch7_l_018"
    l "Hey, Siesta. You weren't listening either, were you?!{ch7_1_n051}"
    $ show_sprites(("サイト 疑念", "ルイズ 学生服 怒り ポーズＢ"))
    voice "ch7_l_019"
    l "All of us. A-l-l o-f u-s!{ch7_1_n052}"
    $ show_sprites(("サイト 疑念", "ルイズ 学生服 ポーズＡ"))
    voice "ch7_l_020"
    l "There's no way it could be just you and Saito alone, is there?!{ch7_1_n053}"
    $ show_sprites(("サイト 疑念"))
    $ show_sprites(("サイト 疑念", "シエスタ 学生服 平常 ポーズＢ"))
    voice "ch7_si_011"
    si "Ah, in that case, I'll turn in first and take the late-night observation… President, please rest first!{ch7_1_n054}"
    $ show_sprites(("サイト 疑念", "シエスタ 照れ"))
    voice "ch7_si_012"
    si "Heh-heh, I can stare at Saito-san's sleeping face all I like…!{ch7_1_n055}"
    $ show_sprites(("サイト 照れ ポーズＢ", "シエスタ 照れ"))
    voice "ch7_s_019"
    s "No, that's… well, I'm glad, but…{ch7_1_n056}"
    $ show_sprites(("サイト 照れ ポーズＢ", "シエスタ ポーズＡ 笑い"))
    voice "ch7_si_013"
    si "You're glad?! I knew it!{ch7_1_n057}"
    $ show_sprites(("サイト 照れ ポーズＢ", "シエスタ ポーズＢ 笑い"))
    voice "ch7_si_014"
    si "And if I accidentally ended up sleeping beside you, wouldn't that be even nicer? It would, wouldn't it?!{ch7_1_n058}"
    $ show_sprites(("サイト 照れ ポーズＡ", "シエスタ ポーズＢ 笑い"))
    voice "ch7_s_020"
    s "S-Sleeping beside…{ch7_1_n059}"
    th "Siesta snuggling up to me under the starry sky… those magnificent breasts pressed right against my back…{ch7_1_t012}"
    $ show_sprites(("サイト 照れ ポーズＡ"))
    $ show_sprites(("サイト 照れ ポーズＡ", "ルイズ 学生服 ポーズＡ 怒り"))
    voice "ch7_l_021"
    l "Saaaaaitooooooo!!{ch7_1_n060}"
    $ show_sprites(("サイト 怒り ポーズＢ", "ルイズ 学生服 ポーズＡ 怒り"))
    voice "ch7_s_021"
    s "Y-Yes!{ch7_1_n061}"
    $ show_sprites(("サイト 怒り ポーズＢ", "ルイズ 学生服 ポーズＢ"))
    voice "ch7_l_022"
    l "You understand, don't you? It's an observation. Of the comet.{ch7_1_n062}"
    voice "ch7_l_023"
    l "We are absolutely not staying overnight to do anything strange, you know!{ch7_1_n063}"
    $ show_sprites(("サイト 呆れ ポーズＢ", "ルイズ 学生服 ポーズＢ"))
    voice "ch7_s_022"
    s "Y-Yes…{ch7_1_n064}"
    $ show_sprites(("サイト 呆れ ポーズＢ", "ルイズ ポーズＡ 怒り"))
    voice "ch7_l_024"
    l "If you do anything strange, you'll be punished!{ch7_1_n065}"
    stop sound
    play sound seb20
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ show_sprites(("サイト ポーズＢ 悲しみ", "ルイズ ポーズＡ 怒り"))
    voice "ch7_s_023"
    s "Whoa!{ch7_1_n066}"
    th "There it is—Louise's whip came out!{ch7_1_t013}"
    $ show_sprites(("サイト ポーズＢ 悲しみ"))
    $ show_sprites(("サイト ポーズＢ 悲しみ", "タバサ 学生服 平常 ポーズＡ"))
    t "……{ch7_1_n067}"
    $ show_sprites(("サイト ポーズＢ 悲しみ"))
    $ show_sprites(("サイト ポーズＢ 悲しみ", "ルイズ 学生服 平常 ポーズＡ"))
    voice "ch7_l_025"
    l "Anyway!{ch7_1_n068}"
    $ show_sprites(("サイト ポーズＢ 悲しみ", "ルイズ 学生服 怒り ポーズＢ"))
    voice "ch7_l_026"
    l "The observation is already decided, so everyone had better show up!{ch7_1_n069}"
    voice "ch7_l_027"
    l "If you're late, or you run away, or the two of you disappear together—punishment!{ch7_1_n070}"
    $ show_sprites(("サイト ポーズＡ 悲しみ", "ルイズ 学生服 怒り ポーズＢ"))
    voice "ch7_s_024"
    s "Y-Yes…{ch7_1_n071}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Looking for a Shooting Star{ch7_1_s03}") from _call_overlay_screen_73
    $ fade_fx("flblack", new_music="bgma12")
    stop sound
    play sound seb37
    $ show_sprites(("サイト 学生服 ポーズＡ 呆れ", "ルイズ 学生服 怒り ポーズＢ"))
    voice "ch7_s_025"
    s "Mm… Someone's here?{ch7_1_n072}"
    stop sound
    play sound seb30
    $ show_sprites(("サイト 学生服 ポーズＡ 呆れ", "ルイズ 学生服 怒り ポーズＢ"))
    $ show_sprites(("サイト 学生服 ポーズＡ 呆れ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 平常 ポーズＢ"))
    $ show_sprites(("サイト", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 平常 ポーズＢ"))
    $ update_sympathy(5, char_key="eleonore")
    voice "ch7_e_001"
    e "There you are.{ch7_1_n073}"
    $ show_sprites(("サイト 学生服 怒り ポーズＢ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 平常 ポーズＢ"))
    voice "ch7_s_026"
    s "Whoa!?{ch7_1_n074}"
    $ show_sprites(("サイト 学生服 ポーズＡ 呆れ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 平常 ポーズＢ"))
    th "Éléonore-san… She should be at our school—{ch7_1_t014}"
    $ choice_result = None
    menu:
        "The principal.{ch7_1_c01}":
            $ choice_result = "principal"
        "A teacher.{ch7_1_c02}":
            $ choice_result = "teacher"
        "A student.{ch7_1_c03}":
            $ choice_result = "student"
    if choice_result == "principal":
        th "The principal, then.{ch7_1_t015}"
        th "You'd think it would be obvious—clearly an adult, married, with a couple of kids, for heaven's sake…{ch7_1_t016}"
        stop sound
        play sound seb24
        $ fade_fx("stage")
        $ shake_fx(strength=1)
        $ show_sprites(("サイト 学生服 ポーズＡ 悲しみ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 平常 ポーズＢ"))
        voice "ch7_s_027"
        s "Guh!{ch7_1_n075}"
        $ show_sprites(("サイト 学生服 ポーズＡ 悲しみ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 呆れ ポーズＢ"))
        voice "ch7_e_002"
        e "I feel like I just heard something extremely rude…?{ch7_1_n076}"
        $ show_sprites(("サイト ポーズＢ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 呆れ ポーズＢ"))
        voice "ch7_s_028"
        s "N-No…{ch7_1_n077}"
        jump sel1_join_ch7_1
    elif choice_result == "teacher":
        th "A teacher.{ch7_1_t017}"
        th "As you can see—older, strict-looking, a textbook old maid married to her job…{ch7_1_t018}"
        stop sound
        play sound seb24
        $ fade_fx("stage")
        $ shake_fx(strength=1)
        stop sound
        play sound seb24
        $ fade_fx("stage")
        $ shake_fx(strength=1)
        $ show_sprites(("サイト ポーズＡ 悲しみ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 平常 ポーズＢ"))
        voice "ch7_s_029"
        s "Guhgyaaaaah!{ch7_1_n078}"
        $ show_sprites(("サイト ポーズＡ 悲しみ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 呆れ ポーズＢ"))
        $ update_sympathy(-10, char_key="eleonore")
        $ tndl(80)
        voice "ch7_e_003"
        e "I have a feeling I just heard words deserving of death…?{ch7_1_n079}"
        $ show_sprites(("サイト ポーズＢ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 呆れ ポーズＢ"))
        voice "ch7_s_030"
        s "N-No…{ch7_1_n080}"
        jump sel1_join_ch7_1
    elif choice_result == "student":
        $ show_sprites(("サイト ポーズＡ 悲しみ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 平常 ポーズＢ"))
        th "A student, same as us. Honestly, I have my doubts… but that's the setup, so what can I do?{ch7_1_t019}"
        $ update_sympathy(10, char_key="eleonore")
        $ tndl(-80)
        $ show_sprites(("サイト ポーズＢ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 平常 ポーズＢ"))
        th "It seems a bit forced, but maybe not… Still, say one more word and I'd be punished. Me, that is.{ch7_1_t020}"
label sel1_join_ch7_1:
    $ show_sprites(None)
    $ show_sprites(("ルイズ 学生服 平常 ポーズＢ"))
    voice "ch7_l_028"
    l "President!{ch7_1_n081}"
    th "Right—the older sister is the Student Council President here, apparently.{ch7_1_t021}"
    th "It's just a role in the book, so it can't be helped. Don't tell me it's some kind of cosplay…{ch7_1_t022}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＢ", "エレオノール 平常 ポーズＡ"))
    voice "ch7_e_004"
    e "…You there, Saito.{ch7_1_n082}"
    $ show_sprites(("エレオノール 平常 ポーズＡ"))
    $ show_sprites(("エレオノール 平常 ポーズＡ", "サイト 怒り ポーズＢ"))
    voice "ch7_s_031"
    s "Yes!{ch7_1_n083}"
    $ show_sprites(("エレオノール ポーズＡ 呆れ", "サイト 怒り ポーズＢ"))
    voice "ch7_e_005"
    e "Don't say anything unnecessary.{ch7_1_n084}"
    $ show_sprites(("エレオノール ポーズＡ 呆れ", "サイト ポーズＡ"))
    voice "ch7_s_032"
    s "Y-Yes!{ch7_1_n085}"
    $ show_sprites(("エレオノール ポーズＡ 呆れ", "サイト ポーズＢ 疑念"))
    th "Why can everyone hear my thoughts…?{ch7_1_t023}"
    $ show_sprites(("エレオノール ポーズＡ 呆れ"))
    $ show_sprites(("エレオノール ポーズＡ 呆れ", "ルイズ 平常 ポーズＢ"))
    voice "ch7_l_029"
    l "So, what business does the Student Council President have with our Astronomy Club?{ch7_1_n086}"
    $ show_sprites(("エレオノール 怒り ポーズＢ", "ルイズ 平常 ポーズＢ"))
    voice "ch7_e_006"
    e "Business or not—I heard from your advisor just now…{ch7_1_n087}"
    $ show_sprites(("エレオノール ポーズＡ", "ルイズ 平常 ポーズＢ"))
    voice "ch7_e_007"
    e "I hear young men and women are staying overnight for stargazing tonight!? I have no memory of permitting any such thing!{ch7_1_n088}"
    $ show_sprites(("ルイズ 平常 ポーズＢ"))
    $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch7_s_033"
    s "You didn't get permission, did you!?{ch7_1_n089}"
    $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト ポーズＡ 呆れ"))
    voice "ch7_l_030"
    l "We didn't have time! Oh, hush! So what if the Astronomy Club does a little stargazing!{ch7_1_n090}"
    $ show_sprites(("ルイズ ポーズＡ 怒り"))
    $ show_sprites(("ルイズ ポーズＡ 怒り", "エレオノール 怒り ポーズＢ"))
    voice "ch7_e_008"
    e "That's just your own convenience, isn't it!? On the student council's side, we can't allow it!{ch7_1_n091}"
    $ show_sprites(("ルイズ ポーズＡ 怒り", "エレオノール ポーズＡ 怒り"))
    voice "ch7_e_009"
    e "If anything happens, how do you intend to take responsibility?{ch7_1_n092}"
    $ show_sprites(("ルイズ ポーズＢ", "エレオノール ポーズＡ 怒り"))
    voice "ch7_l_031"
    l "Nothing's going to happen!{ch7_1_n093}"
    $ show_sprites(("ルイズ ポーズＢ", "エレオノール 平常 ポーズＡ"))
    voice "ch7_e_010"
    e "You can't know that, can you?{ch7_1_n094}"
    $ show_sprites(("ルイズ ポーズＢ 笑い", "エレオノール 平常 ポーズＡ"))
    voice "ch7_l_032"
    l "It won't! Right, Saito?{ch7_1_n095}"
    $ show_sprites(("ルイズ ポーズＢ 笑い"))
    $ show_sprites(("ルイズ ポーズＢ 笑い", "サイト ポーズＡ 怒り"))
    voice "ch7_s_034"
    s "Why are you dragging me into this!?{ch7_1_n096}"
    $ show_sprites(("サイト ポーズＡ 怒り"))
    $ show_sprites(("サイト ポーズＡ 怒り", "シエスタ 学生服 ポーズＢ 笑い"))
    voice "ch7_si_015"
    si "It'll be fine, Saito-san. With the power of our love, we won't let any trouble happen, will we!{ch7_1_n097}"
    $ show_sprites(("サイト 照れ ポーズＢ", "シエスタ 学生服 ポーズＢ 笑い"))
    th "No, Siesta—whoa, if you cling to me like that, those breasts, those breasts—{ch7_1_t024}"
    $ show_sprites(("サイト 照れ ポーズＢ"))
    $ show_sprites(("サイト 照れ ポーズＢ", "ルイズ ポーズＡ 怒り"))
    voice "ch7_l_033"
    l "Hey!! Let go, you stupid dog!!{ch7_1_n098}"
    $ show_sprites(("サイト 悲しみ", "ルイズ ポーズＡ 怒り"))
    voice "ch7_s_035"
    s "Eek!?{ch7_1_n099}"
    $ show_sprites(("サイト 悲しみ", "ルイズ ポーズＡ 怒り"))
    $ show_sprites(("サイト 悲しみ", "ルイズ ポーズＡ 怒り", "シエスタ 平常 ポーズＢ"))
    voice "ch7_si_016"
    si "Ah, sorry, Saito-san. I just remembered something I have to do!{ch7_1_n100}"
    $ show_sprites(("サイト 悲しみ", "ルイズ ポーズＡ 怒り", "シエスタ 平常 ポーズＢ"))
    $ show_sprites(("サイト 悲しみ", "ルイズ ポーズＡ 怒り", "シエスタ 平常 ポーズＢ", "タバサ 学生服 平常 ポーズＢ"))
    voice "ch7_t_005"
    t "Returning books to the library.{ch7_1_n101}"
    voice "ch7_s_036"
    s "No way!{ch7_1_n102}"
    voice "ch7_l_034"
    l "Why, you—! A mere member! A stupid dog! You fool, fool, fool!{ch7_1_n103}"
    stop sound
    play sound seb24
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    stop sound
    play sound seb24
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    voice "ch7_s_037"
    s "Gyaaaaah!{ch7_1_n104}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Looking for a Shooting Star{ch7_1_s04}") from _call_overlay_screen_74
    $ fade_fx("flblack", new_music="bgma15")
    $ show_sprites(("サイト 悲しみ", "ルイズ ポーズＡ 怒り", "シエスタ 平常 ポーズＢ", "タバサ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    voice "ch7_e_011"
    e "In any case! Whatever the reason, I will not permit an overnight observation session! Denied!{ch7_1_n105}"
    $ show_sprites(("サイト 悲しみ", "ルイズ ポーズＡ 怒り", "シエスタ 平常 ポーズＢ", "タバサ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    th "With those stern parting words, President Éléonore left…{ch7_1_t025}"
    th "She's completely in character… But there's the book to think about, so I'll have to talk to her later…{ch7_1_t026}"
    $ show_sprites(("サイト 悲しみ", "ルイズ 学生服 ポーズＡ 呆れ", "シエスタ 平常 ポーズＢ", "タバサ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    voice "ch7_l_035"
    l "Honestly, who does she think she is?{ch7_1_n106}"
    $ show_sprites(("サイト 悲しみ", "ルイズ 学生服 ポーズＡ 呆れ", "シエスタ 平常 ポーズＢ", "タバサ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    $ show_sprites(("サイト 悲しみ", "ルイズ", "シエスタ 平常 ポーズＢ", "タバサ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    $ show_sprites(("サイト 悲しみ", "ルイズ", "シエスタ 平常 ポーズＢ", "タバサ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    voice "ch7_t_006"
    t "…The school rules say staying after hours is prohibited.{ch7_1_n107}"
    th "Of course—Tabitha's already memorized even the school rules…{ch7_1_t027}"
    $ show_sprites(("サイト 悲しみ", "ルイズ 学生服 ポーズＡ 悲しみ", "シエスタ 平常 ポーズＢ", "タバサ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    voice "ch7_l_036"
    l "Muu…{ch7_1_n108}"
    $ show_sprites(("サイト 悲しみ", "ルイズ 学生服 ポーズＡ 悲しみ", "シエスタ 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    $ show_sprites(("サイト 悲しみ", "ルイズ 学生服 ポーズＡ 悲しみ", "シエスタ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    voice "ch7_si_017"
    si "Couldn't we just go get permission now, even at this hour?{ch7_1_n109}"
    $ show_sprites(("サイト 悲しみ", "ルイズ 学生服 ポーズＢ", "シエスタ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    voice "ch7_l_037"
    l "We won't make it in time.{ch7_1_n110}"
    $ show_sprites(("サイト 悲しみ", "ルイズ 学生服 平常 ポーズＢ", "シエスタ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    voice "ch7_l_038"
    l "Even if we apply to the student council, we need the advisor's consent and a parent's approval first, then it goes to the staff meeting for authorization…{ch7_1_n111}"
    $ show_sprites(("サイト 悲しみ", "ルイズ 怒り", "シエスタ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    voice "ch7_l_039"
    l "And only then does the president finally stamp it. At this rate, the comet will be long gone!{ch7_1_n112}"
    $ show_sprites(("サイト 悲しみ", "ルイズ 学生服 ポーズＡ 怒り", "シエスタ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
    voice "ch7_l_040"
    l "The weather and the stars won't wait for us!{ch7_1_n113}"
    $ show_sprites(("サイト 悲しみ", "ルイズ 学生服 ポーズＡ 怒り", "エレオノール 学生服 怒り ポーズＢ"))
    $ show_sprites(("サイト 学生服 平常 ポーズＡ", "ルイズ 学生服 ポーズＡ 怒り", "エレオノール 学生服 怒り ポーズＢ"))
    voice "ch7_s_038"
    s "Then why don't you talk to the Student Council President properly, one more time?{ch7_1_n114}"
    $ show_sprites(("サイト 学生服 平常 ポーズＡ", "ルイズ 学生服 平常 ポーズＡ", "エレオノール 学生服 怒り ポーズＢ"))
    voice "ch7_l_041"
    l "There's no need for that.{ch7_1_n115}"
    $ show_sprites(("サイト 学生服 呆れ ポーズＢ", "ルイズ 学生服 平常 ポーズＡ", "エレオノール 学生服 怒り ポーズＢ"))
    voice "ch7_s_039"
    s "So what are you going to do? You don't mean… President Éléonore…?{ch7_1_n116}"
    $ choice_result = None
    menu:
        "An ambush?{ch7_1_c04}":
            $ choice_result = "ambush"
        "Groveling?{ch7_1_c05}":
            $ choice_result = "prostrate"
        "Seduction?{ch7_1_c06}":
            $ choice_result = "seduce"
    if choice_result == "ambush":
        $ show_sprites(("サイト 学生服 ポーズＡ 怒り", "ルイズ 学生服 平常 ポーズＡ", "エレオノール 学生服 怒り ポーズＢ"))
        voice "ch7_s_040"
        s "Ambush her somewhere quiet! Overthrow the student council!{ch7_1_n117}"
        $ show_sprites(("サイト 学生服 怒り ポーズＢ", "ルイズ 学生服 平常 ポーズＡ", "エレオノール 学生服 怒り ポーズＢ"))
        voice "ch7_s_041"
        s "We'll take over the council and get permission in one go, right?{ch7_1_n118}"
        $ show_sprites(("サイト 学生服 怒り ポーズＢ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
        voice "ch7_l_042"
        l "That'd take way too long. Besides, if we go around ambushing people, it'll be night before we know it!{ch7_1_n119}"
        $ show_sprites(("サイト 学生服 ポーズＢ 悲しみ", "ルイズ 学生服 怒り ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
        voice "ch7_s_042"
        s "Well, that's fair…{ch7_1_n120}"
        $ show_sprites(("サイト 学生服 ポーズＢ 悲しみ", "ルイズ 学生服 平常 ポーズＢ", "エレオノール 学生服 怒り ポーズＢ"))
        jump ch7_2

# Choice 2: the prostrate/seduce branches (source lines 586+) live in part 7_2.
# choice_result carries "ambush" / "prostrate" / "seduce".
    jump ch7_2
    return
