# RENPY_GAME/game/chapters/13/script-ch13_2.rpy
# Part 13_2: canonical JA source chapter_13_scenes0152-0163.txt scenes 0157-0158
# (127 voices per AGENTS §3 window 90..140; strong boundary -> next scene 159; jump ch13_3).
# EN base from JA; JA/RU pairs live in tl/. Replaces the PROVISIONAL ch13_2 stub.
# PROVISIONAL: symbolic BG/BGM/SE names; no proven sprite tag->file mapping
# (no numeric image id in events_full); no invented tK. ??? see WORKFLOW/reports/ch13/2.md.
# Not ported (see report): [LAYER ...] scene-fade decorations, [TRANS crossfade],
# hideall, [msgon]/[msgoff], [savepoint], [beginskip]/[endskip], scene-end [黒]/[白] sets,
# MOVIE/COFFEE, waitAction/waitSEStop/waitLoad/sync/create/setZoom/... per AGENTS §6.
# Sympathy PROVISIONAL: 【好感度】riz ±10 -> update_sympathy(±10, char_key="louise")
#   (events_full f.like_riz±=10, clamp); 【好感度】tundere ±80 -> tndl(±80)
#   (ツンデレパラメータ; no canonical key in sympathy_characters); scene 0158 has no sympathy.

label ch13_2:

# --- scene 0157 -------------------------------------------------------------
label scene0157_ch13_2:
    # [TITLE title("『怪盗と警官』")]: chapter title re-stated; already emitted in part 1 -> not re-emitted
    # [BGM bgm play=bgm26]: symbolic name PROVISIONAL, t{K-1} not applied (no numeric K); [BGM bgm stop=0]
    $ dissolve_fx("美術館内２ 夜", new_music="bgm26")
    stop sound
    # scene starts from black + hideall + crossfade (not ported); [BG stage hide]/[EVENT_CG event hide]
    # symbolic BG 美術館内２ 夜 (PROVISIONAL; events_full SET 美術館内２ 夜; not in canonical [BG] list)
    $ show_sprites("タバサ スーツ 平常 ポーズＡ 左")  # PROVISIONAL tagname+true; [出] omitted (S1 style)
    $ show_sprites("アンリエッタ スーツ ポーズＡ 怒り 右")
    voice "ch13.2_t_001"
    t "You can take off your disguise now."
    $ show_sprites(None)  # [SPRITE アンリエッタ hide]
    voice "ch13.2_h_001"
    h "You don't have to tell me!"
    $ show_sprites(None)  # [SPRITE アンリエッタ hide]; disguise removed -> アンリエッタ replaced by ルイズ
    # [SPRITE ルイズ スーツ 出 平常 ポーズＡ 右]
    $ show_sprites("ルイズ スーツ 平常 ポーズＡ 右")  # PROVISIONAL tagname+true; dispname アンリエッタ->ルイズ in source
    # （目の醒めるような、綺麗な桃色の髪……！）; unvoiced in canonical
    th "A dazzlingly beautiful pink hair…!"
    $ show_sprites(None)  # [SPRITE タバサ hide]
    $ show_sprites("サイト スーツ 怒り ポーズＢ 左")
    voice "ch13.2_s_001"
    s "No way, the princess…!?"
    $ show_sprites("ルイズ スーツ ポーズＢ 笑い")
    voice "ch13.2_l_001"
    # 美人怪盗ルイズ PROVISIONAL
    l "That's right, I'm Mystery Thief Louise!"
    voice "ch13.2_l_002"
    l "I'm a little earlier than the predicted time, but here I come!"
    $ show_sprites(None)  # [SPRITE サイト hide]
    $ show_sprites("タバサ 怒り 左")
    voice "ch13.2_t_002"
    t "You're surrounded. Surrender quietly."
    $ show_sprites("ルイズ スーツ ポーズＡ 怒り")
    voice "ch13.2_l_003"
    l "At least let me finish my speech! Honestly, you're not thoughtful at all!"
    $ show_sprites("タバサ 平常 ポーズＢ")
    voice "ch13.2_t_003"
    t "Not necessary."
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch13.2_l_004"
    l "You, if you don't fix that kind of thing, you'll lose your friends!"
    voice "ch13.2_t_004"
    t "That's not necessary either."
    $ show_sprites("ルイズ スーツ ポーズＡ 呆れ")
    voice "ch13.2_l_005"
    l "Not cute~~!"
    $ show_sprites("タバサ ポーズＡ 笑い")
    voice "ch13.2_t_005"
    t "No problem. There are plenty of people who understand my charm."
    $ show_sprites("ルイズ スーツ 怒り ポーズＢ")
    voice "ch13.2_l_006"
    l "Where!?"
    $ show_sprites("タバサ 平常")
    voice "ch13.2_t_006"
    t "Right there."
    $ show_sprites("ルイズ スーツ ポーズＡ 呆れ")
    voice "ch13.2_l_007"
    l "Huh?"
    # 警部の手 -> chief's hand PROVISIONAL; unvoiced
    th "And the moment Louise looked away, the chief's hand gleamed…!"
    # [LAYER flashbase image=flwhite, level=7] white flash -> flash_fx (not a persistent layer); [LAYER] fades not ported
    $ flash_fx("flwhite", duration=1)  # symbolic flwhite PROVISIONAL
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch13.2_l_008"
    l "Whoa! That was close!"
    $ show_sprites("タバサ ポーズＢ 悲しみ")
    voice "ch13.2_t_007"
    t "Close."
    $ show_sprites("ルイズ スーツ 怒り ポーズＢ")
    voice "ch13.2_l_009"
    l "Honestly, no letting down your guard or leaving an opening!"
    $ show_sprites("ルイズ スーツ ポーズＡ 笑い")
    voice "ch13.2_l_010"
    # タバサ警部 PROVISIONAL
    l "B-But, as expected. That's my rival, Chief Tabitha!"
    # unvoiced
    th "Since when am I a rival?"
    $ show_sprites("タバサ 平常 ポーズＡ")
    voice "ch13.2_t_008"
    t "There's no rival."
    $ show_sprites("ルイズ スーツ ポーズＡ 怒り")
    voice "ch13.2_l_011"
    # 怪盗にはライバルの警部がつきもの
    l "Just admit it! A mystery thief comes with a rival chief!"
    voice "ch13.2_l_012"
    l "Fine, you're my rival. And you have to outsmart me!"
    $ show_sprites(None)  # [SPRITE タバサ hide]
    $ show_sprites("サイト 呆れ ポーズＢ 左")
    voice "ch13.2_s_002"
    s "What a horrible argument… Or rather, it's not even an argument in the first place."
    $ show_sprites("ルイズ スーツ 怒り ポーズＢ")
    voice "ch13.2_l_013"
    l "Did you say something!?"
    $ show_sprites("サイト 悲しみ")
    voice "ch13.2_s_003"
    s "N-No, nothing…"
    $ show_sprites("サイト ポーズＡ")
    # 姫さま PROVISIONAL; unvoiced
    th "But why did Tabitha know my princess was Louise in disguise? Wait, could it be!!"
    # 【選択肢】雰囲気だ！ / 胸だ！ / 匂いだ！ -> all join at *sel_join (events_full; no sympathy on branch 1)
    $ choice_result = None
    menu:
        # 雰囲気だ！
        "It's her atmosphere!":
            $ choice_result = "atmosphere"
        # 胸だ！
        "It's her chest!":
            $ choice_result = "chest"
        # 匂いだ！
        "It's her scent!":
            $ choice_result = "scent"
    $ show_sprites("サイト 怒り")  # source order: sprite reset before branch lines on each branch
    if choice_result == "atmosphere":
        # *sel1_1
        voice "ch13.2_s_004"
        s "It's her atmosphere!{#scene0157_ch13_2_atmos}"
        $ show_sprites("ルイズ スーツ ポーズＡ 呆れ")
        voice "ch13.2_l_014"
        l "Atmosphere!?"
        $ show_sprites("サイト ポーズＢ 笑い")
        voice "ch13.2_s_005"
        s "The real princess is kinder, smarter, more elegant, more refined, more dignified…!"
        $ show_sprites("ルイズ スーツ ポーズＢ 笑い")
        voice "ch13.2_l_015"
        l "Oh? Are you trying to say I don't have any of that?"
        $ show_sprites("サイト 呆れ")
        voice "ch13.2_s_006"
        s "A-Ah, n-no… I'm not saying that kind of thing…"
        $ show_sprites("ルイズ スーツ ポーズＡ 怒り")
        voice "ch13.2_l_016"
        l "You…!"
        voice "ch13.2_l_017"
        # 警察の犬！バカ犬！犬のくせに生意気よ！
        l "Police dog! Stupid dog! Such a cheeky dog!"
        $ show_sprites("サイト 悲しみ")
        voice "ch13.2_s_007"
        s "Eeeeek!"
        $ show_sprites(None)  # [SPRITE allchar image=hide]
        $ show_sprites("タバサ 平常 中央 ポーズＢ")
        voice "ch13.2_t_009"
        t "Both of you, quiet. I'll explain now."
    elif choice_result == "chest":
        # *sel1_2
        voice "ch13.2_s_008"
        # 胸の大きさだ！
        s "It's the size of her chest! Nothing else is possible!"
        $ show_sprites("ルイズ スーツ 照れ ポーズＢ")
        voice "ch13.2_l_018"
        l "W-…!"
        $ show_sprites("サイト 照れ ポーズＡ")
        # unvoiced
        th "Ah, just remembering makes my blood boil, that beautifully swollen, indecent chest…!"
        # まさに胸も女王様; unvoiced
        th "Truly, her chest is queenly!"
        $ show_sprites("サイト 悲しみ")
        voice "ch13.2_s_009"
        s "No matter how big you make a fake, it's still a fake. The real one has the presence, or charm, or…"
        $ show_sprites("ルイズ スーツ ポーズＡ 疑念")
        # 【好感度】riz -? -> events_full f.like_riz-=10 + clamp 0; mapped -10 (PROVISIONAL)
        $ update_sympathy(-10, char_key="louise")  # riz->louise PROVISIONAL
        # 【好感度】tundere -80 -> ツンデレパラメータ; no canonical key -> tndl (PROVISIONAL)
        $ tndl(-80)
        voice "ch13.2_l_019"
        l "Is that all you want to say before dying?"
        $ show_sprites("サイト ポーズＢ 悲しみ")
        voice "ch13.2_s_010"
        s "Ah, no, well, I just stated the facts…"
        $ show_sprites(None)
        $ show_sprites("タバサ 平常 中央 ポーズＢ")
        voice "ch13.2_t_010"
        t "Both of you, quiet. I'll explain."
    else:
        # *sel1_3
        voice "ch13.2_s_011"
        # 匂いだ！匂いの違いだ！
        s "It's her scent! The difference in scent!"
        $ show_sprites("サイト 平常 ポーズＢ")
        voice "ch13.2_s_012"
        s "It's surely different from my princess's usual scent. That must be what Tabitha sensed."
        $ show_sprites("ルイズ スーツ ポーズＢ 悲しみ")
        # 【好感度】riz + -> events_full f.like_riz+=10 + clamp; mapped +10 (PROVISIONAL)
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)  # 【好感度】tundere 80 (PROVISIONAL)
        voice "ch13.2_l_020"
        # くぅ、そんな罠があったなんて…。
        l "Ugh, I didn't know there was such a trap…"
        $ show_sprites(None)  # [SPRITE ルイズ hide]
        $ show_sprites("タバサ 平常 ポーズＡ 右")
        voice "ch13.2_t_011"
        # アンリエッタ巡査 PROVISIONAL
        t "Officer Henrietta doesn't always use the same perfume."
        $ show_sprites("サイト ポーズＡ 呆れ")
        voice "ch13.2_s_013"
        s "Huh? Really?"
        $ show_sprites(None)
        $ show_sprites("タバサ 平常 中央 ポーズＢ")
        voice "ch13.2_t_012"
        t "Then, I'll explain."
    # *sel_join
    voice "ch13.2_t_013"
    # 外れ
    t "What Saito said is off."
    voice "ch13.2_t_014"
    t "I deliberately didn't say what Louise is after at first. And I let everyone do as they please."
    $ show_sprites("タバサ ポーズＡ")
    voice "ch13.2_t_015"
    t "And then, Officer Henrietta, despite there being other valuable things, was only concerned about the diamond in the letter."
    $ show_sprites(None)
    $ show_sprites("タバサ 左")
    $ show_sprites("ルイズ ポーズＡ 呆れ 右")
    voice "ch13.2_l_021"
    l "Ah…!"
    # unvoiced
    th "I see, that's how it is. No matter what, the intended thing weighs on my mind."
    # unvoiced
    th "And, only my princess says 'Mystery Thief Louise', so I thought it was strange…"
    $ show_sprites("ルイズ スーツ ポーズＢ 笑い")
    voice "ch13.2_l_022"
    # タバサ警部
    l "As expected of Chief Tabitha, deduction worthy of my eternal rival!"
    $ show_sprites("タバサ 呆れ ポーズＢ")
    voice "ch13.2_t_016"
    t "Not a rival."
    $ show_sprites("ルイズ スーツ ポーズＡ 怒り")
    voice "ch13.2_l_023"
    # ノリが悪いわね！
    l "Just go with it! You're so boring!"
    $ show_sprites("ルイズ スーツ 平常 ポーズＡ")
    voice "ch13.2_l_024"
    # 手玉に取る
    l "But, when you say it, it's true. Manipulating this Mystery Thief Louise, well done."
    voice "ch13.2_l_025"
    l "Just this once, I'll praise you, Chief Tabitha."
    $ show_sprites("タバサ 平常 ポーズＡ")
    voice "ch13.2_t_017"
    t "I'm going to arrest you."
    # unvoiced
    th "The conversation isn't quite meshing, and it's probably not my imagination…"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]; scene-end 黒 + crossfade not ported
    jump scene0158_ch13_2

