# RENPY_GAME/game/chapters/11/script-ch11_4.rpy
# Part 11_4: canonical JA source chapter_11_scenes0126-0137.txt lines 1396-1812
# (scenes 0134-0137, 92 voices). EN base from JA; JA/RU pairs live in tl/.
# Overlay K=134..137. End of chapter: jump ch12 (stub lives in chapters/12).
# PROVISIONAL: sprite tags from source SET flags, symbolic BGM/BG/SE names;
# no invented tK. 【移動】 targets from ch11_2 call these scenes; flag guards
# make every scene play exactly once for any of the four map choices.
default ch11_move_state = None

label ch11_4:
label scene0134_ch11_4:
    if ch11_move_state == "done0":
        jump scene0135_ch11_4
    call overlay_screen("title", "The Princess Who Never Laughs{#ch11_4_s001}") from _call_overlay_screen_134
    $ fade_fx("flblack", new_music="bgm06")
    $ show_sprites("サイト 平常 ポーズＢ 貴族服")
    th "…Ah, there you are. It's Kirche.{#ch11_4_t001}"
    voice "ch11.4_s_001"
    s "Where did you go, anyway?{#ch11_4_n001}"
    $ show_sprites(None)
    $ show_sprites("キュルケ 平常 ポーズＢ 貴族服")
    $ show_sprites("サイト")
    voice "ch11.4_k_001"
    k "Ah, it's Darling. There wasn't as much to see here as I thought.{#ch11_4_n002}"
    $ show_sprites("サイト 呆れ")
    voice "ch11.4_s_002"
    s "Hey, now. We didn't come here to have fun.{#ch11_4_n003}"
    $ show_sprites("キュルケ ポーズＡ 呆れ")
    voice "ch11.4_k_002"
    k "What's wrong with that?{#ch11_4_n004}"
    $ show_sprites("キュルケ 笑い")
    voice "ch11.4_k_003"
    k "Next time, I want to go somewhere more fun than a place like this.{#ch11_4_n005}"
    $ show_sprites("キュルケ 平常 ポーズＢ")
    voice "ch11.4_k_004"
    k "That's it. Once we get the reward, why don't we go on a lovey-dovey trip, just the two of us?{#ch11_4_n006}"
    voice "ch11.4_s_003"
    s "Lovey-dovey?{#ch11_4_n007}"
    $ show_sprites("キュルケ ポーズＡ 呆れ")
    voice "ch11.4_k_005"
    k "Mm? Let's see…{#ch11_4_n008}"
    $ show_sprites("キュルケ ポーズＢ 笑い")
    voice "ch11.4_k_006"
    k "What sort of lovey-dovey stuff do you want to do, Darling?{#ch11_4_n009}"
    $ show_sprites("サイト 平常")
    voice "ch11.4_s_004"
    s "Eh? T-That's…{#ch11_4_n010}"
    $ choice_result = None
    menu:
        "A blazing-hot romance?{#ch11_4_c001}":
            $ choice_result = "c1"
        "A hot romance?{#ch11_4_c002}":
            $ choice_result = "c2"
        "A mild-fever romance?{#ch11_4_c003}":
            $ choice_result = "c3"

    if choice_result == "c1":
        $ show_sprites("サイト 平常 ポーズＡ")
        voice "ch11.4_s_005"
        s "A blazing-hot romance, huh? H-Haha…{#ch11_4_n011}"
        $ tndl(-60)
        $ show_sprites("キュルケ 照れ")
        voice "ch11.4_k_007"
        k "It lacks specifics, but you want a passionate relationship, do you? Ufufu.{#ch11_4_n012}"
        jump sel_join_0134_ch11_4

    if choice_result == "c2":
        $ show_sprites("サイト 平常 ポーズＡ")
        voice "ch11.4_s_006"
        s "Ah, a hot romance?{#ch11_4_n013}"
        $ tndl(-60)
        $ show_sprites("キュルケ 呆れ")
        voice "ch11.4_k_008"
        k "That's half-hearted. Wouldn't you rather have something even hotter?{#ch11_4_n014}"
        jump sel_join_0134_ch11_4

    else:
        $ show_sprites("サイト 平常 ポーズＡ")
        voice "ch11.4_s_007"
        s "A mild-fever romance?{#ch11_4_n015}"
        $ tndl(-60)
        $ show_sprites("キュルケ 笑い")
        voice "ch11.4_k_009"
        k "A mild fever, hmm? That's nice.{#ch11_4_n016}"
        $ show_sprites("キュルケ 平常")
        voice "ch11.4_k_010"
        k "Incidentally, my mild fever means my body temperature…{#ch11_4_n017}"
        $ show_sprites("サイト 笑い")
        voice "ch11.4_s_008"
        s "Hahahaha…{#ch11_4_n018}"

