# RENPY_GAME/game/chapters/2/script-ch2_1.rpy
# Part 2_1: canonical JA source chapter_02_scenes0012-0021.txt lines 1-748
# (scenes 0012-0014, 137 voices). EN base from JA; JA/RU in tl/{japanese,russian}.
# BGM/SE/CG/sprites/layers: no proven id-to-asset mapping -> PROVISIONAL, not guessed.
# 【条件分岐】 targets taken verbatim from events_full (*param_up/*param_none/*param_down).

label ch2:

    call overlay_screen("title", "The Town Where We Met") from _call_overlay_screen_13
    th "We entered the book and walked through a town along the shore."
    th "We didn't run into Louise in particular, and nothing much happened either."
    th "Then we heard something from an old lady at a shop."
    th "She said a mermaid appears off this coast. That has to be the clue to finishing the book."
    th "So we went out to the beach and began looking for the mermaid…"
    voice "ch2_s_001"
    s "Hmm… I don't see any mermaids."
    # 【好感度】sie + -> f.like_sie+=10 (events_full line 139)
    $ update_sympathy(10, char_key="siesta")
    voice "ch2_si_001"
    si "You're right, I don't see any either… Do you think that story was true?"
    # 【好感度】ere + -> f.like_ere+=5 (events_full line 159)
    $ update_sympathy(5, char_key="eleonore")
    voice "ch2_e_001"
    e "Judging by how the story is going, I'm sure it's true."
    voice "ch2_e_002"
    e "And it must be the key to finishing the book, don't you think?"
    voice "ch2_g_001"
    g "…Mm! I've spotted a cutie. I'll go gather a little information."
    voice "ch2_s_002"
    s "Hey, Guiche!"
    th "That jerk. The moment we get out of this book, I'm telling Montmorency about him!"
    # 【好感度】tav + -> f.like_tav+=10 (events_full line 222)
    $ update_sympathy(10, char_key="tabitha")
    voice "ch2_t_001"
    t "It's all right. He'll come back defeated."
    th "Is that supposed to be reassuring?"
    voice "ch2_s_003"
    s "Forget him — the mermaid! We can't finish the book without finding her."
    voice "ch2_si_002"
    si "That's true…"
    t "……{#ch2_1_016}"
    voice "ch2_si_003"
    si "…Miss Tabitha? Is something wrong?"
    voice "ch2_t_002"
    t "…He's late."
    voice "ch2_si_004"
    si "Late? Do you mean Monsieur de Gramont?"
    voice "ch2_t_003"
    t "If he were acting as usual, he'd be back by now, half in tears. My calculations and the timing don't match."
    th "What kind of calculations is she doing? I want to ask, but I'm afraid of the answer."
    voice "ch2_s_004"
    s "Now that you mention it, he is awfully late… Usually he'd have been dumped ages ago."
    voice "ch2_si_005"
    si "…N-no way! You don't think he despaired and threw himself into the sea, do you…?"
    voice "ch2_e_003"
    e "Surely not."
    voice "ch2_t_004"
    t "Impossible."
    voice "ch2_s_005"
    s "Definitely."
    voice "ch2_si_006"
    si "…Yes, of course."
    voice "ch2_s_006"
    s "Where on earth is Guiche…?"
    voice "ch2_t_005"
    t "There he is."
    th "Huh! She found him fast!"
    voice "ch2_si_007"
    si "Huh? Where?"
    voice "ch2_t_006"
    t "Over there, at the water's edge."
    voice "ch2_e_004"
    e "…He seems to be talking to a girl. Ah — he's been turned down. And now he's calling out to another girl."
    voice "ch2_s_007"
    s "That bastard… He never fails to live down to expectations."
    voice "ch2_e_005"
    e "Wait — isn't that Louise?"
    voice "ch2_s_008"
    s "Really? Ah, it is Louise. Let's go over."
    voice "ch2_si_008"
    si "Saito-san, wait for me!!"
    unk "……{#ch2_1_038}"
    voice "ch2_s_009"
    s "Louise!!"
    unk "……{#ch2_1_040}"
    voice "ch2_s_010"
    s "Louise, what's wrong? Why aren't you talking?"
    voice "ch2_si_009"
    si "Saito-san, please calm down. This world's Miss Vallière seems unable to speak."
    voice "ch2_s_011"
    s "She can't speak?"
    t "……{#ch2_1_044}"
    voice "ch2_si_010"
    si "Um… what should we call you?"
    voice "ch2_s_012"
    s "It's like she's writing in the sand. Let's see… L-o-u-i-s-e…?"
    voice "ch2_si_011"
    si "So it's all right to call you Louise?"
    l "……{#ch2_1_048}"
    voice "ch2_e_006"
    e "She's nodding."
    voice "ch2_s_013"
    s "I see, so her name's Louise. And is it true she can't talk?"
    l "……{#ch2_1_051}"
    voice "ch2_si_012"
    si "Y-yes… She really can't seem to talk."
    l "……{#ch2_1_053}"
    voice "ch2_si_013"
    si "But it must be hard, not being able to speak."
    voice "ch2_s_014"
    s "Yeah… Wait, if that's the case, what was she doing out here?"
    voice "ch2_e_007"
    e "Saito… Louise must have her reasons. Show a little more delicacy, would you?"
    l "……{#ch2_1_057}"
    voice "ch2_si_014"
    si "Wait a moment. Um… S-a-g-a-s-h-i-m-o-n-o?"
    voice "ch2_t_007"
    t "A lost item."
    voice "ch2_s_015"
    s "Hmm? You mean she's looking for something?"
    th "That might be the key to finishing the book…"
    l "……{#ch2_1_062}"
    voice "ch2_g_002"
    g "A lost item… On this whole wide beach? That sounds like a lot of work."
    voice "ch2_e_008"
    e "It depends on what it is. If it's something small, it'd be hopeless."
    l "……{#ch2_1_065}"
    voice "ch2_s_016"
    s "A lost item, huh…"
    $ choice_result = None
    menu:
        "Some keepsake, perhaps?":
            $ choice_result = "ch2_1_keep"
        "Money… or something?":
            $ choice_result = "ch2_1_money"
        "Could it be her lost swimsuit?!":
            $ choice_result = "ch2_1_swim"
    if choice_result == "ch2_1_keep":
        jump ch2_1_keep
    if choice_result == "ch2_1_money":
        jump ch2_1_money
    if choice_result == "ch2_1_swim":
        jump ch2_1_swim
    jump ch2_1_swim

