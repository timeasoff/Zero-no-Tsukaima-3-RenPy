# ============================================================
# Chapter 15, part 1 — script-ch15_1.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_15_scenes0177-0189.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_15_scenes0177-0189.txt
# Chapter 15 = source chapter_15 (scenes 0177..0189, 13 scenes, 400 voices total).
# Part 1 = scenes 0177 + 0178 + 0179 = 121 voices. label ch15; jump ch15_2.
# scene 0179 ends with 【移動】森→scene 186/187/188/189 (NOT → next scene 180);
#   targets scene0186_ch15_3 / scene0187_ch15_3 / scene0188_ch15_3 / scene0189_ch15_4 (later parts); boundary jump ch15_2.
# ============================================================

label ch15:

    call scene0177_ch15_1
    call scene0178_ch15_1
    call scene0179_ch15_1

    # part boundary 15_1 -> 15_2 (scene 0179 has no `→ next scene 180`; see 【移動】 in scene 0179)
    jump ch15_2

    return

# ============================ scene 0177 ============================
label scene0177_ch15_1:
    # [TITLE title("『ドラゴンを探すの！』")]; one title-card per part; K=159
    call overlay_screen("酒場", "Find the Dragon!{#ch15_1_title}") from _call_overlay_screen_159
    $ fade_fx("flblack", hide=True)
    $ fade_fx("酒場 昼", new_music="bgmb09", hide=True)  # PROVISIONAL symbolic
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")
    s "…{#ch15_1_dup2}"
    s "…{#ch15_1_dup3}"
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")
    $ show_sprites("サイト ＲＰＧ服")
    voice "ch15_l_001"
    l "Saito! What's wrong? You look spaced out!?"
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    voice "ch15_s_001"
    s "…Huh?{#ch15_1_dup2}"
    th "Whoa, I lost my train of thought…"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")
    th "Ever since I entered this book's world, there's been no rest. I might be hitting my limit…"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")
    voice "ch15_l_002"
    l "You weren't… not listening to a word I said, were you!?"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15_s_002"
    s "…{#ch15_1_dup4}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    th "I don't even remember what we were talking about…"
    th "But if I ask all kinds of questions now, Louise will naturally get angry, and things will get even messier"
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    th "For now, I should just play along and try to remember on my own"
    $ show_sprites("サイト ポーズＢ")
    voice "ch15_s_003"
    s "Don't worry. I'm listening carefully."
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch15_l_003"
    l "…Really? I couldn't tell."
    # [SPRITE サイト hide]; omitted
    $ show_sprites("モンモランシー 平常 ポーズＡ ＲＰＧ服")
    voice "ch15_m_001"
    m "Louise. You don't need to worry about Saito. Let's just continue our story."
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")
    voice "ch15_l_004"
    l "Wh-What are you saying!? I'm not worried at all!"
    voice "ch15_m_002"
    m "Then all the better. No need to raise your voice."
    $ show_sprites("ルイズ 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15_l_005"
    l "R-Right. Then… uh, where were we?"
    $ show_sprites("モンモランシー ポーズＢ")
    voice "ch15_m_003"
    m "We were on the villagers' testimony."
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")
    voice "ch15_l_006"
    l "That's right. The target apparently ate livestock in a nearby village, then flew off south."
    voice "ch15_l_007"
    l "From that, we can reasonably conclude the target is hiding in the mountains ahead."
    $ show_sprites("モンモランシー ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15_m_004"
    m "So you're going to go to that mountain, then?"
    $ show_sprites("ルイズ 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15_l_008"
    l "Of course. It's pointless unless I see it for myself, isn't it?"
    $ show_sprites("モンモランシー 平常 ポーズＢ")
    voice "ch15_m_005"
    m "Is that so? Don't you think it's unnecessary to go?"
    $ show_sprites("モンモランシー 平常 ポーズＡ ＲＰＧ服")
    voice "ch15_m_006"
    m "I think telling the subjugation squad that's about to be dispatched that it's in the mountains is enough."
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")
    voice "ch15_l_009"
    l "That's not nearly enough. Our unit's mission is reconnaissance. Such a half-baked report wouldn't suffice at all."
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 笑い")
    voice "ch15_l_010"
    l "Come on, let's go find it right away!"
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("ティファニア 平常 ポーズＡ ＲＰＧ服")
    $ update_sympathy(10, char_key="tiffania")
    voice "ch15_tf_001"
    tf "Wait a moment."
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")
    voice "ch15_l_011"
    l "What!? We were just getting excited!"
    $ show_sprites("ティファニア ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15_tf_002"
    tf "I-I'm sorry. But even if it is there, it'd be hard for us alone to find where in the mountain it is."
    $ show_sprites("ルイズ 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15_l_012"
    l "Why?{#ch15_1_dup2}"
    # [SPRITE ティファニア hide]; omitted
    $ show_sprites("タバサ 平常 ポーズＡ ＲＰＧ服")
    $ update_sympathy(10, char_key="tabitha")
    voice "ch15_t_001"
    t "Mountains are wide."
    # [SPRITE タバサ hide]; omitted
    $ show_sprites("シルフィード 平常 ＲＰＧ服 ポーズＢ")
    $ update_sympathy(10, char_key="sylphid")
    voice "ch15_il_001"
    il "Onee-sama is right. The mountain is vast, isn't it?"
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch15_l_013"
    l "O-Of course I know that. Finding the place in that wide mountain is the recon unit's job, isn't it?"
    # [SPRITE シルフィード hide]; omitted
    $ show_sprites("モンモランシー ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15_m_007"
    m "A job…"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")
    voice "ch15_l_014"
    l "Wh-What's with that attitude!? You're not trying to make fun of me, the commander, are you!?"
    $ show_sprites("モンモランシー ポーズＢ")
    voice "ch15_m_008"
    m "Not at all. I just thought you were a little naive."
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")
    voice "ch15_l_015"
    l "Mmmph!"
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    th "I was under the pretense that I'm a soldier in Louise's recon unit, with her as commander"
    th "Momon, Tabitha, Irukukuu, Tefa, are also members of the same Louise squad"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")
    th "But they keep saying 'target', and I can't remember what the target was… Without knowing that, I can't join in"
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    th "I might get scolded, but my own safety comes first. Let me ask about the target…"
    $ show_sprites("ルイズ")
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch15_s_004"
    s "Hey Louise, what's the mission?"
    $ show_sprites("ルイズ ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15_l_016"
    l "…Huh?{#ch15_1_dup3}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")
    voice "ch15_l_017"
    l "What now?! You really weren't listening! It's the dragon investigation, obviously!"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15_s_005"
    s "A-A dragon!?"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch15_l_018"
    l "That's right! Finding the dragon is our mission!"
    stop sound
    stop music fadeout 2.0
    return

# ============================ scene 0178 ============================
label scene0178_ch15_1:
    $ fade_fx("flblack", hide=True)
    $ fade_fx("酒場 昼", new_music="bgm26", hide=True)  # PROVISIONAL symbolic
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")
    th "A dragon!? You mean that dragon? Seriously?"
    voice "ch15_l_019"
    l "I'm dead serious. You really weren't listening, were you? Now, let's start getting ready."
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch15_s_006"
    s "W-Wait. How are we supposed to find a dragon?"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")
    voice "ch15_l_020"
    l "Dragons are huge, so it's easy, right!?"
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch15_s_007"
    s "Huh…?{#ch15_1_dup2}"
    menu:
        "There's no way it's that easy!":
            $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
            voice "ch15_s_008"
            s "Huh? There's no way it's that easy!"
            $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")
            voice "ch15_l_021"
            l "If it's not easy, so what? I intend to complete the mission I've been given, no matter what!"
            th "Well, that's not exactly what I'm trying to say…"
        "Are dragons really that big?":
            $ show_sprites("サイト ポーズＡ 呆れ")
            voice "ch15_s_009"
            s "…Are dragons really that big?"
            $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")
            voice "ch15_l_022"
            l "They're called dragons because they're big, right?"
            voice "ch15_s_010"
            s "That's such a rough way to put it…"
            $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            voice "ch15_l_023"
            l "It's not rough! I'm just stating the facts!"
        "Well, if it's big, it's easier to find.":
            $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
            voice "ch15_s_011"
            s "Well, if it's big, it's easier to find, I guess."
            $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
    voice "ch15_l_024"
    l "Yes, exactly."
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")
    voice "ch15_l_025"
    l "Anyway, once you're ready, meet outside! I'll go on ahead!"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 疑念")
    s "…{#ch15_1_dup5}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")
    voice "ch15_l_026"
    l "Saito, answer!"
    $ show_sprites("サイト ＲＰＧ服 怒り ポーズＢ")
    voice "ch15_s_012"
    s "Yes, understood!"
    $ show_sprites("ルイズ 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15_l_027"
    l "Very well."
    voice "ch15_l_028"
    l "Everyone else, don't dawdle either."
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15_s_013"
    s "…{#ch15_1_dup6}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    th "In the end, are we going out with no plan at all?"
    voice "ch15_s_014"
    s "Louise is commander, huh… This book's going to be rough."
    $ show_sprites("モンモランシー 呆れ ＲＰＧ服 ポーズＢ")
    # [SPRITE サイト hide]; omitted
    voice "ch15_m_009"
    m "Yeah… And on top of that, that personality, right? No rest at all is too much."
    # [SPRITE サイト hide]; omitted
    $ show_sprites("タバサ 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch15_t_002"
    t "Rough."
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("シルフィード ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15_il_002"
    il "Geez, I'm so hungry."
    # [SPRITE タバサ hide]; omitted
    $ show_sprites("ティファニア ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15_tf_003"
    tf "I'm troubled…"
    # [SPRITE シルフィード hide]; omitted
    $ show_sprites("モンモランシー ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15_m_010"
    m "But as Louise's attendants, we have to see the story through to the end, don't we?"
    # [SPRITE ティファニア hide]; omitted
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15_s_015"
    s "Ah, that's true. But to end the story…"
    $ show_sprites("モンモランシー ポーズＢ 悲しみ")
    voice "ch15_m_011"
    m "We have to find the dragon that's our mission…"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch15_s_016"
    s "Wait, isn't getting close to a dragon dangerous? Like, it might attack if we approach…"
    voice "ch15_m_012"
    m "Who knows."
    # [SPRITE サイト hide]; omitted
    $ show_sprites("シルフィード ポーズＡ ＲＰＧ服 怒り")
    voice "ch15_il_003"
    il "That's not true! You're just prejudiced!"
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("タバサ ポーズＡ ＲＰＧ服 怒り")
    voice "ch15_t_003"
    t "Be quiet."
    $ show_sprites("シルフィード ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15_il_004"
    il "O-Onee-sama…"
    $ show_sprites("タバサ 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15_t_004"
    t "Not all dragons are the same."
    $ show_sprites("シルフィード ポーズＡ ＲＰＧ服 怒り")
    voice "ch15_il_005"
    il "R-Really! Just like people, there are bad ones and good ones!"
    # [SPRITE シルフィード hide]; omitted
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    th "It all comes down to luck, I guess…"
    $ show_sprites("タバサ 平常 ポーズＡ")
    voice "ch15_t_005"
    t "I checked."
    $ show_sprites("サイト ＲＰＧ服 怒り ポーズＢ")
    voice "ch15_s_017"
    s "Huh?{#ch15_1_dup2}"
    voice "ch15_t_006"
    t "I went to the village where the dragon supposedly appeared and checked."
    $ show_sprites("サイト 疑念")
    th "Since when…"
    # [SPRITE タバサ hide]; omitted
    $ show_sprites("シルフィード ポーズＡ ＲＰＧ服 笑い")
    voice "ch15_il_006"
    il "Irukukuu went, didn't you. Kyui kyui!"
    # [SPRITE シルフィード hide]; omitted
    $ show_sprites("タバサ 平常 ポーズＡ ＲＰＧ服")
    voice "ch15_t_007"
    t "I talked to the villagers and learned a lot."
    voice "ch15_t_008"
    t "The dragon is a lie."
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15_s_018"
    s "…Huh? Really?"
    $ show_sprites("タバサ 平常 ポーズＢ")
    voice "ch15_t_009"
    t "True."
    # [SPRITE サイト hide]; omitted
    $ show_sprites("シルフィード 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch15_il_007"
    il "Um… a certain man accidentally killed some livestock."
    $ show_sprites("シルフィード ポーズＡ ＲＰＧ服 怒り")
    voice "ch15_il_008"
    il "But but, outrageously, he lied that a dragon ate it!"
    $ show_sprites("シルフィード 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15_il_009"
    il "Just then, by coincidence, someone mistook a tree's shadow for a dragon, and it turned into a big fuss."
    voice "ch15_il_010"
    il "It seems the man who first said 'dragon' couldn't take it back once it got serious."
    $ show_sprites("シルフィード 平常 ポーズＡ")
    voice "ch15_il_011"
    il "He's felt guilty ever since, and confessed it to us Irukukuus. Kyui kyui."
    # [SPRITE タバサ hide]; omitted
    $ show_sprites("モンモランシー 平常 ポーズＡ ＲＰＧ服")
    voice "ch15_m_013"
    m "Is that really true? You mean there's no dragon?"
    $ show_sprites("モンモランシー ＲＰＧ服 ポーズＢ 笑い")
    voice "ch15_m_014"
    m "Then, if we tell Louise this, the story's over, isn't it?"
    # [SPRITE シルフィード hide]; omitted
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15_s_019"
    s "Hmm. What do you think, Tabitha?"
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("タバサ ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15_t_010"
    t "Probability: two percent."
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch15_s_020"
    s "…Right."
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")
    th "I don't know if it's because it's a mission, but Louise is oddly fired up. I don't think she'll accept this story"
    th "But I can't just leave it like this either…"
    $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15_s_021"
    s "A-Anyway, I'll try telling Louise from my side."
    stop sound
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    return

# ============================ scene 0179 ============================
label scene0179_ch15_1:
    $ fade_fx("flblack", hide=True)
    $ fade_fx("ジャングル 昼", new_music="bgmb09", hide=True)  # PROVISIONAL symbolic
    $ show_sprites("ルイズ ポーズＡ 呆れ ＲＰＧ服")
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り")
    th "I relayed Tabitha's story to Louise. But…"
    voice "ch15_s_022"
    s "So, apparently the dragon might have been the villagers mistaking something."
    voice "ch15_l_029"
    l "…{#ch15_1_dup7}"
    $ show_sprites("サイト ＲＰＧ服 怒り ポーズＢ")
    voice "ch15_s_023"
    s "Louise! Are you listening?"
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch15_l_030"
    l "I've heard the story many times. But what are you going to do by reporting it? I want firmer evidence."
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch15_s_024"
    s "No, I'm saying…"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")
    voice "ch15_l_031"
    l "The story's over! Stop talking and start moving!"
    $ show_sprites("サイト 呆れ ポーズＢ")
    th "She won't listen at all. What am I supposed to do…"
    # [SPRITE ルイズ hide]; omitted
    $ show_sprites("モンモランシー ポーズＡ ＲＰＧ服 怒り")
    voice "ch15_m_015"
    m "Hey, Saito! Properly persuade Louise."
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch15_s_025"
    s "I-I know!"
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")
    voice "ch15_l_032"
    l "Saito. Her Majesty judged that a dragon exists and gave us this mission."
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch15_l_033"
    l "Doubting that judgment is the same as doubting Her Majesty. You understand?"
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch15_l_034"
    l "What guarantee the villagers' testimony isn't a sham? What about the situation on the ground? Overturning the mission without even that is a big deal, you know?"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    th "I see — if it's an imperial order, overturning it would be a big deal"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")
    th "At worst, I might have to punish that villager…"
    # [SPRITE サイト hide]; omitted
    $ show_sprites("モンモランシー ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15_m_016"
    m "I get the point. But commander, do you have any effective means of finding the dragon?"
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch15_l_035"
    l "…Effective? Means?"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 笑い")
    voice "ch15_l_036"
    l "Of course. We'll find it with our superb senses and our trained mental strength!"
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("タバサ 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch15_t_011"
    t "In other words, guts and grit."
    # [SPRITE タバサ hide]; omitted
    $ show_sprites("シルフィード ＲＰＧ服 ポーズＢ 笑い")
    voice "ch15_il_012"
    il "No plan at all, huh. Kyui kyui!"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")
    voice "ch15_l_037"
    l "S-Shut up! You're making fun of the commander again! Guts and grit are fine!"
    # [SPRITE シルフィード hide]; omitted
    $ show_sprites("モンモランシー ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15_m_017"
    m "Look, that's not what I mean…"
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15_s_026"
    s "Momon, leave this to me."
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15_l_038"
    l "Wh-What."
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch15_s_027"
    s "We're not making fun of the commander. We're almost at the foot of the mountain. We're talking about what to do after that."
    $ show_sprites("サイト 悲しみ")
    voice "ch15_s_028"
    s "Guts and grit are good, but I'm asking what concretely to do from here."
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15_l_039"
    l "Th-That's…{#ch15_1_dup2}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")
    voice "ch15_l_040"
    l "I-I've been thinking about it properly!"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch15_s_029"
    s "Really? Then what are you going to do? Tell me."
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15_l_041"
    l "Um…{#ch15_1_dup2}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 笑い")
    voice "ch15_l_042"
    l "O-Oh, right! I was going to have everyone split up to search!"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    th "If there is a dragon, splitting up seems dangerous…"
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    th "Well, there isn't actually a dragon, so I guess it doesn't matter…"
    $ show_sprites("サイト ポーズＢ")
    voice "ch15_s_030"
    s "That should let us check faster. Is everyone okay with that?"
    # [SPRITE ルイズ hide]; omitted
    $ show_sprites("ティファニア 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15_tf_004"
    tf "I don't mind."
    # [SPRITE サイト hide]; omitted
    $ show_sprites("モンモランシー 平常 ポーズＡ ＲＰＧ服")
    voice "ch15_m_018"
    m "Nothing to be done."
    # [SPRITE ティファニア hide]; omitted
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")
    voice "ch15_l_043"
    l "Then let's part ways here."
    voice "ch15_l_044"
    l "Return to the dining hall from before by sunset. Understood?"
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    voice "ch15_s_031"
    s "Yeah.{#ch15_1_dup2}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch15_l_045"
    l "Then let's go!"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    th "And she charged straight into the forest. She's not even assigning search areas"
    s "…{#ch15_1_dup8}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")
    th "Even if there were a dragon in this mountain, it doesn't seem likely we'd get any results…"
    th "Even so, I should at least check"
    $ show_sprites("サイト ポーズＡ")
    th "Now then, where should I go…"
    stop sound
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    # scene 0179 ends with 【移動】森→scene 186/187/188/189 (NOT → next scene 180); `moveinit/move` NOT ported;
    # targets in later parts scene0186_ch15_3 / scene0187_ch15_3 / scene0188_ch15_3 / scene0189_ch15_4
    $ sprite_choice([
        {"text": "Forest", "target": "scene0186_ch15_3"},  # 森 -> scene 186 (BK6A_M00)
        {"text": "Forest", "target": "scene0187_ch15_3"},  # 森 -> scene 187 (BK6A_M01)
        {"text": "Forest", "target": "scene0188_ch15_3"},  # 森 -> scene 188 (BK6A_M02)
        {"text": "Forest", "target": "scene0189_ch15_4"},  # 森 -> scene 189 (BK6A_M03)
    ])
    return