label sel_join_0134_ch11_4:
    $ show_sprites("キュルケ 笑い")
    voice "ch11.4_k_011"
    k "Ufufu. I'm looking forward to it.{#ch11_4_n019}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch11.4_s_009"
    s "D-Don't press up against me like that. Someone's going to see us.{#ch11_4_n020}"
    $ show_sprites("キュルケ 平常 ポーズＡ")
    voice "ch11.4_k_012"
    k "So what? Who cares if someone sees?{#ch11_4_n021}"
    $ show_sprites("サイト 呆れ")
    voice "ch11.4_s_010"
    s "A-Anyway, we have to get that reward. Right?{#ch11_4_n022}"
    $ show_sprites("キュルケ 呆れ")
    voice "ch11.4_k_013"
    k "Mm… Well, yes, I suppose.{#ch11_4_n023}"
    $ show_sprites("キュルケ 平常")
    voice "ch11.4_k_014"
    k "Then I'll go to the audience hall ahead of you. Bring everyone along, okay?{#ch11_4_n024}"
    $ show_sprites("サイト 平常")
    voice "ch11.4_s_011"
    s "Yeah, got it.{#ch11_4_n025}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

label scene0135_ch11_4:
    if ch11_move_state == 0:
        return
    if ch11_move_state == "done1":
        jump scene0136_ch11_4
    call overlay_screen("title", "The Princess Who Never Laughs{#ch11_4_s002}") from _call_overlay_screen_135
    $ fade_fx("flblack", new_music="bgm07")
    $ show_sprites("サイト 平常 ポーズＢ 貴族服")
    th "No one's here…{#ch11_4_t002}"
    $ show_sprites(None)
    $ show_sprites("タバサ 平常 ポーズＡ 貴族服")
    t "……{#ch11_4_n026}"
    th "No — there is someone!{#ch11_4_t003}"
    $ show_sprites(None)
    $ show_sprites("タバサ")
    $ show_sprites("サイト")
    voice "ch11.4_s_012"
    s "Hey, Tabitha. So you were here. Why did you come off on your own?{#ch11_4_n027}"
    $ show_sprites("タバサ ポーズＢ")
    $ update_sympathy(10, char_key="tabitha")
    voice "ch11.4_t_001"
    t "Because there was something I wanted to check.{#ch11_4_n028}"
    voice "ch11.4_s_013"
    s "Something you wanted to check?{#ch11_4_n029}"
    $ show_sprites("タバサ ポーズＡ")
    voice "ch11.4_t_002"
    t "More than that — I have something to show you.{#ch11_4_n030}"
    voice "ch11.4_t_003"
    t "A surefire way to make the princess laugh. A magic trick.{#ch11_4_n031}"
    voice "ch11.4_t_004"
    t "I saw the person at the next table doing it when I went for tea.{#ch11_4_n032}"
    $ show_sprites("サイト 呆れ")
    th "What's that? I'll hear her out for now.{#ch11_4_t004}"
    $ show_sprites("タバサ ポーズＢ")
    voice "ch11.4_t_005"
    t "Look at my thumb.{#ch11_4_n033}"
    voice "ch11.4_t_006"
    t "Like this… I hide it with my other hand…{#ch11_4_n034}"
    $ show_sprites("サイト 疑念")
    th "N-No way, surely not…!{#ch11_4_t005}"
    voice "ch11.4_t_007"
    t "And like this… my thumb comes loose.{#ch11_4_n035}"
    $ show_sprites("タバサ ポーズＡ")
    voice "ch11.4_t_008"
    t "It sticks back on… and comes off again. Minyon.{#ch11_4_n036}"
    $ show_sprites("タバサ ポーズＢ")
    $ show_sprites("サイト ポーズＡ")
    voice "ch11.4_s_014"
    s "……{#ch11_4_n037}"
    $ show_sprites("タバサ ポーズＡ")
    voice "ch11.4_t_009"
    t "Minyon.{#ch11_4_n038}"
    $ show_sprites("タバサ ポーズＢ")
    voice "ch11.4_t_010"
    t "Well? Is it funny?{#ch11_4_n039}"
    $ show_sprites("サイト 平常")
    th "…How am I supposed to answer that?{#ch11_4_t006}"
    $ choice_result = None
    menu:
        "Let's go to the audience hall instead{#ch11_4_c004}":
            $ choice_result = "c1"
        "Isn't there anything else?{#ch11_4_c005}":
            $ choice_result = "c2"
        "It's funny{#ch11_4_c006}":
            $ choice_result = "c3"

    if choice_result == "c1":
        $ show_sprites("サイト 笑い")
        voice "ch11.4_s_015"
        s "Let's go to the audience hall instead. We're just scouting it out today.{#ch11_4_n040}"
        jump sel_join_0135_ch11_4

    if choice_result == "c2":
        voice "ch11.4_s_016"
        s "Isn't there anything else?{#ch11_4_n041}"
        $ show_sprites("タバサ 悲しみ")
        $ update_sympathy(-10, char_key="tabitha")  # JA -?; events_full: f.like_tav-=10
        $ tndl(80)
        voice "ch11.4_t_011"
        t "So that means you didn't find it funny.{#ch11_4_n042}"
        $ show_sprites("サイト 悲しみ")
        voice "ch11.4_s_017"
        s "No, that's not what I meant… And don't write it down, either…{#ch11_4_n043}"
        $ show_sprites("サイト 平常")
        voice "ch11.4_s_018"
        s "Um… Anyway, let's go to the audience hall.{#ch11_4_n044}"
        jump sel_join_0135_ch11_4

    else:
        $ show_sprites("サイト 笑い")
        voice "ch11.4_s_019"
        s "It's funny. Ah, ahahahaha! That's our Tabitha, all right.{#ch11_4_n045}"
        $ show_sprites("タバサ 笑い")
        $ update_sympathy(10, char_key="tabitha")
        $ tndl(-80)
        voice "ch11.4_t_012"
        t "……Is that so.{#ch11_4_n046}"
        $ show_sprites("サイト 平常")
        voice "ch11.4_s_020"
        s "We'll decide later whether to show it. For now, let's go to the audience hall.{#ch11_4_n047}"

