# RENPY_GAME/game/chapters/7/script-ch7_2.rpy
# Part 7_2: canonical JA source chapter_07_scenes0070-0081.txt lines 586-1087
# (scene 0073 branches 土下座？/色仕掛け？, scenes 0074-0076; 128 voices).
# EN base written from JA. JA/RU pairs live in tl/. Overlay K=75..77.
# PROVISIONAL by AGENTS §6: symbolic sprite tags from SET (tagname + true flags
# except 出/消去/左/右/中/中央); symbolic BGM/SE names, no invented tK.
# Continues choice_result from part 7_1 (ambush/prostrate/seduce). End: jump ch7_3.
# script-ch7_3.rpy is a planned STUB (created by part 7_3).

label ch7_2:

    # choice_result is set by part 7_1: ambush / prostrate / seduce
    if choice_result == "prostrate":
        $ show_sprites(("サイト 学生服 ポーズＡ 怒り"))
        voice "ch7.2_s_001"
        s "Let's chase her down, let's all prostrate ourselves, and show her we're sincere from the bottom of our hearts!{ch7_2_n001}"
        $ show_sprites(("サイト 学生服 ポーズＡ 怒り", "ルイズ 学生服 怒り ポーズＢ"))
        voice "ch7.2_l_001"
        l "W-Why do we have to do something like that?! There's no reason to go that far!{ch7_2_n002}"
        $ show_sprites(("サイト 学生服 ポーズＡ 怒り", "ルイズ 学生服 ポーズＡ 怒り"))
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        voice "ch7.2_l_002"
        l "A man without pride is the worst — sa-i-te-i!!{ch7_2_n003}"
        $ show_sprites(("サイト 学生服 ポーズＡ 悲しみ", "ルイズ 学生服 ポーズＡ 怒り"))
        voice "ch7.2_s_002"
        s "Gaaaaah…!{ch7_2_n004}"
        $ show_sprites(("サイト 学生服 ポーズＡ 悲しみ", "ルイズ 学生服 平常 ポーズＢ"))
        jump ch7_2_s74
    elif choice_result == "seduce":
        $ show_sprites(("サイト 学生服 呆れ ポーズＢ"))
        voice "ch7.2_s_003"
        s "So seduction is… you come up with terrifying ideas, Louise…{ch7_2_n005}"
        $ show_sprites(("サイト 学生服 呆れ ポーズＢ", "ルイズ 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_l_003"
        l "…Hah?{ch7_2_n006}"
        $ show_sprites(("サイト 学生服 ポーズＡ 呆れ", "ルイズ 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_s_004"
        s "To soften up that Student Council President — rigid and inflexible as she looks — and make her see things our way…{ch7_2_n007}"
        $ show_sprites(("サイト 学生服 ポーズＡ 呆れ", "ルイズ 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_l_004"
        l "Make her do it…?{ch7_2_n008}"
        $ show_sprites(("サイト 学生服 ポーズＡ 怒り", "ルイズ 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_s_005"
        s "You mean to seduce the president yourself and sweep her off her feet, don't you!{ch7_2_n009}"
        $ show_sprites(("サイト 学生服 平常 ポーズＢ", "ルイズ 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_s_006"
        s "'Big sister…' The two of them gazing into each other's eyes, hands twining seductively, skin touching!{ch7_2_n010}"
        $ show_sprites(("サイト 学生服 照れ ポーズＡ", "ルイズ 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_s_007"
        s "Guh! It's yuri! I'm melting!{ch7_2_n011}"
        $ show_sprites(("サイト 学生服 照れ ポーズＡ", "ルイズ 学生服 ポーズＡ 疑念"))
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        voice "ch7.2_l_005"
        l "………{ch7_2_n012}"
        $ show_sprites(("サイト 学生服 照れ ポーズＡ"))
        $ show_sprites(("サイト 学生服 照れ ポーズＡ", "シエスタ 学生服 ポーズＡ 疑念"))
        $ update_sympathy(-10, char_key="siesta")
        voice "ch7.2_si_001"
        si "………{ch7_2_n013}"
        $ show_sprites(("サイト 学生服 平常 ポーズＢ", "シエスタ 学生服 ポーズＡ 疑念"))
        voice "ch7.2_s_008"
        s "U-Um… what's wrong with you two? You're both giving off this pitch-black aura…{ch7_2_n014}"
        $ show_sprites(("サイト 学生服 平常 ポーズＢ"))
        $ show_sprites(("サイト 学生服 平常 ポーズＢ", "ルイズ 学生服 平常 ポーズＢ"))
        voice "ch7.2_l_006"
        l "Well, anyway!{ch7_2_n015}"
        $ show_sprites(("サイト 学生服 平常 ポーズＢ", "ルイズ ポーズＡ"))
        voice "ch7.2_l_007"
        l "If we give up just because we don't have permission, then the Astronomy Club is pointless! Tonight's observation session will go ahead, no matter what!{ch7_2_n016}"
        $ show_sprites(("サイト 呆れ ポーズＢ", "ルイズ ポーズＡ"))
        voice "ch7.2_s_009"
        s "Are you sure about this…?{ch7_2_n017}"
        $ show_sprites(("サイト 呆れ ポーズＢ", "ルイズ 怒り"))
        voice "ch7.2_l_008"
        l "I'm sure!{ch7_2_n018}"
        $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 怒り"))
        voice "ch7.2_s_010"
        s "If we get caught, it won't end with just a scolding. They could suspend the club or shut it down…{ch7_2_n019}"
        $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ ポーズＢ"))
        voice "ch7.2_l_009"
        l "As long as we don't get caught, it's fine!{ch7_2_n020}"
        $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ ポーズＢ"))
        voice "ch7.2_s_011"
        s "We'll get caught in the fallout too, you know? We could even get suspended.{ch7_2_n021}"
        $ show_sprites(("サイト ポーズＡ 呆れ"))
        $ show_sprites(("サイト ポーズＡ 呆れ", "シエスタ 学生服 ポーズＢ 悲しみ"))
        voice "ch7.2_si_002"
        si "That's true. That would be a bit of a problem, wouldn't it?{ch7_2_n022}"
        $ show_sprites(("サイト 呆れ ポーズＢ", "シエスタ 学生服 ポーズＢ 悲しみ"))
        voice "ch7.2_s_012"
        s "Maybe we should think about it a little more?{ch7_2_n023}"
        $ show_sprites(("サイト 呆れ ポーズＢ"))
        $ show_sprites(("サイト 呆れ ポーズＢ", "ルイズ 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_l_010"
        l "I-If you're scared, you don't have to come…{ch7_2_n024}"
        $ show_sprites(("サイト 呆れ ポーズＢ", "ルイズ 学生服 怒り ポーズＢ"))
        voice "ch7.2_l_011"
        l "I wasn't counting on you in the first place!{ch7_2_n025}"
        $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ 学生服 怒り ポーズＢ"))
        voice "ch7.2_s_013"
        s "…Oh, fine… Fine. I'll come along, President.{ch7_2_n026}"
        $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ 学生服 照れ ポーズＢ"))
        voice "ch7.2_l_012"
        l "Saito…{ch7_2_n027}"
        $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ 学生服 怒り ポーズＢ"))
        voice "ch7.2_l_013"
        l "O-Of course. That's only natural for a club member.{ch7_2_n028}"
        $ show_sprites(("サイト ポーズＡ 疑念", "ルイズ 学生服 怒り ポーズＢ"))
        th "Well… she's certainly stubborn.{ch7_2_t001}"
        $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ 学生服 怒り ポーズＢ"))
        voice "ch7.2_s_014"
        s "So… what are we actually going to do?{ch7_2_n029}"
        $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ 学生服 平常 ポーズＡ"))
        voice "ch7.2_l_014"
        l "If we get scolded for being found, then we just have to not be found.{ch7_2_n030}"
        $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 学生服 平常 ポーズＡ"))
        voice "ch7.2_s_015"
        s "Which means…?{ch7_2_n031}"
        $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 学生服 ポーズＢ"))
        voice "ch7.2_l_015"
        l "After school, each of you hide your shoes in your locker, then hide somewhere until nightfall!{ch7_2_n032}"
        $ show_sprites(("サイト ポーズＡ 怒り", "ルイズ 学生服 ポーズＢ"))
        voice "ch7.2_s_016"
        s "That's insane…!{ch7_2_n033}"
        $ show_sprites(("サイト ポーズＡ 怒り", "ルイズ 学生服 ポーズＡ 怒り"))
        voice "ch7.2_l_016"
        l "We're doing it!{ch7_2_n034}"
        $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り"))
        $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "タバサ 学生服 平常 ポーズＢ"))
        voice "ch7.2_t_001"
        t "Understood.{ch7_2_n035}"
        $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り"))
        $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "シエスタ 学生服 ポーズＢ 笑い"))
        voice "ch7.2_si_003"
        si "That sounds like fun!{ch7_2_n036}"
        $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り"))
        $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "サイト 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_s_017"
        s "…I give up.{ch7_2_n037}"
        $ show_sprites(("ルイズ 学生服 ポーズＢ 笑い", "サイト 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_l_017"
        l "All right! Operation: start!{ch7_2_n038}"
        $ show_sprites(("ルイズ 学生服 ポーズＢ 笑い", "サイト ポーズＢ"))
        voice "ch7.2_s_018"
        s "Like that's much of an operation, the way you say it.{ch7_2_n039}"
        stop sound
        stop music fadeout 2.0
        $ fade_fx("flblack")
        jump ch7_2_s74
label ch7_2_s74:
    call overlay_screen("title", "Looking for a Shooting Star{ch7_2_s01}") from _call_overlay_screen_75
    $ fade_fx("flblack", new_music="bgma19")
    th "So… school let out.{ch7_2_t002}"
    th "Just as President Louise said, we all went our separate ways to hide somewhere in the school until nightfall.{ch7_2_t003}"
    th "…Seriously? You've got to be kidding…{ch7_2_t004}"
    $ show_sprites(("サイト 学生服 ポーズＡ 呆れ"))
    voice "ch7.2_s_019"
    s "This is a pain.{ch7_2_n040}"
    $ show_sprites(None)
    $ show_sprites(("エレオノール 学生服 平常 ポーズＢ"))
    $ show_sprites(("エレオノール 学生服 平常 ポーズＢ", "サイト"))
    voice "ch7.2_e_001"
    e "What's a pain?{ch7_2_n041}"
    $ show_sprites(("エレオノール 学生服 平常 ポーズＢ", "サイト 学生服 怒り ポーズＢ"))
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    voice "ch7.2_s_020"
    s "Waaah!?{ch7_2_n042}"
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "サイト 学生服 怒り ポーズＢ"))
    voice "ch7.2_e_002"
    e "What's with the greeting?{ch7_2_n043}"
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "サイト 学生服 ポーズＢ 悲しみ"))
    voice "ch7.2_s_021"
    s "W-Wh-What could it be!?{ch7_2_n044}"
    $ show_sprites(("エレオノール 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＢ 悲しみ"))
    voice "ch7.2_e_003"
    e "Don't be scared. I'm not going to eat you or anything.{ch7_2_n045}"
    $ show_sprites(("エレオノール 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch7.2_s_022"
    s "H-Hah…{ch7_2_n046}"
    $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch7.2_e_004"
    e "That little Louise. Surely she isn't going to force through an observation session after I explained things so carefully.{ch7_2_n047}"
    $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch7.2_s_023"
    s "N-No way. Surely not.{ch7_2_n048}"
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch7.2_e_005"
    e "Are you sure?{ch7_2_n049}"
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "サイト 学生服 ポーズＡ 悲しみ"))
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    th "Eek!{ch7_2_t005}"
    $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch7.2_e_006"
    e "You're not plotting something behind my back, are you?{ch7_2_n050}"
    $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ", "サイト 学生服 ポーズＡ 怒り"))
    voice "ch7.2_s_024"
    s "A-Absolutely not!{ch7_2_n051}"
    $ show_sprites(("エレオノール 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＡ 怒り"))
    voice "ch7.2_e_007"
    e "I think you understand, but I'll say it anyway.{ch7_2_n052}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ", "サイト 学生服 ポーズＡ 怒り"))
    voice "ch7.2_e_008"
    e "Listen. If the Astronomy Club stays in the school building and holds an overnight observation session without permission—{ch7_2_n053}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ", "サイト 呆れ"))
    voice "ch7.2_s_025"
    s "I-If we did?{ch7_2_n054}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ 笑い", "サイト 呆れ"))
    voice "ch7.2_e_009"
    e "…Want to know what would happen?{ch7_2_n055}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ 笑い", "サイト 学生服 怒り ポーズＢ"))
    voice "ch7.2_s_026"
    s "I beg your pardon. From the bottom of my heart.{ch7_2_n056}"
    $ show_sprites(("エレオノール 学生服 平常 ポーズＡ", "サイト 学生服 怒り ポーズＢ"))
    voice "ch7.2_e_010"
    e "Wise of you.{ch7_2_n057}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ", "サイト 学生服 怒り ポーズＢ"))
    voice "ch7.2_e_011"
    e "With a sensible club member like you around, little Louise can relax.{ch7_2_n058}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch7.2_s_027"
    s "But the real problem is how to finish the book…{ch7_2_n059}"
    $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch7.2_e_012"
    e "Morality must be upheld even inside a book. Besides, there might be trouble at an observation session.{ch7_2_n060}"
    $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch7.2_s_028"
    s "True enough…{ch7_2_n061}"
    $ show_sprites(("エレオノール 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch7.2_e_013"
    e "I will fulfill my role. The story demands it of me…{ch7_2_n062}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch7.2_e_014"
    e "Well, then. Whatever you do, don't stay after hours.{ch7_2_n063}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ", "サイト 学生服 ポーズＡ 怒り"))
    voice "ch7.2_s_029"
    s "Y-Yes, ma'am!{ch7_2_n064}"
    $ show_sprites(None)
    $ show_sprites(("サイト 学生服 ポーズＡ 悲しみ"))
    s "………{ch7_2_n065}"
    th "She left…{ch7_2_t006}"
    $ show_sprites(("サイト 学生服 ポーズＢ 疑念"))
    voice "ch7.2_s_031"
    s "Phew… that was scary…{ch7_2_n066}"
    $ show_sprites(("サイト 学生服 ポーズＡ 呆れ"))
    th "This is bad. She came all the way to warn me personally — she must be on her guard.{ch7_2_t007}"
    $ show_sprites(("サイト 学生服 ポーズＡ 悲しみ"))
    th "This could be a problem. That older sister is scary, but Louise is scary too…{ch7_2_t008}"
    $ show_sprites(("サイト 学生服 呆れ ポーズＢ"))
    th "If I said I'd changed my mind and wanted out, she'd be furious…{ch7_2_t009}"
    $ show_sprites(("サイト 学生服 ポーズＢ 悲しみ"))
    th "Aah… what am I going to do…!{ch7_2_t010}"
    $ show_sprites(("サイト 学生服 ポーズＡ 怒り"))
    th "F-First things first… Let's go see how everyone's doing!{ch7_2_t011}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ sprite_choice([
        {"char": "saito", "text": "Roof{ch7_2_m01}", "target": "rooftop_ch7_2"},
        {"char": "saito", "text": "Classroom{ch7_2_m02}", "target": "classroom_ch7_2"},
        {"char": "saito", "text": "Library{ch7_2_m03}", "target": "library_ch7_2"},
        {"char": "saito", "text": "Student Council Room{ch7_2_m04}", "target": "council_room_ch7_2"}
        ])
