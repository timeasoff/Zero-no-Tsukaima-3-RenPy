# ============================================================
# Chapter 31, part 3 - script-ch31_3.rpy (final part).
# JA canon: chapter_31_scenes0332-0341.txt, scenes 0339+0340+0341.
# 140 talk() (all voiced) + 40 thoughts + 3 menus (9 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM/CG, title tags K=216..218.
# ============================================================

label ch31_3:

    # All content of this part is sprite_choice side scenes (scenes 0339-0341,
    # reached from the hub in ch31_1); the main flow ends in part 2.
    return


# Hub target from scene 0335 sprite_choice; must end with return.
label scene0339_ch31_3:

    call overlay_screen("title", "A Serious Consultation{#ch31_3_title1}") from _call_overlay_screen_216
    $ fade_fx("空 昼", hide=True, new_music="bgm06")  # symbolic BG/BGM PROVISIONAL
    th "When it comes to chests… There's only one person!{#ch31_3_t001}"
    th "So…{#ch31_3_t002}"
    $ fade_fx("図書館内部 昼", hide=True, new_music="bgm06")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("k_基本服_平常_poseA_center")
    voice "ch31.3_k_001"
    k "You two coming to see me means you've got something to ask, right? Maybe something about men and women?{#ch31_3_n001}"
    $ show_sprites("tf_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch31.3_s_001"
    s "Ah, yes. Though it's not about men and women.{#ch31_3_n002}"
    $ show_sprites("tf_怒り_poseB")
    voice "ch31.3_tf_001"
    tf "U-Um… I want you to judge whether my chest is real!{#ch31_3_n003}"
    $ show_sprites("s hide")
    $ show_sprites("k_出_疑念_right")
    voice "ch31.3_k_002"
    k "Hah?{#ch31_3_n004}"
    $ show_sprites("tf_poseA_悲しみ")
    voice "ch31.3_tf_002"
    tf "Well… Saito-san said you have an impressive chest, so you'd know.{#ch31_3_n005}"
    $ show_sprites("k_呆れ_poseB")
    voice "ch31.3_k_003"
    k "Well, it is rather… impressive. But whether I can tell is questionable.{#ch31_3_n006}"
    $ show_sprites("tf hide")
    $ show_sprites("s_出_poseB_left")
    voice "ch31.3_s_002"
    s "Come on, don't overthink it. Just hear Tiffa out, will you?{#ch31_3_n007}"
    $ show_sprites("k_平常_poseA")
    voice "ch31.3_k_004"
    k "Hmm, I suppose… I can't refuse the darling.{#ch31_3_n008}"
    th "When it comes to size, Kirche and Tiffa are the academy's twin peaks.{#ch31_3_t003}"
    th "She's sure to give a good answer.{#ch31_3_t004}"
    voice "ch31.3_k_005"
    k "Then could you put your hands behind you?{#ch31_3_n009}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_平常_left")
    voice "ch31.3_tf_003"
    tf "Like this?{#ch31_3_n010}"
    $ show_sprites("k_笑い")
    voice "ch31.3_k_006"
    k "Yes, that's fine… Ufufu, what a cute girl…{#ch31_3_n011}"
    th "…It feels like pink ions have started floating in the room…{#ch31_3_t005}"
    voice "ch31.3_k_007"
    k "Then, excuse me, I'll just check over your clothes…{#ch31_3_n012}"
    $ dissolve_fx("ev76", type="cg")  # PROVISIONAL symbolic CG
    voice "ch31.3_tf_004"
    tf "Kyaa!?{#ch31_3_n013}"
    th "Wait! Kirche is examining Tiffa's chest directly!?{#ch31_3_t006}"
    $ dissolve_fx("ev76b", type="cg")  # PROVISIONAL symbolic CG
    voice "ch31.3_k_008"
    k "My, you really are big. I'm confident in my own, but I might lose to you a little…{#ch31_3_n014}"
    $ dissolve_fx("ev76a", type="cg")  # PROVISIONAL symbolic CG
    voice "ch31.3_tf_005"
    tf "Ah… it's embarrassing… Don't move your fingers so much…{#ch31_3_n015}"
    th "Oh, what should I do?{#ch31_3_t007}"
    $ choice_result = None
    menu:
        "Observe quietly{#ch31_3_e01}":
            $ choice_result = "c1"
        "Ask her{#ch31_3_e02}":
            $ choice_result = "c2"
        "Join in{#ch31_3_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        th "Best to leave this to the girls…{#ch31_3_t008}"
        th "I'll stay quiet…{#ch31_3_t009}"
        jump sel_join_339_ch31_3
    elif choice_result == "c2":
        th "I need to ask Kirche what exactly she's checking.{#ch31_3_t010}"
        voice "ch31.3_s_003"
        s "K-Kirche?{#ch31_3_n016}"
        $ dissolve_fx("ev76b", type="cg")  # PROVISIONAL symbolic CG
        voice "ch31.3_k_009"
        k "Oh my, darling, what's wrong? Want to join in?{#ch31_3_n017}"
        $ dissolve_fx("ev76a", type="cg")  # PROVISIONAL symbolic CG
        voice "ch31.3_tf_006"
        tf "S-Saito-san…{#ch31_3_n018}"
        th "Tiffa, no pleading sidelong glances.{#ch31_3_t011}"
        voice "ch31.3_k_010"
        k "But no. Darling, you wait right there.{#ch31_3_n019}"
        voice "ch31.3_s_004"
        s "Y-Yes!{#ch31_3_n020}"
        jump sel_join_339_ch31_3
    else:
        th "T-There's no choice but to join!!{#ch31_3_t012}"
        voice "ch31.3_s_005"
        s "I-I'll… too.{#ch31_3_n021}"
        $ dissolve_fx("ev76b", type="cg")  # PROVISIONAL symbolic CG
        voice "ch31.3_k_011"
        k "Oh, darling. No.{#ch31_3_n022}"
        voice "ch31.3_s_006"
        s "W-Why?{#ch31_3_n023}"
        voice "ch31.3_k_012"
        k "If you touch this chest, you won't be able to turn back.{#ch31_3_n024}"
        voice "ch31.3_s_007"
        s "Eh!?{#ch31_3_n025}"
        voice "ch31.3_k_013"
        k "It feels so good even I get jealous!{#ch31_3_n026}"
        th "I-It's that amazing…? For now, I'll back off.{#ch31_3_t013}"
        jump sel_join_339_ch31_3

label sel_join_339_ch31_3:
    $ fade_fx("図書館内部 昼", hide=True, new_music="bgm06")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("k_基本服_平常_poseA_left")
    $ show_sprites("tf_基本服_照れ_poseB_right")
    voice "ch31.3_k_014"
    k "There, all done. It's fine — your chest is real.{#ch31_3_n027}"
    voice "ch31.3_tf_007"
    tf "Ah, thank you.{#ch31_3_n028}"
    voice "ch31.3_s_008"
    s "R-Really, you could tell?{#ch31_3_n029}"
    $ show_sprites("k_笑い")
    voice "ch31.3_k_015"
    k "Yes. Perfectly.{#ch31_3_n030}"
    $ show_sprites("tf_poseA_笑い")
    voice "ch31.3_tf_008"
    tf "I'm relieved that Kirche said it's real.{#ch31_3_n031}"
    $ show_sprites("s_出_呆れ_center_poseB")
    th "Since Tiffa's happy, it's fine, but… did Kirche just want to touch it?{#ch31_3_t014}"

    return  # sprite_choice target returns to the hub


# Hub target from scene 0335 sprite_choice; must end with return.
label scene0340_ch31_3:

    call overlay_screen("title", "A Serious Consultation{#ch31_3_title2}") from _call_overlay_screen_217
    $ fade_fx("空 昼", hide=True, new_music="bgm07")  # symbolic BG/BGM PROVISIONAL
    th "When in trouble, best to rely on someone knowledgeable.{#ch31_3_t015}"
    th "So… I went to ask Tabitha.{#ch31_3_t016}"
    $ fade_fx("図書館２Ｆ 昼", hide=True, new_music="bgm07")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("t_基本服_平常_poseA_right")
    voice "ch31.3_il_001"
    il "A way to tell if a chest is real?{#ch31_3_n032}"
    voice "ch31.3_t_001"
    t "I don't know.{#ch31_3_n033}"
    $ show_sprites("tf_基本服_poseB_悲しみ_left")
    voice "ch31.3_tf_009"
    tf "Oof.{#ch31_3_n034}"
    $ show_sprites("t hide")
    $ show_sprites("s_基本服_poseA_呆れ_right")
    th "She's still as blunt as ever.{#ch31_3_t017}"
    $ show_sprites("s_平常")
    voice "ch31.3_s_009"
    s "Come on, don't say that. Tell me.{#ch31_3_n035}"
    $ show_sprites("tf hide")
    $ show_sprites("t_出_left")
    voice "ch31.3_t_002"
    t "I don't know.{#ch31_3_n036}"
    $ show_sprites("s_poseB")
    voice "ch31.3_s_010"
    s "I thought the book-loving Tabitha would know something like that.{#ch31_3_n037}"
    voice "ch31.3_t_003"
    t "I don't memorize unnecessary knowledge.{#ch31_3_n038}"
    $ show_sprites("s_悲しみ")
    voice "ch31.3_s_011"
    s "Unnecessary?{#ch31_3_n039}"
    $ show_sprites("s_疑念")
    th "……{#ch31_3_t018}"
    $ show_sprites("t_疑念")
    th "……{#ch31_3_t019}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_疑念_right")
    voice "ch31.3_tf_010"
    tf "……{#ch31_3_n040}"
    $ show_sprites("tf hide")
    voice "ch31.3_il_002"
    il "……{#ch31_3_n041}"
    $ show_sprites("s_出_poseA_悲しみ_right")
    th "I see… you're right… I'm sorry.{#ch31_3_t020}"
    $ shake_fx(strength=1)
    $ show_sprites("s_怒り")
    voice "ch31.3_s_012"
    s "Ow! Don't hit me with the staff, not with the staff!{#ch31_3_n042}"
    $ show_sprites("t_怒り_poseB")
    voice "ch31.3_t_004"
    t "You were thinking something rude just now.{#ch31_3_n043}"
    voice "ch31.3_s_013"
    s "How did you know!?{#ch31_3_n044}"
    voice "ch31.3_t_005"
    t "I can tell from your eyes.{#ch31_3_n045}"
    th "Guh, Tabitha. Still a frightening girl!{#ch31_3_t021}"
    $ show_sprites("s hide")
    voice "ch31.3_il_003"
    il "Big sister, you're pitiful…{#ch31_3_n046}"
    $ show_sprites("t_平常")
    voice "ch31.3_t_006"
    t "A person's worth isn't decided by their chest.{#ch31_3_n047}"
    $ show_sprites("s_出_悲しみ_right")
    th "It's tear-jerking. Her brave front brings tears. I must say something encouraging!{#ch31_3_t022}"
    $ choice_result = None
    menu:
        "It's a status symbol, it's rare{#ch31_3_e04}":
            $ choice_result = "c1"
        "A chest is just decoration{#ch31_3_e05}":
            $ choice_result = "c2"
        "Heaven doesn't give two gifts{#ch31_3_e06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("s_平常_poseA")
        voice "ch31.3_s_014"
        s "W-Well, you see. Being small is more of a status symbol, isn't it?{#ch31_3_n048}"
        voice "ch31.3_s_015"
        s "And it's rare, too.{#ch31_3_n049}"
        $ show_sprites("t hide")
        $ show_sprites("tf_出_poseA_悲しみ_left")
        voice "ch31.3_tf_011"
        tf "R-Really?{#ch31_3_n050}"
        $ show_sprites("s_poseB_笑い")
        voice "ch31.3_s_016"
        s "Ah, no, of course — being big is also a fine status symbol and rare!{#ch31_3_n051}"
        $ show_sprites("tf hide")
        $ show_sprites("t_出_悲しみ_left")
        voice "ch31.3_t_007"
        t "Terrible.{#ch31_3_n052}"
        $ show_sprites("s_poseA")
        voice "ch31.3_s_017"
        s "Ah, no, small is good too! Really good!{#ch31_3_n053}"
        $ show_sprites("t hide")
        voice "ch31.3_il_004"
        il "You're being swept away by your own words.{#ch31_3_n054}"
        jump sel_join_340_ch31_3
    elif choice_result == "c2":
        $ show_sprites("s_平常_poseA")
        voice "ch31.3_s_018"
        s "Well, you see. A chest is just decoration.{#ch31_3_n055}"
        $ show_sprites("t hide")
        $ show_sprites("tf_出_poseA_悲しみ_left")
        voice "ch31.3_tf_012"
        tf "For a decoration, it seems too big…{#ch31_3_n056}"
        $ show_sprites("s_照れ")
        voice "ch31.3_s_019"
        s "Y-Yes, I suppose.{#ch31_3_n057}"
        $ show_sprites("tf hide")
        $ show_sprites("t_出_poseA_呆れ_left")
        voice "ch31.3_t_008"
        t "Your head is the decoration.{#ch31_3_n058}"
        $ show_sprites("s_怒り")
        voice "ch31.3_s_020"
        s "That's rude!{#ch31_3_n059}"
        $ show_sprites("t hide")
        voice "ch31.3_il_005"
        il "Big sister's a little angry, isn't she?{#ch31_3_n060}"
        jump sel_join_340_ch31_3
    else:
        $ show_sprites("s_平常_poseA")
        voice "ch31.3_s_021"
        s "That's the 'heaven doesn't give two gifts' thing. Tabitha's smart, so the nutrients went…{#ch31_3_n061}"
        $ show_sprites("t hide")
        $ show_sprites("tf_出_poseA_悲しみ_left")
        voice "ch31.3_tf_013"
        tf "Is that so…?{#ch31_3_n062}"
        $ show_sprites("tf hide")
        $ show_sprites("t_出_平常_poseA_left")
        voice "ch31.3_t_009"
        t "Being smart or having a big chest. Which is better?{#ch31_3_n063}"
        $ show_sprites("s_poseB_悲しみ")
        voice "ch31.3_s_022"
        s "M-Me? I… I think both are good! Yes!{#ch31_3_n064}"
        $ show_sprites("t hide")
        voice "ch31.3_il_006"
        il "Your 'keep the peace' attitude is exploding.{#ch31_3_n065}"
        jump sel_join_340_ch31_3

