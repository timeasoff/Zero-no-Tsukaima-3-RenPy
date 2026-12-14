# ============================================================
# Chapter 28, part 4 - script-ch28_4.rpy
# JA canon: chapter_28_scenes0302-0311.txt, scenes 0306+0307+0308.
# 132 talk() (130 voiced, 2 unvoiced) + 10 thoughts + 2 three-way menus (6 choices).
# label ch28_4 (0306+0307) -> jump ch28_5; label scene0308_ch28_4 (hub target) -> return.
# Naming: part 2+ -> ch28.4_<spk>_<NNN>; tags {#ch28_4_NNN}/{#ch28_4_tNNN}/{#ch28_4_eNN}.
# PROVISIONAL: sprite tags, symbolic BG/BGM/CG names, title tags, K=176..178, ch28_5 stub.
# ============================================================

label ch28_4:

    # --- scene 0306 - tea room, evening ---
    call overlay_screen("title", "Siesta and Rivel{#ch28_4_title1}") from _call_overlay_screen_176
    $ fade_fx("喫茶店控え室 夜", hide=True, new_music="bgmb20")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("サイト_基本服_平常_poseA_center")
    voice "ch28.4_s_001"
    s "I'm home—!{#ch28_4_n001}"
    $ show_sprites(None)
    $ show_sprites("ルイズ_基本服_平常_poseA_left")
    $ show_sprites("シエスタ_基本服_平常_poseA_right")
    voice "ch28.4_si_001"
    si "Ah, Saito, welcome back.\nYou're late.{#ch28_4_n002}"
    voice "ch28.4_l_001"
    l "Saito, welcome back.{#ch28_4_n003}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_right")
    voice "ch28.4_s_002"
    s "Sorry I'm late.{#ch28_4_n004}"
    $ show_sprites("ルイズ_poseB_笑い")
    voice "ch28.4_l_002"
    l "No, it's fine.\nAs long as you're back…{#ch28_4_n005}"
    voice "ch28.4_s_003"
    s "Louise…{#ch28_4_n006}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("テクスト_基本服_poseA_笑い_left")
    voice "ch28.4_tex_001"
    tex "Even though we haven't eaten yet,\nthis is what you'd call 'thanks for the meal'.{#ch28_4_n007}"
    $ show_sprites("サイト_呆れ")
    voice "ch28.4_s_004"
    s "What do you mean?{#ch28_4_n008}"
    $ show_sprites("テクスト_平常")
    voice "ch28.4_tex_002"
    tex "Isn't it obvious…?{#ch28_4_n009}"
    voice "ch28.4_tex_003"
    tex "That conversation you just had with the ladies —\nfrom any angle, it looked like\n husband and wife.{#ch28_4_n010}"
    $ show_sprites("サイト_怒り")
    voice "ch28.4_s_005"
    s "N-No way!!!{#ch28_4_n011}"
    $ show_sprites("テクスト hide")
    $ show_sprites("シエスタ_照れ_poseB_left")
    voice "ch28.4_si_002"
    si "M-Married?\nTh-That's… embarrassing…{#ch28_4_n012}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("リーヴル_基本服_平常_poseA_left")
    voice "ch28.4_riv_001"
    riv "So, Saito — which of them\nis your proper wife?{#ch28_4_n013}"
    $ show_sprites("サイト_poseB")
    voice "ch28.4_s_006"
    s "Don't add fuel to the fire!{#ch28_4_n014}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("シエスタ_怒り_left")
    voice "ch28.4_si_003"
    si "Saito!\nWhich one is it!?{#ch28_4_n015}"
    stop sound
    # [SE SE se play=seb16, buf=0] not ported (USER DECISION, as in 28_1..28_3)
    $ shake_fx(strength=2)
    $ show_sprites("サイト_poseA")
    voice "ch28.4_s_007"
    s "Ow!!!\nL-Louise… why so suddenly…?{#ch28_4_n016}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_poseA_怒り_left")
    voice "ch28.4_l_003"
    l "I don't know!\nI just got angry, that's all!{#ch28_4_n017}"
    $ show_sprites("サイト_悲しみ")
    th "Here we go again…\nIs today a day for trouble with women, or what?{#ch28_4_t001}"
    th "…\n…\n…{#ch28_4_t002}"
    $ show_sprites("リーヴル_poseA_笑い_left")
    $ show_sprites("サイト_poseA_笑い_right")
    voice "ch28.4_s_008"
    s "Phew, that was delicious!{#ch28_4_n018}"
    voice "ch28.4_riv_002"
    riv "Yes, it really was.{#ch28_4_n019}"
    $ show_sprites("サイト hide")
    $ show_sprites("テクスト_right")
    voice "ch28.4_tex_004"
    tex "Master, a meal like this now and then\nisn't such a bad thing, is it?{#ch28_4_n020}"
    voice "ch28.4_riv_003"
    riv "Mm… yes.\nIt's been ages since anything tasted this good…{#ch28_4_n021}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("シエスタ_照れ_poseA_left")
    voice "ch28.4_si_004"
    si "Ah, thank you…\nI learned to cook from my uncle in the capital.{#ch28_4_n022}"
    voice "ch28.4_tex_005"
    tex "Huh. Lady Siesta, is it?\nYou have an uncle in the capital?{#ch28_4_n023}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_悲しみ_left")
    voice "ch28.4_l_004"
    l "Uncle…\nMother and father…{#ch28_4_n024}"
    $ show_sprites("テクスト hide")
    $ show_sprites("サイト_悲しみ_right")
    voice "ch28.4_s_009"
    s "Louise?\nDid you remember something?{#ch28_4_n025}"
    $ show_sprites("ルイズ_poseB")
    voice "ch28.4_l_005"
    l "………{#ch28_4_n026}"
    $ show_sprites("ルイズ_呆れ")
    voice "ch28.4_l_006"
    l "No. I thought I'd remembered something,\nbut it seems I haven't.{#ch28_4_n027}"
    voice "ch28.4_s_010"
    s "I see…{#ch28_4_n028}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch28.4_l_007"
    l "Saito… I'm sorry.{#ch28_4_n029}"
    $ show_sprites("サイト_平常")
    voice "ch28.4_s_011"
    s "It's fine. You'll remember soon.{#ch28_4_n030}"
    voice "ch28.4_l_008"
    l "Mm…{#ch28_4_n031}"
    $ show_sprites(None)
    $ show_sprites("リーヴル_平常_poseA_left")
    $ show_sprites("シエスタ_平常_poseA_right")
    voice "ch28.4_si_005"
    si "By the way, Miss Rivel,\nhow are your parents doing?{#ch28_4_n032}"
    $ show_sprites("リーヴル_poseB_悲しみ")
    voice "ch28.4_riv_004"
    riv "My parents…\nNo, there's nothing to tell.{#ch28_4_n033}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("テクスト_悲しみ_right")
    voice "ch28.4_tex_006"
    tex "Master…{#ch28_4_n034}"
    $ show_sprites("テクスト hide")
    $ show_sprites("シエスタ_悲しみ_right")
    voice "ch28.4_si_006"
    si "Eh?\nUm…{#ch28_4_n035}"
    voice "ch28.4_riv_005"
    riv "My business doesn't matter to you, does it?{#ch28_4_n036}"
    $ choice_result = None
    menu:
        "Don't talk about her like that.{#ch28_4_e01}":
            $ choice_result = "c1"
        "What's gotten into you?{#ch28_4_e02}":
            $ choice_result = "c2"
        "Calm down a little.{#ch28_4_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("シエスタ hide")
        $ show_sprites("サイト_怒り_right")
        voice "ch28.4_s_012"
        s "Rivel, isn't that going a bit too far?\nTalking like that is going to hurt Siesta.{#ch28_4_n037}"
        $ show_sprites("サイト hide")
        $ show_sprites("シエスタ_poseB_悲しみ_right")
        voice "ch28.4_si_007"
        si "Saito…{#ch28_4_n038}"
        jump sel_join_306_ch28_4
    elif choice_result == "c2":
        $ show_sprites("シエスタ hide")
        $ show_sprites("サイト_悲しみ_right")
        voice "ch28.4_s_013"
        s "Rivel?\nWhat's come over you?{#ch28_4_n039}"
        $ show_sprites("リーヴル hide")
        $ show_sprites("ルイズ_poseA_悲しみ_left")
        voice "ch28.4_l_009"
        l "Did something…\noffend you?{#ch28_4_n040}"
        voice "ch28.4_s_014"
        s "We don't think Rivel is someone\nto be brushed aside.{#ch28_4_n041}"
        $ show_sprites("ルイズ hide")
        $ show_sprites("リーヴル_left")
        voice "ch28.4_riv_006"
        riv "…………{#ch28_4_n042}"
        jump sel_join_306_ch28_4
    else:
        $ show_sprites("シエスタ hide")
        $ show_sprites("サイト_怒り_right")
        voice "ch28.4_s_015"
        s "H-Hey, Rivel.\nJust calm down a little, okay?{#ch28_4_n043}"
        voice "ch28.4_riv_007"
        riv "I'm not angry, and I'm not upset either.{#ch28_4_n044}"
        $ show_sprites("サイト_poseB")
        voice "ch28.4_s_016"
        s "No, I mean, the way you just said it\nwas a bit much, don't you think?{#ch28_4_n045}"
        $ show_sprites("リーヴル_悲しみ")
        voice "ch28.4_riv_008"
        riv "………{#ch28_4_n046}"
        $ show_sprites("サイト hide")
        $ show_sprites("シエスタ_呆れ_right")
        voice "ch28.4_si_008"
        si "Saito.\nIt's just… being spoken to so harshly…{#ch28_4_n047}"
        $ show_sprites("リーヴル_poseA_呆れ")
        voice "ch28.4_riv_009"
        riv "Really…\nThere's nothing enjoyable about hearing it.\nMy circumstances… really…{#ch28_4_n048}"
        $ show_sprites(None)
        $ show_sprites("ルイズ_center_poseB_悲しみ")
        voice "ch28.4_l_010"
        l "…Circumstances?{#ch28_4_n049}"
        $ show_sprites(None)
        $ show_sprites("テクスト_呆れ_center")
        voice "ch28.4_tex_007"
        tex "………{#ch28_4_n050}"
        stop sound
        stop music fadeout 2.0
        jump sel_join_306_ch28_4