label ch2_1_keep:

    voice "ch2_s_017"
    s "Something with a memory attached, perhaps?"
    voice "ch2_si_015"
    si "A keepsake… It would be sad to lose something like that, wouldn't it?"
    voice "ch2_t_008"
    t "But she's shaking her head."
    # 【好感度】riz + -> f.like_riz+=10 (events_full line 861)
    $ update_sympathy(10, char_key="louise")
    # ツンデレパラメータ 80: separate mechanic absent (DEFERRED, see ch2/1.md)
    l "……{#ch2_1_070}"
    voice "ch2_g_003"
    g "Well, well… Maybe just a little off?"
    voice "ch2_s_018"
    s "So I was slightly off, huh…"
    jump ch2_1_join

label ch2_1_money:

    voice "ch2_s_019"
    s "Is it money?"
    voice "ch2_e_009"
    e "Hmm… If that were it, I suppose I could understand why she'd be desperate."
    voice "ch2_t_009"
    t "Money matters."
    l "……{#ch2_1_076}"
    voice "ch2_si_016"
    si "But it doesn't seem to be that."
    jump ch2_1_join

label ch2_1_swim:

    voice "ch2_s_020"
    s "Got it! She's looking for her lost swimsuit!"
    voice "ch2_g_004"
    g "What! Is that true! Then I simply must be the one to…"
    voice "ch2_s_021"
    s "Hold it! No stealing a march on me!"
    # 【好感度】sie - -> f.like_sie-=10 (events_full line 991)
    $ update_sympathy(-10, char_key="siesta")
    voice "ch2_si_017"
    si "…Saito-san?"
    # 【好感度】ere - -> f.like_ere-=10 (events_full line 1005)
    $ update_sympathy(-10, char_key="eleonore")
    voice "ch2_e_010"
    e "These lecherous brats…"
    # 【好感度】tav - -> f.like_tav-=10 (events_full line 1019)
    $ update_sympathy(-10, char_key="tabitha")
    voice "ch2_t_010"
    t "Pervert."
    # 【好感度】riz - -> f.like_riz-=10 (events_full line 1033)
    $ update_sympathy(-10, char_key="louise")
    # ツンデレパラメータ -80: separate mechanic absent (DEFERRED, see ch2/1.md)
    l "……{#ch2_1_084}"
    voice "ch2_s_022"
    s "Don't be like that… It was a playful Tristain joke."
    l "……{#ch2_1_086}"

