# RENPY_GAME/game/chapters/8/script-ch8_3.rpy
# Part 8_3: canonical JA source chapter_08_scenes0082-0097.txt lines 989-1569
# (scenes 0088-0091 up to `→ next scene 92`; 134 voices).
# EN base written from JA. JA/RU pairs live in tl/. Overlay K=89..92.
# PROVISIONAL by AGENTS §6: symbolic sprite tags from SET events (tagname +
# true flags except 出/消去/左/右/中/中央); symbolic BGM/SE/BG names, no invented tK.
# Menus: choice_result branches join at sel1_join_ch8_3_{1,2};
# 【移動】 targets call wrappers that play the destination scene (94-97 in 8_4)
# once and return; ch8_move_state marks the played scene so the main line skips it.
# End of part: jump ch8_4 (script-ch8_4.rpy is an explicit STUB to be replaced).

label ch8_3:

    call overlay_screen("title", "Classmates{#ch8_3_s01}") from _call_overlay_screen_89
    $ fade_fx("flblack", new_music="bgma19")
    th "That was close, but the bell saved me.{#ch8_3_t001}"
    th "For the story's sake, I should probably tell everyone what happened, but…{#ch8_3_t002}"
    th "If I told them my mind and Louise's had switched, my big sister would seriously lose her temper.{#ch8_3_t003}"
    th "And she probably won't separate the Louise in the book from the Louise here…{#ch8_3_t004}"
    th "Well, I guess that's family kindness for you…{#ch8_3_t005}"
    th "And then classes began—{#ch8_3_t006}"
    th "Nothing much went wrong during class.{#ch8_3_t007}"
    th "The breaks between classes were easier than the morning had been.{#ch8_3_t008}"
    th "Everyone seemed to think Louise and I had had a fight.{#ch8_3_t009}"
    th "That worked out fine for us.{#ch8_3_t010}"
    th "Except there was a problem.{#ch8_3_t011}"
    th "A huge, enormous, downright fatal and dangerous problem.{#ch8_3_t012}"
    th "At first, neither Louise nor I noticed.{#ch8_3_t013}"
    th "But by the end of the first class there were signs.{#ch8_3_t014}"
    th "And by the end of the next one, we were hit with a clear, undeniable awareness.{#ch8_3_t015}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    play music bgma17
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ"))
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "サイト 学生服 平常 ポーズＢ"))
    voice "ch8.3_l_001"
    l "Louise… Saito. Just a sec.{#ch8_3_n001}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "サイト ポーズＡ 呆れ"))
    voice "ch8.3_s_001"
    s "Wh-what is it?{#ch8_3_n002}"
    th "Whispering in a corner of the classroom.{#ch8_3_t016}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch8.3_l_002"
    l "You don't want to go to the bathroom?{#ch8_3_n003}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 呆れ ポーズＢ"))
    voice "ch8.3_s_002"
    s "So you're the same, too?{#ch8_3_n004}"
    voice "ch8.3_l_003"
    l "Of course I am. It's been since this morning.{#ch8_3_n005}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 怒り"))
    voice "ch8.3_s_003"
    s "What are we supposed to do?!{#ch8_3_n006}"
    $ show_sprites(("ルイズ 悲しみ", "サイト 怒り"))
    voice "ch8.3_l_004"
    l "What do you mean—we have to go, don't we?{#ch8_3_n007}"
    $ show_sprites(("ルイズ 悲しみ", "サイト ポーズＡ"))
    voice "ch8.3_s_004"
    s "If you go, I'll kill you.{#ch8_3_n008}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト ポーズＡ"))
    voice "ch8.3_l_005"
    l "No way!{#ch8_3_n009}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト ポーズＢ"))
    voice "ch8.3_s_005"
    s "No way! Not a chance!{#ch8_3_n010}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＢ"))
    voice "ch8.3_l_006"
    l "What about you? What are you going to do?{#ch8_3_n011}"
    voice "ch8.3_l_007"
    l "It's about time you hit your limit, isn't it?{#ch8_3_n012}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＡ 呆れ"))
    voice "ch8.3_s_006"
    s "No, I'm not.{#ch8_3_n013}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch8.3_l_008"
    l "No, I can't—it's a bodily function. There's no holding it.{#ch8_3_n014}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 怒り"))
    voice "ch8.3_s_007"
    s "I don't want to, and that's final. Absolutely not.{#ch8_3_n015}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 怒り ポーズＢ"))
    voice "ch8.3_s_008"
    s "I'd rather die than let anyone see me in a place like this! I'd sooner wet myself!{#ch8_3_n016}"
    $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト 怒り ポーズＢ"))
    voice "ch8.3_l_009"
    l "Wait, please—don't do it in this body!{#ch8_3_n017}"
    $ fade_fx("flblack")
    th "…\n…\n…{#ch8_3_t017}"
    $ fade_fx("flblack")
    th "Naturally, the longer it went on, the worse it got…{#ch8_3_t018}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ"))
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "カトレア 学生服 ポーズＡ 悲しみ"))
    voice "ch8.3_l_010"
    l "Ugh… ah… uuugh…!{#ch8_3_n018}"
    voice "ch8.3_c_001"
    c "Louise, what's wrong?!{#ch8_3_n019}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ"))
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "エレオノール 学生服 平常 ポーズＢ"))
    voice "ch8.3_e_001"
    e "You look pale. Let's go to the infirmary.{#ch8_3_n020}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "エレオノール 学生服 平常 ポーズＢ"))
    voice "ch8.3_l_011"
    l "N-no, it's not that… It's just…{#ch8_3_n021}"
    th "No good—if I stand up, it'll get even worse, unbearable, impossible…!{#ch8_3_t019}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ"))
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "カトレア ポーズＢ 笑い"))
    voice "ch8.3_c_002"
    c "Oh my, I see.{#ch8_3_n022}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ"))
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "エレオノール ポーズＡ 呆れ"))
    voice "ch8.3_e_002"
    e "Really… why torture yourself like this?{#ch8_3_n023}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "エレオノール ポーズＡ 呆れ"))
    voice "ch8.3_l_012"
    l "Eh… eh?{#ch8_3_n024}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ"))
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "カトレア"))
    voice "ch8.3_c_003"
    c "If you fidget like that, it's obvious.{#ch8_3_n025}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ"))
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "エレオノール ポーズＡ"))
    voice "ch8.3_e_003"
    e "It's the bathroom, isn't it? Then let's go.{#ch8_3_n026}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "エレオノール ポーズＡ"))
    voice "ch8.3_l_013"
    l "Go…?{#ch8_3_n027}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "エレオノール ポーズＢ"))
    voice "ch8.3_e_004"
    e "I'll go with you. What a hopeless child.{#ch8_3_n028}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ"))
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "カトレア ポーズＢ 悲しみ"))
    voice "ch8.3_c_004"
    c "You don't want to come with us?{#ch8_3_n029}"
    $ show_sprites(("ルイズ 照れ", "カトレア ポーズＢ 悲しみ"))
    voice "ch8.3_l_014"
    l "That's not… I mean, it's not that…{#ch8_3_n030}"
    $ show_sprites(None)
    $ show_sprites(("エレオノール"))
    $ show_sprites(("エレオノール", "サイト ポーズＡ 怒り"))
    voice "ch8.3_s_009"
    s "Hey—wait!{#ch8_3_n031}"
    $ show_sprites(("エレオノール 平常 ポーズＡ", "サイト ポーズＡ 怒り"))
    voice "ch8.3_e_005"
    e "What?{#ch8_3_n032}"
    $ show_sprites(("エレオノール 平常 ポーズＡ", "サイト 平常"))
    voice "ch8.3_s_010"
    s "N-no, it's just… I was wondering where you were taking Louise…{#ch8_3_n033}"
    $ show_sprites(("エレオノール 呆れ ポーズＢ", "サイト 平常"))
    voice "ch8.3_e_006"
    e "Do you have business in the girls' bathroom?{#ch8_3_n034}"
    $ show_sprites(("エレオノール 呆れ ポーズＢ", "サイト 呆れ ポーズＢ"))
    voice "ch8.3_s_011"
    s "N-no, that's not…{#ch8_3_n035}"
    $ show_sprites(("エレオノール 呆れ ポーズＢ"))
    $ show_sprites(("エレオノール 呆れ ポーズＢ", "カトレア 平常 ポーズＡ"))
    voice "ch8.3_c_005"
    c "Well then, Louise, let's go.{#ch8_3_n036}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ ポーズＡ 悲しみ"))
    th "…Sorry, Louise! I can't refuse when your sisters treat me like this!{#ch8_3_t020}"
    th "Believe me, I don't want to disobey you!{#ch8_3_t021}"
    $ show_sprites(("ルイズ ポーズＢ"))
    th "So in return, you can use my body to go to the bathroom, too!{#ch8_3_t022}"
    $ show_sprites(("ルイズ 照れ"))
    th "But wait—I'm in Louise's body right now… The girls' bathroom… forbidden territory…{#ch8_3_t023}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ"))
    $ show_sprites(("ルイズ", "カトレア ポーズＢ 悲しみ"))
    voice "ch8.3_c_006"
    c "My, your face is all red.{#ch8_3_n037}"
    $ show_sprites(("カトレア ポーズＢ 悲しみ"))
    $ show_sprites(("カトレア ポーズＢ 悲しみ", "エレオノール 平常 ポーズＡ"))
    voice "ch8.3_e_007"
    e "You're at your limit, aren't you? Let's hurry.{#ch8_3_n038}"
    $ show_sprites(None)
    $ show_sprites(("サイト ポーズＡ 怒り"))
    voice "ch8.3_s_012"
    s "Traitor——!!{#ch8_3_n039}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Classmates{#ch8_3_s02}") from _call_overlay_screen_90
    $ fade_fx("flblack", new_music="bgma11")
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ"))
    voice "ch8.3_l_015"
    l "Ugh…{#ch8_3_n040}"
    th "It's over… in more ways than one. My body feels amazing, though—{#ch8_3_t024}"
    $ show_sprites(("ルイズ 学生服 照れ ポーズＢ"))
    th "That was something… shocking in more ways than one.{#ch8_3_t025}"
    $ show_sprites(("ルイズ 学生服 呆れ ポーズＢ"))
    th "I wonder if Louise took care of my body properly.{#ch8_3_t026}"
    th "Which is worse—having something missing, or having something extra?{#ch8_3_t027}"
    $ show_sprites(("ルイズ 学生服 照れ ポーズＢ"))
    voice "ch8.3_l_016"
    l "Ugh…{#ch8_3_n041}"
    th "N-no, I'm not going to think about that anymore!{#ch8_3_t028}"
    th "The bathroom alone was shocking enough—any more and I'll fall apart!{#ch8_3_t029}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ"))
    voice "ch8.3_l_017"
    l "…Let's change the subject.{#ch8_3_n042}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    # S11: the map is a side trip to one of scenes 94-97 (part 8_4). The chosen
    # scene is played by call and then skipped on the continuation main line,
    # so it is heard exactly once per playthrough.
    $ ch8_move_state = None
    $ sprite_choice([
        {"char": "saito", "text": "Hallway{#ch8_3_m01}", "target": "hallway_ch8_3"},
        {"char": "saito", "text": "Student Council Room{#ch8_3_m02}", "target": "council_room_ch8_3"},
        {"char": "saito", "text": "Classroom{#ch8_3_m03}", "target": "classroom_ch8_3"},
        {"char": "saito", "text": "Roof{#ch8_3_m04}", "target": "rooftop_ch8_3"}
        ])
    call overlay_screen("title", "Classmates{#ch8_3_s03}") from _call_overlay_screen_91
    $ fade_fx("flblack", new_music="bgmb14")
    stop sound
    play sound seb07
    th "Classes are finally over…{#ch8_3_t030}"
    $ show_sprites(("サイト 学生服 ポーズＡ 呆れ"))
    voice "ch8.3_s_013"
    s "Finally.{#ch8_3_n043}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ"))
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "サイト"))
    voice "ch8.3_l_018"
    l "Ah… I'm exhausted.{#ch8_3_n044}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "サイト ポーズＢ"))
    voice "ch8.3_s_014"
    s "Me too…{#ch8_3_n045}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＢ"))
    voice "ch8.3_l_019"
    l "I'm getting used to this way of speaking, too.{#ch8_3_n046}"
    voice "ch8.3_s_015"
    s "Same here… Though I guess it's kind of fun.{#ch8_3_n047}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＢ"))
    voice "ch8.3_l_020"
    l "People get used to things amazingly fast, don't they?{#ch8_3_n048}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト 悲しみ"))
    voice "ch8.3_s_016"
    s "Yeah.{#ch8_3_n049}"
    $ show_sprites(("ルイズ 悲しみ", "サイト 悲しみ"))
    voice "ch8.3_l_021"
    l "I'm starting to feel like we can somehow manage like this… and that scares me.{#ch8_3_n050}"
    $ show_sprites(("ルイズ 悲しみ", "サイト ポーズＡ 怒り"))
    voice "ch8.3_s_017"
    s "Stop it! Don't joke about that!{#ch8_3_n051}"
    $ show_sprites(("ルイズ ポーズＡ", "サイト ポーズＡ 怒り"))
    voice "ch8.3_l_022"
    l "Right… it's no joke, is it…{#ch8_3_n052}"
    th "What if we never change back?!{#ch8_3_t031}"
    $ show_sprites(("ルイズ ポーズＡ", "サイト ポーズＢ 悲しみ"))
    voice "ch8.3_s_018"
    s "Hey, Saito… Just suppose, suppose…{#ch8_3_n053}"
    voice "ch8.3_s_019"
    s "If we're still like this tomorrow… what would we do?{#ch8_3_n054}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "サイト ポーズＢ 悲しみ"))
    voice "ch8.3_l_023"
    l "You were thinking the same thing… Right… if we can't change back…{#ch8_3_n055}"
    $ choice_result = None
    menu:
        "…I don't know{#ch8_3_c01}":
            $ choice_result = "unsure"
        "Let's give up{#ch8_3_c02}":
            $ choice_result = "giveup"
        "Let's get married{#ch8_3_c03}":
            $ choice_result = "marry"
    if choice_result == "unsure":
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＢ 悲しみ"))
        voice "ch8.3_l_024"
        l "Honestly… I don't know. I haven't the faintest idea what to do.{#ch8_3_n056}"
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＡ 悲しみ"))
        voice "ch8.3_s_020"
        s "Yeah. I'm the same.{#ch8_3_n057}"
        jump sel1_join_ch8_3_1
    elif choice_result == "giveup":
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＡ 悲しみ"))
        voice "ch8.3_l_025"
        l "There's nothing for it but to give up, isn't there?{#ch8_3_n058}"
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＡ 怒り"))
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        voice "ch8.3_s_021"
        s "No way!{#ch8_3_n059}"
        $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト ポーズＡ 怒り"))
        voice "ch8.3_l_026"
        l "If we can't change back, that's what'll happen naturally, won't it?{#ch8_3_n060}"
        $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 呆れ ポーズＢ"))
        voice "ch8.3_s_022"
        s "I know, but…!{#ch8_3_n061}"
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト 呆れ ポーズＢ"))
        voice "ch8.3_l_027"
        l "We can't hide it completely, so I'll tell the few people who'll believe us.{#ch8_3_n062}"
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＡ 悲しみ"))
        voice "ch8.3_s_023"
        s "…Is that the only… way…?{#ch8_3_n063}"
        th "You're so upset your way of speaking slipped back to normal, didn't it?{#ch8_3_t032}"
        th "…Wait, I'm the one ending up sounding like Louise.{#ch8_3_t033}"
        jump sel1_join_ch8_3_1
    else:
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＡ 悲しみ"))
        voice "ch8.3_l_028"
        l "If it comes to that, we'll have to make a decision.{#ch8_3_n064}"
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＡ 悲しみ"))
        voice "ch8.3_s_024"
        s "A decision? About what?{#ch8_3_n065}"
        $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト ポーズＡ 悲しみ"))
        voice "ch8.3_l_029"
        l "We'll have to get married, I guess.{#ch8_3_n066}"
        $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト 照れ"))
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        voice "ch8.3_s_025"
        s "Pff! Heh heh heh, married!?{#ch8_3_n067}"
        th "Oh, she's blushing.{#ch8_3_t034}"
        th "Seeing your own face go red is strange—ugh, I look ridiculous!{#ch8_3_t035}"
        $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト 怒り ポーズＢ"))
        voice "ch8.3_s_026"
        s "What's that supposed to mean! What do you mean, married?!{#ch8_3_n068}"
        voice "ch8.3_s_027"
        s "Why do we have to get married, me and you?!{#ch8_3_n069}"
        voice "ch8.3_s_028"
        s "Why! How come! Explain yourself!{#ch8_3_n070}"
        $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト 怒り ポーズＢ"))
        voice "ch8.3_l_030"
        l "Wait, Louise, calm down!{#ch8_3_n071}"
        $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト ポーズＡ 怒り"))
        voice "ch8.3_s_029"
        s "I'm calm!{#ch8_3_n072}"
        th "She's so upset she's slipped back into her usual way of talking, too!{#ch8_3_t036}"
        $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト ポーズＡ 怒り"))
        voice "ch8.3_l_031"
        l "All right, listen carefully.{#ch8_3_n073}"
        voice "ch8.3_l_032"
        l "I don't know everything about you, Louise.{#ch8_3_n074}"
        $ show_sprites(("ルイズ ポーズＡ", "サイト ポーズＡ 怒り"))
        voice "ch8.3_l_033"
        l "And you don't know everything about me.{#ch8_3_n075}"
        $ show_sprites(("ルイズ ポーズＡ", "サイト 呆れ ポーズＢ"))
        voice "ch8.3_s_030"
        s "Obviously.{#ch8_3_n076}"
        voice "ch8.3_l_034"
        l "So as long as we're swapped, we'll both make mistakes and show our flaws.{#ch8_3_n077}"
        $ show_sprites(("ルイズ ポーズＡ", "サイト 呆れ ポーズＢ"))
        voice "ch8.3_l_035"
        l "But if we're always together, I think we could cover for each other in almost everything.{#ch8_3_n078}"
        $ show_sprites(("ルイズ ポーズＡ", "サイト ポーズＡ 悲しみ"))
        voice "ch8.3_s_031"
        s "Th-that's true, but…{#ch8_3_n079}"
        $ show_sprites(("ルイズ 悲しみ", "サイト ポーズＡ 悲しみ"))
        voice "ch8.3_l_036"
        l "If we can't change back, we'll be together for the rest of our lives.{#ch8_3_n080}"
        $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト ポーズＡ 悲しみ"))
        voice "ch8.3_l_037"
        l "Which is basically the same as marriage, right?{#ch8_3_n081}"
        $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト 照れ ポーズＢ"))
        voice "ch8.3_s_032"
        s "Y-yes, I know that!{#ch8_3_n082}"
        $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト 照れ ポーズＡ"))
        voice "ch8.3_s_033"
        s "…If you really want it that badly, I suppose I could say yes.{#ch8_3_n083}"
        $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト ポーズＡ 怒り"))
        voice "ch8.3_s_034"
        s "Don't get me wrong! It's to protect my own reputation!{#ch8_3_n084}"
        $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト 照れ ポーズＢ"))
        voice "ch8.3_s_035"
        s "Ugh, this isn't about being happy or anything like that!{#ch8_3_n085}"
        $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト 照れ ポーズＢ"))
        voice "ch8.3_l_038"
        l "No need to dwell on that now, is there?{#ch8_3_n086}"
        $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＡ 怒り"))
        voice "ch8.3_s_036"
        s "It is important!{#ch8_3_n087}"
        $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト ポーズＡ 怒り"))
        voice "ch8.3_l_039"
        l "Don't press me with my own face!{#ch8_3_n088}"
        $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト ポーズＢ"))
        voice "ch8.3_s_037"
        s "And you stop being vulgar with my face!{#ch8_3_n089}"
        $ show_sprites(("ルイズ 悲しみ", "サイト ポーズＢ"))
        voice "ch8.3_l_040"
        l "……{#ch8_3_n090}"
        $ show_sprites(("ルイズ 悲しみ", "サイト ポーズＡ 悲しみ"))
        voice "ch8.3_s_038"
        s "Phew, phew, phew…{#ch8_3_n091}"