label sel_join_340_ch31_3:
    voice "ch31.3_il_007"
    il "Poor big sister! I want to give her some of mine! Kyui kyui!{#ch31_3_n066}"
    $ show_sprites("s hide")
    $ show_sprites("t_出_平常_right")
    voice "ch31.3_t_010"
    t "I don't need it.{#ch31_3_n067}"
    voice "ch31.3_t_011"
    t "Whether I have a chest or not, I'm still me. That's all.{#ch31_3_n068}"
    $ show_sprites("tf_出_平常_poseB_left")
    voice "ch31.3_tf_014"
    tf "…Is that your way of telling me not to worry so much?{#ch31_3_n069}"
    voice "ch31.3_t_012"
    t "Interpret it however you like.{#ch31_3_n070}"
    $ show_sprites("tf_笑い")
    voice "ch31.3_tf_015"
    tf "…Yes. Thank you!{#ch31_3_n071}"
    th "As expected of Tabitha — well said.{#ch31_3_t023}"
    $ show_sprites("tf hide")
    voice "ch31.3_il_008"
    il "Then what's the massage big sister always does in the bath? Isn't it to make them bigger?{#ch31_3_n072}"
    $ show_sprites("s_出_poseB_left_疑念")
    th "……{#ch31_3_t024}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_left_疑念")
    voice "ch31.3_tf_016"
    tf "……{#ch31_3_n073}"
    $ show_sprites("t_怒り_poseB")
    voice "ch31.3_t_013"
    t "…No food for a week.{#ch31_3_n074}"
    $ show_sprites("tf hide")
    voice "ch31.3_il_009"
    il "Eh!? No way! That's awful! Way too awful!{#ch31_3_n075}"
    $ show_sprites("t hide")
    $ show_sprites("s_出_平常_poseA_right")
    voice "ch31.3_s_023"
    s "W-Well, you seem busy, so we'll be going. See you.{#ch31_3_n076}"
    $ show_sprites("s hide")
    $ show_sprites("t_出_poseA_right")
    voice "ch31.3_t_014"
    t "And no talking for a week.{#ch31_3_n077}"
    voice "ch31.3_il_010"
    il "Too cruel! Kyui kyui!{#ch31_3_n078}"

    return  # sprite_choice target returns to the hub