label ch2_1_join:

    voice "ch2_s_023"
    s "Anyway, she's lost something, right? Then we'll help her look."
    voice "ch2_si_018"
    si "Yes, more people will make it go faster."
    voice "ch2_t_011"
    t "A mass search is the first rule of finding things."
    l "……{#ch2_1_090}"
    voice "ch2_g_005"
    g "Come on, don't be shy. Tell us what you've lost."
    l "……{#ch2_1_092}"
    voice "ch2_s_024"
    s "Huh?! Ah! W-wait!!!"
    voice "ch2_si_019"
    si "…She left."
    voice "ch2_s_025"
    s "Did I say something that upset her?"
    voice "ch2_t_012"
    t "Perhaps our help was unwanted."
    voice "ch2_e_011"
    e "True. Kindness isn't always welcome."
    voice "ch2_s_026"
    s "……{#ch2_1_098}"
    th "A lost item…"
    jump ch2_1_s2

label ch2_1_s2:

    call overlay_screen("title", "The Town Where We Met{#ch2_1_s2}") from _call_overlay_screen_14
    voice "ch2_si_020"
    si "Maybe Miss Vallière is the mermaid."
    voice "ch2_s_027"
    s "I see… Given how the story is going, that's a possibility."
    voice "ch2_g_006"
    g "But Louise had proper legs."
    voice "ch2_e_012"
    e "Why would legs come into it?"
    voice "ch2_g_007"
    g "Well, when you think of a mermaid, the lower half is a fish and the upper half is a beautiful woman, isn't it?"
    voice "ch2_s_028"
    s "Ah… Yeah, that's the image I have too."
    voice "ch2_si_021"
    si "But what if those legs were given to her…?"
    voice "ch2_t_013"
    t "The legend of the Little Mermaid."
    voice "ch2_si_022"
    si "Yes, the legend of the Little Mermaid. I read it after we entered this book."
    voice "ch2_si_023"
    si "The mermaid living in the sea falls in love with a prince at first sight and gains human legs in exchange for her voice."
    th "Now that I think about it, I feel like I read a story like that as a kid."
    voice "ch2_g_008"
    g "Good grief, you're a romantic, Siesta."
    voice "ch2_si_024"
    si "N-not that there's anything wrong with it! Girls always dream of a prince."
    th "Louise a mermaid… Hmm. If that's true, what on earth was she looking for?"
    voice "ch2_si_025"
    si "…Saito-san?{#ch2_1_114}"
    th "I don't know — I can't stop thinking about it. If I go now… maybe I can still catch her."
    voice "ch2_s_029"
    s "Siesta…"
    voice "ch2_si_026"
    si "Huh? Y-yes, what is it?"
    voice "ch2_s_030"
    s "Sorry, I'm going after Louise. I feel like I can still catch her."
    voice "ch2_si_027"
    si "H-huh?! Wait… Saito-san!"
    voice "ch2_si_028"
    si "……{#ch2_1_120}"
    voice "ch2_si_029"
    si "He's gone…"
    jump ch2_1_s3

label ch2_1_s3:

    call overlay_screen("title", "The Town Where We Met{#ch2_1_s3}") from _call_overlay_screen_15
    # events_full line 1537: eval f.tmp_bk1b_03 = 0
    $ tmp_bk1b_03 = 0
    th "…Ah! There she is!"
    th "Finally found her… I never thought it would take this long."
    th "Anyway, for now…"
    $ choice_result = None
    menu:
        "Call out right away.":
            $ choice_result = "ch2_1_early"
        "Wait a little and watch.":
            $ choice_result = "ch2_1_wait"
        "Is it all right to call out?":
            $ choice_result = "ch2_1_hesitate"
    if choice_result == "ch2_1_early":
        jump ch2_1_early
    if choice_result == "ch2_1_wait":
        jump ch2_1_wait
    if choice_result == "ch2_1_hesitate":
        jump ch2_1_hesitate
    jump ch2_1_early

