# RENPY_GAME/game/chapters/1/script-ch1_5.rpy
# Part 1_5 (final): canonical JA source chapter_01_scenes0000-0011.txt lines 2079-2544.
# Scene 0009 choice branches 2/3 + join, scene 0010 (M02/jungle), scene 0011 (M03/camp2).
# EN base written from JA; JA/RU translations in tl/{japanese,russian}.
# BGM/SE/CG/sprites/layers have no proven id-to-asset mapping and are not ported
# (see WORKFLOW/reports/ch1/5.md and WORKFLOW/reports/log.md).


label ch1_5:

    jump ch1_5_s9_join

label ch1_5_s9_watch:

    $ show_sprites("サイト 平常")
    voice "ch1.s_148"
    s "I'm watching you, make no mistake."
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch1.l_160"
    l "Even so… It is a fact that you were scoring points."
    $ show_sprites("サイト 水着 ポーズＡ 怒り")
    voice "ch1.s_149"
    s "So what? There's nothing wrong with scoring points."
    $ show_sprites("サイト ポーズＢ")
    voice "ch1.s_150"
    s "It's something that needs doing, isn't it? Someone has to do it."
    voice "ch1.s_151"
    s "So I did it—why wouldn't that deserve credit?!"
    # 【好感度】 source line 2093: up
    $ update_sympathy(10, char_key="louise")
    # 【好感度】 source line 2094: tundere parameter 80 — no separate Ren'Py mechanic (DEFERRED)
    $ show_sprites("ルイズ ポーズＡ 笑い")
    $ tndl(80)
    voice "ch1.l_161"
    l "Saito… thank you."
    jump ch1_5_s9_join

label ch1_5_s9_everyone:

    $ show_sprites("サイト 平常")
    voice "ch1.s_152"
    s "It's fine. Everyone will understand."
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch1.l_162"
    l "True… But even if they don't understand, that is fine by me."
    voice "ch1.l_163"
    l "I'm just doing what I believe I should do."

label ch1_5_s9_join:

    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch1.l_164"
    l "Come on, let's keep cleaning."
    voice "ch1.l_165"
    l "Saito, don't just stand there—help me. There's plenty of heavy stuff to move."
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch1.s_153"
    s "Ah. Got it."
    # End of scene 0009 (MAPDEST move): return to the map via the wrapper.
    return