label ch7_2_s75:
    call overlay_screen("title", "Looking for a Shooting Star{ch7_2_s02}") from _call_overlay_screen_76
    $ fade_fx("flblack", new_music="bgma13")
    $ show_sprites(("サイト 学生服 平常 ポーズＢ"))
    th "Phew… I think I made it without being seen… The sun's finally down, so — to the roof…{ch7_2_t012}"
    voice "ch7.2_s_032"
    s "…Hm?{ch7_2_n067}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ 学生服 平常 ポーズＢ"))
    $ show_sprites(("ルイズ 学生服 平常 ポーズＢ", "サイト"))
    voice "ch7.2_l_018"
    l "Saito, you're late. You're the very last one. Do you have any idea what a club member should do?{ch7_2_n068}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch7.2_s_033"
    s "Hey, with four of us, somebody's bound to be last.{ch7_2_n069}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＡ 呆れ"))
    voice "ch7.2_l_019"
    l "Shut up, would you?{ch7_2_n070}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト 平常 ポーズＢ"))
    th "A telescope has been set up. It's a pretty big, serious one.{ch7_2_t013}"
    voice "ch7.2_s_034"
    s "Did you set that up?{ch7_2_n071}"
    $ show_sprites(("ルイズ 笑い", "サイト 平常 ポーズＢ"))
    voice "ch7.2_l_020"
    l "Of course. I'm the president, so naturally.{ch7_2_n072}"
    $ show_sprites(("ルイズ 笑い", "サイト ポーズＡ 笑い"))
    voice "ch7.2_s_035"
    s "Seeing stuff like this makes it feel like an Astronomy Club, doesn't it?{ch7_2_n073}"
    $ show_sprites(("サイト ポーズＡ 笑い"))
    $ show_sprites(("サイト ポーズＡ 笑い", "シエスタ 学生服 ポーズＢ 笑い"))
    voice "ch7.2_si_004"
    si "It's exciting, isn't it, Saito-san!{ch7_2_n074}"
    $ show_sprites(("サイト ポーズＡ 笑い"))
    $ show_sprites(("サイト ポーズＡ 笑い", "タバサ 学生服 ポーズＢ 笑い"))
    t "………{ch7_2_n075}"
    $ show_sprites(("サイト 平常", "タバサ 学生服 ポーズＢ 笑い"))
    th "Ah, Tabitha's staring intently at the telescope.{ch7_2_t014}"
    th "She pats it a little, walks around to the other side, and pats it again… She's really fascinated.{ch7_2_t015}"
    voice "ch7.2_s_036"
    s "I wonder if the comet's visible yet?{ch7_2_n076}"
    $ show_sprites(("サイト 平常"))
    $ show_sprites(("サイト 平常", "ルイズ 学生服 平常 ポーズＢ"))
    voice "ch7.2_l_021"
    l "Soon. It should appear in the southeast.{ch7_2_n077}"
    $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ 学生服 平常 ポーズＢ"))
    voice "ch7.2_s_037"
    s "Which means… over there?{ch7_2_n078}"
    $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ 学生服 ポーズＡ"))
    voice "ch7.2_l_022"
    l "Don't rush. They say it'll become really visible in about an hour.{ch7_2_n079}"
    $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ 笑い"))
    voice "ch7.2_l_023"
    l "We can watch the comet's tail start to grow long from these front-row seats!{ch7_2_n080}"
    $ show_sprites(("サイト ポーズＢ 笑い", "ルイズ 笑い"))
    voice "ch7.2_s_038"
    s "I see. That's something to look forward to, then.{ch7_2_n081}"
    $ show_sprites(("サイト ポーズＢ 笑い"))
    $ show_sprites(("サイト ポーズＢ 笑い", "シエスタ 学生服 ポーズＢ 笑い"))
    voice "ch7.2_si_005"
    si "How wonderful.{ch7_2_n082}"
    $ show_sprites(("サイト ポーズＢ 笑い"))
    $ show_sprites(("サイト ポーズＢ 笑い", "タバサ 学生服 平常 ポーズＡ"))
    voice "ch7.2_t_003"
    t "…Around what time?{ch7_2_n083}"
    $ show_sprites(("サイト ポーズＢ 笑い"))
    $ show_sprites(("サイト ポーズＢ 笑い", "ルイズ 学生服 怒り ポーズＢ"))
    voice "ch7.2_l_024"
    l "I told you, just a little longer!{ch7_2_n084}"
    $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ 学生服 怒り ポーズＢ"))
    voice "ch7.2_s_039"
    s "Well, if it's just a little longer, we might as well take it easy until then.{ch7_2_n085}"
    $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ 学生服 平常 ポーズＡ"))
    voice "ch7.2_l_025"
    l "Right. Rushing won't make the comet come any faster, so let's settle in and wait.{ch7_2_n086}"
    $ show_sprites(("サイト 平常 ポーズＢ"))
    $ show_sprites(("サイト 平常 ポーズＢ", "シエスタ 学生服 ポーズＡ 笑い"))
    voice "ch7.2_si_006"
    si "You're right, Saito-san. Let's settle in and wait, too.{ch7_2_n087}"
    th "Even as she said it, Siesta's hips edged over to me…{ch7_2_t016}"
    $ show_sprites(("シエスタ 学生服 ポーズＡ 笑い"))
    $ show_sprites(("シエスタ 学生服 ポーズＡ 笑い", "ルイズ 学生服 ポーズＡ 怒り"))
    voice "ch7.2_l_026"
    l "Hey! Get away from me!{ch7_2_n088}"
    voice "ch7.2_e_015"
    e "Indeed.{ch7_2_n089}"
    $ show_sprites(("シエスタ 学生服 ポーズＡ 笑い", "ルイズ 学生服 ポーズＢ"))
    voice "ch7.2_l_027"
    l "Right! What do you think you're doing, clinging to him?{ch7_2_n090}"
    voice "ch7.2_e_016"
    e "Lamentable… To carry on like this, in a place like this, at night.{ch7_2_n091}"
    voice "ch7.2_l_028"
    l "See? Even the Student Council President says so!{ch7_2_n092}"
    stop music fadeout 0.5
    $ show_sprites(("シエスタ 学生服 ポーズＡ 笑い"))
    $ show_sprites(("シエスタ 学生服 ポーズＡ 笑い", "サイト ポーズＡ 悲しみ"))
    play music bgm28
    voice "ch7.2_s_040"
    s "Eh…?{ch7_2_n093}"
    $ show_sprites(("シエスタ 学生服 ポーズＡ 悲しみ", "サイト ポーズＡ 悲しみ"))
    voice "ch7.2_si_007"
    si "My…{ch7_2_n094}"
    $ show_sprites(("サイト ポーズＡ 悲しみ"))
    $ show_sprites(("サイト ポーズＡ 悲しみ", "ルイズ 学生服 ポーズＡ 呆れ"))
    voice "ch7.2_l_029"
    l "Umm…{ch7_2_n095}"
    $ show_sprites(None)
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ"))
    voice "ch7.2_e_017"
    e "What is it?{ch7_2_n096}"
    $ show_sprites(None)
    $ show_sprites(("サイト 学生服 怒り ポーズＢ"))
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    voice "ch7.2_s_041"
    s "Waaaaaaaaaaaaaaaah!?{ch7_2_n097}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
