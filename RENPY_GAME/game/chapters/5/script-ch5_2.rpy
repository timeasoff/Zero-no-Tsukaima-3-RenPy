# RENPY_GAME/game/chapters/5/script-ch5_2.rpy
# Part 5_2: canonical JA source chapter_05_scenes0046-0057.txt lines 386-918
# (scenes 0048-0050, 140 voices: 74 Louise, 66 Saito). EN base from JA;
# JA/RU pairs live in tl/. Exact arguments: events_full scenes 0048-0050
# (events 1426-3336). Overlay K=49,50,51 (unique; prev max=48).
# BG/CG/SPRITE/BGM/SE/LAYER/VIBRATE: no proven id->asset mapping -> PROVISIONAL,
# not ported (see WORKFLOW/reports/ch5/2.md); title cards only.
# 移動 targets (BK2B_M00..M03 / scenes 54-57): PROVISIONAL local map labels,
# handed to 5_3/5_4. End of part: jump ch5_3.

label ch5_2:

    # JA line 387 / events_full 1433: title card (scene 0048)
    call overlay_screen("title", "The Magical Girl Is Very Busy{#ch5_2_s48}") from _call_overlay_screen_49
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgma03")
    voice "ch5.l_051"
    l "…To…ito….{#ch5_2_001}"
    voice "ch5.s_051"
    s "Mm… ………, ….{#ch5_2_002}"
    voice "ch5.l_052"
    l "…Saito!{#ch5_2_003}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 平常 ポーズＡ 貴族服",))
    voice "ch5.s_052"
    s "Guh…!{#ch5_2_004}"
    voice "ch5.l_053"
    l "Honestly, you finally woke up?{#ch5_2_005}"
    voice "ch5.s_053"
    s "Huh? Louise? Where… are we?{#ch5_2_006}"
    $ show_sprites(("ルイズ 呆れ",))
    voice "ch5.l_054"
    l "Still half asleep? I'm Louise, the magical girl. And you're my familiar — the dog.{#ch5_2_007}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_055"
    l "This is my room. Got it?{#ch5_2_008}"
    voice "ch5.s_054"
    s "Ah, right. I remember now.{#ch5_2_009}"
    th "Right, I slept alongside Louise yesterday, didn't I.{#ch5_2_t01}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_056"
    l "So, there's something I want to tell you, Saito.{#ch5_2_010}"
    voice "ch5.s_055"
    s "Um, what could it be? From that whip in your hand, I can pretty much guess.{#ch5_2_011}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_057"
    l "Hm? Go ahead, say it. I won't get angry.{#ch5_2_012}"
    voice "ch5.s_056"
    s "You really won't be angry?{#ch5_2_013}"
    $ show_sprites(("ルイズ ポーズＢ 笑い",))
    voice "ch5.l_058"
    l "Of course I won't.{#ch5_2_014}"
    voice "ch5.s_057"
    s "Eeeee…, something like 'a familiar should wake before its master'?{#ch5_2_015}"
    $ show_sprites(("ルイズ ポーズＡ 笑い",))
    voice "ch5.l_059"
    l "Ding, ding! Correct. You did know, didn't you.{#ch5_2_016}"
    voice "ch5.s_058"
    s "Well, we've known each other a long time. You'd think you'd know that much.{#ch5_2_017}"
    $ show_sprites(("ルイズ ポーズＡ 怒り",))
    voice "ch5.l_060"
    l "Then why didn't you get up?{#ch5_2_018}"
    voice "ch5.s_059"
    s "Huh? Are you angry?{#ch5_2_019}"
    $ show_sprites(("ルイズ ポーズＢ",))
    voice "ch5.l_061"
    l "Do I look angry to you? There must be something wrong with your eyes, too.{#ch5_2_020}"
    voice "ch5.s_060"
    s "But you just said you weren't angry!{#ch5_2_021}"
    voice "ch5.l_062"
    l "I said I wouldn't be angry even if you got the answer wrong.{#ch5_2_022}"
    voice "ch5.s_061"
    s "That's ridiculous!{#ch5_2_023}"
    $ fade_fx("flblack")
    voice "ch5.l_063"
    l "I'm saying you don't look sorry at all, you stupid dog!{#ch5_2_024}"
    voice "ch5.s_062"
    s "I'm sorrry!{#ch5_2_025}"
    stop sound
    play sound seb17
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    voice "ch5.l_064"
    l "Hmph. Stay like that and sleep a little longer.{#ch5_2_026}"
    th "　・　・　・{#ch5_2_t02}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ",))
    voice "ch5.l_065"
    l "Come on, how long are you going to lie there?{#ch5_2_027}"
    voice "ch5.s_063"
    s "Fweh! Oh, you're off to school?{#ch5_2_028}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ",))
    voice "ch5.l_066"
    l "I have to study, and after school I have to be a magical girl. It's so hard….{#ch5_2_029}"
    voice "ch5.s_064"
    s "Huh? But that clock says it's Sunday.{#ch5_2_030}"
    $ show_sprites(("ルイズ ポーズＡ 笑い",))
    voice "ch5.l_067"
    l "Huh? Oh, you're right. So there's no school today….{#ch5_2_031}"
    voice "ch5.s_065"
    s "Good grief. She's quite a clumsy magical girl.{#ch5_2_032}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_068"
    l "S-shut up! Fine, I'll become a magical girl and help the people in town.{#ch5_2_033}"
    voice "ch5.s_066"
    s "Yeah, yeah.{#ch5_2_034}"
    $ show_sprites(("ルイズ ポーズＢ 疑念",))
    voice "ch5.l_069"
    l "…{#ch5_2_035}"
    s "…{#ch5_2_036}"
    voice "ch5.l_070"
    l "…Hold on.{#ch5_2_037}"
    voice "ch5.s_067"
    s "Hmm? What's wrong?{#ch5_2_038}"
    $ show_sprites(("ルイズ ポーズＡ 疑念",))
    voice "ch5.l_071"
    l "Why are you looking at me like that?{#ch5_2_039}"
    voice "ch5.s_068"
    s "Don't ask me. Just hurry up and transform.{#ch5_2_040}"
    $ show_sprites(("ルイズ ポーズＡ 怒り",))
    voice "ch5.l_072"
    l "Then turn around!{#ch5_2_041}"
    stop sound
    $ hit_fx()
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    voice "ch5.s_069"
    s "Eeek?!{#ch5_2_042}"
    $ fade_fx("flblack")
    $ fade_fx("ERROR", type="cg")
    voice "ch5.s_070"
    s "Honestly, if you're a magical girl, you could use magic to change, at least.{#ch5_2_043}"
    voice "ch5.l_073"
    l "Shut up. Using magic on something like that would be a waste.{#ch5_2_044}"
    voice "ch5.s_071"
    s "Wow. She hasn't a shred of emotion, this magical girl.{#ch5_2_045}"
    voice "ch5.l_074"
    l "You complain about everything. There, you can turn around now.{#ch5_2_046}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    $ fade_fx("ev32", type="cg")
    $ dissolve_fx("ev32a", type="cg", new_music="bgmb05")
    $ flash_fx("flwhite", duration=1)
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.s_072"
    s "Yeah, yeah. Whoa, what are you wearing?!{#ch5_2_047}"
    $ show_sprites(("ルイズ ポーズＢ 笑い",))
    voice "ch5.l_075"
    l "It's a magical girl's outfit. Cute, don't you think?{#ch5_2_048}"
    voice "ch5.s_073"
    s "If you ask whether it's cute… I suppose I'd have to say yes.{#ch5_2_049}"
    $ show_sprites(("ルイズ ポーズＡ 怒り",))
    voice "ch5.l_076"
    l "What? You've got a problem with it?{#ch5_2_050}"
    voice "ch5.s_074"
    s "You're not going out in town dressed like that, are you?{#ch5_2_051}"
    $ show_sprites(("ルイズ 照れ ポーズＢ",))
    voice "ch5.l_077"
    l "It can't be helped. I can't use proper magic unless I'm dressed like this.{#ch5_2_052}"
    voice "ch5.s_075"
    s "You mean she changes clothes without even transforming…?{#ch5_2_053}"
    $ show_sprites(("ルイズ ポーズＡ 怒り",))
    voice "ch5.l_078"
    l "S-shut up! Say any more and…!{#ch5_2_054}"
    voice "ch5.s_076"
    s "All right, then! Let's go help the people in trouble in town again today!{#ch5_2_055}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_079"
    l "Honestly, she's so full of herself.{#ch5_2_056}"

    # JA 610-613 / events_full 2201-2206: moveinit/moveadd/move
    #   BK2B_M00.KS 生徒会室 (TCG07_1D1) -> scene 54
    #   BK2B_M01.KS 商店街   (TCG31_1D1) -> scene ?
    #   BK2B_M02.KS 学校前   (TCG34_1D1) -> scene 56
    #   BK2B_M03.KS 駅前     (TCG01_1C1) -> scene 57
    # S9: sprite_choice() uses renpy.call(target). Each target plays its
    # destination scene via a wrapper, then returns. PS2: MAPDEST move() in the
    # destination returns to BK2B_03 (scene 0049) — so the basic line resumes
    # here at scene 0049, not at the chosen destination's tail.
    $ ch5_move_chosen = None
    $ sprite_choice([
        {"char": "saito", "text": "Student council room{#ch5_2_c01}", "target": "ch5_2_map_00"},
        {"char": "louise", "text": "Shopping street{#ch5_2_c02}", "target": "ch5_2_map_01"},
        {"char": "saito", "text": "In front of the school{#ch5_2_c03}", "target": "ch5_2_map_02"},
        {"char": "louise", "text": "In front of the station{#ch5_2_c04}", "target": "ch5_2_map_03"},
    ])
    jump ch5_2_s49