label ch1_5_s10:

    call overlay_screen("title", "{#ch1_5_2121}Survival Island") from _call_overlay_screen_11
    stop music fadeout 1.0
    play music bgmb10  # PROVISIONAL: JA BGM bgmb10, no numeric K
    $ show_sprites(("ルイズ 平常 水着 ポーズＡ", "サイト 水着 呆れ ポーズＢ"))
    voice "ch1.s_154"
    s "Hey, what are you planning to do, coming all the way out here?"
    voice "ch1.l_166"
    l "What do you mean? I'm gathering ingredients. I want to make up for what I wasted yesterday, myself."
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch1.s_155"
    s "I see… Well, that is a good attitude. So then… hm?"
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch1.l_167"
    l "Saito? Something wrong?"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch1.s_156"
    s "Shh! Quiet…"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch1.l_168"
    l "Hm?"
    voice "ch1.s_157"
    s "Something… I hear something."
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch1.l_169"
    l "…I don't hear anything, though."
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch1.s_158"
    s "…It is over here!"
    play sound "seb35"
    $ show_sprites(None)
    voice "ch1.l_170"
    l "Ah!? Saito!"
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    voice "ch1.l_171"
    l "Hey! Don't just take off like that! What if we get separated?!"
    $ show_sprites(("ルイズ", "サイト 水着 怒り ポーズＢ"))
    voice "ch1.s_159"
    s "It should be around here… Ah!"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_172"
    l "What now—what's going… Aah!! C-Cattleya!!"
    th "Cattleya's surrounded by a pack of animals! If they attack her like this—!"
    # 【好感度】 source line 2185: up
    $ update_sympathy(5, char_key="cattleya")
    $ show_sprites(("カトレア 平常 水着 ポーズＡ", "カトレア 平常 ポーズＢ"))
    voice "ch1.c_046"
    c "…Oh? Louise and Saito-san. What are you doing in a place like this?"
    $ show_sprites(("カトレア", "ルイズ 水着 ポーズＡ 怒り"))
    voice "ch1.l_173"
    l "Wh-what do you mean—this is no time to be so casual!"
    $ show_sprites("サイト 水着 ポーズＡ 怒り")
    voice "ch1.s_160"
    s "Exactly! We'll help her right away!"
    $ show_sprites("カトレア ポーズＢ")
    voice "ch1.c_047"
    c "Help her? What do you mean?"
    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1.s_161"
    s "…Huh?"
    $ show_sprites("カトレア 悲しみ")
    voice "ch1.c_048"
    c "Oh, is someone in trouble?! If so, I have to help too…"
    th "No, no, no! That is not it at all!"
    $ show_sprites("サイト 疑念")
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1.l_174"
    l "{#ch1_5_2211}……"
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_175"
    l "…Hey, Saito. Does something seem off to you?"
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_162"
    s "What a coincidence. I was thinking the same thing."
    $ show_sprites("カトレア 平常 水着 ポーズＢ")
    voice "ch1.c_049"
    c "…Yes?"
    voice "ch1.s_163"
    s "Um, Cattleya…"
    $ show_sprites("カトレア ポーズＡ")
    voice "ch1.c_050"
    c "Yes?"
    voice "ch1.s_164"
    s "Aren't you being attacked?"
    $ show_sprites("カトレア ポーズＡ")
    voice "ch1.c_051"
    c "Huh? Me? No, nothing of the sort."
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_176"
    l "But the animals…"
    $ show_sprites("カトレア ポーズＢ 笑い")
    voice "ch1.c_052"
    c "Oh, you mean these little ones. Actually… for some reason, they've taken a liking to me…"
    $ show_sprites("サイト 水着 ポーズＡ 疑念")
    voice "ch1.s_165"
    s "Taken a liking to you…?"
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1.l_177"
    l "Wild animals?! I can't believe it."
    $ show_sprites("カトレア ポーズＢ 悲しみ")
    voice "ch1.c_053"
    c "I can hardly believe it myself, but there it is…"
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_166"
    s "So we just have to accept it as fact, huh."
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1.l_178"
    l "{#ch1_5_2250}……"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch1.l_179"
    l "But… what do we do about this?"
    $ show_sprites("カトレア ポーズＡ")
    voice "ch1.c_054"
    c "What to do? I don't know myself."
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch1.l_180"
    l "We can't leave it like this forever, can we?"
    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1.s_167"
    s "Yeah…"
    $ choice_result = None
    menu:
        "Well, we might as well let them go.":
            $ choice_result = "ch1_5_s10_release"
        "Meat! A feast is ours!":
            $ choice_result = "ch1_5_s10_meat"
        "Why don't we keep them?":
            $ choice_result = "ch1_5_s10_keep"

    if choice_result == "ch1_5_s10_release":
        jump ch1_5_s10_release
    if choice_result == "ch1_5_s10_meat":
        jump ch1_5_s10_meat
    if choice_result == "ch1_5_s10_keep":
        jump ch1_5_s10_keep
    else:
        jump ch1_5_s10_release

label ch1_5_s10_release:

    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_168"
    s "Well, I guess we should just let them go."
    # 【好感度】 source line 2267: up
    $ update_sympathy(10, char_key="cattleya")
    # 【好感度】 source line 2268: tundere parameter -80 — no separate Ren'Py mechanic (DEFERRED)
    $ show_sprites("カトレア 平常")
    $ tndl(-80)
    voice "ch1.c_055"
    c "Yes, that is really the only thing to do, isn't it."
    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1.s_169"
    s "I mean, I couldn't eat them, but keeping them is another matter…"
    $ show_sprites("カトレア ポーズＢ")
    voice "ch1.c_056"
    c "Then I'd like them to live here in the jungle, taking it easy."
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_170"
    s "Right."
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_181"
    l "Well, it can't be helped."
    # End of scene 0010 branch (MAPDEST move): return to the map via the wrapper.
    return