# Hub target from scene 0335 sprite_choice; must end with return.
label scene0341_ch31_3:

    call overlay_screen("title", "A Serious Consultation{#ch31_3_title3}") from _call_overlay_screen_218
    $ fade_fx("空 昼", hide=True, new_music="bgm08")  # symbolic BG/BGM PROVISIONAL
    th "When it comes to chests… there's no one else but her.{#ch31_3_t025}"
    th "The one Siesta called 'the queen of chests'…{#ch31_3_t026}"
    th "I immediately asked the guard and got permission to see her in a hurry.{#ch31_3_t027}"
    $ fade_fx("王の間 昼", hide=True, new_music="bgm08")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("h_基本服_poseA_笑い_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch31.3_h_001"
    h "Oh, Familiar-san and Miss Tiffania! Welcome!{#ch31_3_n079}"
    th "Still, coming to see a busy princess with this sort of request — what are we thinking?{#ch31_3_t028}"
    voice "ch31.3_h_002"
    h "How is Louise doing?{#ch31_3_n080}"
    $ show_sprites("s_呆れ")
    voice "ch31.3_s_024"
    s "Ah, yes, she's calmed down a lot. And, well… I have another request today.{#ch31_3_n081}"
    $ show_sprites("h_平常_poseB")
    voice "ch31.3_h_003"
    h "My! My! The Familiar asking me for a favor…!{#ch31_3_n082}"
    voice "ch31.3_h_004"
    h "Please tell me anything. If it's within my power, I'll be happy to.{#ch31_3_n083}"
    $ show_sprites("s_poseB_悲しみ")
    voice "ch31.3_s_025"
    s "W-Well, you see… I'd like you to hear Tiffa's troubles.{#ch31_3_n084}"
    $ show_sprites("h_poseA")
    voice "ch31.3_h_005"
    h "Miss Tiffania's? My, what sort of trouble? Please, tell me anything?{#ch31_3_n085}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_悲しみ_right")
    voice "ch31.3_tf_017"
    tf "U-Um… I… I think mine might be a little too big.{#ch31_3_n086}"
    voice "ch31.3_tf_018"
    tf "And so… that's…{#ch31_3_n087}"
    voice "ch31.3_h_006"
    h "I see. So that's it. But that's something given by God.{#ch31_3_n088}"
    th "Oh, even God came up. As expected of the queen. Even her words are queenly.{#ch31_3_t029}"
    voice "ch31.3_tf_019"
    tf "Is that really so…?{#ch31_3_n089}"
    voice "ch31.3_h_007"
    h "Yes. And besides, I like it — Miss Tiffania's…{#ch31_3_n090}"
    th "W-What!? An unexpected line! Are you coming out, princess!?{#ch31_3_t030}"
    $ show_sprites("h_笑い")
    voice "ch31.3_h_008"
    h "Those big ears. Aren't they cute, like a bunny's?{#ch31_3_n091}"
    $ show_sprites("tf hide")
    $ show_sprites("s_出_呆れ_right")
    voice "ch31.3_s_026"
    s "A bunny…?{#ch31_3_n092}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_呆れ_poseB_right")
    voice "ch31.3_tf_020"
    tf "…Ears?{#ch31_3_n093}"
    voice "ch31.3_h_009"
    h "Yes.{#ch31_3_n094}"
    th "This smile… She's definitely misunderstood.{#ch31_3_t031}"
    voice "ch31.3_tf_021"
    tf "No, that's… not the ears…{#ch31_3_n095}"
    $ show_sprites("h_平常")
    voice "ch31.3_h_010"
    h "Oh, is that not it? Then what's troubling you…?{#ch31_3_n096}"
    $ show_sprites("tf hide")
    $ show_sprites("s_出_poseB_悲しみ_right")
    th "As expected of the princess… Even her airheadedness is queenly… Now, how to make her understand?{#ch31_3_t032}"
    $ choice_result = None
    menu:
        "Body language{#ch31_3_e07}":
            $ choice_result = "c1"
        "The eyes speak as much as the mouth{#ch31_3_e08}":
            $ choice_result = "c2"
        "Say it plainly{#ch31_3_e09}":
            $ choice_result = "c3"
    if choice_result == "c1":
        th "If I say it outright, Tiffa will be embarrassed. Body language is the only way!{#ch31_3_t033}"
        voice "ch31.3_s_027"
        s "Hup. Ho. Hah.{#ch31_3_n097}"
        $ show_sprites("h hide")
        $ show_sprites("tf_出_poseA_left_疑念")
        voice "ch31.3_tf_022"
        tf "…Saito-san? What are you doing?{#ch31_3_n098}"
        th "Damn, don't look at me with those pitying eyes!{#ch31_3_t034}"
        $ show_sprites("tf hide")
        $ show_sprites("h_出_悲しみ_left")
        voice "ch31.3_h_011"
        h "I see, so that's what you meant… I understand.{#ch31_3_n099}"
        $ show_sprites("s_笑い")
        voice "ch31.3_s_028"
        s "O-Oh, you understood!?{#ch31_3_n100}"
        $ show_sprites("h_poseB")
        voice "ch31.3_h_012"
        h "Yes. Please wait a moment. I'll call the royal physician.{#ch31_3_n101}"
        $ show_sprites("s_呆れ_poseB")
        voice "ch31.3_s_029"
        s "That's not what I meant…{#ch31_3_n102}"
        jump sel_join_341_ch31_3
    elif choice_result == "c2":
        th "They say the eyes speak as much as the mouth. I'll do my best as Earth's representative!{#ch31_3_t035}"
        $ show_sprites("h_悲しみ")
        voice "ch31.3_h_013"
        h "?{#ch31_3_n103}"
        $ show_sprites("s_怒り")
        th "The part I want her to understand… I'll stare at it!!{#ch31_3_t036}"
        voice "ch31.3_h_014"
        h "U-Um, Familiar-san…?{#ch31_3_n104}"
        th "Stare…{#ch31_3_t037}"
        $ show_sprites("h_poseB")
        voice "ch31.3_h_015"
        h "U-Um…{#ch31_3_n105}"
        $ show_sprites("h hide")
        $ show_sprites("tf_出_poseA_left")
        voice "ch31.3_tf_023"
        tf "Saito-san, what's wrong? You look scary.{#ch31_3_n106}"
        $ show_sprites("s_poseB_悲しみ")
        voice "ch31.3_s_030"
        s "Eh? Ah, sorry…{#ch31_3_n107}"
        $ show_sprites("tf hide")
        $ show_sprites("h_出_照れ_left")
        voice "ch31.3_h_016"
        h "The Familiar's gaze is so intense… Is this an invitation for tonight? I…{#ch31_3_n108}"
        $ show_sprites("s_怒り")
        voice "ch31.3_s_031"
        s "It's not that!{#ch31_3_n109}"
        jump sel_join_341_ch31_3
    else:
        th "It's probably the princess. I'll have to say it plainly.{#ch31_3_t038}"
        voice "ch31.3_s_032"
        s "Um, actually, Tiffa's, um…{#ch31_3_n110}"
        $ show_sprites("h hide")
        $ show_sprites("tf_出_poseA_怒り_left")
        voice "ch31.3_tf_024"
        tf "Kyaa!{#ch31_3_n111}"
        $ shake_fx(strength=1)
        $ show_sprites("s_怒り_poseB")
        voice "ch31.3_s_033"
        s "Guh!{#ch31_3_n112}"
        $ show_sprites("s_poseA_呆れ")
        voice "ch31.3_s_034"
        s "T-Tiffa, what are you doing!?{#ch31_3_n113}"
        $ show_sprites("tf_照れ")
        voice "ch31.3_tf_025"
        tf "I'm sorry! I was just… embarrassed…{#ch31_3_n114}"
        $ show_sprites("s_照れ")
        voice "ch31.3_s_035"
        s "Ah, I see.{#ch31_3_n115}"
        $ show_sprites("s_平常")
        voice "ch31.3_s_036"
        s "Ah, well, about my request — Tiffa…{#ch31_3_n116}"
        $ show_sprites("tf_怒り_poseB")
        voice "ch31.3_tf_026"
        tf "Nooo!{#ch31_3_n117}"
        $ shake_fx(strength=1)
        $ show_sprites("s_怒り_poseB")
        voice "ch31.3_s_037"
        s "Ghuaa!{#ch31_3_n118}"
        $ show_sprites("tf hide")
        $ show_sprites("h_出_呆れ_poseB_left")
        voice "ch31.3_h_017"
        h "Um… Familiar-san. We haven't gotten anywhere in this conversation…{#ch31_3_n119}"
        $ show_sprites("s_呆れ")
        voice "ch31.3_s_038"
        s "Indeed…{#ch31_3_n120}"
        jump sel_join_341_ch31_3