label ch5_2_s49:

    # JA line 615 / events_full 2214: title card (scene 0049)
    call overlay_screen("title", "The Magical Girl Is Very Busy{#ch5_2_s49}") from _call_overlay_screen_50
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgma12")
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.l_080"
    l "Phew. Looks like I've met today's helping quota.{#ch5_2_057}"
    voice "ch5.s_077"
    s "What's that 'helping quota'? A quota? Where's it displayed?{#ch5_2_058}"
    $ show_sprites(("ルイズ ポーズＢ",))
    voice "ch5.l_081"
    l "Yes. If I don't fill the quota every day, I get cursed.{#ch5_2_059}"
    voice "ch5.s_078"
    s "Being a magical girl is pretty tough, isn't it.{#ch5_2_060}"
    th "She completely ignored my question about where it's displayed.{#ch5_2_t03}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_082"
    l "Yes. And I have to walk around town in this embarrassing outfit.{#ch5_2_061}"

    # JA 644-646 / events_full 2298-2301: seladd + select
    $ choice_result = None
    menu:
        "Were you embarrassed?{#ch5_2_c05}":
            $ choice_result = "ch5_2_49_shy"
        "I think it's cute{#ch5_2_c06}":
            $ choice_result = "ch5_2_49_cute"
        "It sure is hard{#ch5_2_c07}":
            $ choice_result = "ch5_2_49_tough"
    if choice_result == "ch5_2_49_shy":
        jump ch5_2_49_shy
    if choice_result == "ch5_2_49_cute":
        jump ch5_2_49_cute
    if choice_result == "ch5_2_49_tough":
        jump ch5_2_49_tough
    jump ch5_2_49_shy

