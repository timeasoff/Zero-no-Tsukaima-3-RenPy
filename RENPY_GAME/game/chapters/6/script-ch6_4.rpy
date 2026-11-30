# RENPY_GAME/game/chapters/6/script-ch6_4.rpy
# Part 6_4: canonical JA source chapter_06_scenes0058-0069.txt lines 1374-1744
# (branch 3 of scene 0067, scenes 0068-0069, 101 voices). EN base from JA; JA/RU in tl/.
# Exact arguments: events_full chapter_06_scenes0058-0069.txt (events 4701-6090).
# Overlay K=69..70 (max was 68). Voice names: ch6.4_<spk>_<NNN> (continuation of 6_3).
# PROVISIONAL by AGENTS §6: symbolic sprite tags from [SPRITE]/SET (tagname + true
# flags except 出/消去/左/右/中/中央); symbolic BGM/SE names, no invented tK;
# id-to-asset mapping unproven (image_id_map.csv filenames empty).
# End of chapter: jump ch7 (stub label ch7 exists in chapters/7/script-ch7_1.rpy).

label ch6_4:
    if choice_result == "me":
        $ show_sprites(("サイト 照れ ポーズＡ",))
        voice "ch6.4_s_001"
        s "Must be nice…{#ch6_4_n001}"
        $ show_sprites(("サイト ポーズＢ 疑念",))
        th "I wonder if I could get grabbed like that too? …Just a little…{#ch6_4_t01}"
        th "But that's pretty problematic, isn't it. No, no, no… Ah, I'm tormented…{#ch6_4_t02}"
        $ show_sprites(("サイト ポーズＢ 疑念", "ティファニア 学生服 ポーズＡ 呆れ"))
        $ update_sympathy(-10, char_key="tiffania")
        $ tndl(-80)
        voice "ch6.4_tf_001"
        tf "Saito-san… Something about your eyes and hands feels off…{#ch6_4_n002}"
    voice "ch6.4_s_002"
    s "N-no, I just mean Tiffa is attractive! Just carry yourself with confidence.{#ch6_4_n003}"
    $ show_sprites(("サイト 平常 ポーズＡ", "ティファニア 学生服 ポーズＡ 呆れ"))
    $ show_sprites(("サイト 平常 ポーズＡ", "ティファニア 学生服 平常 ポーズＡ"))
    voice "ch6.4_s_003"
    s "There are people in this world who, much as they want them, don't have half that much — flat and smooth…{#ch6_4_n004}"
    $ show_sprites(("サイト ポーズＡ 笑い", "ティファニア 学生服 平常 ポーズＡ"))
    voice "ch6.4_s_004"
    s "There are even people whose chests are so flat you wonder if they have any at all.{#ch6_4_n005}"
    $ show_sprites(("サイト ポーズＡ 怒り", "ティファニア 学生服 平常 ポーズＡ"))
    voice "ch6.4_s_005"
    s "Yeah, I've always wondered whether you can even call that a chest—{#ch6_4_n006}"
    voice "ch6.4_l_001"
    l "SAAAAIIITOOOO!{#ch6_4_n007}"
    $ show_sprites(("サイト ポーズＡ 悲しみ", "ティファニア 学生服 平常 ポーズＡ"))
    $ fade_fx("flblack")
    $ shake_fx(strength=2)
    $ fade_fx("flblack")
    voice "ch6.4_s_006"
    s "Aaaaaaaah!?{#ch6_4_n008}"
    $ show_sprites(("サイト ポーズＡ 悲しみ", "ティファニア 学生服 平常 ポーズＡ"))
    voice "ch6.4_tf_002"
    tf "Is something wrong?{#ch6_4_n009}"
    $ show_sprites(("サイト ポーズＢ 悲しみ", "ティファニア 学生服 平常 ポーズＡ"))
    voice "ch6.4_s_007"
    s "N-no, that voice just now — that was Louise's voice!{#ch6_4_n010}"
    voice "ch6.4_tf_003"
    tf "Is Louise all right?{#ch6_4_n011}"
    $ show_sprites(("サイト ポーズＡ 疑念", "ティファニア 学生服 平常 ポーズＡ"))
    th "She didn't hear that!? Was it a hallucination!? But that force that shook my very guts…{#ch6_4_t03}"
    $ show_sprites(("サイト ポーズＡ 疑念", "ティファニア 学生服 平常 ポーズＢ"))
    voice "ch6.4_tf_004"
    tf "Saito-san, you've gone pale…{#ch6_4_n012}"
    $ show_sprites(("サイト 平常 ポーズＢ", "ティファニア 学生服 平常 ポーズＢ"))
    voice "ch6.4_s_008"
    s "I'm fine, I'm fine… Well then…{#ch6_4_n013}"
    th "Danger… I have to get out of here now…{#ch6_4_t04}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Say Hello to the Student Council President!{#ch6_4_s01}") from _call_overlay_screen_69
    $ fade_fx("flblack")
    stop music
    play music bgmb13
    $ fade_fx("flblack")
    $ show_sprites(("サイト 学生服 平常 ポーズＢ",))
    voice "ch6.4_s_009"
    s "Now, where are we…{#ch6_4_n014}"
    stop sound
    play sound seb33
    voice "ch6.4_s_010"
    s "Oh?{#ch6_4_n015}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 学生服 平常 ポーズＡ",))
    $ show_sprites(("シルフィード 学生服 平常 ポーズＡ", "サイト"))
    $ update_sympathy(10, char_key="sylphid")
    voice "ch6.4_il_001"
    il "Oh, it's Saito, is it?{#ch6_4_n016}"
    $ show_sprites(("シルフィード 学生服 平常 ポーズＡ", "サイト ポーズＡ"))
    voice "ch6.4_s_011"
    s "Oh, it's just Irukukuu.{#ch6_4_n017}"
    $ show_sprites(("シルフィード 怒り ポーズＢ", "サイト ポーズＡ"))
    voice "ch6.4_il_002"
    il "''Just''? How rude. Kyu.{#ch6_4_n018}"
    $ show_sprites(("シルフィード 怒り ポーズＢ", "サイト 平常 ポーズＢ"))
    voice "ch6.4_s_012"
    s "Sorry, sorry.{#ch6_4_n019}"
    $ show_sprites(("シルフィード 怒り ポーズＢ", "サイト ポーズＡ"))
    voice "ch6.4_s_013"
    s "So, what are you doing?{#ch6_4_n020}"
    $ show_sprites(("シルフィード 平常 ポーズＡ", "サイト ポーズＡ"))
    voice "ch6.4_il_003"
    il "It's basketball, you know.{#ch6_4_n021}"
    $ show_sprites(("シルフィード 平常 ポーズＡ", "サイト ポーズＢ"))
    voice "ch6.4_s_014"
    s "Basketball? Huh…{#ch6_4_n022}"
    $ show_sprites(("シルフィード 笑い", "サイト ポーズＢ"))
    voice "ch6.4_il_004"
    il "This is my favorite, you know.{#ch6_4_n023}"
    $ show_sprites(("シルフィード 笑い", "サイト 悲しみ"))
    voice "ch6.4_s_015"
    s "Basketball… I get that. But who with? Or are you practicing shooting alone?{#ch6_4_n024}"
    $ show_sprites(("シルフィード 呆れ ポーズＢ", "サイト 悲しみ"))
    voice "ch6.4_il_005"
    il "Opponent?{#ch6_4_n025}"
    $ show_sprites(("シルフィード 呆れ ポーズＢ", "サイト ポーズＡ"))
    voice "ch6.4_s_016"
    s "Because, if it's basketball…{#ch6_4_n026}"
    $ show_sprites(("シルフィード ポーズＡ", "サイト ポーズＡ"))
    voice "ch6.4_il_006"
    il "???{#ch6_4_n027}"
    $ show_sprites(("シルフィード ポーズＡ", "サイト ポーズＡ 呆れ"))
    voice "ch6.4_s_017"
    s "???{#ch6_4_n028}"
    $ show_sprites(("シルフィード ポーズＡ", "サイト 平常 ポーズＡ"))
    voice "ch6.4_s_018"
    s "Um… Irukukuu, you like basketball, right?{#ch6_4_n029}"
    $ show_sprites(("シルフィード ポーズＢ 笑い", "サイト 平常 ポーズＡ"))
    voice "ch6.4_il_007"
    il "Yes, I love basketball.{#ch6_4_n030}"
    $ show_sprites(("シルフィード ポーズＢ 笑い", "サイト ポーズＡ 疑念"))
    s "…{#ch6_4_nv01}"
    $ show_sprites(("シルフィード ポーズＢ 笑い", "サイト 悲しみ"))
    th "What exactly does she like about basketball?{#ch6_4_t05}"
    $ choice_result = None
    menu:
        "Maybe it's the speed?{#ch6_4_c01}":
            $ choice_result = "speed"
        "Maybe the thrill of scoring?{#ch6_4_c02}":
            $ choice_result = "goal"
        "Maybe the team play?{#ch6_4_c03}":
            $ choice_result = "team"
    if choice_result == "speed":
        $ show_sprites(("シルフィード ポーズＢ 笑い", "サイト ポーズＢ 笑い"))
        voice "ch6.4_s_019"
        s "Is it because it's fast and energetic?{#ch6_4_n031}"
        $ show_sprites(("シルフィード ポーズＡ 呆れ", "サイト ポーズＢ 笑い"))
        voice "ch6.4_il_008"
        il "Fast? Basketball isn't fast at all.{#ch6_4_n032}"
        $ show_sprites(("シルフィード ポーズＡ 呆れ", "サイト ポーズＢ 悲しみ"))
        voice "ch6.4_s_020"
        s "Not fast? Just how amazing are you, Irukukuu?{#ch6_4_n033}"
        $ show_sprites(("シルフィード 悲しみ", "サイト ポーズＢ 悲しみ"))
        voice "ch6.4_il_009"
        il "Saito, you say strange things.{#ch6_4_n034}"
        $ show_sprites(("シルフィード 平常 ポーズＡ", "サイト ポーズＢ 悲しみ"))
        voice "ch6.4_il_010"
        il "The basketball doesn't move by itself, you know.{#ch6_4_n035}"
        $ update_sympathy(10, char_key="sylphid")
        $ tndl(-80)
        voice "ch6.4_il_011"
        il "If it doesn't move, it's neither fast nor slow. Kyuikyu!{#ch6_4_n036}"
    elif choice_result == "goal":
        $ show_sprites(("シルフィード 平常 ポーズＡ", "サイト ポーズＢ 笑い"))
        voice "ch6.4_s_021"
        s "Is it the rush of jumping up and slamming the ball into the hoop?{#ch6_4_n037}"
        $ show_sprites(("シルフィード 平常 ポーズＡ", "サイト ポーズＡ 笑い"))
        voice "ch6.4_s_022"
        s "Or that moment when the ball goes swoosh through the hoop—{#ch6_4_n038}"
        $ show_sprites(("シルフィード 平常", "サイト ポーズＡ 笑い"))
        $ update_sympathy(-10, char_key="sylphid")
        $ tndl(80)
        voice "ch6.4_il_012"
        il "I don't know about that. Besides, what's a goal?{#ch6_4_n039}"
        $ show_sprites(("シルフィード 平常", "サイト 平常 ポーズＡ"))
        voice "ch6.4_s_023"
        s "Eh… um…{#ch6_4_n040}"
        $ show_sprites(("シルフィード 平常", "サイト ポーズＡ 疑念"))
        th "She plays basketball but doesn't know what a goal is…{#ch6_4_t06}"
        $ show_sprites(("シルフィード ポーズＢ 笑い", "サイト ポーズＡ 疑念"))
        voice "ch6.4_il_013"
        il "I don't care about that ring. I just like the basketball.{#ch6_4_n041}"
        $ show_sprites(("シルフィード ポーズＢ 笑い", "サイト 呆れ ポーズＢ"))
        voice "ch6.4_s_024"
        s "???{#ch6_4_n042}"
    elif choice_result == "team":
        $ show_sprites(("シルフィード ポーズＢ 笑い", "サイト ポーズＢ 笑い"))
        voice "ch6.4_s_025"
        s "Is it the fun of passing and running around together as a team?{#ch6_4_n043}"
        $ show_sprites(("シルフィード 呆れ ポーズＢ", "サイト ポーズＢ 笑い"))
        voice "ch6.4_il_014"
        il "Team play? Kyu?{#ch6_4_n044}"
        $ show_sprites(("シルフィード 平常", "サイト ポーズＢ 笑い"))
        voice "ch6.4_il_015"
        il "Irukukuu is alone. Not a team.{#ch6_4_n045}"
        $ show_sprites(("シルフィード 平常", "サイト 平常 ポーズＢ"))
        voice "ch6.4_s_026"
        s "No, but basketball is that kind of sport…{#ch6_4_n046}"
        $ show_sprites(("シルフィード ポーズＡ 呆れ", "サイト 平常 ポーズＢ"))
        voice "ch6.4_il_016"
        il "Sport? What's that?{#ch6_4_n047}"
        $ show_sprites(("シルフィード ポーズＡ 呆れ", "サイト ポーズＡ 呆れ"))
        voice "ch6.4_s_027"
        s "You like basketball, right?{#ch6_4_n048}"
        $ show_sprites(("シルフィード 平常", "サイト ポーズＡ 呆れ"))
        voice "ch6.4_il_017"
        il "I love basketball. Kyuikyu!{#ch6_4_n049}"
    voice "ch6.4_s_028"
    s "Ah… no way, you mean… You don't like the sport called basketball — you like the basketball itself?{#ch6_4_n050}"
    $ show_sprites(("シルフィード 平常 ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch6.4_il_018"
    il "I don't really know, but I like how these little bumps feel in my hands.{#ch6_4_n051}"
    $ show_sprites(("シルフィード 平常 ポーズＢ", "サイト 呆れ ポーズＢ"))
    voice "ch6.4_s_029"
    s "I figured as much…{#ch6_4_n052}"
    $ show_sprites(("シルフィード 笑い", "サイト 呆れ ポーズＢ"))
    voice "ch6.4_il_019"
    il "The ''pon, pon'' sound is fun too. And the pattern when it rolls is interesting.{#ch6_4_n053}"
    $ show_sprites(("シルフィード 平常 ポーズＡ", "サイト 呆れ ポーズＢ"))
    voice "ch6.4_il_020"
    il "Won't you play with me too, Saito? Kyuikyu!{#ch6_4_n054}"
    $ show_sprites(("シルフィード 平常 ポーズＡ", "サイト ポーズＢ 悲しみ"))
    voice "ch6.4_s_030"
    s "Sorry… I'll pass.{#ch6_4_n055}"
    th "…Let's go somewhere else.{#ch6_4_t07}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Say Hello to the Student Council President!{#ch6_4_s02}") from _call_overlay_screen_70
    stop music
    play music bgm07
    $ fade_fx("flblack")
    $ show_sprites(("サイト 学生服 平常 ポーズＢ",))
    voice "ch6.4_s_031"
    s "Now, this should be… hmm?{#ch6_4_n056}"
    $ show_sprites(None)
    th "Whoa!? The atmosphere on this floor is completely different, isn't it?{#ch6_4_t08}"
    th "They're brimming with energy, working with dead-serious looks in their eyes!! Wh-what's going on?{#ch6_4_t09}"
    $ show_sprites(("タバサ 学生服 平常 ポーズＡ",))
    t "…{#ch6_4_nv02}"
    $ show_sprites(None)
    $ show_sprites(("タバサ",))
    $ show_sprites(("タバサ", "サイト 学生服 平常 ポーズＡ"))
    $ update_sympathy(10, char_key="tabitha")
    voice "ch6.4_s_032"
    s "Tabitha, you're in charge here, right?{#ch6_4_n057}"
    voice "ch6.4_t_001"
    t "Yes.{#ch6_4_n058}"
    $ show_sprites(("タバサ", "サイト 学生服 ポーズＢ"))
    voice "ch6.4_s_033"
    s "Somehow, the energy here is completely different from the other classes…{#ch6_4_n059}"
    $ show_sprites(("タバサ 学生服 ポーズＢ", "サイト 学生服 ポーズＢ"))
    voice "ch6.4_t_002"
    t "I devised something.{#ch6_4_n060}"
    voice "ch6.4_s_034"
    s "Like what?{#ch6_4_n061}"
    voice "ch6.4_t_003"
    t "I raised both efficiency and motivation.{#ch6_4_n062}"
    $ show_sprites(("タバサ 学生服 ポーズＢ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch6.4_s_035"
    s "Efficient and full of motivation, eh? How did you— Ah, I get it!{#ch6_4_n063}"
    $ choice_result = None
    menu:
        "With force{#ch6_4_c04}":
            $ choice_result = "power"
        "With charm{#ch6_4_c05}":
            $ choice_result = "charm"
        "With eloquence{#ch6_4_c06}":
            $ choice_result = "eloquence"
    if choice_result == "power":
        $ show_sprites(("タバサ 学生服 ポーズＢ", "サイト 学生服 ポーズＡ 怒り"))
        voice "ch6.4_s_036"
        s "Force, of course! No mercy for anyone who defies you — the fatal iron-fist punishment!{#ch6_4_n064}"
        $ show_sprites(("タバサ 疑念", "サイト 学生服 ポーズＡ 怒り"))
        $ update_sympathy(-10, char_key="tabitha")
        $ tndl(80)
        t "…{#ch6_4_nv03}"
        $ show_sprites(("タバサ 疑念", "サイト 疑念"))
        voice "ch6.4_s_037"
        s "I feel like you're looking at me with an incredibly cold stare…{#ch6_4_n065}"
        voice "ch6.4_t_004"
        t "It's not your imagination.{#ch6_4_n066}"
        $ show_sprites(("タバサ 疑念", "サイト 悲しみ"))
        voice "ch6.4_s_038"
        s "Ugh…{#ch6_4_n067}"
    elif choice_result == "charm":
        $ show_sprites(("タバサ 疑念", "サイト 学生服 照れ ポーズＡ"))
        voice "ch6.4_s_039"
        s "I put on a smile dripping with charm — ''Please work for me, won't you?♪''{#ch6_4_n068}"
        $ show_sprites(("タバサ 疑念", "サイト 学生服 怒り ポーズＢ"))
        voice "ch6.4_s_040"
        s "Teary eyes looking up at you, hands clasped in a devastating ''please'' pose!{#ch6_4_n069}"
        $ show_sprites(("タバサ 疑念", "サイト 学生服 ポーズＡ 笑い"))
        voice "ch6.4_s_041"
        s "That's it! That'll get them moving! Heart and soul on fire, working like cart horses!{#ch6_4_n070}"
        $ show_sprites(("タバサ 悲しみ", "サイト 学生服 ポーズＡ 笑い"))
        $ update_sympathy(-20, char_key="tabitha")
        $ tndl(80)
        t "…{#ch6_4_nv04}"
        $ show_sprites(("タバサ 悲しみ", "サイト 疑念"))
        voice "ch6.4_s_042"
        s "Why are you looking at me with such pitiful eyes…?{#ch6_4_n071}"
        voice "ch6.4_t_005"
        t "It's not your imagination.{#ch6_4_n072}"
        $ show_sprites(("タバサ 悲しみ", "サイト 悲しみ"))
        voice "ch6.4_s_043"
        s "Ugh…{#ch6_4_n073}"
    elif choice_result == "eloquence":
        $ show_sprites(("タバサ 悲しみ", "サイト 平常 ポーズＢ"))
        voice "ch6.4_s_044"
        s "You got everyone fired up with that silver tongue of yours, didn't you!{#ch6_4_n074}"
        $ show_sprites(("タバサ 悲しみ", "サイト ポーズＢ 笑い"))
        voice "ch6.4_s_045"
        s "Yes — like a dictator who moved a nation with three inches of tongue, a flood of beautiful words pouring out like water down a board!{#ch6_4_n075}"
        $ show_sprites(("タバサ 呆れ ポーズＢ", "サイト ポーズＢ 笑い"))
        t "…{#ch6_4_nv05}"
        $ show_sprites(("タバサ 呆れ ポーズＢ", "サイト 平常 ポーズＢ"))
        voice "ch6.4_s_046"
        s "…Um, wrong?{#ch6_4_n076}"
        $ show_sprites(("タバサ ポーズＡ", "サイト 平常 ポーズＢ"))
        voice "ch6.4_t_006"
        t "Wrong.{#ch6_4_n077}"
        $ show_sprites(("タバサ ポーズＡ", "サイト 悲しみ"))
        voice "ch6.4_s_047"
        s "Ugh…{#ch6_4_n078}"
    voice "ch6.4_s_048"
    s "So what's your secret, really? You can spill it by now, can't you?{#ch6_4_n079}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト 悲しみ"))
    voice "ch6.4_t_007"
    t "Efficiency and motivation. I improved efficiency and raised motivation.{#ch6_4_n080}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch6.4_s_049"
    s "You make it sound so easy… If it were that simple, nobody would ever struggle.{#ch6_4_n081}"
    voice "ch6.4_t_008"
    t "Efficiency is the executive committee's job. Divide all the work properly so nobody is left idle.{#ch6_4_n082}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト 平常 ポーズＡ"))
    voice "ch6.4_s_050"
    s "I see.{#ch6_4_n083}"
    $ show_sprites(("タバサ 平常 ポーズＡ", "サイト 平常 ポーズＡ"))
    voice "ch6.4_t_009"
    t "For motivation, I split the same task into several groups and set them to work at once, competing.{#ch6_4_n084}"
    voice "ch6.4_t_010"
    t "The group that finishes its share first gets a cash prize right there on the spot.{#ch6_4_n085}"
    $ show_sprites(("タバサ 平常 ポーズＡ", "サイト ポーズＡ 呆れ"))
    voice "ch6.4_s_051"
    s "Hmm… I've heard of this method somewhere before.{#ch6_4_n086}"
    $ show_sprites(("タバサ 平常 ポーズＡ", "サイト 平常 ポーズＢ"))
    voice "ch6.4_s_052"
    s "Right — a biography I read back in elementary school. Toyotomi Hideyoshi, wasn't it? They say he made everyone compete to repair the castle walls.{#ch6_4_n087}"
    $ show_sprites(("タバサ 平常 ポーズＡ", "サイト ポーズＢ 笑い"))
    voice "ch6.4_s_053"
    s "You came up with the same idea as a great man — that's our Tabitha!{#ch6_4_n088}"
    $ show_sprites(("タバサ 平常 ポーズＡ", "サイト 呆れ ポーズＢ"))
    voice "ch6.4_s_054"
    s "…Wait, a cash prize? Do we even have that kind of budget?{#ch6_4_n089}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト 呆れ ポーズＢ"))
    voice "ch6.4_t_011"
    t "This.{#ch6_4_n090}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト 平常 ポーズＡ"))
    th "A card cut from cardboard, fairly elaborate — like an event ticket…?{#ch6_4_t10}"
    voice "ch6.4_t_012"
    t "After the festival ends, take these to the student council room and they'll exchange them for money.{#ch6_4_n091}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト 平常 ポーズＢ"))
    voice "ch6.4_s_055"
    s "Wow… that's amazing. I can't believe Louise actually approved that.{#ch6_4_n092}"
    $ show_sprites(("タバサ 平常 ポーズＡ", "サイト 平常 ポーズＢ"))
    voice "ch6.4_t_013"
    t "Retroactive approval.{#ch6_4_n093}"
    $ show_sprites(("タバサ 平常 ポーズＡ", "サイト ポーズＡ 怒り"))
    voice "ch6.4_s_056"
    s "Retroactive…? Hey, now!{#ch6_4_n094}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト ポーズＡ 怒り"))
    voice "ch6.4_t_014"
    t "With this, our class will be the first to build the very best thing, and I'll apply for a bigger budget on the strength of that record.{#ch6_4_n095}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト 平常 ポーズＡ"))
    voice "ch6.4_s_057"
    s "Isn't that walking a tightrope? Are you sure it'll work?{#ch6_4_n096}"
    voice "ch6.4_t_015"
    t "If it passes, good. Even if it doesn't, I've already taken measures, so there's no problem.{#ch6_4_n097}"
    $ show_sprites(("タバサ 平常 ポーズＢ", "サイト ポーズＡ 笑い"))
    voice "ch6.4_s_058"
    s "Can I ask what those measures are?{#ch6_4_n098}"
    $ show_sprites(("タバサ 平常 ポーズＡ", "サイト ポーズＡ 笑い"))
    voice "ch6.4_t_016"
    t "Secret.{#ch6_4_n099}"
    $ show_sprites(("タバサ ポーズＢ 笑い", "サイト ポーズＡ 笑い"))
    voice "ch6.4_t_017"
    t "If you hear it, you'll be an accomplice too. Is that all right?{#ch6_4_n100}"
    $ show_sprites(("タバサ ポーズＢ 笑い", "サイト 呆れ ポーズＢ"))
    voice "ch6.4_s_059"
    s "…Not okay! Well then.{#ch6_4_n101}"
    $ show_sprites(("タバサ ポーズＢ 笑い", "サイト ポーズＢ 疑念"))
    th "I just got a huge chill! Danger!{#ch6_4_t11}"
    th "…Tabitha is one person I must never make an enemy of.{#ch6_4_t12}"
    $ show_sprites(("タバサ ポーズＢ 笑い", "サイト 平常 ポーズＡ"))
    th "Now, where should I go next?{#ch6_4_t13}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump ch7
    return