label sel_join_0135_ch11_4:
    $ show_sprites("タバサ 平常 ポーズＡ")
    voice "ch11.4_t_013"
    t "No. I have somewhere to go.{#ch11_4_n048}"
    $ show_sprites("サイト 呆れ")
    voice "ch11.4_s_021"
    s "H-Hey! Tabitha!{#ch11_4_n049}"
    $ show_sprites(None)
    $ show_sprites("サイト 平常")
    voice "ch11.4_s_022"
    s "And she's gone. What can you do…{#ch11_4_n050}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

label scene0136_ch11_4:
    if ch11_move_state == 1:
        return
    if ch11_move_state == "done2":
        jump scene0137_ch11_4
    call overlay_screen("title", "The Princess Who Never Laughs{#ch11_4_s003}") from _call_overlay_screen_136
    $ fade_fx("flblack", new_music="bgmb11")
    $ show_sprites("サイト 平常 ポーズＡ 貴族服")
    voice "ch11.4_e_001"
    e "Saito!{#ch11_4_n051}"
    $ show_sprites("サイト 悲しみ")
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ fade_fx("stage")
    voice "ch11.4_s_023"
    s "Eep!? Wh-Who's there!{#ch11_4_n052}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＢ 貴族服")
    $ show_sprites("サイト")
    $ update_sympathy(5, char_key="eleonore")
    voice "ch11.4_e_002"
    e "It is I.{#ch11_4_n053}"
    $ show_sprites("サイト 呆れ")
    voice "ch11.4_s_024"
    s "O-Oh, it's Sister. Please don't sneak up on me and call out like that.{#ch11_4_n054}"
    $ show_sprites("エレオノール 呆れ")
    voice "ch11.4_e_003"
    e "Honestly, you're hopeless! Can't you be a little more careful?{#ch11_4_n055}"
    $ show_sprites("サイト 平常")
    voice "ch11.4_s_025"
    s "Huh? What's come over you? I didn't do anything, did I?{#ch11_4_n056}"
    $ show_sprites("エレオノール ポーズＡ")
    voice "ch11.4_e_004"
    e "You did! It's about the laundry!{#ch11_4_n057}"
    $ show_sprites("サイト 呆れ")
    voice "ch11.4_s_026"
    s "Huh?{#ch11_4_n058}"
    $ show_sprites("エレオノール 怒り")
    voice "ch11.4_e_005"
    e "You! How exactly did you wash them?!{#ch11_4_n059}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch11.4_s_027"
    s "E-Erm…{#ch11_4_n060}"
    $ show_sprites("サイト 疑念")
    th "Did something go wrong with the laundry?{#ch11_4_t007}"
    $ choice_result = None
    menu:
        "The jacket?{#ch11_4_c007}":
            $ choice_result = "c1"
        "The underwear?{#ch11_4_c008}":
            $ choice_result = "c2"
        "Everything?{#ch11_4_c009}":
            $ choice_result = "c3"

    if choice_result == "c1":
        $ show_sprites("サイト 平常")
        voice "ch11.4_s_028"
        s "The jacket…?{#ch11_4_n061}"
        $ show_sprites("エレオノール 照れ")
        voice "ch11.4_e_006"
        e "Not the jacket. It's the underwear!{#ch11_4_n062}"
        $ show_sprites("エレオノール 怒り")
        voice "ch11.4_e_007"
        e "You washed it so roughly! Underwear should be pressed gently in the water — that's the basic rule!{#ch11_4_n063}"
        jump sel_join_0136_ch11_4

    if choice_result == "c2":
        $ show_sprites("サイト 平常")
        voice "ch11.4_s_029"
        s "Could you mean… the underwear?{#ch11_4_n064}"
        $ show_sprites("エレオノール 怒り ポーズＢ")
        $ update_sympathy(-10, char_key="eleonore")  # JA -?; events_full: f.like_ere-=10
        $ tndl(80)
        voice "ch11.4_e_008"
        e "Yes, exactly! You washed it so roughly! Underwear should be pressed gently — that's the basic rule, isn't it?!{#ch11_4_n065}"
        jump sel_join_0136_ch11_4

    else:
        $ show_sprites("サイト 平常")
        voice "ch11.4_s_030"
        s "Both top and bottom…?{#ch11_4_n066}"
        $ show_sprites("エレオノール 怒り ポーズＢ")
        $ update_sympathy(10, char_key="eleonore")
        $ tndl(-80)
        voice "ch11.4_e_009"
        e "Just the underwear. Of course rough washing ruins underwear, doesn't it?!{#ch11_4_n067}"