# events_full 2302: label *sel1_1
label ch5_2_49_shy:

    voice "ch5.s_079"
    s "So you are embarrassed, Louise? I thought you liked wearing it.{#ch5_2_062}"
    # JA 650-651 / events_full 2314-2318: f.like_riz-=10 (clamp 0); tundere -80 — tundere scale added ($ tndl)
    $ update_sympathy(-10, char_key="louise")
    $ show_sprites(("ルイズ 照れ ポーズＡ",))
    $ tndl(-80)
    voice "ch5.l_083"
    l "O-of course this outfit is embarrassing!{#ch5_2_063}"
    voice "ch5.s_080"
    s "I see. Well, if Louise doesn't like it, I guess that's that.{#ch5_2_064}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_084"
    l "What? Are you saying you like this outfit better?{#ch5_2_065}"
    voice "ch5.s_081"
    s "Yeah, I do.{#ch5_2_066}"
    th "Though I do think she'd suit it better with a slightly bigger chest…{#ch5_2_t04}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_085"
    l "What's wrong with my chest?{#ch5_2_067}"
    voice "ch5.s_082"
    s "Huh? How did you hear that?! Is that magic?{#ch5_2_068}"
    $ show_sprites(("ルイズ ポーズＡ 怒り",))
    voice "ch5.l_086"
    l "H-hm… I did think you were staring at my chest rather hard.{#ch5_2_069}"
    voice "ch5.l_087"
    l "Surely you weren't thinking something rude about it…{#ch5_2_070}"
    voice "ch5.s_083"
    s "I wasn't! I wasn't! I never said her chest should be bigger — oops.{#ch5_2_071}"
    # JA 672-673 / events_full 2417-2421: f.like_riz-=10 (clamp 0); tundere -80 — tundere scale added ($ tndl)
    $ update_sympathy(-10, char_key="louise")
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    $ tndl(-80)
    voice "ch5.l_088"
    l "D-did you just say 'if only it were bigger'?{#ch5_2_072}"
    voice "ch5.s_084"
    s "No, master, you're plenty attractive as you are! Even a flat chest is popular with some people…{#ch5_2_073}"
    voice "ch5.l_089"
    l "I don't need your opinion!{#ch5_2_074}"
    # events_full 2450: goto *sel_join
    jump ch5_2_49_join

