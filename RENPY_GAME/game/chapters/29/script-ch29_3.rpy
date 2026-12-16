# ============================================================
# Chapter 29, part 3 - script-ch29_3.rpy
# JA canon: chapter_29_scenes0312-0321.txt, scenes 0319+0320+0321.
# 97 talk() (all voiced) + 23 thoughts + 3 menus (9 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM/CG, title tags K=193..198.
# ============================================================

label ch29_3:

    call overlay_screen("title", "Siesta and Rivel{#ch29_3_title1}") from _call_overlay_screen_193
    $ fade_fx("図書館内部 夜", hide=True, new_music="bgmb12")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("tf_基本服_平常_poseA_center")
    th "Huh, there's Teffa. Wasn't she with Siesta?{#ch29_3_t001}"
    voice "ch29.3_s_001"
    s "Teffa!{#ch29_3_n001}"
    $ show_sprites("tf_出_left")
    $ show_sprites("s_基本服_poseA_笑い_right")
    voice "ch29.3_tf_001"
    tf "Ah, Saito.{#ch29_3_n002}"
    $ show_sprites("s_呆れ")
    voice "ch29.3_s_002"
    s "Where's Siesta?{#ch29_3_n003}"
    $ show_sprites("tf_平常_poseB")
    voice "ch29.3_tf_002"
    tf "We were together just a moment ago,\nbut this room is big, so we've split up\nto search.{#ch29_3_n004}"
    $ show_sprites("s_平常")
    voice "ch29.3_s_003"
    s "I see…{#ch29_3_n005}"
    $ show_sprites("s hide")
    $ show_sprites("h_基本服_平常_poseA_right")
    voice "ch29.3_h_001"
    h "By the way, Tiffania —\ncan you sense the magic?{#ch29_3_n006}"
    $ show_sprites("tf_poseA")
    voice "ch29.3_tf_003"
    tf "Yes, Your Majesty.\nMagic fills this place.{#ch29_3_n007}"
    $ show_sprites("tf_悲しみ")
    voice "ch29.3_tf_004"
    tf "And it feels like it's getting\nstronger than before.{#ch29_3_n008}"
    $ show_sprites("h_poseB_悲しみ")
    voice "ch29.3_h_002"
    h "As I thought…\nI wasn't the only one.{#ch29_3_n009}"
    voice "ch29.3_tf_005"
    tf "Tabitha said the same thing before.\nI didn't understand then, but now even I\ncan tell clearly.{#ch29_3_n010}"
    $ show_sprites("s_出_center_poseB_悲しみ")
    th "Magic stuff…\nWhenever this comes up, I'm really the odd one out…{#ch29_3_t002}"
    $ choice_result = None
    menu:
        "Might as well observe{#ch29_3_e01}":
            $ choice_result = "c1"
        "Listen to their conversation{#ch29_3_e02}":
            $ choice_result = "c2"
        "Try to sense the magic{#ch29_3_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        th "Just listening quietly would be a waste, so\nI'll observe the two of them closely…{#ch29_3_t003}"
        $ show_sprites("h_出_left")
        $ show_sprites("tf_出_poseB_right")
        voice "ch29.3_h_003"
        h "This magic must come from the 'old books',\nafter all.{#ch29_3_n011}"
        voice "ch29.3_tf_006"
        tf "Even so…\nWe've solved stories, so there should be\nfewer books now…{#ch29_3_n012}"
        th "Both of them are so big…\nA simply outrageous volume.{#ch29_3_t004}"
        th "The princess's overall balance makes\nher chest stand out…{#ch29_3_t005}"
        th "Teffa's chest alone could kill a person…{#ch29_3_t006}"
        th "Damn…\nThat's fantasy for you…{#ch29_3_t007}"
        voice "ch29.3_h_004"
        h "Familiar?{#ch29_3_n013}"
        $ show_sprites("tf hide")
        $ show_sprites("s_出_照れ_poseA_right")
        voice "ch29.3_s_004"
        s "E-Eep?{#ch29_3_n014}"
        voice "ch29.3_h_005"
        h "What's wrong?\nYou look quite scary.{#ch29_3_n015}"
        $ show_sprites("s_平常")
        voice "ch29.3_s_005"
        s "N-No…\nIt's nothing.{#ch29_3_n016}"
        $ show_sprites("h_poseA_悲しみ")
        jump sel_join_319_main_ch29_3
    elif choice_result == "c2":
        th "As a familiar, I should listen.\nThey say anything's a challenge…{#ch29_3_t008}"
        voice "ch29.3_s_006"
        s "Your Highness, what does magic feel like?{#ch29_3_n017}"
        $ show_sprites("h_出_平常_left")
        $ show_sprites("s_出_平常_poseA_right")
        voice "ch29.3_h_006"
        h "Oh? You don't feel it, Familiar?{#ch29_3_n018}"
        $ show_sprites("s_呆れ")
        voice "ch29.3_s_007"
        s "I've never had any psychic sense…{#ch29_3_n019}"
        voice "ch29.3_s_008"
        s "So won't you tell me?\nWhat magic feels like.{#ch29_3_n020}"
        $ show_sprites("h_poseB")
        voice "ch29.3_h_007"
        h "I don't know if everyone feels it the same,\nbut the air itself feels a bit tingly, doesn't it?{#ch29_3_n021}"
        $ show_sprites("s_poseB_悲しみ")
        voice "ch29.3_s_009"
        s "I see.\nI feel nothing at all.{#ch29_3_n022}"
        $ show_sprites("h hide")
        $ show_sprites("tf_出_呆れ_poseB_left")
        voice "ch29.3_tf_007"
        tf "Saito, you should pay proper attention\nin class from now on, okay?{#ch29_3_n023}"
        voice "ch29.3_s_010"
        s "You're right, I'll be more careful.{#ch29_3_n024}"
        $ show_sprites("tf hide")
        $ show_sprites("h_出_poseA_悲しみ_left")
        jump sel_join_319_main_ch29_3
    else:
        th "Here's a good chance for Earth's representative\nto feel magic!{#ch29_3_t009}"
        $ show_sprites("s_poseA_呆れ")
        th "Ugh…{#ch29_3_t010}"
        $ show_sprites("s_怒り_poseB")
        th "Guh…{#ch29_3_t011}"
        $ show_sprites("s_呆れ")
        th "Haa…{#ch29_3_t012}"
        $ show_sprites("h_出_poseB_悲しみ_left")
        $ show_sprites("s_出_poseA_悲しみ_right")
        voice "ch29.3_h_008"
        h "Familiar?{#ch29_3_n025}"
        $ show_sprites("s_平常")
        voice "ch29.3_s_011"
        s "Y-Yes?{#ch29_3_n026}"
        voice "ch29.3_h_009"
        h "What's wrong?\nYou're making quite a scary face.{#ch29_3_n027}"
        voice "ch29.3_s_012"
        s "N-No…\nIt's nothing.{#ch29_3_n028}"
        th "No good after all…{#ch29_3_t013}"
        $ show_sprites("h_poseA_悲しみ")
        jump sel_join_319_main_ch29_3