label ch1_5_s10_meat:

    $ show_sprites(("サイト 平常 水着 ポーズＡ", "サイト 水着 ポーズＡ 笑い"))
    voice "ch1.s_171"
    s "Meat! We've got ourselves a feast! A meal just isn't a meal without meat!"
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_182"
    l "A meat dish… I suppose I would like to try that."
    # 【好感度】 source line 2293: down
    $ update_sympathy(-10, char_key="cattleya")
    # 【好感度】 source line 2294: tundere parameter 80 — no separate Ren'Py mechanic (DEFERRED)
    $ show_sprites("カトレア 水着 ポーズＡ 怒り")
    $ tndl(80)
    voice "ch1.c_057"
    c "…You are both joking, aren't you?"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_183"
    l "Eh?! Ah, ha ha. Of course we'd never do anything you dislike, Cattleya."
    voice "ch1.l_184"
    l "H-hey, Saito."
    $ show_sprites("サイト 水着 ポーズＡ 笑い")
    voice "ch1.s_172"
    s "Ah, yeah, that's right. Ha ha ha ha!"
    # End of scene 0010 branch (MAPDEST move): return to the map via the wrapper.
    return

label ch1_5_s10_keep:

    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1.s_173"
    s "Why don't we try keeping them?"
    $ show_sprites("カトレア 平常")
    voice "ch1.c_058"
    c "Keep them… you mean these little ones?"
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1.l_185"
    l "Hey, do you have any idea how many there are? They'd need food and everything."
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_174"
    s "Ah, right."
    $ show_sprites("カトレア ポーズＢ")
    voice "ch1.c_059"
    c "Besides, I don't want to disrupt the life they live now."
    voice "ch1.s_175"
    s "Well, if Cattleya says she is fine, I suppose that is all right…"
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_186"
    l "Honestly, stop making me worry like that."
    $ show_sprites("カトレア ポーズＡ 笑い")
    voice "ch1.c_060"
    c "Heh heh, I'm sorry, Louise."
    $ show_sprites("ルイズ 水着 照れ ポーズＡ")
    voice "ch1.l_187"
    l "Y-you don't have to apologize… I-I'm leaving!"
    $ show_sprites("サイト 水着 ポーズＡ 怒り")
    voice "ch1.s_176"
    s "Ah! Hey, Louise!"
    $ show_sprites("カトレア 平常 ポーズＢ")
    voice "ch1.c_061"
    c "Oh my, is she sulking?"
    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1.s_177"
    s "Honestly—if you are going to sulk, don't run off."
    $ show_sprites("カトレア 水着 ポーズＡ 笑い")
    voice "ch1.c_062"
    c "Heh, we had better hurry. She is already out of sight."
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_178"
    s "Sorry. We will catch up with you later."
    $ show_sprites("カトレア 平常 水着 ポーズＢ")
    voice "ch1.c_063"
    c "Mm-hm."
    # End of scene 0010 branch (MAPDEST move): return to the map via the wrapper.
    return