# events_full 2451: label *sel1_2
label ch5_2_49_cute:

    voice "ch5.s_085"
    s "But I think it's cute.{#ch5_2_075}"
    # JA 681-682 / events_full 2461-2465: f.like_riz+=10 (clamp 255); tundere 80 — tundere scale added ($ tndl)
    $ update_sympathy(10, char_key="louise")
    $ show_sprites(("ルイズ 照れ ポーズＢ",))
    $ tndl(80)
    voice "ch5.l_090"
    l "C-cute? H-how dare you call your master cute to her face!{#ch5_2_076}"
    voice "ch5.s_086"
    s "Wait, that was a compliment! Why are you turning red and getting angry?!{#ch5_2_077}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_091"
    l "Shut uuup!{#ch5_2_078}"
    # events_full 2499: goto *sel_join
    jump ch5_2_49_join

# events_full 2500: label *sel1_3
label ch5_2_49_tough:

    voice "ch5.s_087"
    s "It is tough, walking around town in that outfit.{#ch5_2_079}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_092"
    l "You could at least compliment me a little.{#ch5_2_080}"
    voice "ch5.s_088"
    s "Oh, so you actually like it? Then just say so.{#ch5_2_081}"
    $ show_sprites(("ルイズ 照れ ポーズＢ",))
    voice "ch5.l_093"
    l "Liking it and being embarrassed are different things! You're my familiar, so show your master a little more respect.{#ch5_2_082}"
    voice "ch5.s_089"
    s "Sure, I'm your familiar. But I'm just a dog, really.{#ch5_2_083}"
    # JA 705-706 / events_full 2556-2560: f.like_riz-=10 (clamp 0); tundere -80 — tundere scale added ($ tndl)
    $ update_sympathy(-10, char_key="louise")
    $ show_sprites(("ルイズ ポーズＡ 怒り",))
    $ tndl(-80)
    voice "ch5.l_094"
    l "…I see. Then perhaps I should teach you how to respect your master a little.{#ch5_2_084}"
    voice "ch5.s_090"
    s "U-um, master? Why are you raising that wand?{#ch5_2_085}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_095"
    l "It's so I can do this!{#ch5_2_086}"
    stop sound
    play sound seb17
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    voice "ch5.s_091"
    s "Gyaaaah!{#ch5_2_087}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ",))
    voice "ch5.l_096"
    l "Honestly, the sheer rudeness of it.{#ch5_2_088}"
    voice "ch5.s_092"
    s "Ugh, she always treats me terribly.{#ch5_2_089}"

# events_full 2594: label *sel_join (no goto in source - fallthrough)
label ch5_2_49_join:

    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_097"
    l "Oh? What's that? It's noisy over there.{#ch5_2_090}"
    voice "ch5.s_093"
    s "I smell something burning from that direction. Is it a fire?{#ch5_2_091}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_098"
    l "You're a dog, all right. You can tell by smell.{#ch5_2_092}"
    voice "ch5.s_094"
    s "Thank you for the compliment.{#ch5_2_093}"
    th "Still, having this as my first real moment today is a little pathetic.{#ch5_2_t05}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_099"
    l "Anyway, let's go check it out. Lead the way, Saito.{#ch5_2_094}"
    voice "ch5.s_095"
    s "Right! This way, Louise!{#ch5_2_095}"
    # events_full 2726: next(BK2B_04.ks) -> scene 0050
    jump ch5_2_s50

