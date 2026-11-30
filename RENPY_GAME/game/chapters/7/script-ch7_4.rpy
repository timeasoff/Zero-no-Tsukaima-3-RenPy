# RENPY_GAME/game/chapters/7/script-ch7_4.rpy
# Part 7_4: canonical JA source chapter_07_scenes0070-0081.txt lines 1582-2014
# (scene 0079 branches 2/3, scenes 0080-0081 to the end of chapter 7;
# 106 voices). EN base written from JA. JA/RU pairs live in tl/. Overlay K=81..82.
# PROVISIONAL by AGENTS §6: symbolic sprite tags from SET (tagname + true flags
# except 出/消去/左/右/中/中央); symbolic BGM/SE names, no invented tK.
# Continues the scene 0079 branch chosen in 7_3 (choice79_result == costume / naughty).
# Scene 0080: 【選択肢】 -> menu + choice80_result; branches 1/2 jump to the merge
# label, branch 3 is the default path. Scene 0081: menu + choice81_result;
# branches 1/2 jump to the merge label, branch 3 is the default path.
# End of chapter 7: jump ch8 (ch8 stub lives in script-ch8_1.rpy).

label ch7_4:
    if choice79_result == "costume":

        $ show_sprites(("サイト 平常 ポーズＡ"))
        voice "ch7.4_s_001"
        s "It's a costume party.{#ch7_4_n001}"
        $ show_sprites(("サイト ポーズＢ"))
        voice "ch7.4_s_002"
        s "They call it cosplay, too.{#ch7_4_n002}"
        $ show_sprites(("サイト ポーズＢ", "シエスタ ポーズＡ 呆れ"))
        voice "ch7.4_si_001"
        si "Co-splay…?{#ch7_4_n003}"
        $ show_sprites(("サイト 笑い", "シエスタ ポーズＡ 呆れ"))
        voice "ch7.4_s_003"
        s "I said Siesta had turned into a chair, and it made me think of that.{#ch7_4_n004}"
        $ show_sprites(("サイト 笑い", "シエスタ ポーズＢ 笑い"))
        voice "ch7.4_si_002"
        si "Is it a party from your homeland, Saito-san? It sounds fun!{#ch7_4_n005}"
    # → next scene 79: merge (*sel_join) of the scene 0079 branches
    elif choice79_result == "naughty":
        $ show_sprites(("サイト 平常 ポーズＡ", "シエスタ ポーズＢ 笑い"))
        voice "ch7.4_s_004"
        s "Oh, absolutely… If you want to hide where nobody will find you, inside the teacher's desk, inside a locker…{#ch7_4_n006}"
        $ show_sprites(("サイト 照れ ポーズＢ", "シエスタ ポーズＢ 笑い"))
        voice "ch7.4_s_005"
        s "You know what you do, right? When two people hide together…{#ch7_4_n007}"
        voice "ch7.4_si_003"
        si "Ah…!{#ch7_4_n008}"
        $ show_sprites(("サイト 照れ ポーズＢ", "シエスタ 照れ ポーズＢ"))
        $ update_sympathy(10, char_key="siesta")
        $ tndl(-80)
        voice "ch7.4_si_004"
        si "Y-You mean that…!?{#ch7_4_n009}"
        $ show_sprites(("サイト ポーズＡ 疑念", "シエスタ 照れ ポーズＢ"))
        th "Just kidding~{#ch7_4_t001}"
        $ show_sprites(("サイト 平常 ポーズＢ", "シエスタ 照れ ポーズＢ"))
        th "Now then, let me tell you the truth—{#ch7_4_t002}"
        $ show_sprites(("サイト 平常 ポーズＢ", "シエスタ 照れ ポーズＡ"))
        voice "ch7.4_si_005"
        si "So… Saito-san…{#ch7_4_n010}"
        voice "ch7.4_si_006"
        si "How about we do some… 'bousai'… together?{#ch7_4_n011}"
        $ show_sprites(("サイト ポーズＡ 呆れ", "シエスタ 照れ ポーズＡ"))
        voice "ch7.4_s_006"
        s "Eh?{#ch7_4_n012}"
        $ show_sprites(("サイト ポーズＡ 呆れ", "シエスタ 照れ ポーズＢ"))
        voice "ch7.4_si_007"
        si "There's a locker right there…{#ch7_4_n013}"
        voice "ch7.4_si_008"
        si "If the two of us get in, there won't be any space left… We'll be pressed together, just like that, for a long time… all right?{#ch7_4_n014}"
        $ show_sprites(("サイト 照れ ポーズＡ", "シエスタ 照れ ポーズＢ"))
        voice "ch7.4_s_007"
        s "E-E-Eh!?{#ch7_4_n015}"
        $ show_sprites(("サイト 照れ ポーズＢ", "シエスタ 照れ ポーズＢ"))
        voice "ch7.4_s_008"
        s "W-W-W-Wait, wait, wait, wait, Siesta, wait!{#ch7_4_n016}"
        $ show_sprites(("サイト 照れ ポーズＢ", "シエスタ ポーズＡ"))
        voice "ch7.4_si_009"
        si "Come on, Saito-san…{#ch7_4_n017}"
        th "Aaaaaah!!{#ch7_4_t003}"
        $ show_sprites(("サイト 照れ ポーズＡ", "シエスタ ポーズＡ"))
        th "…And yet… just a little, no, quite a bit, no, a great deal—I couldn't bring myself to resist…{#ch7_4_t004}"
        $ show_sprites(("サイト 照れ ポーズＢ", "シエスタ ポーズＡ"))
        voice "ch7.4_s_009"
        s "A-ahaha. Well, I guess it can't be helped… the two of us until dark…{#ch7_4_n018}"
        stop sound
        play sound seb37
        th "Hm? Someone's coming!?{#ch7_4_t005}"
        $ show_sprites(None)
        voice "ch7.4_l_001"
        l "The dumb dog kissed the maid~♪ Made goo-goo eyes and kissed her~♪{#ch7_4_n019}"
        voice "ch7.4_l_002"
        l "Master got angry and cracked the whip~♪ Cracked it on the dumb dog's back~♪{#ch7_4_n020}"
        stop sound
        play sound seb36
        $ show_sprites(("シエスタ ポーズＢ 疑念"))
        $ show_sprites(("シエスタ ポーズＢ 疑念", "サイト 学生服 ポーズＡ 疑念"))
        voice "ch7.4_s_010"
        s "………{#ch7_4_n021}"
        $ show_sprites(("シエスタ 呆れ", "サイト 学生服 ポーズＡ 疑念"))
        voice "ch7.4_si_010"
        si "Saito-san?{#ch7_4_n022}"
        $ show_sprites(("シエスタ 呆れ", "サイト 学生服 ポーズＡ 怒り"))
        voice "ch7.4_s_011"
        s "G-Gsorry! I just remembered I have something to do!{#ch7_4_n023}"
        $ show_sprites(("シエスタ 呆れ", "サイト 学生服 呆れ ポーズＢ"))
        th "Anyway, this is no way to hide…{#ch7_4_t006}"
        th "All I can do is pray we aren't found until night.{#ch7_4_t007}"
        $ show_sprites(("シエスタ 呆れ", "サイト 学生服 平常 ポーズＡ"))
        voice "ch7.4_s_012"
        s "See you. Later.{#ch7_4_n024}"
        stop sound
        stop music fadeout 2.0
        $ fade_fx("flblack")