label sel_join_319_main_ch29_3:
    voice "ch29.3_h_010"
    h "The sheer size of this magic…\nSomething is about to happen, isn't it?{#ch29_3_n029}"
    $ show_sprites("s_悲しみ")
    voice "ch29.3_s_013"
    s "Something…{#ch29_3_n030}"
    voice "ch29.3_h_011"
    h "Tiffania, please be very careful.{#ch29_3_n031}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_平常_poseA_right")
    voice "ch29.3_tf_008"
    tf "Thank you.\nPlease be careful too, Your Majesty.{#ch29_3_n032}"
    $ show_sprites("h_平常")
    voice "ch29.3_h_012"
    h "Yes.{#ch29_3_n033}"
    $ show_sprites("s_出_center_poseB_悲しみ")
    th "I need to be careful too.\nAnd I have to protect the princess…{#ch29_3_t014}"
    th "Still, what is about to happen…?{#ch29_3_t015}"

    call overlay_screen("title", "Siesta and Rivel{#ch29_3_title2}") from _call_overlay_screen_194
    $ fade_fx("図書館２Ｆ 夜", hide=True, new_music="bgmb18")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("tex_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch29.3_tex_001"
    tex "Oh, it's you, Saito.\nYou're not doing anything weird to the ladies, are you?{#ch29_3_n034}"
    $ show_sprites("s_怒り")
    voice "ch29.3_s_014"
    s "I'm not! More's the pity.{#ch29_3_n035}"
    $ show_sprites("tex hide")
    $ show_sprites("h_基本服_poseA_悲しみ_left")
    voice "ch29.3_h_013"
    h "He hasn't, more's the pity.{#ch29_3_n036}"
    $ show_sprites("s_悲しみ")
    voice "ch29.3_s_015"
    s "More's the pity?\nWell, anyway — what about Rivel?{#ch29_3_n037}"
    $ show_sprites("h hide")
    $ show_sprites("tex_出_呆れ_left")
    voice "ch29.3_tex_002"
    tex "Oh, in her room.\nCurrently in self-imposed confinement.{#ch29_3_n038}"
    voice "ch29.3_tex_003"
    tex "She comes out sometimes, but\nshe shuts herself in again right away.\nWhat a playful lady.{#ch29_3_n039}"
    $ show_sprites("s_呆れ_poseB")
    voice "ch29.3_s_016"
    s "I see…{#ch29_3_n040}"
    $ choice_result = None
    menu:
        "She's feeling down!{#ch29_3_e04}":
            $ choice_result = "c1"
        "Something's up{#ch29_3_e05}":
            $ choice_result = "c2"
        "Could it be a love letter?{#ch29_3_e06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("s_poseA_悲しみ")
        voice "ch29.3_s_017"
        s "She's down, isn't she?{#ch29_3_n041}"
        $ show_sprites("tex_悲しみ")
        voice "ch29.3_tex_004"
        tex "If you mean the lights, they're fine, I think.{#ch29_3_n042}"
        voice "ch29.3_s_018"
        s "That's not what I mean.\nWhy won't she talk to us?{#ch29_3_n043}"
        $ show_sprites("s_呆れ")
        voice "ch29.3_s_019"
        s "Shutting herself away won't\nsolve anything.{#ch29_3_n044}"
        $ show_sprites("tex_平常")
        voice "ch29.3_tex_005"
        tex "I appreciate it, but give\nthe master a little time.{#ch29_3_n045}"
        voice "ch29.3_s_020"
        s "Yeah…{#ch29_3_n046}"
        jump sel_join_320_main_ch29_3
    elif choice_result == "c2":
        voice "ch29.3_s_021"
        s "Something's going on, I think.\nWhat do you think, Your Highness?{#ch29_3_n047}"
        $ show_sprites("tex hide")
        $ show_sprites("h_出_poseB_悲しみ_left")
        voice "ch29.3_h_014"
        h "I'm not sure myself.{#ch29_3_n048}"
        $ show_sprites("h hide")
        $ show_sprites("tex_出_悲しみ_left")
        voice "ch29.3_tex_006"
        tex "Sorry for causing trouble\nwith my lack of power.{#ch29_3_n049}"
        $ show_sprites("s_平常_poseA")
        voice "ch29.3_s_022"
        s "Forget about it.{#ch29_3_n050}"
        jump sel_join_320_main_ch29_3
    else:
        $ show_sprites("s_怒り")
        th "Hiding something from others…\nThat can only mean a love letter!{#ch29_3_t016}"
        $ show_sprites("s_poseA_呆れ")
        voice "ch29.3_s_023"
        s "I mean, that can't be it, right?{#ch29_3_n051}"
        $ show_sprites("tex hide")
        $ show_sprites("h_出_呆れ_poseB_left")
        voice "ch29.3_h_015"
        h "Love letter?\nI'm curious — what is that?{#ch29_3_n052}"
        $ show_sprites("s_悲しみ")
        voice "ch29.3_s_024"
        s "D-Did you hear that?{#ch29_3_n053}"
        $ show_sprites("s hide")
        $ show_sprites("tex_出_平常_right")
        voice "ch29.3_tex_007"
        tex "Milady.\nA love letter is when you write down\nyour own feelings of love.{#ch29_3_n054}"
        $ show_sprites("h_poseA_悲しみ")
        voice "ch29.3_h_016"
        h "My, how romantic!\nBut I can't imagine Rivel writing\na love letter right now.{#ch29_3_n055}"
        $ show_sprites("tex hide")
        $ show_sprites("s_出_poseA_悲しみ_right")
        voice "ch29.3_s_025"
        s "Right…{#ch29_3_n056}"
        jump sel_join_320_main_ch29_3

label sel_join_320_main_ch29_3:
    voice "ch29.3_s_026"
    s "So we're no wiser, then…{#ch29_3_n057}"
    $ show_sprites("tex hide")
    $ show_sprites("h_出_悲しみ_left")
    voice "ch29.3_h_017"
    h "Yes.\nLet's leave this to Texte.{#ch29_3_n058}"
    voice "ch29.3_s_027"
    s "Yes.\nTexte, Rivel is in your hands.{#ch29_3_n059}"
    $ show_sprites("h hide")
    $ show_sprites("tex_出_left")
    voice "ch29.3_tex_008"
    tex "You don't have to tell me.\nI'll keep a close watch.{#ch29_3_n060}"

    call overlay_screen("title", "Siesta and Rivel{#ch29_3_title3}") from _call_overlay_screen_195
    $ dissolve_fx("ev03c", type="cg")  # PROVISIONAL symbolic CG
    th "Louise was in the room…{#ch29_3_t017}"
    voice "ch29.3_s_028"
    s "Louise, how are you?{#ch29_3_n061}"
    voice "ch29.3_l_001"
    l "Saito… right?\nMy familiar.{#ch29_3_n062}"
    voice "ch29.3_s_029"
    s "Yeah, that's right.\nI'm Saito.{#ch29_3_n063}"
    voice "ch29.3_h_018"
    h "I wondered if you were awake again, so I came.{#ch29_3_n064}"
    $ dissolve_fx("ev03b", type="cg")  # PROVISIONAL symbolic CG
    voice "ch29.3_l_002"
    l "My princess…\nYou go so far for me.{#ch29_3_n065}"
    voice "ch29.3_h_019"
    h "Louise, we've even talked\nall through the night before, you know?{#ch29_3_n066}"
    voice "ch29.3_l_003"
    l "I don't remember.\nOnly vaguely, really.{#ch29_3_n067}"
    voice "ch29.3_h_020"
    h "I see, I'm sorry.\nAre you eating properly?{#ch29_3_n068}"
    voice "ch29.3_l_004"
    l "That's… it won't go down.{#ch29_3_n069}"
    th "She looks really uncomfortable.\nBut I can understand that feeling.{#ch29_3_t018}"
    voice "ch29.3_l_005"
    l "Even though I can't remember anything, I understand.{#ch29_3_n070}"
    voice "ch29.3_l_006"
    l "When I look at your face,\nI feel such nostalgia, and my chest aches.{#ch29_3_n071}"
    voice "ch29.3_l_007"
    l "I want to remember everything soon and be of use to you…{#ch29_3_n072}"
    voice "ch29.3_l_008"
    l "And you, standing behind me, too.{#ch29_3_n073}"
    voice "ch29.3_s_030"
    s "Eh? Me?{#ch29_3_n074}"
    $ dissolve_fx("ev03c", type="cg")  # PROVISIONAL symbolic CG
    voice "ch29.3_l_009"
    l "I don't know why, but I'm happy.\nAnd sad, but…{#ch29_3_n075}"
    voice "ch29.3_s_031"
    s "But, what?{#ch29_3_n076}"
    $ dissolve_fx("ev03b", type="cg")  # PROVISIONAL symbolic CG
    voice "ch29.3_l_010"
    l "Somehow, I feel strangely irritated…{#ch29_3_n077}"
    voice "ch29.3_s_032"
    s "H-Haha!\nTh-That just means you're feeling better!{#ch29_3_n078}"
    th "This is… going pretty well.\nI can feel she'll be back soon.{#ch29_3_t019}"
    th "But she's become so subdued,\nthe Louise I know…{#ch29_3_t020}"
    th "Should I comfort her a little?\nAs her familiar?{#ch29_3_t021}"
    $ choice_result = None
    menu:
        "Comfort her{#ch29_3_e07}":
            $ choice_result = "c1"
        "Tease her{#ch29_3_e08}":
            $ choice_result = "c2"
        "A lullaby, maybe{#ch29_3_e09}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch29.3_s_033"
        s "Right.\nAfter we left, did anything strange\nhappen in this room?{#ch29_3_n079}"
        voice "ch29.3_l_011"
        l "Anything strange?\nNo, nothing in particular.\nI was asleep, so I wouldn't know.{#ch29_3_n080}"
        voice "ch29.3_s_034"
        s "Thanks for your cooperation!{#ch29_3_n081}"
        voice "ch29.3_l_012"
        l "Eh? Eh?? What?\nWhy did my cooperation suddenly\nget mentioned?{#ch29_3_n082}"
        voice "ch29.3_s_035"
        s "I was patrolling the library\nas the princess's guard, right?\nRight, Your Highness?{#ch29_3_n083}"
        voice "ch29.3_h_021"
        h "Yes.\nThat's right.{#ch29_3_n084}"
        voice "ch29.3_s_036"
        s "Phew, that's a relief.\nWith Louise watching this place,\nI can relax.{#ch29_3_n085}"
        $ dissolve_fx("ev03c", type="cg")  # PROVISIONAL symbolic CG
        voice "ch29.3_l_013"
        l "Saito…{#ch29_3_n086}"
        $ dissolve_fx("ev03b", type="cg")  # PROVISIONAL symbolic CG
        jump sel_join_321_main_ch29_3
    elif choice_result == "c2":
        voice "ch29.3_s_037"
        s "Well, just go to sleep!\nChildren who sleep grow big!\nGet big and strong!{#ch29_3_n087}"
        voice "ch29.3_l_014"
        l "I don't know why, but\nI'm really irritated…{#ch29_3_n088}"
        voice "ch29.3_h_022"
        h "Familiar, you mustn't say such things\nto a girl.{#ch29_3_n089}"
        voice "ch29.3_s_038"
        s "I know.\nSorry, Louise.\nI was just trying to cheer you up.{#ch29_3_n090}"
        voice "ch29.3_l_015"
        l "Hmph…{#ch29_3_n091}"
        th "She's cute like this, but\nit's not the real Louise…{#ch29_3_t022}"
        jump sel_join_321_main_ch29_3
    else:
        voice "ch29.3_s_039"
        s "Shall I sing you a lullaby?{#ch29_3_n092}"
        voice "ch29.3_h_023"
        h "Louise isn't that much of a child.{#ch29_3_n093}"
        voice "ch29.3_s_040"
        s "Haha, right…{#ch29_3_n094}"
        jump sel_join_321_main_ch29_3

label sel_join_321_main_ch29_3:
    voice "ch29.3_s_041"
    s "Well, I'll get back to my patrol.\nSleep quietly, okay?{#ch29_3_n095}"
    $ dissolve_fx("ev00b", type="cg")  # PROVISIONAL symbolic CG
    th "……{#ch29_3_t023}"
    voice "ch29.3_s_042"
    s "Well, she's already asleep.{#ch29_3_n096}"
    voice "ch29.3_h_024"
    h "Hehe.\nLet's go, Familiar.{#ch29_3_n097}"

    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    return  # end of chapter 29


# Hub target from scene 0315 sprite_choice; must end with return.
label scene0319_ch29_3:

    call overlay_screen("title", "Siesta and Rivel{#ch29_3_title4}") from _call_overlay_screen_196
    $ fade_fx("図書館内部 夜", hide=True, new_music="bgmb12")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("tf_基本服_平常_poseA_center")
    th "Huh, there's Teffa. Wasn't she with Siesta?{#ch29_3_t001}"
    voice "ch29.3_s_001"
    s "Teffa!{#ch29_3_n098}"
    $ show_sprites("tf_出_left")
    $ show_sprites("s_基本服_poseA_笑い_right")
    voice "ch29.3_tf_001"
    tf "Ah, Saito.{#ch29_3_n099}"
    $ show_sprites("s_呆れ")
    voice "ch29.3_s_002"
    s "Where's Siesta?{#ch29_3_n100}"
    $ show_sprites("tf_平常_poseB")
    voice "ch29.3_tf_002"
    tf "We were together just a moment ago,\nbut this room is big, so we've split up\nto search.{#ch29_3_n101}"
    $ show_sprites("s_平常")
    voice "ch29.3_s_003"
    s "I see…{#ch29_3_n102}"
    $ show_sprites("s hide")
    $ show_sprites("h_基本服_平常_poseA_right")
    voice "ch29.3_h_001"
    h "By the way, Tiffania —\ncan you sense the magic?{#ch29_3_n103}"
    $ show_sprites("tf_poseA")
    voice "ch29.3_tf_003"
    tf "Yes, Your Majesty.\nMagic fills this place.{#ch29_3_n104}"
    $ show_sprites("tf_悲しみ")
    voice "ch29.3_tf_004"
    tf "And it feels like it's getting\nstronger than before.{#ch29_3_n105}"
    $ show_sprites("h_poseB_悲しみ")
    voice "ch29.3_h_002"
    h "As I thought…\nI wasn't the only one.{#ch29_3_n106}"
    voice "ch29.3_tf_005"
    tf "Tabitha said the same thing before.\nI didn't understand then, but now even I\ncan tell clearly.{#ch29_3_n107}"
    $ show_sprites("s_出_center_poseB_悲しみ")
    th "Magic stuff…\nWhenever this comes up, I'm really the odd one out…{#ch29_3_t002}"
    $ choice_result = None
    menu:
        "Might as well observe{#ch29_3_e01}":
            $ choice_result = "c1"
        "Listen to their conversation{#ch29_3_e02}":
            $ choice_result = "c2"
        "Try to sense the magic{#ch29_3_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        th "Just listening quietly would be a waste, so\nI'll observe the two of them closely…{#ch29_3_t003}"
        $ show_sprites("h_出_left")
        $ show_sprites("tf_出_poseB_right")
        voice "ch29.3_h_003"
        h "This magic must come from the 'old books',\nafter all.{#ch29_3_n108}"
        voice "ch29.3_tf_006"
        tf "Even so…\nWe've solved stories, so there should be\nfewer books now…{#ch29_3_n109}"
        th "Both of them are so big…\nA simply outrageous volume.{#ch29_3_t004}"
        th "The princess's overall balance makes\nher chest stand out…{#ch29_3_t005}"
        th "Teffa's chest alone could kill a person…{#ch29_3_t006}"
        th "Damn…\nThat's fantasy for you…{#ch29_3_t007}"
        voice "ch29.3_h_004"
        h "Familiar?{#ch29_3_n110}"
        $ show_sprites("tf hide")
        $ show_sprites("s_出_照れ_poseA_right")
        voice "ch29.3_s_004"
        s "E-Eep?{#ch29_3_n111}"
        voice "ch29.3_h_005"
        h "What's wrong?\nYou look quite scary.{#ch29_3_n112}"
        $ show_sprites("s_平常")
        voice "ch29.3_s_005"
        s "N-No…\nIt's nothing.{#ch29_3_n113}"
        $ show_sprites("h_poseA_悲しみ")
        jump sel_join_319_hub319_ch29_3
    elif choice_result == "c2":
        th "As a familiar, I should listen.\nThey say anything's a challenge…{#ch29_3_t008}"
        voice "ch29.3_s_006"
        s "Your Highness, what does magic feel like?{#ch29_3_n114}"
        $ show_sprites("h_出_平常_left")
        $ show_sprites("s_出_平常_poseA_right")
        voice "ch29.3_h_006"
        h "Oh? You don't feel it, Familiar?{#ch29_3_n115}"
        $ show_sprites("s_呆れ")
        voice "ch29.3_s_007"
        s "I've never had any psychic sense…{#ch29_3_n116}"
        voice "ch29.3_s_008"
        s "So won't you tell me?\nWhat magic feels like.{#ch29_3_n117}"
        $ show_sprites("h_poseB")
        voice "ch29.3_h_007"
        h "I don't know if everyone feels it the same,\nbut the air itself feels a bit tingly, doesn't it?{#ch29_3_n118}"
        $ show_sprites("s_poseB_悲しみ")
        voice "ch29.3_s_009"
        s "I see.\nI feel nothing at all.{#ch29_3_n119}"
        $ show_sprites("h hide")
        $ show_sprites("tf_出_呆れ_poseB_left")
        voice "ch29.3_tf_007"
        tf "Saito, you should pay proper attention\nin class from now on, okay?{#ch29_3_n120}"
        voice "ch29.3_s_010"
        s "You're right, I'll be more careful.{#ch29_3_n121}"
        $ show_sprites("tf hide")
        $ show_sprites("h_出_poseA_悲しみ_left")
        jump sel_join_319_hub319_ch29_3
    else:
        th "Here's a good chance for Earth's representative\nto feel magic!{#ch29_3_t009}"
        $ show_sprites("s_poseA_呆れ")
        th "Ugh…{#ch29_3_t010}"
        $ show_sprites("s_怒り_poseB")
        th "Guh…{#ch29_3_t011}"
        $ show_sprites("s_呆れ")
        th "Haa…{#ch29_3_t012}"
        $ show_sprites("h_出_poseB_悲しみ_left")
        $ show_sprites("s_出_poseA_悲しみ_right")
        voice "ch29.3_h_008"
        h "Familiar?{#ch29_3_n122}"
        $ show_sprites("s_平常")
        voice "ch29.3_s_011"
        s "Y-Yes?{#ch29_3_n123}"
        voice "ch29.3_h_009"
        h "What's wrong?\nYou're making quite a scary face.{#ch29_3_n124}"
        voice "ch29.3_s_012"
        s "N-No…\nIt's nothing.{#ch29_3_n125}"
        th "No good after all…{#ch29_3_t013}"
        $ show_sprites("h_poseA_悲しみ")
        jump sel_join_319_hub319_ch29_3

label sel_join_319_hub319_ch29_3:
    voice "ch29.3_h_010"
    h "The sheer size of this magic…\nSomething is about to happen, isn't it?{#ch29_3_n126}"
    $ show_sprites("s_悲しみ")
    voice "ch29.3_s_013"
    s "Something…{#ch29_3_n127}"
    voice "ch29.3_h_011"
    h "Tiffania, please be very careful.{#ch29_3_n128}"
    $ show_sprites("s hide")
    $ show_sprites("tf_出_平常_poseA_right")
    voice "ch29.3_tf_008"
    tf "Thank you.\nPlease be careful too, Your Majesty.{#ch29_3_n129}"
    $ show_sprites("h_平常")
    voice "ch29.3_h_012"
    h "Yes.{#ch29_3_n130}"
    $ show_sprites("s_出_center_poseB_悲しみ")
    th "I need to be careful too.\nAnd I have to protect the princess…{#ch29_3_t014}"
    th "Still, what is about to happen…?{#ch29_3_t015}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    return


# Hub target from scene 0315 sprite_choice; must end with return.
label scene0320_ch29_3:

    call overlay_screen("title", "Siesta and Rivel{#ch29_3_title5}") from _call_overlay_screen_197
    $ fade_fx("図書館２Ｆ 夜", hide=True, new_music="bgmb18")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("tex_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch29.3_tex_001"
    tex "Oh, it's you, Saito.\nYou're not doing anything weird to the ladies, are you?{#ch29_3_n131}"
    $ show_sprites("s_怒り")
    voice "ch29.3_s_014"
    s "I'm not! More's the pity.{#ch29_3_n132}"
    $ show_sprites("tex hide")
    $ show_sprites("h_基本服_poseA_悲しみ_left")
    voice "ch29.3_h_013"
    h "He hasn't, more's the pity.{#ch29_3_n133}"
    $ show_sprites("s_悲しみ")
    voice "ch29.3_s_015"
    s "More's the pity?\nWell, anyway — what about Rivel?{#ch29_3_n134}"
    $ show_sprites("h hide")
    $ show_sprites("tex_出_呆れ_left")
    voice "ch29.3_tex_002"
    tex "Oh, in her room.\nCurrently in self-imposed confinement.{#ch29_3_n135}"
    voice "ch29.3_tex_003"
    tex "She comes out sometimes, but\nshe shuts herself in again right away.\nWhat a playful lady.{#ch29_3_n136}"
    $ show_sprites("s_呆れ_poseB")
    voice "ch29.3_s_016"
    s "I see…{#ch29_3_n137}"
    $ choice_result = None
    menu:
        "She's feeling down!{#ch29_3_e04}":
            $ choice_result = "c1"
        "Something's up{#ch29_3_e05}":
            $ choice_result = "c2"
        "Could it be a love letter?{#ch29_3_e06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("s_poseA_悲しみ")
        voice "ch29.3_s_017"
        s "She's down, isn't she?{#ch29_3_n138}"
        $ show_sprites("tex_悲しみ")
        voice "ch29.3_tex_004"
        tex "If you mean the lights, they're fine, I think.{#ch29_3_n139}"
        voice "ch29.3_s_018"
        s "That's not what I mean.\nWhy won't she talk to us?{#ch29_3_n140}"
        $ show_sprites("s_呆れ")
        voice "ch29.3_s_019"
        s "Shutting herself away won't\nsolve anything.{#ch29_3_n141}"
        $ show_sprites("tex_平常")
        voice "ch29.3_tex_005"
        tex "I appreciate it, but give\nthe master a little time.{#ch29_3_n142}"
        voice "ch29.3_s_020"
        s "Yeah…{#ch29_3_n143}"
        jump sel_join_320_hub320_ch29_3
    elif choice_result == "c2":
        voice "ch29.3_s_021"
        s "Something's going on, I think.\nWhat do you think, Your Highness?{#ch29_3_n144}"
        $ show_sprites("tex hide")
        $ show_sprites("h_出_poseB_悲しみ_left")
        voice "ch29.3_h_014"
        h "I'm not sure myself.{#ch29_3_n145}"
        $ show_sprites("h hide")
        $ show_sprites("tex_出_悲しみ_left")
        voice "ch29.3_tex_006"
        tex "Sorry for causing trouble\nwith my lack of power.{#ch29_3_n146}"
        $ show_sprites("s_平常_poseA")
        voice "ch29.3_s_022"
        s "Forget about it.{#ch29_3_n147}"
        jump sel_join_320_hub320_ch29_3
    else:
        $ show_sprites("s_怒り")
        th "Hiding something from others…\nThat can only mean a love letter!{#ch29_3_t016}"
        $ show_sprites("s_poseA_呆れ")
        voice "ch29.3_s_023"
        s "I mean, that can't be it, right?{#ch29_3_n148}"
        $ show_sprites("tex hide")
        $ show_sprites("h_出_呆れ_poseB_left")
        voice "ch29.3_h_015"
        h "Love letter?\nI'm curious — what is that?{#ch29_3_n149}"
        $ show_sprites("s_悲しみ")
        voice "ch29.3_s_024"
        s "D-Did you hear that?{#ch29_3_n150}"
        $ show_sprites("s hide")
        $ show_sprites("tex_出_平常_right")
        voice "ch29.3_tex_007"
        tex "Milady.\nA love letter is when you write down\nyour own feelings of love.{#ch29_3_n151}"
        $ show_sprites("h_poseA_悲しみ")
        voice "ch29.3_h_016"
        h "My, how romantic!\nBut I can't imagine Rivel writing\na love letter right now.{#ch29_3_n152}"
        $ show_sprites("tex hide")
        $ show_sprites("s_出_poseA_悲しみ_right")
        voice "ch29.3_s_025"
        s "Right…{#ch29_3_n153}"
        jump sel_join_320_hub320_ch29_3

label sel_join_320_hub320_ch29_3:
    voice "ch29.3_s_026"
    s "So we're no wiser, then…{#ch29_3_n154}"
    $ show_sprites("tex hide")
    $ show_sprites("h_出_悲しみ_left")
    voice "ch29.3_h_017"
    h "Yes.\nLet's leave this to Texte.{#ch29_3_n155}"
    voice "ch29.3_s_027"
    s "Yes.\nTexte, Rivel is in your hands.{#ch29_3_n156}"
    $ show_sprites("h hide")
    $ show_sprites("tex_出_left")
    voice "ch29.3_tex_008"
    tex "You don't have to tell me.\nI'll keep a close watch.{#ch29_3_n157}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    return


# Hub target from scene 0315 sprite_choice; must end with return.
label scene0321_ch29_3:

    call overlay_screen("title", "Siesta and Rivel{#ch29_3_title6}") from _call_overlay_screen_198
    $ dissolve_fx("ev03c", type="cg")  # PROVISIONAL symbolic CG
    th "Louise was in the room…{#ch29_3_t017}"
    voice "ch29.3_s_028"
    s "Louise, how are you?{#ch29_3_n158}"
    voice "ch29.3_l_001"
    l "Saito… right?\nMy familiar.{#ch29_3_n159}"
    voice "ch29.3_s_029"
    s "Yeah, that's right.\nI'm Saito.{#ch29_3_n160}"
    voice "ch29.3_h_018"
    h "I wondered if you were awake again, so I came.{#ch29_3_n161}"
    $ dissolve_fx("ev03b", type="cg")  # PROVISIONAL symbolic CG
    voice "ch29.3_l_002"
    l "My princess…\nYou go so far for me.{#ch29_3_n162}"
    voice "ch29.3_h_019"
    h "Louise, we've even talked\nall through the night before, you know?{#ch29_3_n163}"
    voice "ch29.3_l_003"
    l "I don't remember.\nOnly vaguely, really.{#ch29_3_n164}"
    voice "ch29.3_h_020"
    h "I see, I'm sorry.\nAre you eating properly?{#ch29_3_n165}"
    voice "ch29.3_l_004"
    l "That's… it won't go down.{#ch29_3_n166}"
    th "She looks really uncomfortable.\nBut I can understand that feeling.{#ch29_3_t018}"
    voice "ch29.3_l_005"
    l "Even though I can't remember anything, I understand.{#ch29_3_n167}"
    voice "ch29.3_l_006"
    l "When I look at your face,\nI feel such nostalgia, and my chest aches.{#ch29_3_n168}"
    voice "ch29.3_l_007"
    l "I want to remember everything soon and be of use to you…{#ch29_3_n169}"
    voice "ch29.3_l_008"
    l "And you, standing behind me, too.{#ch29_3_n170}"
    voice "ch29.3_s_030"
    s "Eh? Me?{#ch29_3_n171}"
    $ dissolve_fx("ev03c", type="cg")  # PROVISIONAL symbolic CG
    voice "ch29.3_l_009"
    l "I don't know why, but I'm happy.\nAnd sad, but…{#ch29_3_n172}"
    voice "ch29.3_s_031"
    s "But, what?{#ch29_3_n173}"
    $ dissolve_fx("ev03b", type="cg")  # PROVISIONAL symbolic CG
    voice "ch29.3_l_010"
    l "Somehow, I feel strangely irritated…{#ch29_3_n174}"
    voice "ch29.3_s_032"
    s "H-Haha!\nTh-That just means you're feeling better!{#ch29_3_n175}"
    th "This is… going pretty well.\nI can feel she'll be back soon.{#ch29_3_t019}"
    th "But she's become so subdued,\nthe Louise I know…{#ch29_3_t020}"
    th "Should I comfort her a little?\nAs her familiar?{#ch29_3_t021}"
    $ choice_result = None
    menu:
        "Comfort her{#ch29_3_e07}":
            $ choice_result = "c1"
        "Tease her{#ch29_3_e08}":
            $ choice_result = "c2"
        "A lullaby, maybe{#ch29_3_e09}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch29.3_s_033"
        s "Right.\nAfter we left, did anything strange\nhappen in this room?{#ch29_3_n176}"
        voice "ch29.3_l_011"
        l "Anything strange?\nNo, nothing in particular.\nI was asleep, so I wouldn't know.{#ch29_3_n177}"
        voice "ch29.3_s_034"
        s "Thanks for your cooperation!{#ch29_3_n178}"
        voice "ch29.3_l_012"
        l "Eh? Eh?? What?\nWhy did my cooperation suddenly\nget mentioned?{#ch29_3_n179}"
        voice "ch29.3_s_035"
        s "I was patrolling the library\nas the princess's guard, right?\nRight, Your Highness?{#ch29_3_n180}"
        voice "ch29.3_h_021"
        h "Yes.\nThat's right.{#ch29_3_n181}"
        voice "ch29.3_s_036"
        s "Phew, that's a relief.\nWith Louise watching this place,\nI can relax.{#ch29_3_n182}"
        $ dissolve_fx("ev03c", type="cg")  # PROVISIONAL symbolic CG
        voice "ch29.3_l_013"
        l "Saito…{#ch29_3_n183}"
        $ dissolve_fx("ev03b", type="cg")  # PROVISIONAL symbolic CG
        jump sel_join_321_hub321_ch29_3
    elif choice_result == "c2":
        voice "ch29.3_s_037"
        s "Well, just go to sleep!\nChildren who sleep grow big!\nGet big and strong!{#ch29_3_n184}"
        voice "ch29.3_l_014"
        l "I don't know why, but\nI'm really irritated…{#ch29_3_n185}"
        voice "ch29.3_h_022"
        h "Familiar, you mustn't say such things\nto a girl.{#ch29_3_n186}"
        voice "ch29.3_s_038"
        s "I know.\nSorry, Louise.\nI was just trying to cheer you up.{#ch29_3_n187}"
        voice "ch29.3_l_015"
        l "Hmph…{#ch29_3_n188}"
        th "She's cute like this, but\nit's not the real Louise…{#ch29_3_t022}"
        jump sel_join_321_hub321_ch29_3
    else:
        voice "ch29.3_s_039"
        s "Shall I sing you a lullaby?{#ch29_3_n189}"
        voice "ch29.3_h_023"
        h "Louise isn't that much of a child.{#ch29_3_n190}"
        voice "ch29.3_s_040"
        s "Haha, right…{#ch29_3_n191}"
        jump sel_join_321_hub321_ch29_3

label sel_join_321_hub321_ch29_3:
    voice "ch29.3_s_041"
    s "Well, I'll get back to my patrol.\nSleep quietly, okay?{#ch29_3_n192}"
    $ dissolve_fx("ev00b", type="cg")  # PROVISIONAL symbolic CG
    th "……{#ch29_3_t023}"
    voice "ch29.3_s_042"
    s "Well, she's already asleep.{#ch29_3_n193}"
    voice "ch29.3_h_024"
    h "Hehe.\nLet's go, Familiar.{#ch29_3_n194}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    return