label ch5_2_s50:

    # JA line 751 / events_full 2734: title card (scene 0050)
    call overlay_screen("title", "The Magical Girl Is Very Busy{#ch5_2_s50}") from _call_overlay_screen_51
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgma18")
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.s_096"
    s "Louise, look! There's fire coming from over there!{#ch5_2_096}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_100"
    l "Hey, why's the fire so fierce? The whole building is burning!{#ch5_2_097}"
    voice "ch5.l_101"
    l "Is anyone still inside? Hey, what's happening with the fire?!{#ch5_2_098}"
    stop sound
    $ blow_fx()
    $ show_sprites(("ルイズ ポーズＡ 悲しみ",))
    voice "ch5.l_102"
    l "Eek!{#ch5_2_099}"
    voice "ch5.s_097"
    s "Louise, are you all right?!{#ch5_2_100}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_103"
    l "Yes, I'm fine. But everyone's too busy running to listen to me.{#ch5_2_101}"
    voice "ch5.s_098"
    s "Louise, I'll try to gather information. With a dog's ears, I might pick out someone's voice.{#ch5_2_102}"
    voice "ch5.l_104"
    l "I'll try a little harder to listen, too.{#ch5_2_103}"
    th "　・　・　・{#ch5_2_t06}"
    th "…Damn it, there are too many sounds. I can't find any meaningful words!{#ch5_2_t07}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ ポーズＡ 悲しみ 魔法少女",))
    voice "ch5.l_105"
    l "…It sounds like there's still someone inside. I hear people saying someone got left behind.{#ch5_2_104}"
    voice "ch5.s_099"
    s "Louise, just put the fire out with magic already.{#ch5_2_105}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_106"
    l "Huh? Who said I could use such a convenient spell?{#ch5_2_106}"
    voice "ch5.s_100"
    s "Huh?{#ch5_2_107}"
    $ show_sprites(("ルイズ 平常",))
    voice "ch5.l_107"
    l "Just because I'm a magical girl doesn't mean I can do anything with magic. The only spell I can use is an explosion…{#ch5_2_108}"
    th "That's the one spell you'd least want to use, isn't it…{#ch5_2_t08}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_108"
    l "For now, let's wait for the fire engines. The fire's too strong.{#ch5_2_109}"
    voice "ch5.s_101"
    s "Hah? What are you saying? You should go save them, shouldn't you?{#ch5_2_110}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_109"
    l "Why do I have to go? I've already met today's quota, haven't I?{#ch5_2_111}"

    # JA 825-827 / events_full 2977-2980: seladd + select
    $ choice_result = None
    menu:
        "Fine, I'll go{#ch5_2_c08}":
            $ choice_result = "ch5_2_50_go"
        "You're a magical girl, aren't you?{#ch5_2_c09}":
            $ choice_result = "ch5_2_50_girl"
        "Think of it as tomorrow's quota{#ch5_2_c10}":
            $ choice_result = "ch5_2_50_tomorrow"
    if choice_result == "ch5_2_50_go":
        jump ch5_2_50_go
    if choice_result == "ch5_2_50_girl":
        jump ch5_2_50_girl
    if choice_result == "ch5_2_50_tomorrow":
        jump ch5_2_50_tomorrow
    jump ch5_2_50_go

# events_full 2981: label *sel1_1
label ch5_2_50_go:

    voice "ch5.s_102"
    s "What are you talking about? Saving people has nothing to do with points!{#ch5_2_112}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ",))
    voice "ch5.l_110"
    l "There's no way to put out a fire this strong. And it's dangerous.{#ch5_2_113}"
    voice "ch5.s_103"
    s "The fire engines still aren't here! What if we're too late?!{#ch5_2_114}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ",))
    voice "ch5.l_111"
    l "…{#ch5_2_115}"
    voice "ch5.s_104"
    s "Enough! I'll go by myself!{#ch5_2_116}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_112"
    l "Wait, Saito! …I'll go too.{#ch5_2_117}"
    # events_full 3043: goto *sel_join
    jump ch5_2_50_join

# events_full 3020: label *sel1_2
label ch5_2_50_girl:

    voice "ch5.s_105"
    s "You're a magical girl who helps people, right? Then isn't now the time to help them?{#ch5_2_118}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_113"
    l "But I can't put out that fire. And it's really dangerous in there.{#ch5_2_119}"
    voice "ch5.s_106"
    s "I know it's dangerous. I'll protect you, Louise! So let's go!{#ch5_2_120}"
    # JA 853-854 / events_full 3081-3085: f.like_riz+=10 (clamp 255); tundere 80 — tundere scale added ($ tndl)
    $ update_sympathy(10, char_key="louise")
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    $ tndl(80)
    voice "ch5.l_114"
    l "You're right. I am a magical girl. Let's go, Saito.{#ch5_2_121}"
    # events_full 3098: goto *sel_join
    jump ch5_2_50_join