label sel_join_341_ch31_3:
    $ fade_fx("王の間 昼", hide=True, new_music="bgm08")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("h_出_平常_poseA_left")
    $ show_sprites("tf_出_照れ_poseB_right")
    voice "ch31.3_h_018"
    h "I see. So this is about Miss Tiffania's chest…?{#ch31_3_n121}"
    voice "ch31.3_tf_027"
    tf "Y-Yes…{#ch31_3_n122}"
    $ show_sprites("h_悲しみ")
    voice "ch31.3_h_019"
    h "Indeed… You certainly are big. Much more than me…{#ch31_3_n123}"
    $ show_sprites("tf hide")
    $ show_sprites("s_出_平常_poseA_right")
    th "Mm-hmm.{#ch31_3_t039}"
    $ show_sprites("h_poseB")
    voice "ch31.3_h_020"
    h "More than me… much more…{#ch31_3_n124}"
    $ show_sprites("s_悲しみ")
    voice "ch31.3_s_039"
    s "Y-Your Highness?{#ch31_3_n125}"
    $ show_sprites("h_平常")
    voice "ch31.3_h_021"
    h "Since taking the throne, I've learned one thing.{#ch31_3_n126}"
    voice "ch31.3_s_040"
    s "Yes?{#ch31_3_n127}"
    $ show_sprites("h_poseA_怒り")
    voice "ch31.3_h_022"
    h "That a person's worth is not decided by their chest!{#ch31_3_n128}"
    $ show_sprites("s_呆れ_poseB")
    voice "ch31.3_s_041"
    s "Hah?{#ch31_3_n129}"
    voice "ch31.3_h_023"
    h "So! I think the Familiar is seriously mistaken!{#ch31_3_n130}"
    $ show_sprites("h_poseB")
    voice "ch31.3_h_024"
    h "For Louise's sake and mine, this isn't good. Sit properly there!{#ch31_3_n131}"
    $ show_sprites("s_poseA")
    voice "ch31.3_s_042"
    s "Y-Yes, ma'am!?{#ch31_3_n132}"
    $ fade_fx("王の間 昼", hide=True, new_music="bgm08")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("h_出_poseA_center_怒り")
    voice "ch31.3_h_025"
    h "So, without obsessing over chest size, I want you to become a fine knight — you, Familiar-san!{#ch31_3_n133}"
    $ show_sprites("tf_出_poseA_笑い_left")
    $ show_sprites("s_出_poseA_悲しみ_right")
    voice "ch31.3_s_043"
    s "Y-Yes!! I understand, Your Majesty!{#ch31_3_n134}"
    voice "ch31.3_tf_028"
    tf "Thank you, Your Majesty! I… I was moved!{#ch31_3_n135}"
    $ show_sprites("s hide")
    $ show_sprites("h_出_平常_right")
    voice "ch31.3_h_026"
    h "Is that so. You understood… Thank you.{#ch31_3_n136}"
    $ show_sprites("tf hide")
    $ show_sprites("s_出_left_疑念")
    th "Tiffa, are you serious?{#ch31_3_t040}"
    $ show_sprites("h_笑い")
    voice "ch31.3_h_027"
    h "Yes, come again anytime. Ufufu.{#ch31_3_n137}"
    $ show_sprites("s_呆れ")
    voice "ch31.3_s_044"
    s "Y-Yes…{#ch31_3_n138}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_笑い_left")
    voice "ch31.3_tf_029"
    tf "When I get lost again, I'll remember Your Majesty's words. Thank you for today.{#ch31_3_n139}"
    $ show_sprites("h_poseB")
    voice "ch31.3_h_028"
    h "Yes, come again sometime. Ufufufu.{#ch31_3_n140}"

    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    return