label sel1_join_ch8_3_1:
    $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.3_l_041"
    l "…Anyway, let's head home for today.{#ch8_3_n092}"
    $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト 呆れ ポーズＢ"))
    voice "ch8.3_s_039"
    s "Yes.{#ch8_3_n093}"
    $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト ポーズＡ 悲しみ"))
    s "……{#ch8_3_n094}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.3_l_042"
    l "What's wrong?{#ch8_3_n095}"
    voice "ch8.3_s_040"
    s "…Your hand.{#ch8_3_n096}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.3_l_043"
    l "Hand?{#ch8_3_n097}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト ポーズＢ"))
    voice "ch8.3_s_041"
    s "Hold it.{#ch8_3_n098}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＢ"))
    voice "ch8.3_l_044"
    l "…Oh.{#ch8_3_n099}"
    th "Not a small hand in mine—my small hand is gripping a large one.{#ch8_3_t037}"
    th "Louise's hands are so tiny, come to think of it. Compared to them, I'm not that big—but my hand feels enormous.{#ch8_3_t038}"
    th "So this is what men look like to girls, huh.{#ch8_3_t039}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＢ 悲しみ"))
    voice "ch8.3_s_042"
    s "…So this is what I look like from a man's point of view.{#ch8_3_n100}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "サイト ポーズＢ 悲しみ"))
    voice "ch8.3_l_045"
    l "I was thinking the same thing.{#ch8_3_n101}"
    voice "ch8.3_s_043"
    s "I see…{#ch8_3_n102}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.3_s_044"
    s "…Saito. I don't ever want to be a boy again.{#ch8_3_n103}"
    voice "ch8.3_s_045"
    s "I'm tall and strong, but I want to be my real self after all.{#ch8_3_n104}"
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.3_l_046"
    l "Me too.{#ch8_3_n105}"
    voice "ch8.3_l_047"
    l "This body is small and soft, and really cute…{#ch8_3_n106}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.3_l_048"
    l "Honestly, I don't look all that cool from the outside either—it's a little complicated.{#ch8_3_n107}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.3_l_049"
    l "Still, I'd rather have my own body.{#ch8_3_n108}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＢ"))
    voice "ch8.3_s_046"
    s "Yes…{#ch8_3_n109}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.3_s_047"
    s "I want to change back.{#ch8_3_n110}"
    $ show_sprites(("ルイズ ポーズＢ 笑い", "サイト ポーズＡ 悲しみ"))
    voice "ch8.3_l_050"
    l "Let's.{#ch8_3_n111}"
    $ show_sprites(("ルイズ ポーズＢ 笑い", "サイト ポーズＢ"))
    voice "ch8.3_s_048"
    s "Saito…{#ch8_3_n112}"
    th "The hand holding mine tightened.{#ch8_3_t040}"
    $ show_sprites(("ルイズ ポーズＢ 笑い", "サイト 照れ"))
    voice "ch8.3_s_049"
    s "A-ah, this is just to cheer you up! There's no deep meaning or anything, all right?!{#ch8_3_n113}"
    $ show_sprites(("ルイズ ポーズＡ 笑い", "サイト 照れ"))
    voice "ch8.3_l_051"
    l "I know.{#ch8_3_n114}"
    th "I gripped my own hand firmly with Louise's small one…{#ch8_3_t041}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Classmates{#ch8_3_s04}") from _call_overlay_screen_92
    $ fade_fx("flblack", new_music="bgma03")
    th "And then—the next morning.{#ch8_3_t042}"
    th "I'd half hoped that waking up would find us back to normal.{#ch8_3_t043}"
    voice "ch8.3_l_052"
    l "Still… not back… huh.{#ch8_3_n115}"
    th "I looked at my hand. No matter how I looked at it, it was Louise's hand.{#ch8_3_t044}"
    th "I hurried to call Louise.{#ch8_3_t045}"
    $ fade_fx("flblack")
    th "…\n…\n…{#ch8_3_t046}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ"))
    th "We came back to the place. If this experiment fails too…{#ch8_3_t047}"
    $ show_sprites(("ルイズ 悲しみ"))
    th "What will become of Louise and me…? I'm starting to get worried.{#ch8_3_t048}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ"))
    $ show_sprites(("ルイズ", "サイト 学生服 ポーズＢ 悲しみ"))
    voice "ch8.3_s_050"
    s "We slept, and we still didn't change back.{#ch8_3_n116}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 学生服 ポーズＢ 悲しみ"))
    voice "ch8.3_l_053"
    l "So all that's left is this, huh…{#ch8_3_n117}"
    th "Bump into each other again, at the same time and in the same place!{#ch8_3_t049}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 呆れ"))
    voice "ch8.3_s_051"
    s "Yes.{#ch8_3_n118}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.3_s_052"
    s "If this fails, we'll really have to think carefully about what to do next.{#ch8_3_n119}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.3_l_054"
    l "Right. Let's do it.{#ch8_3_n120}"
    voice "ch8.3_s_053"
    s "Yes…{#ch8_3_n121}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＢ 悲しみ"))
    voice "ch8.3_s_054"
    s "Hey, Saito.{#ch8_3_n122}"
    voice "ch8.3_s_055"
    s "Are you sure this plan is really all right?{#ch8_3_n123}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＢ 悲しみ"))
    voice "ch8.3_l_055"
    l "Well…{#ch8_3_n124}"
    $ choice_result = None
    menu:
        "I don't know{#ch8_3_c04}":
            $ choice_result = "unsure"
        "Let's try it{#ch8_3_c05}":
            $ choice_result = "try"
        "Of course it's fine!{#ch8_3_c06}":
            $ choice_result = "sure"
    if choice_result == "unsure":
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＢ 悲しみ"))
        voice "ch8.3_l_056"
        l "I don't know either.{#ch8_3_n125}"
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＡ 悲しみ"))
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        voice "ch8.3_s_056"
        s "Right…{#ch8_3_n126}"
        jump sel1_join_ch8_3_2
    elif choice_result == "try":
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＡ 悲しみ"))
        voice "ch8.3_l_057"
        l "You never know until you try.{#ch8_3_n127}"
        voice "ch8.3_l_058"
        l "Then let's just try it, first and foremost!{#ch8_3_n128}"
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト 平常 ポーズＡ"))
        voice "ch8.3_s_057"
        s "I suppose so…{#ch8_3_n129}"
        jump sel1_join_ch8_3_2
    else:
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト 平常 ポーズＡ"))
        voice "ch8.3_l_059"
        l "Of course it's fine!{#ch8_3_n130}"
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト 平常 ポーズＡ"))
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        voice "ch8.3_s_058"
        s "…Thank you. It's reassuring to hear you say that.{#ch8_3_n131}"
