# RENPY_GAME/game/chapters/4/script-ch4_2.rpy
# Part 4_2: canonical JA source chapter_04_scenes0034-0045.txt lines 609-1010 inclusive
# (scene 0037 continuation, 0038, 0039; 101 voiced lines + 11 thoughts).
# EN base written from JA; JA/RU live in tl/. Exact event arguments:
# events_full chapter_04_scenes0034-0045.txt (choice 3275-3277, likes 1968/3297,
# conditional 2157-2159, next 2309/2736/3325). Assets without proven id -> PROVISIONAL,
# Etalon retrofit (fx -> sprites -> voice) done with JA symbolic names;
# id-to-asset unproven -> PROVISIONAL (see WORKFLOW/reports/ch4/etalon.md).
# New overlay K=39,40.

default choice_result = None

label ch4_2:

    # JA 609-663: branch *sel1_2 / *sel1_3 after the choice made in part 4_1.
    # S8: result "a" was already resolved in part 4_1 (JA 574-607), so keep it
    # out of the *sel1_3 branch below and let it rejoin at JA 670+.
    if choice_result == "a":
        pass
    elif choice_result == "b":
        # JA 612-613; events 1968/1970/1972: f.like_riz+=10; tsundere +80 (not implemented).
        $ update_sympathy(10, char_key="louise")
        $ show_sprites("サイト タキシード 照れ ポーズＡ")
        voice "ch4.s_001"
        s "It's hard to know where to look, isn't it?!{#ch4_2_001}"
        $ tndl(80)  # JA ツンデレパラメータ
        $ show_sprites(("サイト タキシード 照れ ポーズＡ", "ルイズ 平常 ポーズＢ 魔法少女"))
        voice "ch4.l_001"
        l "There's no helping it—this is the phantom thief costume.{#ch4_2_002}"
        th "Louise looks so cute in this… though part of me wants to see more…{#ch4_2_t01}"
        $ show_sprites(("サイト タキシード ポーズＡ 疑念", "ルイズ 平常 ポーズＢ 魔法少女"))
        $ show_sprites(("サイト タキシード 照れ ポーズＡ", "ルイズ 平常 ポーズＢ 魔法少女"))
        voice "ch4.s_002"
        s "It really is embarrassing!{#ch4_2_003}"
        $ show_sprites(("サイト タキシード 照れ ポーズＡ", "ルイズ 怒り ポーズＢ 魔法少女"))
        voice "ch4.l_002"
        l "Don't say it's embarrassing!{#ch4_2_004}"
        $ hit_fx()  # JA seb16 + vibrate(1)
        $ fade_fx("stage")  # PROVISIONAL: JA stage
        $ shake_fx(strength=1)  # JA vibrate(1)
        $ fade_fx("stage")  # PROVISIONAL: JA stage
        $ show_sprites(("サイト タキシード ポーズＡ 悲しみ", "ルイズ 怒り ポーズＢ 魔法少女"))
        voice "ch4.s_003"
        s "Guh!{#ch4_2_005}"
        $ show_sprites(None)
        $ show_sprites("カトレア 平常 ポーズＢ 魔法少女")
        voice "ch4.c_001"
        c "My, my. Louise, Saito—shall we get back to our conversation?{#ch4_2_006}"
        $ show_sprites(None)
        $ show_sprites("ルイズ 平常 ポーズＢ 魔法少女")
        voice "ch4.l_003"
        l "Yes, Sister!{#ch4_2_007}"
        $ show_sprites(("ルイズ 平常 ポーズＢ 魔法少女", "サイト タキシード 平常 ポーズＢ"))
        voice "ch4.s_004"
        s "Ah, sorry.{#ch4_2_008}"
    else:
        # JA 641-663: branch *sel1_3, no sympathy change.
        $ show_sprites(("ルイズ 平常 ポーズＢ 魔法少女", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4.s_005"
        s "If we're phantom thieves, I guess it can't be helped.{#ch4_2_009}"
        $ show_sprites(("ルイズ 呆れ ポーズＢ 魔法少女", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4.l_004"
        l "What? Do you have some complaint?{#ch4_2_010}"
        th "In the real world that would be impossible, but this is a story inside a book.{#ch4_2_t02}"
        th "And besides… Louise looks kind of cute in that outfit too.{#ch4_2_t03}"
        $ show_sprites(("ルイズ 呆れ ポーズＢ 魔法少女", "サイト タキシード ポーズＡ 疑念"))
        $ show_sprites(("ルイズ 呆れ ポーズＢ 魔法少女", "サイト 照れ"))
        $ show_sprites(("ルイズ 照れ ポーズＡ 魔法少女", "サイト 照れ"))
        voice "ch4.l_005"
        l "Hey, don't stare at me like that—it's embarrassing.{#ch4_2_011}"
        $ show_sprites(None)
        $ show_sprites("エレオノール 平常 ポーズＢ 魔法少女")
        voice "ch4.e_001"
        e "Hey, Tiny Louise. Hurry up and move the story along.{#ch4_2_012}"
        $ show_sprites(None)
        $ show_sprites("ルイズ 平常 ポーズＡ 魔法少女")
        voice "ch4.l_006"
        l "Okaaay.{#ch4_2_013}"
        $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4.s_006"
        s "So, what exactly are we stealing?{#ch4_2_014}"

    # JA 664-666 conditional branch f.tmp_bk2a_03 == 1/2/3; events 2157-2159.
    # Result labels *sel_result01/02/03 (events 2161-2169) change sprites only,
    # no dialogue; FX not ported (no proven id), so all three converge here.
    if choice_result == "a":
        pass
    elif choice_result == "b":
        pass
    else:
        pass

    # JA 670-712: common result of the first choice (scene 0037 -> next scene 38).
    $ show_sprites(None)
    $ show_sprites("ルイズ 平常 ポーズＢ 魔法少女")
    voice "ch4.l_007"
    l "The biggest sapphire in the world. I hear it's been brought to the museum.{#ch4_2_015}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＢ 魔法少女")
    voice "ch4.e_002"
    e "So stealing that is our objective this time, is it?{#ch4_2_016}"
    $ show_sprites(None)
    $ show_sprites("カトレア ポーズＢ 悲しみ 魔法少女")
    voice "ch4.c_002"
    c "I wonder if I can do it too…?{#ch4_2_017}"
    $ show_sprites("ルイズ ポーズＢ 笑い 魔法少女")
    voice "ch4.l_008"
    l "What are you saying, Sister Cattleya? There's nothing impossible for us three sisters!{#ch4_2_018}"
    $ show_sprites("ルイズ ポーズＡ 笑い 魔法少女")
    voice "ch4.l_009"
    l "We've always pulled through together, haven't we?!{#ch4_2_019}"
    $ show_sprites(None)
    $ show_sprites("サイト タキシード ポーズＡ 呆れ")
    voice "ch4.s_007"
    s "Huh? So I don't get to play any part at all?{#ch4_2_020}"
    $ show_sprites("ルイズ 呆れ ポーズＢ 魔法少女")
    voice "ch4.l_010"
    l "Of course. You're a rookie on your first day. You okay in the head?{#ch4_2_021}"
    $ show_sprites("サイト タキシード ポーズＡ 悲しみ")
    voice "ch4.s_008"
    s "Ah… right, yeah.{#ch4_2_022}"
    $ show_sprites("ルイズ 平常 ポーズＢ 魔法少女")
    voice "ch4.l_011"
    l "Depending on how you do this time, I'll promote you from apprentice to assistant. Do your best.{#ch4_2_023}"
    $ show_sprites("サイト タキシード ポーズＡ 疑念")
    voice "ch4.s_009"
    s "Yeah, yeah.{#ch4_2_024}"
    $ show_sprites("ルイズ 平常 ポーズＡ 魔法少女")
    voice "ch4.l_012"
    l "All right, let's go, then!{#ch4_2_025}"

    label ch4_2_s38:

    call overlay_screen("title", "Tale of the Three Sisters{#ch4_2_s38}") from _call_overlay_screen_39
    stop music fadeout 2.0
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgma17")  # PROVISIONAL: JA BGM bgma17, no numeric K
    $ show_sprites("ルイズ 平常 ポーズＡ 魔法少女")
    voice "ch4.l_013"
    l "Here it is. The blue sapphire is right here.{#ch4_2_026}"
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites(("ルイズ", "サイト タキシード 平常 ポーズＢ"))
    voice "ch4.s_010"
    s "Whoa, this museum's pretty huge.{#ch4_2_027}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ 魔法少女")
    voice "ch4.c_003"
    c "I don't see any guards, do you?{#ch4_2_028}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＢ 魔法少女")
    voice "ch4.e_003"
    e "How convenient. Let's walk in openly, straight through the front.{#ch4_2_029}"
    $ show_sprites(("エレオノール 平常 ポーズＢ 魔法少女", "サイト 呆れ"))
    voice "ch4.s_011"
    s "Wait a sec! That's not how a phantom thief does it!{#ch4_2_030}"
    $ show_sprites(("エレオノール 怒り", "サイト 呆れ"))
    voice "ch4.e_004"
    e "Besides, a phantom thief hardly suits me! Why must I sneak about like this?!{#ch4_2_031}"
    $ show_sprites(("エレオノール ポーズＡ", "サイト 呆れ"))
    voice "ch4.e_005"
    e "And it's all your fault, Tiny Louise!{#ch4_2_032}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＢ 悲しみ 魔法少女")
    voice "ch4.l_014"
    l "Eek, eek~! Stop it, Sister~!{#ch4_2_033}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ 魔法少女")
    voice "ch4.c_004"
    c "Sister, if you make so much noise, we'll be found, you know?{#ch4_2_034}"
    $ show_sprites("エレオノール 平常 ポーズＢ")
    voice "ch4.e_006"
    e "Yes, yes… I lost my composure, didn't I?{#ch4_2_035}"
    $ show_sprites(None)
    $ show_sprites("サイト タキシード 平常 ポーズＡ")
    voice "ch4.s_012"
    s "So, do we break in through the back door or a window? Louise, do you have any tools?{#ch4_2_036}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 呆れ 魔法少女")
    voice "ch4.l_015"
    l "The tools are in your bag, aren't they? What did you think that backpack was for?{#ch4_2_037}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ 魔法少女", "サイト タキシード 平常 ポーズＢ"))
    voice "ch4.s_013"
    s "Ah, right. Now that you mention it, yeah.{#ch4_2_038}"
    th "It's all so unreal my brain can't keep up…{#ch4_2_t04}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ 魔法少女", "サイト ポーズＡ 呆れ"))
    $ show_sprites(("ルイズ ポーズＡ 呆れ 魔法少女", "サイト タキシード ポーズＢ 悲しみ"))
    voice "ch4.s_014"
    s "Let's see, glass cutter… and. What's this, a rope ladder? And… a rope with grappling hooks, I guess.{#ch4_2_039}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ 魔法少女", "サイト ポーズＡ"))
    voice "ch4.s_015"
    s "Huh? Is this all that's in here?{#ch4_2_040}"
    $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト ポーズＡ"))
    voice "ch4.l_016"
    l "Is something wrong?{#ch4_2_041}"
    $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト タキシード ポーズＡ 呆れ"))
    voice "ch4.s_016"
    s "How are we supposed to sneak in with just this? Don't you at least have lockpicks?{#ch4_2_042}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト タキシード ポーズＡ 呆れ"))
    voice "ch4.l_017"
    l "What's that? I've never even heard of such a thing.{#ch4_2_043}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ 魔法少女")
    voice "ch4.c_005"
    c "What sort of tool is a lockpick?{#ch4_2_044}"
    $ show_sprites(("カトレア 平常 ポーズＡ 魔法少女", "サイト ポーズＢ"))
    voice "ch4.s_017"
    s "It's a tool for opening a lock without a key.{#ch4_2_045}"
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＡ 怒り 魔法少女")
    voice "ch4.e_007"
    e "Hold on—isn't that a crime?!{#ch4_2_046}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 呆れ 魔法少女")
    voice "ch4.l_018"
    l "Shh! Sister, you're being too loud.{#ch4_2_047}"
    $ show_sprites("エレオノール 平常 ポーズＢ")
    voice "ch4.e_008"
    e "Oh, I'm sorry. But I simply cannot do anything so criminal!{#ch4_2_048}"
    $ show_sprites(None)
    $ show_sprites("サイト タキシード ポーズＡ 呆れ")
    voice "ch4.s_018"
    s "I mean, being a phantom thief is already a crime, isn't it?…{#ch4_2_049}"
    $ show_sprites(("サイト タキシード ポーズＡ 呆れ", "ルイズ 呆れ ポーズＢ"))
    voice "ch4.l_019"
    l "Oh, stop fussing. If a phantom thief breaks into a mansion, they come in through the roof, obviously.{#ch4_2_050}"
    $ show_sprites(("サイト 疑念", "ルイズ 呆れ ポーズＢ"))
    voice "ch4.s_019"
    s "Through the roof is… standard, huh?…{#ch4_2_051}"
    $ show_sprites(("サイト 疑念", "ルイズ 平常 ポーズＡ"))
    voice "ch4.l_020"
    l "Yes, it's standard. So hurry up.{#ch4_2_052}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ 平常 ポーズＡ"))
    voice "ch4.s_020"
    s "Huh? Do what?{#ch4_2_053}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ 平常 ポーズＢ"))
    voice "ch4.l_021"
    l "Make a path to the roof with that rope, of course.{#ch4_2_054}"
    voice "ch4.s_021"
    s "Me?{#ch4_2_055}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ 呆れ ポーズＢ"))
    voice "ch4.l_022"
    l "Who else is there?{#ch4_2_056}"
    $ show_sprites(("サイト タキシード ポーズＢ 悲しみ", "ルイズ 呆れ ポーズＢ"))
    voice "ch4.s_022"
    s "Fine, fine. I got it.{#ch4_2_057}"
    th "Phew… She's still as demanding as ever…{#ch4_2_t05}"
    # JA 844; events 2736 next(BK2A_05.ks) -> scene 0039.
    jump ch4_2_s39

    label ch4_2_s39:

    call overlay_screen("title", "Tale of the Three Sisters{#ch4_2_s39}") from _call_overlay_screen_40
    th "Phew. I made it down somehow.{#ch4_2_t06}"
    th "Never did I think we'd really break in through the roof.{#ch4_2_t07}"
    stop music fadeout 2.0
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgmb08")  # PROVISIONAL: JA BGM bgmb08, no numeric K
    $ show_sprites(("サイト タキシード 呆れ ポーズＢ", "ルイズ 呆れ ポーズＢ"))
    $ show_sprites(("サイト タキシード 平常 ポーズＢ", "ルイズ 呆れ ポーズＢ"))
    $ show_sprites(("サイト 疑念", "ルイズ 呆れ ポーズＢ"))
    voice "ch4.e_009"
    e "Saito, is anyone down there?{#ch4_2_058}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ 呆れ ポーズＢ"))
    voice "ch4.s_023"
    s "Yeah, looks clear. You can come down now.{#ch4_2_059}"
    voice "ch4.e_010"
    e "All right. Come on, Louise, go on down.{#ch4_2_060}"
    voice "ch4.l_023"
    l "Eh? Kyaaaa—!{#ch4_2_061}"
    $ show_sprites(("サイト 呆れ", "ルイズ 呆れ ポーズＢ"))
    voice "ch4.s_024"
    s "Whoa, you idiot! I told you not to shout—guh!{#ch4_2_062}"
    $ hit_fx()  # JA seb26 + vibrate(2)
    $ fade_fx("stage")  # PROVISIONAL: JA stage
    $ shake_fx(strength=2)  # JA vibrate(2)
    $ fade_fx("stage")  # PROVISIONAL: JA stage
    $ show_sprites(None)
    $ show_sprites("サイト 呆れ")
    $ show_sprites(("サイト 呆れ", "ルイズ ポーズＡ 悲しみ 魔法少女"))
    voice "ch4.l_024"
    l "Ow, ow… Looks like we made it inside, anyway.{#ch4_2_063}"
    voice "ch4.s_025"
    s "Ouch… Hmm? Something rough and familiar under my hand.{#ch4_2_064}"
    $ show_sprites(("サイト 呆れ", "ルイズ 怒り"))
    voice "ch4.l_025"
    l "Saaaito? What do you think you're doing?{#ch4_2_065}"
    $ show_sprites(("サイト ポーズＢ 悲しみ", "ルイズ 怒り"))
    voice "ch4.s_026"
    s "Eh… eep!? If I'm not mistaken, that's Louise's chest!?{#ch4_2_066}"
    $ show_sprites(("サイト 疑念", "ルイズ 怒り"))
    voice "ch4.s_027"
    s "Louise's… chest?{#ch4_2_067}"
    $ show_sprites(("サイト 疑念", "ルイズ ポーズＢ"))
    voice "ch4.l_026"
    l "Y-you… you've been muttering about something rough and going 'eep' and stuff…{#ch4_2_068}"
    voice "ch4.l_027"
    l "Nice nerve you've got there.{#ch4_2_069}"
    $ show_sprites(("サイト 呆れ", "ルイズ ポーズＢ"))
    voice "ch4.s_028"
    s "No, it's just… force majeure, okay?!{#ch4_2_070}"
    voice "ch4.l_028"
    l "E-even if touching my chest was, by some mistake, by chance, force majeure…{#ch4_2_071}"
    $ show_sprites(("サイト 呆れ", "ルイズ ポーズＡ"))
    voice "ch4.l_029"
    l "But that reaction of yours was no force majeure, was it?{#ch4_2_072}"
    $ show_sprites(("サイト 平常", "ルイズ ポーズＡ"))
    voice "ch4.s_029"
    s "Ah… Ha-ha. Maybe you're right.{#ch4_2_073}"
    $ show_sprites(("サイト 平常", "ルイズ ポーズＢ"))
    voice "ch4.l_030"
    l "Y-you…!{#ch4_2_074}"
    $ show_sprites(None)
    $ show_sprites("カトレア 怒り ポーズＢ 魔法少女")
    voice "ch4.c_006"
    c "Louise, don't get too angry.{#ch4_2_075}"
    $ show_sprites(("カトレア 怒り ポーズＢ 魔法少女", "ルイズ 平常 ポーズＡ 魔法少女"))
    voice "ch4.l_031"
    l "Sister Cattleya!{#ch4_2_076}"
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＡ 呆れ 魔法少女")
    voice "ch4.e_011"
    e "Honestly, if you shout like that, the guards might find us.{#ch4_2_077}"
    $ show_sprites(("エレオノール ポーズＡ 呆れ 魔法少女", "ルイズ ポーズＡ 呆れ 魔法少女"))
    voice "ch4.l_032"
    l "B-but…{#ch4_2_078}"
    $ show_sprites(("エレオノール ポーズＢ 悲しみ 魔法少女", "ルイズ ポーズＡ 呆れ 魔法少女"))
    voice "ch4.e_012"
    e "Landing from a height is nothing if you use magic, is it?{#ch4_2_079}"
    $ show_sprites(("エレオノール 怒り ポーズＢ 魔法少女", "ルイズ ポーズＡ 呆れ 魔法少女"))
    voice "ch4.e_013"
    e "And you still can't even do that… When we get home, I'll train you properly. Brace yourself!{#ch4_2_080}"
    $ show_sprites(("エレオノール 怒り ポーズＢ 魔法少女", "ルイズ 悲しみ"))
    voice "ch4.l_033"
    l "Yes…{#ch4_2_081}"
    th "No, no—in this world, magic has nothing to do with it, does it?{#ch4_2_t08}"
    th "Louise is nodding along on impulse, but she definitely doesn't get it.{#ch4_2_t09}"
    $ show_sprites(None)
    $ show_sprites("サイト タキシード ポーズＡ 疑念")
    $ show_sprites("サイト タキシード 平常 ポーズＡ")
    voice "ch4.s_030"
    s "Phew. Well, we did manage to break in.{#ch4_2_082}"
    $ show_sprites(("サイト タキシード 平常 ポーズＡ", "ルイズ 平常 ポーズＢ"))
    voice "ch4.l_034"
    l "Right. Let's split up and look for the sapphire.{#ch4_2_083}"
    $ show_sprites(("サイト タキシード ポーズＡ 呆れ", "ルイズ 平常 ポーズＢ"))
    voice "ch4.s_031"
    s "Wouldn't it be better if we stuck together?{#ch4_2_084}"
    $ show_sprites(("サイト タキシード ポーズＡ 呆れ", "ルイズ 呆れ ポーズＢ"))
    voice "ch4.l_035"
    l "What are you talking about? We don't know where it is, so splitting up will be faster.{#ch4_2_085}"
    $ show_sprites(("サイト タキシード 呆れ ポーズＢ", "ルイズ 呆れ ポーズＢ"))
    voice "ch4.s_032"
    s "Didn't you check where it might be?{#ch4_2_086}"
    $ show_sprites(("サイト タキシード 呆れ ポーズＢ", "ルイズ 怒り ポーズＢ"))
    voice "ch4.l_036"
    l "S-shut up. I'm not used to this, so of course I don't know.{#ch4_2_087}"
    th "Good grief. At this rate, I can't tell which of us is the apprentice.{#ch4_2_t10}"
    $ show_sprites(("サイト タキシード ポーズＢ 疑念", "ルイズ 怒り ポーズＢ"))
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＢ 魔法少女")
    $ show_sprites(("エレオノール 平常 ポーズＢ 魔法少女", "ルイズ 平常 ポーズＢ"))
    voice "ch4.e_014"
    e "The path splits four ways here. I'll search this way.{#ch4_2_088}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ 魔法少女")
    voice "ch4.c_007"
    c "Then I'll take this path.{#ch4_2_089}"
    voice "ch4.l_037"
    l "I'll go down this one.{#ch4_2_090}"
    $ show_sprites(None)
    $ show_sprites("サイト タキシード 平常 ポーズＢ")
    voice "ch4.s_033"
    s "Then I'll take the one that's left.{#ch4_2_091}"
    $ show_sprites(("サイト タキシード 平常 ポーズＢ", "ルイズ ポーズＢ"))
    voice "ch4.l_038"
    l "If you find it, don't panic—tell everyone, okay?{#ch4_2_092}"
    voice "ch4.s_034"
    s "I know.{#ch4_2_093}"
    th "After all, this is Louise's story.{#ch4_2_t11}"
    $ show_sprites(("サイト ポーズＡ", "ルイズ ポーズＢ"))
    $ show_sprites(("サイト ポーズＡ", "ルイズ ポーズＡ 呆れ"))
    voice "ch4.l_039"
    l "Oh, and Saito—watch out for sensors and things, okay?{#ch4_2_094}"
    $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ ポーズＡ 呆れ"))
    voice "ch4.s_035"
    s "How exactly am I supposed to watch out?{#ch4_2_095}"

    # JA 989-991; events 3275-3277 seladd, 3280 select.
    $ choice_result = None
    menu:
        "I'll just have to manage somehow{#ch4_2_c01}":
            $ choice_result = "a"
        "Got any tools?{#ch4_2_c02}":
            $ choice_result = "b"
        "There's no way I can{#ch4_2_c03}":
            $ choice_result = "c"
    if choice_result == "a":
        # JA 992-999; events 3278-3284 (branch *sel1_1), next at line 999.
        voice "ch4.s_036"
        s "Well, I suppose I'll just have to manage somehow.{#ch4_2_096}"
        $ show_sprites(("サイト ポーズＡ 呆れ", "ルイズ 平常 ポーズＡ"))
        voice "ch4.l_040"
        l "That's right. For a rookie, you're not half bad.{#ch4_2_097}"
        $ show_sprites(("サイト 疑念", "ルイズ 平常 ポーズＡ"))
        voice "ch4.s_037"
        s "Gee, thanks.{#ch4_2_098}"
    elif choice_result == "b":
        # JA 1000-1010; events 3286-3325: f.like_riz+=10; tsundere +80 (not implemented).
        $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ 平常 ポーズＡ"))
        voice "ch4.s_038"
        s "Is there something that can detect sensors or what?{#ch4_2_099}"
        # JA 1003-1004; events 3297/3301.
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)  # JA ツンデレパラメータ
        $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ 平常 ポーズＡ"))
        voice "ch4.l_041"
        l "No, there isn't. But you'll just have to figure that much out yourself.{#ch4_2_100}"
        $ show_sprites(("サイト ポーズＢ 疑念", "ルイズ 平常 ポーズＡ"))
        voice "ch4.s_039"
        s "Yeah… I already went through the backpack, didn't I?{#ch4_2_101}"

    # JA 1010; events 3325 goto(*sel_join). Branch *sel1_3 (JA 1011+) and the
    # following move targets (scenes 42-45) are beyond this part -> 4_3/4_4 (PROVISIONAL).
    jump ch4_3