label sel_join_306_ch28_4:

    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    # --- scene 0307 - Rivel apology; COFFEE -> pause(1.0) ---
    call overlay_screen("title", "Siesta and Rivel{#ch28_4_title2}") from _call_overlay_screen_177
    $ fade_fx("喫茶店控え室 夜", hide=True, new_music="bgmb03")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("リーヴル_基本服_poseA_center_悲しみ")
    voice "ch28.4_riv_010"
    riv "I'm sorry…\nI'll be going first.{#ch28_4_n051}"
    voice "ch28.4_riv_011"
    riv "I still have work I have to do…{#ch28_4_n052}"
    $ show_sprites(None)
    $ show_sprites("リーヴル_基本服_poseA_悲しみ_left")
    $ show_sprites("サイト_基本服_poseA_怒り_right")
    voice "ch28.4_s_017"
    s "Ah, Rivel!{#ch28_4_n053}"
    voice "ch28.4_riv_012"
    riv "Siesta, the food was delicious.{#ch28_4_n054}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_基本服_poseA_呆れ_right")
    voice "ch28.4_si_009"
    si "H-Hah…{#ch28_4_n055}"
    $ show_sprites("リーヴル hide")
    stop sound
    # [SE SE se play=seb13, buf=0] not ported (USER DECISION, as in 28_1..28_3)
    $ show_sprites("ルイズ_基本服_poseA_悲しみ_left")
    voice "ch28.4_l_011"
    l "I wonder what's wrong with her.{#ch28_4_n056}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_悲しみ_right")
    voice "ch28.4_s_018"
    s "Beats me…{#ch28_4_n057}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("テクスト_基本服_poseA_悲しみ_left")
    voice "ch28.4_tex_008"
    tex "Sorry about that.\nThat was… well, one of Master's bad habits.{#ch28_4_n058}"
    voice "ch28.4_tex_009"
    tex "When he's asked about something he doesn't want to talk about,\nhe runs away right away.\nOf course, he isn't angry or anything.{#ch28_4_n059}"
    $ show_sprites("テクスト hide")
    $ show_sprites("シエスタ_悲しみ_left")
    voice "ch28.4_si_010"
    si "………{#ch28_4_n060}"
    voice "ch28.4_s_019"
    s "Siesta only asked about her parents.\nWhy did you react like that?{#ch28_4_n061}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("テクスト_left")
    voice "ch28.4_tex_010"
    tex "For Master…\nthat's just how it is.{#ch28_4_n062}"
    $ show_sprites("サイト_poseB")
    voice "ch28.4_s_020"
    s "Huh?{#ch28_4_n063}"
    voice "ch28.4_tex_011"
    tex "I can't tell you any more than this.\nAnd, like Master just said, it's not something we need to say out loud.{#ch28_4_n064}"
    $ show_sprites("サイト_poseA")
    voice "ch28.4_s_021"
    s "Texte…{#ch28_4_n065}"
    voice "ch28.4_tex_012"
    tex "For Master, it's a subject he doesn't want touched.\nThat's all you need to know.{#ch28_4_n066}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_right")
    voice "ch28.4_si_011"
    si "………{#ch28_4_n067}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_poseB_悲しみ_right")
    voice "ch28.4_l_012"
    l "………{#ch28_4_n068}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("サイト_right")
    voice "ch28.4_s_022"
    s "I see…\nI understand…{#ch28_4_n069}"
    th "I guess it's best not to bring this up again…{#ch28_4_t003}"
    $ show_sprites("テクスト_平常")
    voice "ch28.4_tex_013"
    tex "Well, don't take it too hard.\nAnd… if possible, I'd like you to keep being good to Master.{#ch28_4_n070}"
    $ show_sprites("サイト_平常")
    voice "ch28.4_s_023"
    s "Like I'd stop liking him over something like that.\nEveryone's got one or two things they don't want to be asked about.{#ch28_4_n071}"
    $ show_sprites("サイト hide")
    $ show_sprites("ルイズ_平常_right")
    voice "ch28.4_l_013"
    l "Right. It's not like anyone's at fault.\nNot Rivel, and not Siesta…{#ch28_4_n072}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("シエスタ_right")
    voice "ch28.4_si_012"
    si "Miss Vallière…{#ch28_4_n073}"
    $ show_sprites("テクスト_笑い")
    voice "ch28.4_tex_014"
    tex "Well, that got a bit gloomy,\nbut really, don't worry about it.{#ch28_4_n074}"
    voice "ch28.4_tex_015"
    tex "Master's probably reflecting on it too.\nWell, I'll be going as well.{#ch28_4_n075}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_right")
    voice "ch28.4_s_024"
    s "Yeah, sorry about that.{#ch28_4_n076}"
    $ show_sprites("テクスト_平常")
    voice "ch28.4_tex_016"
    tex "You could say that.{#ch28_4_n077}"
    stop music fadeout 1.0
    call overlay_screen("title", "Siesta and Rivel{#ch28_4_title3}") from _call_overlay_screen_178
    stop sound
    stop music fadeout 2.0
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    $ pause(1.0)  # [COFFEE] -> pause(1.0), signature not invented

    jump ch28_5