label ch7_4_s79_join:

    call overlay_screen("title", "Looking for a Shooting Star{#ch7_4_s01}") from _call_overlay_screen_81
    $ fade_fx("flblack", new_music="bgm07")
    $ show_sprites(("シエスタ 呆れ", "サイト 学生服 平常 ポーズＢ"))
    th "The library… there should be plenty of places here where no one would notice.{#ch7_4_t008}"
    voice "ch7.4_s_013"
    s "Ah…{#ch7_4_n025}"
    $ show_sprites(None)
    $ show_sprites(("タバサ 学生服 平常 ポーズＡ"))
    $ show_sprites(("タバサ 学生服 平常 ポーズＡ", "サイト"))
    $ update_sympathy(10, char_key="tabitha")
    t "………{#ch7_4_n026}"
    th "Tabitha, silently reading away as usual.{#ch7_4_t009}"
    voice "ch7.4_s_014"
    s "Tabitha. Are you hiding here?{#ch7_4_n027}"
    $ show_sprites(("タバサ 怒り ポーズＢ", "サイト"))
    voice "ch7.4_t_002"
    t "Shh.{#ch7_4_n028}"
    voice "ch7.4_t_003"
    t "You mustn't say things like that so carelessly.{#ch7_4_n029}"
    $ show_sprites(("タバサ 怒り ポーズＢ", "サイト ポーズＡ 悲しみ"))
    voice "ch7.4_s_015"
    s "Yes…{#ch7_4_n030}"
    $ show_sprites(("タバサ 怒り ポーズＢ", "サイト 平常"))
    th "Keep it down, keep it down…{#ch7_4_t010}"
    $ show_sprites(("タバサ 怒り ポーズＢ", "サイト ポーズＢ"))
    voice "ch7.4_s_016"
    s "Are you hiding here, Tabitha?{#ch7_4_n031}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト ポーズＢ"))
    voice "ch7.4_t_004"
    t "Yes.{#ch7_4_n032}"
    voice "ch7.4_s_017"
    s "I found a good hiding place.{#ch7_4_n033}"
    voice "ch7.4_t_005"
    t "………{#ch7_4_n034}"
    th "She gave a tiny nod.{#ch7_4_t011}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト ポーズＡ"))
    voice "ch7.4_s_018"
    s "Where?{#ch7_4_n035}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト ポーズＢ 笑い"))
    voice "ch7.4_s_019"
    s "If it's all right, I could come too—{#ch7_4_n036}"
    $ show_sprites(("タバサ ポーズＡ 怒り", "サイト ポーズＢ 笑い"))
    voice "ch7.4_t_006"
    t "No.{#ch7_4_n037}"
    $ show_sprites(("タバサ ポーズＡ 怒り", "サイト ポーズＢ 悲しみ"))
    voice "ch7.4_s_020"
    s "Why not?{#ch7_4_n038}"
    $ show_sprites(("タバサ 平常 ポーズＡ", "サイト ポーズＢ 悲しみ"))
    voice "ch7.4_t_007"
    t "Secret.{#ch7_4_n039}"
    $ show_sprites(("タバサ 平常 ポーズＡ", "サイト 平常 ポーズＡ"))
    voice "ch7.4_s_021"
    s "What's the harm?{#ch7_4_n040}"
    $ show_sprites(("タバサ ポーズＢ", "サイト 平常 ポーズＡ"))
    voice "ch7.4_t_008"
    t "You'll be found.{#ch7_4_n041}"
    $ show_sprites(("タバサ ポーズＢ", "サイト 悲しみ"))
    voice "ch7.4_s_022"
    s "…A place where two people can't hide?{#ch7_4_n042}"
    $ show_sprites(("タバサ ポーズＡ", "サイト 悲しみ"))
    voice "ch7.4_t_009"
    t "Even saying that would be a hint, so it's all secret.{#ch7_4_n043}"
    $ show_sprites(("タバサ ポーズＡ", "サイト ポーズＡ 呆れ"))
    voice "ch7.4_s_023"
    s "…Ugh…{#ch7_4_n044}"
    th "All right, I'll try to deduce it.{#ch7_4_t012}"
    $ choice80_result = None
    menu:
        "On top of the bookshelf!{#ch7_4_c01}":
            $ choice80_result = "bookshelf"
        "Inside the checkout counter!{#ch7_4_c02}":
            $ choice80_result = "counter"
        "In the closed stacks!{#ch7_4_c03}":
            $ choice80_result = "stacks"
    if choice80_result == "bookshelf":
        $ show_sprites(("タバサ ポーズＡ", "サイト ポーズＡ 笑い"))
        voice "ch7.4_s_024"
        s "It's on top of the bookshelf!{#ch7_4_n045}"
        $ show_sprites(("タバサ ポーズＡ", "サイト 平常 ポーズＡ"))
        voice "ch7.4_s_025"
        s "Tabitha's light, so she'd climb easily, and small, so she'd be hard to spot!{#ch7_4_n046}"
        $ show_sprites(("タバサ ポーズＡ", "サイト ポーズＡ 笑い"))
        voice "ch7.4_s_026"
        s "Well? I'm right, aren't I?{#ch7_4_n047}"
        $ show_sprites(("タバサ 疑念", "サイト ポーズＡ 笑い"))
        $ update_sympathy(-10, char_key="tabitha")
        $ tndl(80)
        t "………{#ch7_4_n048}"
        $ show_sprites(("タバサ 疑念", "サイト ポーズＡ 呆れ"))
        th "Huh… I'm getting a cold stare…{#ch7_4_t013}"
        $ show_sprites(("タバサ 平常", "サイト ポーズＡ 呆れ"))
        voice "ch7.4_t_011"
        t "Because you'd see it. So no.{#ch7_4_n049}"
        $ show_sprites(("タバサ 平常", "サイト 呆れ ポーズＢ"))
        voice "ch7.4_s_027"
        s "See it? Umm…{#ch7_4_n050}"
        $ show_sprites(("タバサ 平常 ポーズＢ", "サイト 呆れ ポーズＢ"))
        voice "ch7.4_t_012"
        t "Your skirt.{#ch7_4_n051}"
        $ show_sprites(("タバサ 平常 ポーズＢ", "サイト 平常 ポーズＡ"))
        voice "ch7.4_s_028"
        s "Ah!{#ch7_4_n052}"
        $ show_sprites(("タバサ 怒り", "サイト 平常 ポーズＡ"))
        voice "ch7.4_t_013"
        t "Too loud.{#ch7_4_n053}"
        $ show_sprites(("タバサ 怒り", "サイト ポーズＢ 悲しみ"))
        voice "ch7.4_s_029"
        s "S-Sorry…{#ch7_4_n054}"
        $ show_sprites(("タバサ 怒り", "サイト 平常 ポーズＢ"))
        th "True… if I climbed up there, my skirt would be completely visible…!{#ch7_4_t014}"
        $ show_sprites(("タバサ 怒り", "サイト 照れ ポーズＢ"))
        th "…Though, come to think of it, I wouldn't mind seeing that…{#ch7_4_t015}"
        $ show_sprites(("タバサ 疑念", "サイト 照れ ポーズＢ"))
        t "………{#ch7_4_n055}"
        $ show_sprites(("タバサ 疑念", "サイト 呆れ"))
        th "Ah, now the stare is even colder!{#ch7_4_t016}"
        jump ch7_4_s80_join
    elif choice80_result == "counter":
        $ show_sprites(("タバサ 疑念", "サイト ポーズＢ 笑い"))
        voice "ch7.4_s_030"
        s "Isn't it inside that checkout counter?{#ch7_4_n056}"
        $ show_sprites(("タバサ 疑念", "サイト 平常 ポーズＢ"))
        voice "ch7.4_s_031"
        s "In the shade, it's harder to see you from outside.{#ch7_4_n057}"
        $ show_sprites(("タバサ 疑念", "サイト 平常 ポーズＡ"))
        voice "ch7.4_s_032"
        s "Tabitha, you're so small you could hide completely inside a shelf, couldn't you?{#ch7_4_n058}"
        $ show_sprites(("タバサ 怒り ポーズＢ", "サイト 平常 ポーズＡ"))
        t "………{#ch7_4_n059}"
        $ show_sprites(("タバサ 怒り ポーズＢ", "サイト ポーズＡ 悲しみ"))
        th "Ah… her eyes have turned stern…{#ch7_4_t017}"
        voice "ch7.4_s_033"
        s "Did calling you small offend you?{#ch7_4_n060}"
        $ show_sprites(("タバサ 怒り ポーズＢ", "サイト 平常 ポーズＢ"))
        voice "ch7.4_s_034"
        s "It's all right—compared to Louise, you're not small at all!{#ch7_4_n061}"
        voice "ch7.4_s_035"
        s "You won't find anyone smaller anywhere in this school!{#ch7_4_n062}"
        $ show_sprites(("タバサ ポーズＡ 怒り", "サイト 平常 ポーズＢ"))
        voice "ch7.4_t_016"
        t "Ah, Louise.{#ch7_4_n063}"
        $ show_sprites(("タバサ ポーズＡ 怒り", "サイト ポーズＡ 怒り"))
        $ fade_fx("stage")
        $ shake_fx(strength=2)
        voice "ch7.4_s_036"
        s "Aaaaaah!! I'm sorry! Sorry, sorry!!{#ch7_4_n064}"
        $ show_sprites(("タバサ 呆れ ポーズＢ", "サイト ポーズＡ 怒り"))
        voice "ch7.4_t_017"
        t "…Then you shouldn't have said it.{#ch7_4_n065}"
        jump ch7_4_s80_join
    # choice80_result == "stacks": third branch of scene 0080
    $ show_sprites(("タバサ 呆れ ポーズＢ", "サイト ポーズＡ 笑い"))
    voice "ch7.4_s_037"
    s "Libraries have a closed stack, don't they?{#ch7_4_n066}"
    voice "ch7.4_s_038"
    s "Where they keep the books that aren't out on the shelves.{#ch7_4_n067}"
    voice "ch7.4_s_039"
    s "You're a regular here, Tabitha, so I bet you have a key to the stack or something…{#ch7_4_n068}"
    $ show_sprites(("タバサ 呆れ ポーズＢ", "サイト 平常 ポーズＡ"))
    voice "ch7.4_s_040"
    s "What do you think? Am I close?{#ch7_4_n069}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト 平常 ポーズＡ"))
    $ update_sympathy(10, char_key="tabitha")
    $ tndl(-80)
    t "………{#ch7_4_n070}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト ポーズＡ 笑い"))
    th "Ah… she looked away…{#ch7_4_t018}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト 平常 ポーズＡ"))
    th "Hmm, that seemed to hit the mark.{#ch7_4_t019}"
    $ show_sprites(("タバサ ポーズＡ", "サイト 平常 ポーズＡ"))
    voice "ch7.4_t_019"
    t "Secret.{#ch7_4_n071}"
    voice "ch7.4_s_041"
    s "I didn't say anything.{#ch7_4_n072}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト 平常 ポーズＡ"))
    voice "ch7.4_t_020"
    t "In any case, it's a secret.{#ch7_4_n073}"
    $ show_sprites(("タバサ ポーズＡ", "サイト 平常 ポーズＡ"))
    voice "ch7.4_t_021"
    t "Again, tonight.{#ch7_4_n074}"
    $ show_sprites(("タバサ ポーズＡ", "サイト ポーズＢ 悲しみ"))
    th "Is this her way of telling me to go away?{#ch7_4_t020}"
    th "Can't be helped. I'll try somewhere else.{#ch7_4_t021}"
    $ show_sprites(("タバサ 照れ ポーズＡ", "サイト ポーズＢ 悲しみ"))
    voice "ch7.4_t_022"
    t "…Perhaps another time.{#ch7_4_n075}"
    $ show_sprites(None)
    $ show_sprites(("サイト ポーズＡ 呆れ"))
    voice "ch7.4_s_042"
    s "Eh?{#ch7_4_n076}"
    th "I… definitely heard that, didn't I…{#ch7_4_t022}"
    $ show_sprites(("サイト ポーズＢ 悲しみ"))
    th "I turned around, but Tabitha had already gone back to her book.{#ch7_4_t023}"
    th "…Or so it seemed, her cheeks were just a little bit red…{#ch7_4_t024}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