label sel_join_0136_ch11_4:
    $ show_sprites("サイト 呆れ")
    voice "ch11.4_s_031"
    s "I'm sorry. But why bring it up now…?{#ch11_4_n068}"
    $ show_sprites("エレオノール 呆れ ポーズＢ")
    voice "ch11.4_e_010"
    e "Because… the elastic snapped.{#ch11_4_n069}"
    $ show_sprites("サイト 平常")
    voice "ch11.4_s_032"
    s "…Elastic? D-Don't tell me it snapped and they were about to fall off…{#ch11_4_n070}"
    $ show_sprites("エレオノール 照れ")
    voice "ch11.4_e_011"
    e "Hah!{#ch11_4_n071}"
    $ hit_fx()  # JA SE seb24 (hit)
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    $ show_sprites("サイト 悲しみ")
    voice "ch11.4_s_033"
    s "Guh!{#ch11_4_n072}"
    $ show_sprites("サイト 呆れ")
    voice "ch11.4_s_034"
    s "Ow, ow, ow…{#ch11_4_n073}"
    $ show_sprites("エレオノール 呆れ")
    voice "ch11.4_e_012"
    e "Serves you right. I patched it up today, but try doing the same thing tomorrow and see…{#ch11_4_n074}"
    $ show_sprites("サイト 悲しみ")
    voice "ch11.4_s_035"
    s "Y-Yes… I'll be careful…{#ch11_4_n075}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