label ch2_1_early:

    th "I have to call out to her."
    th "I finally found her — if I lose her now, this was all for nothing."
    # events_full line 1592: eval f.tmp_bk1b_03 = 1
    $ tmp_bk1b_03 = 1
    jump ch2_1_join2

label ch2_1_wait:

    th "…Maybe I should watch her a bit longer before calling out."
    th "Wait… From the outside, I must look like a total creep."
    th "N-no, I'll call out right away."
    # events_full line 1613: eval f.tmp_bk1b_03 = 2
    $ tmp_bk1b_03 = 2
    jump ch2_1_join2

label ch2_1_hesitate:

    th "…It's okay to call out to her, right?"
    th "We've only just met — could she think I'm annoying for following her?"
    # events_full line 1648: eval f.tmp_bk1b_03 = 3
    $ tmp_bk1b_03 = 3

label ch2_1_join2:

    voice "ch2_s_031"
    s "……{#ch2_1_132}"
    th "Ugh! There's no point thinking about it now. Time for a suicide charge!"
    voice "ch2_s_032"
    s "Heeeey!"
    # 【条件分岐】events_full 1699-1702: if tmp_bk1b_03 == 1 -> *param_up,
    #                                  2 -> *param_none, 3 -> *param_down, else -> *param_end
    if tmp_bk1b_03 == 1:
        jump ch2_1_param_up
    if tmp_bk1b_03 == 2:
        jump ch2_1_param_none
    if tmp_bk1b_03 == 3:
        jump ch2_1_param_down
    jump ch2_1_param_end

label ch2_1_param_up:

    # 【好感度】riz + -> f.like_riz+=10 (events_full line 1711); *param_up
    $ update_sympathy(10, char_key="louise")
    # ツンデレパラメータ 80: separate mechanic absent (DEFERRED, see ch2/1.md)
    jump ch2_1_param_end

label ch2_1_param_none:

    # *param_none: no sympathy change (events_full 1719-1727)
    jump ch2_1_param_end

label ch2_1_param_down:

    # 【好感度】riz - -> f.like_riz-=10 (events_full line 1736); *param_down
    $ update_sympathy(-10, char_key="louise")
    # ツンデレパラメータ -80: separate mechanic absent (DEFERRED, see ch2/1.md)