# --- scene 0158 -------------------------------------------------------------
label scene0158_ch13_2:
    # [TITLE title("『怪盗と警官』")]: chapter title re-stated; not re-emitted
    # [BGM bgm play=bgma18]: symbolic PROVISIONAL; [BGM bgm stop=0]; scene starts from black + hideall (not ported)
    $ dissolve_fx("美術館内２ 夜", new_music="bgma18")  # symbolic BG 美術館内２ 夜 PROVISIONAL
    $ show_sprites("タバサ スーツ 平常 ポーズＡ 左")
    $ show_sprites("ルイズ スーツ ポーズＢ 悲しみ 右")
    voice "ch13.2_l_026"
    l "But, you see… I can't let myself be caught."
    voice "ch13.2_t_018"
    t "Resistance is futile. Escape is impossible."
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch13.2_l_027"
    l "Is that so?"
    # （いやな予感！） unvoiced
    th "Bad premonition!"
    $ show_sprites("ルイズ 笑い")
    voice "ch13.2_l_028"
    l "Take this!"
    # scene-fade 黒 + hideall + crossfade (not ported); [BGM not changed here]
    # [EVENT_CG event image=ev46a, level=500] -> first CG over sprites -> fade_fx (PROVISIONAL symbolic ev46a)
    $ fade_fx("ev46a", type="cg")  # ev46a PROVISIONAL
    # [BG stage image=stage, level=200] + [VIBRATE vibrate(2)] + [BG stage image=stage, level=200]
    $ fade_fx("stage")  # symbolic stage PROVISIONAL; [SET stage 揺れ１]; stage-shaking folded into shake_fx
    $ shake_fx(strength=2)  # [VIBRATE vibrate(2)] -> shake_fx; vibrate level=2
    $ fade_fx("stage")
    voice "ch13.2_s_014"
    s "Whoa!?"
    voice "ch13.2_c_001"
    c "Ah! Saito-san got caught so easily!"
    voice "ch13.2_il_001"
    il "Caught helplessly and pitifully with nothing to do! Saito is really useless. Kyuikyui!"
    voice "ch13.2_t_019"
    t "To take the most useless bottom rung as a hostage…"
    voice "ch13.2_s_015"
    s "Sorry, can I die right now?"
    $ dissolve_fx("ev46a", type="cg")  # [EVENT_CG ev46a]; ev46a PROVISIONAL
    voice "ch13.2_l_029"
    l "You were such a pitiful person."
    voice "ch13.2_l_030"
    # 負け犬。バカ犬。
    l "Come to think of it, you have a dog-like atmosphere. Loser dog. Stupid dog."
    voice "ch13.2_s_016"
    s "Ugh…"
    $ dissolve_fx("ev46", type="cg")  # [EVENT_CG ev46] ev46 PROVISIONAL
    voice "ch13.2_l_031"
    # 人質
    l "Well, fine. For now, you're a hostage."
    voice "ch13.2_l_032"
    # タバサ警部
    l "Chief Tabitha. Clear the way. Otherwise, this stupid dog will have something terrible happen."
    # unvoiced; no [voice]
    t "…………{#scene0158_ch13_2_t1}"
    voice "ch13.2_l_033"
    l "Clear the way, and let us escape."
    # unvoiced
    t "…………{#scene0158_ch13_2_t2}"
    voice "ch13.2_l_034"
    l "You can't hear me. Clear the way!"
    voice "ch13.2_c_002"
    # タバサさん
    c "Tabitha-san…"
    voice "ch13.2_il_002"
    # お姉さま
    il "What should we do, big sister? Kyuikyui?"
    voice "ch13.2_t_020"
    t "Everyone, keep surrounding as you are."
    voice "ch13.2_l_035"
    l "I said clear the way!"
    voice "ch13.2_t_021"
    t "No."
    voice "ch13.2_l_036"
    l "Open it! Do you not care what happens to the hostage!?"
    # unvoiced
    t "…………{#scene0158_ch13_2_t3}"
    # unvoiced
    th "N-No way, she won't say it's okay…?"
    # unvoiced
    th "Even if it's Tabitha, she's not that cold… I… think… not…"
    voice "ch13.2_s_017"
    s "Tabitha…!"
    voice "ch13.2_l_037"
    # バカ犬
    l "This stupid dog doesn't make a pathetic face! It's like I'm some huge villain!"
    voice "ch13.2_s_018"
    s "No, in this situation, you're a fine villain."
    voice "ch13.2_l_038"
    # 義賊よ！美人怪盗ルイズ！ PROVISIONAL
    l "That's not it! I'm a noble thief! Mystery Thief Louise!"
    voice "ch13.2_l_039"
    # 民衆の味方
    l "I steal treasure from the rich and share it with the poor, for I'm the ally of the people!"
    voice "ch13.2_t_022"
    t "Thieves are arrested."
    voice "ch13.2_l_040"
    l "You! Can't you say it in a better way!?"
    voice "ch13.2_t_023"
    # 却下
    t "Rejected."
    voice "ch13.2_l_041"
    l "Well, fine, just clear the way already!"
    voice "ch13.2_t_024"
    t "No.{#scene0158_ch13_2_no2}"
    # unvoiced
    th "What will happen to me…"
    voice "ch13.2_l_042"
    l "If you don't open it, this person will…"
    voice "ch13.2_s_019"
    s "W-What will happen?"
    voice "ch13.2_l_043"
    # 恥辱
    l "You'll have the most embarrassing experience in the world! That's right, the greatest humiliation of your life!"
    voice "ch13.2_l_044"
    # ベッドの中で頭を抱えて転げ回る
    l "This dog will, from now on, every time he remembers what happened, roll around clutching his head in bed!"
    voice "ch13.2_s_020"
    s "What are you going to do!?"
    voice "ch13.2_l_045"
    l "If you don't want that, clear the way!"
    voice "ch13.2_t_025"
    # サイト巡査 PROVISIONAL; 二階級特進
    t "…Officer Saito. Congratulations on the two-grade promotion."
    voice "ch13.2_s_021"
    s "Is it already decided!?!"
    # [EVENT_CG event image=ev46, level=500]
    $ dissolve_fx("ev46", type="cg")
    voice "ch13.2_l_046"
    # ほ、ほ、本当にやるわよ！
    l "F-F-For real, I'll do it! Are you sure?"
    voice "ch13.2_l_047"
    l "It's because of you that this guy's life ends!"
    voice "ch13.2_t_026"
    t "No. It's your fault."
    voice "ch13.2_t_027"
    t "Officer Saito has that much resolve too."
    voice "ch13.2_s_022"
    s "I don't!"
    voice "ch13.2_t_028"
    t "You do."
    voice "ch13.2_s_023"
    s "I don't!{#scene0158_ch13_2_not3}"
    voice "ch13.2_t_029"
    t "Everyone, cheer."
    voice "ch13.2_il_003"
    il "Saito was a very brave kid. He'll live on in Irukukuu's heart forever!"
    voice "ch13.2_c_003"
    # サイトさん
    c "Saito-san… You were a good colleague. …We won't forget you."
    voice "ch13.2_t_030"
    t "Congratulations on the two-grade promotion."
    voice "ch13.2_s_024"
    s "Daaaaaa!"
    voice "ch13.2_t_031"
    # 応援終わり
    t "End of cheering."
    voice "ch13.2_s_025"
    s "I'm not happy with that cheering."
    voice "ch13.2_t_032"
    t "I'm arresting you."
    voice "ch13.2_s_026"
    s "Eeeeeeeeeeek!!"
    voice "ch13.2_l_048"
    l "Ugh…!"
    # [BG stage image=stage, level=200] + [VIBRATE vibrate(2)] + [BG stage image=stage, level=200]
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    stop sound
    play sound seb28  # [SE se play=seb28, buf=0]; PROVISIONAL no SE file proven
    voice "ch13.2_s_027"
    s "Wah!?"
    stop sound
    play sound seb17  # [SE se play=seb17, buf=0]; PROVISIONAL no SE file proven
    # [LAYER whitebase image=flwhite, level=7] white flash -> flash_fx; scene/hideall + 白/美術館内２ sets not ported
    # "whitework" (task) = PS2 白/white work -> flash white; PROVISIONAL symbolic
    $ flash_fx("flwhite", duration=1)  # symbolic flwhite PROVISIONAL; no proven 'whitework' asset
    voice "ch13.2_s_028"
    s "Whoa!?"
    voice "ch13.2_c_004"
    # 煙幕
    c "Smoke screen!?"
    voice "ch13.2_l_049"
    l "For today, I'll count it as my loss!"
    voice "ch13.2_l_050"
    l "Chief Tabitha, remember! Next time I'll definitely outsmart you! Bye!"
    voice "ch13.2_c_005"
    c "Ah, she's escaping!"
    voice "ch13.2_il_004"
    il "Catch her!"
    voice "ch13.2_t_033"
    t "It's fine. Too late now."
    stop music fadeout 0.5  # [BGM bgm stop=500]; symbolic [BGM bgm play=bgma02] handed to next scene; not ported here
    # [BGM bgm play=bgma02]: symbolic PROVISIONAL; scene-end 白->美術館内２ sets + whitebase not ported
    play music bgma02  # symbolic bgma02 PROVISIONAL; [BGM bgm stop=0]; scene 0158 -> 0159 bg differs
    # scene-end 黒 + hideall + crossfade not ported
    $ show_sprites("タバサ スーツ 平常 ポーズＢ 左")
    $ show_sprites("サイト スーツ ポーズＡ 呆れ 右")
    voice "ch13.2_s_029"
    # ふう……助かった……。って、タバサ！追わないのか？
    s "Phew… saved… Wait, Tabitha! Won't you chase her?"
    voice "ch13.2_t_034"
    t "No problem. This time, there's no damage. And she can be caught anytime."
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch13.2_s_030"
    s "Amazing confidence… I wonder what Louise would think."
    $ show_sprites("タバサ ポーズＡ")
    voice "ch13.2_t_035"
    t "It's fine. If she gets angry, she becomes even easier to catch."
    $ show_sprites("サイト 悲しみ")
    voice "ch13.2_s_031"
    s "…That's horrible."
    voice "ch13.2_t_036"
    # アンリエッタ巡査
    t "She won't come tonight. Everyone, look for Officer Henrietta. She must be asleep somewhere."
    # unvoiced; アンリエッタさん
    th "Afterward, Henrietta-san, who had been tied up in a locker room and put to sleep, was found"
    # unvoiced; 怪盗
    th "No particular injuries. That part is indeed a mystery thief, huh"
    stop sound
    stop music fadeout 2.0  # [BGM bgm stop=2000]; scene-end 黒 + hideall + crossfade not ported
    jump ch13_3