label scene0137_ch11_4:
    if ch11_move_state == 2:
        return
    if ch11_move_state == "done3":
        jump scene0137_end_ch11_4
    call overlay_screen("title", "The Princess Who Never Laughs{#ch11_4_s004}") from _call_overlay_screen_137
    $ fade_fx("flblack", new_music="bgm07")
    $ show_sprites("タバサ 平常 ポーズＡ 貴族服")
    th "In here… Hmm? Tabitha's here.{#ch11_4_t008}"
    $ show_sprites(None)
    $ show_sprites("タバサ")
    $ show_sprites("サイト 平常 ポーズＡ 貴族服")
    $ update_sympathy(10, char_key="tabitha")
    voice "ch11.4_s_036"
    s "Tabitha, what were you doing in the dining hall?{#ch11_4_n076}"
    t "……{#ch11_4_n077}"
    $ show_sprites("サイト 笑い")
    voice "ch11.4_s_037"
    s "Are you hungry, by any chance?{#ch11_4_n078}"
    voice "ch11.4_t_014"
    t "No…{#ch11_4_n079}"
    $ show_sprites("サイト 平常")
    voice "ch11.4_s_038"
    s "There's nothing shameful about being hungry, you know.{#ch11_4_n080}"
    $ show_sprites("タバサ ポーズＢ")
    voice "ch11.4_t_015"
    t "No…{#ch11_4_n081}"
    $ show_sprites("サイト 疑念")
    th "Mm. She's one stubborn girl.{#ch11_4_t009}"
    th "I want to get Tabitha to admit she's hungry, somehow.{#ch11_4_t010}"
    $ choice_result = None
    menu:
        "Are you really not hungry?{#ch11_4_c010}":
            $ choice_result = "c1"
        "Is there something you want to eat?{#ch11_4_c011}":
            $ choice_result = "c2"
        "Why did you come here?{#ch11_4_c012}":
            $ choice_result = "c3"

    if choice_result == "c1":
        $ show_sprites("サイト 笑い")
        voice "ch11.4_s_039"
        s "Are you really not hungry? If you are, I was going to treat you to dinner later.{#ch11_4_n082}"
        $ show_sprites("タバサ ポーズＡ")
        voice "ch11.4_t_016"
        t "I'm really not hungry. But I saw hazelnut grass being carried in here. That's why I came — I was curious.{#ch11_4_n083}"
        th "Tabitha's staring straight at me…{#ch11_4_t011}"
        th "Since she isn't lying, is she hinting that I should treat her later?{#ch11_4_t012}"
        jump sel_join_0137_ch11_4

    if choice_result == "c2":
        $ show_sprites("サイト 平常")
        voice "ch11.4_s_040"
        s "Is there something you want to eat?{#ch11_4_n084}"
        $ show_sprites("タバサ ポーズＢ")
        $ update_sympathy(-10, char_key="tabitha")  # JA -?; events_full: f.like_tav-=10
        $ tndl(80)
        voice "ch11.4_t_017"
        t "Yes.{#ch11_4_n085}"
        $ show_sprites("サイト 呆れ")
        voice "ch11.4_s_041"
        s "You're hungry after all, aren't you?{#ch11_4_n086}"
        $ show_sprites("タバサ ポーズＡ")
        voice "ch11.4_t_018"
        t "I saw a huge amount of hazelnut grass being carried in. I'm not hungry right now, but it's on my mind.{#ch11_4_n087}"
        $ show_sprites("サイト 平常")
        voice "ch11.4_s_042"
        s "I-I see…{#ch11_4_n088}"
        jump sel_join_0137_ch11_4

    else:
        $ show_sprites("サイト 呆れ")
        voice "ch11.4_s_043"
        s "Then why did you come here?{#ch11_4_n089}"
        $ show_sprites("タバサ ポーズＡ")
        $ update_sympathy(10, char_key="tabitha")
        $ tndl(-80)
        voice "ch11.4_t_019"
        t "I saw a huge amount of hazelnut grass being carried in. I'm not hungry, but it's on my mind.{#ch11_4_n090}"
        $ show_sprites("サイト 平常")
        voice "ch11.4_s_044"
        s "A-Ah, I get it now.{#ch11_4_n091}"

label sel_join_0137_ch11_4:
    $ show_sprites("サイト 平常")
    voice "ch11.4_s_045"
    s "Right. Once we're done meeting the princess, let's go get dinner.{#ch11_4_n092}"
    $ show_sprites("サイト 笑い")
    voice "ch11.4_s_046"
    s "Of course, I'm paying.{#ch11_4_n093}"
    th "Tabitha's stomach is bottomless, but if I make the princess laugh, the reward money comes in. Well, it'll be fine.{#ch11_4_t013}"
    $ show_sprites("タバサ ポーズＡ")
    voice "ch11.4_t_020"
    t "All right.{#ch11_4_n094}"
    $ show_sprites("サイト 平常")
    th "Well, if she's satisfied, I guess it's fine…{#ch11_4_t014}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

label scene0137_end_ch11_4:
    if ch11_move_state == 3:
        return

    jump ch12