# Hub target from scene 0303 (sprite_choice): renpy.call -> must end with return.
label scene0308_ch28_4:

    # --- scene 0308 - the market ---
    call overlay_screen("title", "Siesta and Rivel{#ch28_4_title4}") from _call_overlay_screen_179
    $ fade_fx("繁華街 昼", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("シエスタ_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch28.4_s_025"
    s "Whoa…\nThis place is something.{#ch28_4_n078}"
    voice "ch28.4_si_013"
    si "If you come here, you can find just about anything —\nvegetables, meat, and so on.{#ch28_4_n079}"
    th "This is the market near the castle, all right.\nIt's bursting with life.{#ch28_4_t004}"
    voice "ch28.4_s_026"
    s "More importantly, you're going to buy a bunch of stuff, right?\nI'll carry the bags.\nLet's get moving.{#ch28_4_n080}"
    $ show_sprites("シエスタ_笑い")
    voice "ch28.4_si_014"
    si "Ah, yes!\nYou're right, let's go.{#ch28_4_n081}"
    th "…\n…\n…{#ch28_4_t005}"
    $ fade_fx("ev57", type="cg")  # PROVISIONAL symbolic CG
    voice "ch28.4_s_027"
    s "Huh.\nThey sell all sorts of things besides food.{#ch28_4_n082}"
    voice "ch28.4_si_015"
    si "Yes.\nAnything you need for daily life is here.{#ch28_4_n083}"
    voice "ch28.4_si_016"
    si "Of course, some luxury ingredients are a bit much, I suppose.{#ch28_4_n084}"
    voice "ch28.4_om_001"
    om "Well, well, miss maid.\nHere with your husband today?{#ch28_4_n085}"
    $ dissolve_fx("ev57a", type="cg")  # PROVISIONAL symbolic CG
    voice "ch28.4_si_017"
    si "N-No!\nSaito and I aren't like that!\nPlease don't tease me.{#ch28_4_n086}"
    voice "ch28.4_si_018"
    si "But, shall we say my future husband…?\nOr my future lord and master…?\nOr my future master…?{#ch28_4_n087}"
    voice "ch28.4_s_028"
    s "Sorry — let's just say we're friends.{#ch28_4_n088}"
    voice "ch28.4_om_002"
    om "You've got it rough too, huh?{#ch28_4_n089}"
    $ dissolve_fx("ev57", type="cg")  # PROVISIONAL symbolic CG
    voice "ch28.4_si_019"
    si "Eh? Eh?\nWhat's wrong?{#ch28_4_n090}"
    voice "ch28.4_om_003"
    om "N-No, it's nothing.\nWe got some good stuff in today.\nHow about this one?{#ch28_4_n091}"
    voice "ch28.4_si_020"
    si "Mm, I'd like to get it too,\nbut my budget's a little…\nI really do want to add it, though.{#ch28_4_n092}"
    voice "ch28.4_si_021"
    si "I know for sure it would make it taste better.\nBut…{#ch28_4_n093}"
    voice "ch28.4_om_004"
    om "Ah, fine! I'll throw this in for free!{#ch28_4_n094}"
    voice "ch28.4_si_022"
    si "Really!?\nThank you!!{#ch28_4_n095}"
    voice "ch28.4_om_005"
    om "It's nothing.\nYou always take care of me, after all.{#ch28_4_n096}"
    voice "ch28.4_om_006"
    om "Besides, I can't let a girl look sad.\nMake something tasty for your boyfriend!{#ch28_4_n097}"
    voice "ch28.4_si_023"
    si "Yes!\nThank you!\nWell, Saito, shall we go?{#ch28_4_n098}"
    voice "ch28.4_s_029"
    s "A-Ah…{#ch28_4_n099}"
    th "Huh. Siesta's pretty well-known in this market.\nAnd besides…{#ch28_4_t006}"
    s "………{#ch28_4_n100}"
    voice "ch28.4_si_024"
    si "Saito?\nIs something wrong?{#ch28_4_n101}"
    voice "ch28.4_s_030"
    s "Siesta…{#ch28_4_n102}"
    $ choice_result = None
    menu:
        "She's like a mother…{#ch28_4_e04}":
            $ choice_result = "c1"
        "She's like a femme fatale…{#ch28_4_e05}":
            $ choice_result = "c2"
        "She's got it all figured out…{#ch28_4_e06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch28.4_s_031"
        s "You're like a mother.{#ch28_4_n103}"
        $ dissolve_fx("ev57a", type="cg")  # PROVISIONAL symbolic CG
        voice "ch28.4_si_025"
        si "Eh!?{#ch28_4_n104}"
        voice "ch28.4_s_032"
        s "No, 'mother' is rude, isn't it…\n'Housewife-like'…\nThat's not quite right either.{#ch28_4_n105}"
        voice "ch28.4_si_026"
        si "Me… I'm the mother?\nAnd you're the father, of course…\nEep!{#ch28_4_n106}"
        voice "ch28.4_s_033"
        s "…Siesta?{#ch28_4_n107}"
        voice "ch28.4_si_027"
        si "Shopping together like this…\nIt's like we're newlyweds!\nAh, how many children should we have…?{#ch28_4_n108}"
        voice "ch28.4_si_028"
        si "Ch-Children!\nThat's much too soon for me!\nBut… if it's with Saito… hehe.{#ch28_4_n109}"
        s "………{#ch28_4_n110}"
        voice "ch28.4_si_029"
        si "I was going to call Saito… 'd-dear'…\nNo! That's too embarrassing!\nBut, but, if it's Saito…{#ch28_4_n111}"
        th "Did some weird switch flip again?\nOr rather, why is she squirming like that…?{#ch28_4_t007}"
        jump sel_join_308_ch28_4
    elif choice_result == "c2":
        voice "ch28.4_s_034"
        s "You're like a femme fatale.{#ch28_4_n112}"
        voice "ch28.4_si_030"
        si "…Femme fatale?{#ch28_4_n113}"
        voice "ch28.4_s_035"
        s "You know…\nLike making a man spend money on you with your charms.{#ch28_4_n114}"
        voice "ch28.4_si_031"
        si "Mm, I would never do such a thing!\nSo that's how you see me, Saito.{#ch28_4_n115}"
        voice "ch28.4_s_036"
        s "No, I'm sorry — wait, what?{#ch28_4_n116}"
        $ dissolve_fx("ev57a", type="cg")  # PROVISIONAL symbolic CG
        voice "ch28.4_si_032"
        si "But if my charms ever made Saito fall for me…{#ch28_4_n117}"
        voice "ch28.4_si_033"
        si "Ah…\nSaito, not here…\nBut… knowing you feel that way makes me happy.{#ch28_4_n118}"
        voice "ch28.4_s_037"
        s "………{#ch28_4_n119}"
        th "Hey, what are you imagining over there…?{#ch28_4_t008}"
        jump sel_join_308_ch28_4
    else:
        voice "ch28.4_s_038"
        s "You're certainly quick to take advantage.{#ch28_4_n120}"
        voice "ch28.4_si_034"
        si "Is that so?{#ch28_4_n121}"
        voice "ch28.4_s_039"
        s "Yeah. You got a discount out of them fair and square.{#ch28_4_n122}"
        voice "ch28.4_si_035"
        si "Buying lots of good things cheaply is the basics of shopping.{#ch28_4_n123}"
        voice "ch28.4_s_040"
        s "I see…\nBut if you looked at me like that, I'd give in too.{#ch28_4_n124}"
        voice "ch28.4_si_036"
        si "That you'd give me a discount, Saito… I couldn't…{#ch28_4_n125}"
        $ dissolve_fx("ev57a", type="cg")  # PROVISIONAL symbolic CG
        voice "ch28.4_si_037"
        si "If you'd accept my feelings, Saito,\nwhat's money…{#ch28_4_n126}"
        voice "ch28.4_s_041"
        s "H-Hey…{#ch28_4_n127}"
        voice "ch28.4_si_038"
        si "Ah, Saito…\nNot while it's still daylight…{#ch28_4_n128}"
        th "What is she imagining…\nAnd please, don't give me some weird role.{#ch28_4_t009}"
        voice "ch28.4_si_039"
        si "Aah…\nSaito! Saito!!{#ch28_4_n129}"
        voice "ch28.4_s_042"
        s "Ugh…{#ch28_4_n130}"
        th "Now I'm completely exposed…\nI just wish she'd come back to reality soon.{#ch28_4_t010}"
        voice "ch28.4_si_040"
        si "Hehe, Saito… hehehe.{#ch28_4_n131}"
        voice "ch28.4_s_043"
        s "Sigh…{#ch28_4_n132}"
        stop sound
        stop music fadeout 2.0
        jump sel_join_308_ch28_4

label sel_join_308_ch28_4:

    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)

    return  # sprite_choice target returns to the hub


# PROVISIONAL E7 stub - removed when part 28_5 is ported.
label ch28_5:
    return