label ch1_5_s11:

    call overlay_screen("title", "{#ch1_5_2356}Survival Island") from _call_overlay_screen_12
    stop music fadeout 1.0
    play music bgm09  # PROVISIONAL: JA BGM bgm09, no numeric K
    $ show_sprites("モンモランシー 水着 ポーズＡ 呆れ")
    voice "ch1.m_011"
    m "Heave… ho. …Phew."
    $ show_sprites(("モンモランシー", "サイト 平常 水着 ポーズＢ"))
    voice "ch1.s_179"
    s "Hey, you are really working hard."
    voice "ch1.m_012"
    m "…Yes, I think so myself."
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_188"
    l "…You look like you are having a rough time."
    $ show_sprites("モンモランシー 平常")
    voice "ch1.m_013"
    m "It is worse than rough. But I volunteered for this, so I'll do what needs doing."
    $ show_sprites("サイト 水着 呆れ ポーズＢ")
    voice "ch1.s_180"
    s "Water is heavy, isn't it."
    $ show_sprites("モンモランシー 怒り ポーズＢ")
    voice "ch1.m_014"
    m "Honestly, Saito, you could help a little."
    $ show_sprites("サイト ポーズＡ")
    voice "ch1.s_181"
    s "But isn't this a lot of water? It's just drinking water, right?"
    $ show_sprites("モンモランシー 呆れ")
    voice "ch1.m_015"
    m "…You just do not get it, do you."
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch1.s_182"
    s "Hah?"
    $ show_sprites("モンモランシー ポーズＢ")
    voice "ch1.m_016"
    m "You have no idea how hard things are for a girl."
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch1.s_183"
    s "Hard? What is hard about it?"
    $ show_sprites("モンモランシー ポーズＡ 怒り")
    voice "ch1.m_017"
    m "Isn't it obvious? It's hair!!"
    $ show_sprites("サイト 呆れ")
    voice "ch1.s_184"
    s "…Hair?"
    $ show_sprites("モンモランシー ポーズＢ")
    voice "ch1.m_018"
    m "That's right! A girl's hair is her very life! I care for it every day so it won't be damaged!"
    $ show_sprites("モンモランシー 呆れ")
    voice "ch1.m_019"
    m "And there's no shower here, so I can't take care of it at all."
    $ show_sprites("サイト 平常")
    voice "ch1.s_185"
    s "Well, it is a deserted island."
    $ show_sprites("モンモランシー 怒り")
    voice "ch1.m_020"
    m "But if I wash it in the sea, the salt water will damage it!"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch1.s_186"
    s "Does seawater really damage it that much?"
    $ show_sprites("ルイズ 水着 怒り ポーズＢ")
    voice "ch1.l_189"
    l "Saaaaito…"
    $ show_sprites("サイト 平常 水着 ポーズＢ")
    voice "ch1.s_187"
    s "{#ch1_5_2424}Hm?"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch1.l_190"
    l "You don't understand! You don't understand a girl's troubles at all!"
    $ show_sprites("サイト 呆れ")
    voice "ch1.s_188"
    s "{#ch1_5_2430}L-Louise?"
    th "Oh no. Did I just touch a nerve?"
    $ show_sprites(("サイト 疑念", "ルイズ ポーズＢ"))
    voice "ch1.l_191"
    l "Do you know how much trouble we go to in order to keep our hair like this!?"
    voice "ch1.l_192"
    l "One wrong shampoo, and that alone would be—!!"
    $ show_sprites("サイト 悲しみ")
    voice "ch1.s_189"
    s "O-okay! I am sorry, all right?!"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch1.l_193"
    l "…Hmph!"
    th "Girls' obsession with their hair is terrifying."
    $ show_sprites("サイト 疑念")
    $ show_sprites("モンモランシー 平常 水着 ポーズＡ")
    voice "ch1.m_021"
    m "That is why you can never have too much water."
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch1.l_194"
    l "True… Everyone here has long hair, so it must be a lot of work…"
    $ show_sprites("モンモランシー 呆れ ポーズＢ")
    voice "ch1.m_022"
    m "Sigh… Honestly, nothing ever goes our way."
    $ show_sprites("ルイズ 呆れ")
    voice "ch1.l_195"
    l "Really…"
    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1.s_190"
    s "Hey, now, don't be so down about it."
    $ choice_result = None
    menu:
        "Nobody will care.":
            $ choice_result = "ch1_5_s11_nobody"
        "I don't care about that.":
            $ choice_result = "ch1_5_s11_dontcare"
        "Why not just wash them in the river?":
            $ choice_result = "ch1_5_s11_river"

    if choice_result == "ch1_5_s11_nobody":
        jump ch1_5_s11_nobody
    if choice_result == "ch1_5_s11_dontcare":
        jump ch1_5_s11_dontcare
    if choice_result == "ch1_5_s11_river":
        jump ch1_5_s11_river
    else:
        jump ch1_5_s11_nobody