label ch7_2_s76:
    call overlay_screen("title", "Looking for a Shooting Star{ch7_2_s03}") from _call_overlay_screen_77
    $ fade_fx("flblack", new_music="bgma17")
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ"))
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch7.2_s_042"
    s "How did she know we were all staying!?{ch7_2_n098}"
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "サイト ポーズＢ 悲しみ"))
    th "Well, knowing Louise, I suppose I should've expected her to force it through.{ch7_2_t017}"
    $ show_sprites(("エレオノール 学生服 平常 ポーズＡ", "サイト ポーズＢ 悲しみ"))
    voice "ch7.2_e_018"
    e "…Everyone, disband. Now.{ch7_2_n099}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ", "サイト ポーズＢ 悲しみ"))
    voice "ch7.2_e_019"
    e "I told you, didn't I? I will not permit an unauthorised overnight observation session.{ch7_2_n100}"
    voice "ch7.2_e_020"
    e "If you insist, then apply for permission first and do it properly afterward.{ch7_2_n101}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ"))
    $ show_sprites(("エレオノール 学生服 ポーズＢ", "ルイズ 学生服 ポーズＡ 怒り"))
    voice "ch7.2_l_030"
    l "Then we won't get to see the comet!{ch7_2_n102}"
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "ルイズ 学生服 ポーズＡ 怒り"))
    voice "ch7.2_e_021"
    e "That is outside the student council's jurisdiction.{ch7_2_n103}"
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "ルイズ 学生服 ポーズＢ"))
    voice "ch7.2_l_031"
    l "That's terrible! It's tyrannical!{ch7_2_n104}"
    $ show_sprites(("エレオノール 学生服 平常 ポーズＢ", "ルイズ 学生服 ポーズＢ"))
    voice "ch7.2_e_022"
    e "I'm telling you to follow the rules.{ch7_2_n105}"
    $ show_sprites(("エレオノール 学生服 平常 ポーズＢ"))
    $ show_sprites(("エレオノール 学生服 平常 ポーズＢ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch7.2_s_043"
    s "Umm…{ch7_2_n106}"
    $ choice76_result = None
    menu:
        "That's a bit harsh, isn't it?{ch7_2_c01}":
            $ choice76_result = "harsh"
        "Come on, just this once{ch7_2_c02}":
            $ choice76_result = "persuade"
        "How about dancing with me instead?{ch7_2_c03}":
            $ choice76_result = "dance"
    if choice76_result == "harsh":
        $ show_sprites(("サイト 学生服 平常 ポーズＢ"))
        voice "ch7.2_s_044"
        s "Excuse me, but isn't that a bit unfair?{ch7_2_n107}"
        $ show_sprites(("サイト 学生服 平常 ポーズＢ", "エレオノール 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_e_023"
        e "My. Louise, you haven't been keeping your club members in line, have you?{ch7_2_n108}"
        $ show_sprites(("サイト 学生服 呆れ ポーズＢ", "エレオノール 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_s_045"
        s "Please don't put it that way. Tonight is the best night for it, and—{ch7_2_n109}"
        $ show_sprites(("サイト 学生服 怒り ポーズＢ", "エレオノール 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_s_046"
        s "More than that, everyone in the Astronomy Club — myself included — really wants to see that comet!{ch7_2_n110}"
        $ show_sprites(("サイト 学生服 ポーズＡ 怒り", "エレオノール 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_s_047"
        s "Isn't taking the students' feelings into account part of the student council's job too!?{ch7_2_n111}"
        $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ"))
        $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "ルイズ 学生服 照れ ポーズＡ"))
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        voice "ch7.2_l_032"
        l "Saito…{ch7_2_n112}"
        $ show_sprites(("エレオノール 学生服 平常 ポーズＢ", "ルイズ 学生服 照れ ポーズＡ"))
        voice "ch7.2_e_024"
        e "I suppose so. The student council does respect the students' feelings, of course.{ch7_2_n113}"
        $ show_sprites(("エレオノール 学生服 平常 ポーズＢ"))
        $ show_sprites(("エレオノール 学生服 平常 ポーズＢ", "サイト 学生服 平常 ポーズＢ"))
        voice "ch7.2_s_048"
        s "Then!{ch7_2_n114}"
        $ show_sprites(("エレオノール 学生服 ポーズＡ 怒り", "サイト 学生服 平常 ポーズＢ"))
        voice "ch7.2_e_025"
        e "All the more reason, then.{ch7_2_n115}"
        $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "サイト 学生服 平常 ポーズＢ"))
        voice "ch7.2_e_026"
        e "If you wanted an observation session that badly, why didn't you apply in advance?{ch7_2_n116}"
        $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ", "サイト 学生服 平常 ポーズＢ"))
        voice "ch7.2_e_027"
        e "You knew the comet was coming quite a while ago, didn't you?{ch7_2_n117}"
        $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ"))
        $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ", "ルイズ 学生服 ポーズＡ 悲しみ"))
        voice "ch7.2_l_033"
        l "T-That's…{ch7_2_n118}"
        $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ"))
        $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "サイト 学生服 ポーズＡ 呆れ"))
        voice "ch7.2_s_049"
        s "Ugh…{ch7_2_n119}"
        jump ch7_3_s77_join
    elif choice76_result == "persuade":
        $ show_sprites(("サイト 学生服 ポーズＢ"))
        voice "ch7.2_s_050"
        s "It's true, maybe we were at fault for not applying beforehand.{ch7_2_n120}"
        voice "ch7.2_s_051"
        s "If it rains, we'll have to change our plans. We just wanted you to understand that…{ch7_2_n121}"
        $ show_sprites(None)
        $ show_sprites(("ルイズ 学生服 平常 ポーズＡ"))
        voice "ch7.2_l_034"
        l "That's enough, Saito.{ch7_2_n122}"
        $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "エレオノール 学生服 平常 ポーズＢ"))
        voice "ch7.2_e_028"
        e "…Well, I suppose I see how it'd be hard to apply for one specific day.{ch7_2_n123}"
        $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "エレオノール 学生服 平常 ポーズＡ"))
        voice "ch7.2_e_029"
        e "Even so, you could have applied for 'sometime between these dates, on a day with good weather.'{ch7_2_n124}"
        $ show_sprites(("エレオノール 学生服 平常 ポーズＡ"))
        $ show_sprites(("エレオノール 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＡ 怒り"))
        voice "ch7.2_s_052"
        s "Eh…? You can do that!?{ch7_2_n125}"
        $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ", "サイト 学生服 ポーズＡ 怒り"))
        voice "ch7.2_e_030"
        e "Yes, you can. Why didn't you?{ch7_2_n126}"
        $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ"))
        $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ", "ルイズ 学生服 ポーズＡ 悲しみ"))
        voice "ch7.2_l_035"
        l "Uu… I didn't know you could do that!{ch7_2_n127}"
        $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "ルイズ 学生服 ポーズＡ 悲しみ"))
        voice "ch7.2_e_031"
        e "If you'd asked, I would have told you.{ch7_2_n128}"
        $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "ルイズ 学生服 ポーズＡ 怒り"))
        voice "ch7.2_l_036"
        l "How can I ask about something I don't even know about!{ch7_2_n129}"
        $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り"))
        $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り", "サイト 学生服 呆れ ポーズＢ"))
        voice "ch7.2_s_053"
        s "Louise, calm down.{ch7_2_n130}"
        jump ch7_3_s77_join

    # Dance branch (choice 3, source lines 1088+) lives in part 7_3.
    jump ch7_3
    return

# 【移動】 destinations (scenes 78-81) are outside part 7_2; their dialogue
# is not in this part. Labels exist so sprite_choice() can call+return.
# PROVISIONAL: destination assets/content are not in this part (report §PROVISIONAL).
label rooftop_ch7_2:
    # 【移動】屋上 → scene 78
    return

label classroom_ch7_2:
    # 【移動】教室 → scene 79
    return

label library_ch7_2:
    # 【移動】図書室 → scene 80
    return

label council_room_ch7_2:
    # 【移動】生徒会室 → scene 81
    return