label sel1_join_ch8_3_2:
    $ show_sprites(("ルイズ 笑い", "サイト 平常 ポーズＡ"))
    voice "ch8.3_l_060"
    l "Come on—if we dawdle we'll run out of time. Get ready, let's do it!{#ch8_3_n132}"
    $ show_sprites(("ルイズ 笑い", "サイト 呆れ"))
    voice "ch8.3_s_059"
    s "…Stop talking like that.{#ch8_3_n133}"
    th "The plan was simple—just as yesterday, I'd charge from one side and Louise from the other.{#ch8_3_t050}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト 呆れ"))
    voice "ch8.3_l_061"
    l "All right, here we go!{#ch8_3_n134}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト 怒り ポーズＢ"))
    voice "ch8.3_s_060"
    s "I told you to stop talking like that!{#ch8_3_n135}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump ch8_4

    return

# S11: 【移動】 destinations (scenes 94-97) live in part 8_4. Each sprite_choice
# target sets the state, calls a wrapper that plays the real scene, and returns.
# The wrapper marks the scene done ("doneN"); scene starts in 8_4 skip the
# already-played scene on the main line, so no voice is heard twice.
label hallway_ch8_3:
    # 【移動】廊下 → scene 94 (scene94_ch8_4, first voice ch8.4_l_026)
    $ ch8_move_state = 0
    call ch8_move_00 from _call_ch8_3_move_00
    return