# events_full 3099: label *sel1_3
label ch5_2_50_tomorrow:

    voice "ch5.s_107"
    s "Think of it as collecting tomorrow's quota. A fire this big must be worth plenty of points, right?{#ch5_2_122}"
    # JA 862-863 / events_full 3113-3117: f.like_riz-=10 (clamp 0); tundere -80 — tundere scale added ($ tndl)
    $ update_sympathy(-10, char_key="louise")
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    $ tndl(-80)
    voice "ch5.l_115"
    l "It doesn't work that way. Tomorrow's quota has to be collected tomorrow.{#ch5_2_123}"
    voice "ch5.s_108"
    s "So you're saying you won't go?{#ch5_2_124}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ",))
    voice "ch5.l_116"
    l "Because it's a pain. And it looks dangerous…{#ch5_2_125}"
    voice "ch5.s_109"
    s "Oh, is that so! Then I'll go alone!{#ch5_2_126}"
    $ show_sprites(("ルイズ ポーズＡ 怒り",))
    voice "ch5.l_117"
    l "Hey, wait a moment!{#ch5_2_127}"
    voice "ch5.s_110"
    s "What? Stopping me won't do any good.{#ch5_2_128}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_118"
    l "…My familiar says he's going, so I can't very well stay behind, can I?{#ch5_2_129}"
    voice "ch5.s_111"
    s "So you'll come with me?!{#ch5_2_130}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_119"
    l "D-don't get the wrong idea! I'm going to save them, and you're just tagging along!{#ch5_2_131}"

# events_full 3210: label *sel_join (no goto in source - fallthrough)
label ch5_2_50_join:

    voice "ch5.s_112"
    s "Right. Let's go!{#ch5_2_132}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_120"
    l "Saito, wait a second!{#ch5_2_133}"
    voice "ch5.s_113"
    s "Now what? Don't tell me you got cold feet.{#ch5_2_134}"
    $ show_sprites(("ルイズ ポーズＡ 悲しみ",))
    voice "ch5.l_121"
    l "That's not it. It's just, um…{#ch5_2_135}"
    voice "ch5.s_114"
    s "Then say it plainly.{#ch5_2_136}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_122"
    l "D-don't overdo it, okay? You're just a familiar, a dog… Promise me.{#ch5_2_137}"
    voice "ch5.s_115"
    s "…I understand. But if you're in danger, Louise, I can't keep that promise.{#ch5_2_138}"
    $ show_sprites(("ルイズ 照れ ポーズＡ",))
    voice "ch5.l_123"
    l "Huh? You mean…?{#ch5_2_139}"
    voice "ch5.s_116"
    s "Come on, let's go. We don't have time.{#ch5_2_140}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_124"
    l "Hey! Saito, wait for me!{#ch5_2_141}"

# JA 909-917 / events_full 3312-3335: SE/BGM/LAYER - not ported (PROVISIONAL).
    # events_full 3336: next(BK2B_05.ks) -> scene 0051 (part 5_3)
    jump ch5_3

# S9: sprite_choice targets. Each target plays its destination scene through a
# wrapper (call ... from _call_ch5_move_NN, then return); the scene ends with an
# early return back here, so control resumes at the line after sprite_choice().
# PS2: destination's MAPDEST move() returns to BK2B_03 = scene 0049.
label ch5_2_map_00:

    # BK2B_M00.KS / 生徒会室 -> scene 54 (JA line 1329), label ch5_3_map_00.
    $ ch5_move_chosen = 0
    call ch5_move_00 from _call_ch5_move_00
    return

label ch5_2_map_01:

    # BK2B_M01.KS / 商店街 -> JA says "scene ?": PROVISIONAL fall-back to scene 51.
    $ ch5_move_chosen = 1
    call ch5_move_01 from _call_ch5_move_01
    return

label ch5_2_map_02:

    # BK2B_M02.KS / 学校前 -> scene 56 (JA 1664), label ch5_4_map_02.
    $ ch5_move_chosen = 2
    call ch5_move_02 from _call_ch5_move_02
    return

label ch5_2_map_03:

    # BK2B_M03.KS / 駅前 -> scene 57 (JA 1841), label ch5_4_map_03.
    $ ch5_move_chosen = 3
    call ch5_move_03 from _call_ch5_move_03
    return

label ch5_move_00:

    call ch5_3_map_00 from _call_ch5_move_00_scene
    return

label ch5_move_01:

    call ch5_3 from _call_ch5_move_01_scene
    return

label ch5_move_02:

    call ch5_4_map_02 from _call_ch5_move_02_scene
    return

label ch5_move_03:

    call ch5_4_map_03 from _call_ch5_move_03_scene
    return