label ch1_5_s11_nobody:

    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch1.s_191"
    s "But there's nobody here but us. Nobody is going to care."
    # 【好感度】 source line 2466: down
    $ update_sympathy(-10, char_key="louise")
    # 【好感度】 source line 2467: tundere parameter -80 — no separate Ren'Py mechanic (DEFERRED)
    $ show_sprites("ルイズ 怒り ポーズＢ")
    $ tndl(-80)
    voice "ch1.l_196"
    l "…What did you say?"
    $ show_sprites("モンモランシー 水着 ポーズＡ 怒り")
    voice "ch1.m_023"
    m "Was it your mouth that just said something foolish…?"
    th "Whoa! Oh no, I think I stepped on another landmine!!"
    $ show_sprites("サイト 呆れ")
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    voice "ch1.l_197"
    l "Honestly, that is exactly why girls do not like you."
    $ show_sprites("サイト 悲しみ")
    voice "ch1.s_192"
    s "Ugh! You hit me right where it hurts most…"
    # End of scene 0011 branch (MAPDEST move): return to the map; bookdone/ch2
    # now happens once on the main line after scene 0007.
    return

label ch1_5_s11_dontcare:

    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch1.s_193"
    s "I don't care about it anyway."
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch1.l_198"
    l "…It does not matter what you think."
    $ show_sprites("モンモランシー 水着 呆れ ポーズＢ")
    voice "ch1.m_024"
    m "That's right. What Saito thinks has nothing to do with us."
    $ show_sprites("サイト 悲しみ")
    voice "ch1.s_194"
    s "Sniff, sniff…"
    # End of scene 0011 branch (MAPDEST move): return to the map; bookdone/ch2
    # now happens once on the main line after scene 0007.
    return

label ch1_5_s11_river:

    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch1.s_195"
    s "I mean, if carrying water is such a pain, why not wash your hair in the river?"
    $ show_sprites("ルイズ 疑念")
    voice "ch1.l_199"
    l "{#ch1_5_2500}……"
    $ show_sprites("モンモランシー 水着 ポーズＡ 疑念")
    voice "ch1.m_025"
    m "{#ch1_5_2503}……"
    voice "ch1.s_196"
    s "Then we would not have to carry so much of it, right?"
    $ show_sprites("モンモランシー 平常")
    voice "ch1.m_026"
    m "…That might actually work."
    # 【好感度】 source line 2510: up
    $ update_sympathy(10, char_key="louise")
    # 【好感度】 source line 2511: tundere parameter 80 — no separate Ren'Py mechanic (DEFERRED)
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    $ tndl(80)
    voice "ch1.l_200"
    l "Yes… it might be a good idea."
    $ show_sprites("モンモランシー ポーズＢ 疑念")
    voice "ch1.m_027"
    m "My only worry is that Saito might come peeking."
    voice "ch1.l_201"
    l "Then we could take turns keeping watch…"
    th "That is a harsh way to talk about me…"
    $ show_sprites("モンモランシー 平常 ポーズＡ")
    voice "ch1.m_028"
    m "Anyway, setting that aside—we still have to fetch more water."
    voice "ch1.m_029"
    m "I had no idea we used this much water in a day. Saito, if you're really free, come help me."
    $ show_sprites(("モンモランシー", "サイト 平常 水着 ポーズＡ"))
    voice "ch1.s_197"
    s "A-ah… all right."
    $ show_sprites("モンモランシー ポーズＢ")
    voice "ch1.m_030"
    m "Well then, I will go get another load."
    th "…She really looks worn out. Maybe I will help her later."
    $ show_sprites("サイト")
    stop music fadeout 1.0
    # End of scene 0011 branch (MAPDEST move): return to the map; bookdone/ch2
    # now happens once on the main line after scene 0007.
    return

# End of chapter 1; the book's ending is scene 0007 (bookdone, events_full 6108),
# which jumps to ch2. Transition to next mode is not agreed in the project (PROVISIONAL).