label ch7_4_s80_join:

    call overlay_screen("title", "Looking for a Shooting Star{#ch7_4_s02}") from _call_overlay_screen_82
    $ fade_fx("flblack", new_music="bgmb11")
    th "Surely nobody would hide in a place like this…{#ch7_4_t025}"
    th "It might just be a blind spot.{#ch7_4_t026}"
    voice "ch7.4_s_043"
    s "All right, let's take a look…{#ch7_4_n077}"
    th "I don't come here often, so… I feel a bit out of place.{#ch7_4_t027}"
    $ show_sprites(("サイト ポーズＢ 悲しみ", "エレオノール 学生服 平常 ポーズＡ"))
    $ show_sprites(("サイト 学生服 平常 ポーズＢ 悲しみ", "エレオノール 学生服 平常 ポーズＡ"))
    s "………{#ch7_4_n078}"
    $ update_sympathy(5, char_key="eleonore")
    voice "ch7.4_e_001"
    e "Oh?{#ch7_4_n079}"
    $ show_sprites(("サイト ポーズＡ 怒り", "エレオノール 学生服 平常 ポーズＡ"))
    voice "ch7.4_s_045"
    s "Wah!?{#ch7_4_n080}"
    $ show_sprites(("サイト ポーズＡ 怒り", "エレオノール 学生服 ポーズＡ 呆れ"))
    voice "ch7.4_e_002"
    e "What's that for, all of a sudden?{#ch7_4_n081}"
    $ show_sprites(("サイト ポーズＡ 怒り", "エレオノール 学生服 平常 ポーズＢ"))
    voice "ch7.4_e_003"
    e "Louise does it too—is that the usual greeting in the Astronomy Club?{#ch7_4_n082}"
    voice "ch7.4_e_004"
    e "Or do you just fill the club with rude people?{#ch7_4_n083}"
    $ show_sprites(("サイト 呆れ ポーズＢ", "エレオノール 学生服 平常 ポーズＢ"))
    voice "ch7.4_s_046"
    s "N-No, it's just that…!{#ch7_4_n084}"
    $ show_sprites(("サイト 疑念", "エレオノール 学生服 平常 ポーズＢ"))
    th "Ugh… to think I'd run into her face to face!{#ch7_4_t028}"
    $ show_sprites(("サイト 疑念", "エレオノール 学生服 平常 ポーズＡ"))
    voice "ch7.4_e_005"
    e "So, what business brings you here?{#ch7_4_n085}"
    $ show_sprites(("サイト 疑念", "エレオノール 学生服 呆れ ポーズＢ"))
    voice "ch7.4_e_006"
    e "Surely you haven't come to ask permission for the observation session.{#ch7_4_n086}"
    $ show_sprites(("サイト ポーズＡ 悲しみ", "エレオノール 学生服 呆れ ポーズＢ"))
    th "Ugh, she looks so displeased…{#ch7_4_t029}"
    $ show_sprites(("サイト ポーズＡ 悲しみ", "エレオノール 学生服 ポーズＡ 呆れ"))
    voice "ch7.4_e_007"
    e "Hah… like president, like member.{#ch7_4_n087}"
    $ show_sprites(("サイト ポーズＡ 悲しみ", "エレオノール 怒り ポーズＢ"))
    voice "ch7.4_e_008"
    e "I told you no, and still you're unbelievably persistent.{#ch7_4_n088}"
    $ show_sprites(("サイト 呆れ", "エレオノール 怒り ポーズＢ"))
    voice "ch7.4_s_047"
    s "N-No, that's not it at all…{#ch7_4_n089}"
    $ show_sprites(("サイト 呆れ", "エレオノール 学生服 平常 ポーズＢ"))
    voice "ch7.4_e_009"
    e "Oh? Then what is your business?{#ch7_4_n090}"
    $ show_sprites(("サイト ポーズＡ 悲しみ", "エレオノール 学生服 平常 ポーズＢ"))
    th "I-I blew it. I can't exactly say 'I'm looking for a place to hide until night'!{#ch7_4_t030}"
    th "What excuse can I give…{#ch7_4_t031}"
    $ choice81_result = None
    menu:
        "I got the wrong room.{#ch7_4_c04}":
            $ choice81_result = "wrong_room"
        "No, it's not that I have any particular business.{#ch7_4_c05}":
            $ choice81_result = "no_business"
        "I came to see you.{#ch7_4_c06}":
            $ choice81_result = "visit"
    if choice81_result == "wrong_room":
        $ show_sprites(("サイト ポーズＢ 笑い", "エレオノール 学生服 平常 ポーズＢ"))
        voice "ch7.4_s_048"
        s "I, um, I got the wrong room…{#ch7_4_n091}"
        $ show_sprites(("サイト ポーズＢ 笑い", "エレオノール 学生服 ポーズＡ"))
        voice "ch7.4_e_010"
        e "Wrong? What exactly did you get wrong?{#ch7_4_n092}"
        $ show_sprites(("サイト ポーズＢ 悲しみ", "エレオノール 学生服 ポーズＡ"))
        th "N-No, don't!{#ch7_4_t032}"
        $ show_sprites(("サイト ポーズＢ 悲しみ", "エレオノール 学生服 ポーズＢ"))
        voice "ch7.4_e_011"
        e "You… come over here a moment, won't you?{#ch7_4_n093}"
        $ show_sprites(("サイト 怒り", "エレオノール 学生服 ポーズＢ"))
        th "The back of the room… beyond the desk!{#ch7_4_t033}"
        $ show_sprites(("サイト ポーズＡ", "エレオノール 学生服 ポーズＢ"))
        th "If I go in there, I'll never escape!{#ch7_4_t034}"
        $ show_sprites(("サイト 怒り ポーズＢ", "エレオノール 学生服 ポーズＢ"))
        voice "ch7.4_s_049"
        s "N-No, excuse me!{#ch7_4_n094}"
        $ show_sprites(("サイト 怒り ポーズＢ", "エレオノール 学生服 ポーズＡ 怒り"))
        voice "ch7.4_e_012"
        e "Ah! Hey!{#ch7_4_n095}"
        jump ch7_4_s81_join
    elif choice81_result == "no_business":
        $ show_sprites(("サイト ポーズＢ 笑い", "エレオノール 学生服 ポーズＡ 怒り"))
        voice "ch7.4_s_050"
        s "No, it's not really any particular business.{#ch7_4_n096}"
        $ show_sprites(("サイト ポーズＢ 笑い", "エレオノール 学生服 ポーズＡ 悲しみ"))
        voice "ch7.4_e_013"
        e "What was that? The Student Council room with no business? That's ridiculous.{#ch7_4_n097}"
        voice "ch7.4_e_014"
        e "As I see it, you came snooping around to get something on me.{#ch7_4_n098}"
        $ show_sprites(("サイト ポーズＢ 笑い", "エレオノール 学生服 ポーズＡ 怒り"))
        $ update_sympathy(-10, char_key="eleonore")
        $ tndl(80)
        voice "ch7.4_e_015"
        e "You little sneak thief! Prepare yourself!{#ch7_4_n099}"
        $ show_sprites(("サイト 怒り ポーズＢ", "エレオノール 学生服 ポーズＡ 怒り"))
        voice "ch7.4_s_051"
        s "Eeeeeek!{#ch7_4_n100}"
        jump ch7_4_s81_join
    # choice81_result == "visit": third branch of scene 0081
    $ show_sprites(("サイト ポーズＢ 笑い", "エレオノール 学生服 ポーズＡ 怒り"))
    th "Her brows sharpen, her white teeth flash☆{#ch7_4_t035}"
    voice "ch7.4_s_052"
    s "I came to see you.{#ch7_4_n101}"
    voice "ch7.4_s_053"
    s "A fellow student. Someone my own age, in the bloom of youth — y-o-u.{#ch7_4_n102}"
    $ show_sprites(("サイト ポーズＢ 笑い", "エレオノール 照れ ポーズＢ"))
    $ update_sympathy(10, char_key="eleonore")
    $ tndl(-80)
    voice "ch7.4_e_016"
    e "Oh… my… really…?{#ch7_4_n103}"
    $ show_sprites(("サイト ポーズＢ 笑い", "エレオノール ポーズＡ"))
    voice "ch7.4_e_017"
    e "That's right, I'm a student… and there are any number of men around me now… but… no.{#ch7_4_n104}"
    $ show_sprites(("サイト 平常 ポーズＡ", "エレオノール ポーズＡ"))
    th "Good, she's blushing, she's blushing. I'm not bad myself, am I?{#ch7_4_t036}"
    $ show_sprites(("サイト 平常 ポーズＡ", "エレオノール 平常 ポーズＢ"))
    voice "ch7.4_e_018"
    e "Mm… wait a moment…{#ch7_4_n105}"
    $ show_sprites(("サイト 平常 ポーズＡ", "エレオノール 呆れ ポーズＢ"))
    voice "ch7.4_e_019"
    e "If you call someone youthful, that means they aren't young to begin with, doesn't it?{#ch7_4_n106}"
    $ show_sprites(("サイト 呆れ ポーズＢ", "エレオノール 呆れ ポーズＢ"))
    voice "ch7.4_s_054"
    s "E-Eh… ah… no… that's… I mean…!?{#ch7_4_n107}"
    $ show_sprites(("サイト 呆れ ポーズＢ", "エレオノール ポーズＢ 悲しみ"))
    voice "ch7.4_e_020"
    e "…So you were making fun of me after all.{#ch7_4_n108}"
    $ show_sprites(("サイト 呆れ ポーズＢ", "エレオノール 怒り ポーズＢ"))
    voice "ch7.4_e_021"
    e "I won't forgive you! Stay right there!{#ch7_4_n109}"
    stop sound
    play sound seb20
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ show_sprites(("サイト 悲しみ", "エレオノール 怒り ポーズＢ"))
    th "Aagh, she brought out a whip!!{#ch7_4_t037}"
    th "It looks many times stronger than Louise's—a real whip, no joke!{#ch7_4_t038}"
    $ show_sprites(("サイト 怒り ポーズＢ", "エレオノール 怒り ポーズＢ"))
    voice "ch7.4_s_055"
    s "E-Excuse me!{#ch7_4_n110}"
    $ show_sprites(("サイト 怒り ポーズＢ", "エレオノール ポーズＡ 怒り"))
    voice "ch7.4_e_022"
    e "Waaaaait!{#ch7_4_n111}"
    stop sound
    play sound seb20
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    voice "ch7.4_s_056"
    s "Gyaaaaaaah!!{#ch7_4_n112}"
    th "Run!{#ch7_4_t039}"
    th "Anyway, somewhere else!{#ch7_4_t040}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")

label ch7_4_s81_join:
    # End of chapter 7 -> next mode
    jump ch8
    return