label council_room_ch8_3:
    # 【移動】生徒会室 → scene 95 (sel1_join_ch8_4_1, first voice ch8.4_e_001)
    $ ch8_move_state = 1
    call ch8_move_01 from _call_ch8_3_move_01
    return

label classroom_ch8_3:
    # 【移動】教室 → scene 96 (sel1_join_ch8_4_2, first voice ch8.4_c_001)
    $ ch8_move_state = 2
    call ch8_move_02 from _call_ch8_3_move_02
    return

label rooftop_ch8_3:
    # 【移動】屋上 → scene 97 (sel1_join_ch8_4_3, first voice ch8.4_l_055)
    $ ch8_move_state = 3
    call ch8_move_03 from _call_ch8_3_move_03
    return

label ch8_move_00:
    call scene94_ch8_4 from _call_ch8_3_move_00_scene
    $ ch8_move_state = "done0"
    return

label ch8_move_01:
    call sel1_join_ch8_4_1 from _call_ch8_3_move_01_scene
    $ ch8_move_state = "done1"
    return

label ch8_move_02:
    call sel1_join_ch8_4_2 from _call_ch8_3_move_02_scene
    $ ch8_move_state = "done2"
    return

label ch8_move_03:
    call sel1_join_ch8_4_3 from _call_ch8_3_move_03_scene
    $ ch8_move_state = "done3"
    return