label ch2_1_param_end:

    l "……{#ch2_1_135}"
    voice "ch2_s_033"
    s "Phew, phew… I finally found you."
    voice "ch2_s_034"
    s "I couldn't find you at all, so I… I searched everywhere."
    l "……{#ch2_1_138}"
    voice "ch2_s_035"
    s "I wanted to talk with you a little more. We only just met — saying goodbye after that would be lonely, wouldn't it?"
    voice "ch2_s_036"
    s "So let's be friends a little more… Wait, now I sound just like Guiche."
    l "……{#ch2_1_141}"
    voice "ch2_s_037"
    s "But I really do want to talk… Ah!"
    l "……{#ch2_1_143}"
    th "Right… The Louise in this book can't talk, can she."
    voice "ch2_s_038"
    s "…Sorry. I wasn't thinking."
    l "……{#ch2_1_146}"
    voice "ch2_s_039"
    s "It's just… I can't stop thinking about you."
    voice "ch2_s_040"
    s "Looking for something must be hard, and I'd like to help if I can…"
    voice "ch2_s_041"
    s "…Huh? Whoa!"
    th "W-what! She suddenly grabbed my arm…"
    l "…! …!"
    voice "ch2_s_042"
    s "What's gotten into you… Okay, okay! I understand!"
    voice "ch2_s_043"
    s "I'll follow you, so don't pull so hard."
    voice "ch2_s_044"
    s "…Here?"
    l "……{#ch2_1_155}"
    voice "ch2_s_045"
    s "There's nothing here, just an ordinary beach…"
    l "……{#ch2_1_157}"
    th "What is she pointing at on the sand…?"
    voice "ch2_s_046"
    s "…Ah, of course — she's writing it down."
    l "……{#ch2_1_160}"
    voice "ch2_s_047"
    s "Okay, now we can talk."
    l "……{#ch2_1_162}"
    voice "ch2_s_048"
    s "So… um."
    l "……{#ch2_1_164}"
    voice "ch2_s_049"
    s "Hm? R-e-a-l-l-y? You're writing?"
    voice "ch2_s_050"
    s "Of course. It's something important you've lost, isn't it?"
    l "……{#ch2_1_167}"
    voice "ch2_s_051"
    s "You… were you worried because you couldn't find it?"
    l "……{#ch2_1_169}"
    voice "ch2_s_052"
    s "Y-o-u c-a-n't do it alone anymore."
    voice "ch2_s_053"
    s "I'll help you too, so let's do our best."
    l "……{#ch2_1_172}"
    voice "ch2_s_054"
    s "So… what are you looking for? Even a drawing would do — can you tell me?"
    l "……{#ch2_1_174}"
    th "Oh, it looks like she'll tell me this time."
    voice "ch2_s_055"
    s "Erm… A bottle?"
    l "……{#ch2_1_177}"
    voice "ch2_s_056"
    s "A bottle… Yeah, that'd be hard to find on a beach."
    l "……{#ch2_1_179}"
    voice "ch2_s_057"
    s "Even so, it's important to you. Then I have to find it, no matter what."
    l "……{#ch2_1_181}"
    voice "ch2_s_058"
    s "By the way… It's not an empty bottle or anything, is it?"
    l "……{#ch2_1_183}"
    voice "ch2_s_059"
    s "R-right! There's something inside it, right? S-sorry for asking something weird."
    th "Thank goodness… If it were just picking up an empty bottle, I might have given up."
    voice "ch2_s_060"
    s "All right! Then let's get right to it…"
    voice "ch2_si_030"
    si "Saito-saaan!!!"
    voice "ch2_s_061"
    s "…Siesta?"
    voice "ch2_si_031"
    si "I finally found you. Please don't disappear on your own again."
    voice "ch2_s_062"
    s "S-sorry…"
    l "……{#ch2_1_191}"
    voice "ch2_si_032"
    si "Saito-san, why did you chase after Miss Vallière?"
    voice "ch2_s_063"
    s "That's…"
    th "　・　・{#ch2_1_194}"
    voice "ch2_g_009"
    g "Hmm, so she's looking for a bottle… That's certainly troublesome."
    voice "ch2_t_014"
    t "If it's buried in the sand, it'll be hard to find."
    voice "ch2_e_013"
    e "Even so, it must be important enough that you have to find it."
    l "……{#ch2_1_198}"
    voice "ch2_si_033"
    si "Yes. Let's split up and search."
    voice "ch2_s_064"
    s "…True."
    voice "ch2_t_015"
    t "Considering how big this place is, we should hurry."
    voice "ch2_e_014"
    e "Yes. Once the sun sets, we won't be able to search at all."
    voice "ch2_e_015"
    e "And if there's something inside, someone else might pick it up."
    voice "ch2_s_065"
    s "Right, then let's hurry!"
    l "……{#ch2_1_205}"
    $ sprite_choice([
        {"char": "siesta", "text": "Beach{#ch2_1_map00}", "target": "ch2_1_map_00"},
        {"char": "saito", "text": "Beach{#ch2_1_map01}", "target": "ch2_1_map_01"},
        {"char": "louise", "text": "Town along the shore", "target": "ch2_1_map_02"},
        {"char": "tabitha", "text": "Beach{#ch2_1_map03}", "target": "ch2_1_map_03"},
    ])
    jump ch2_2

label ch2_1_map_00:

    # PROVISIONAL / ???: events_full storage BK1B_M00.ks (JA 'scene ?') has no
    # resolved label in the not-yet-ported parts 2_2..2_4; temporary jump to ch2_2.
    jump ch2_2

label ch2_1_map_01:

    # PROVISIONAL / ???: events_full storage BK1B_M01.ks (JA 'scene 19') has no
    # resolved label in the not-yet-ported parts 2_2..2_4; temporary jump to ch2_2.
    jump ch2_2

label ch2_1_map_02:

    # events_full BK1B_M02.ks = JA 'scene 20' -> real label in part 2_4.
    # Was a temporary jump to ch2_2 (PROVISIONAL); closed by S4, see ch2/4.md §2.
    jump ch2_4

label ch2_1_map_03:

    # events_full BK1B_M03.ks = JA 'scene 21' -> real label in part 2_4.
    # Was a temporary jump to ch2_2 (PROVISIONAL); closed by S4, see ch2/4.md §2.
    jump ch2_4_s2
