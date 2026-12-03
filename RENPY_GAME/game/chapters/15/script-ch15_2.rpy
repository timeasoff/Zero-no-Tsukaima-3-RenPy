# ============================================================
# Chapter 15, part 2 — script-ch15_2.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_15_scenes0177-0189.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_15_scenes0177-0189.txt
# Chapter 15 = source chapter_15 (scenes 0177..0189, 13 scenes, 400 voices total).
# Part 2 = scenes 0180 + 0181 + 0182 = 128 voices. label ch15_2; boundary 15_1 -> 15_2 = `jump ch15_2` (from ch15_1); jump ch15_3.
# scene-0180 `→ next scene 181`; scene-0181 `→ next scene 182`; scene-0182 `→ next scene 184` in source order,
#   BUT part boundary here is synthetic `jump ch15_3` (part 15_3 = scenes 0183-0188; scene-0183 reachable in source
#   order but scene-0182 `→ next scene 184`); scene-0182 source `→ next scene 184`, part end `jump ch15_3`. PROVISIONAL (see report/log).
# scene-0181 【選択肢】→scene 181 -> menu -> converge; sel1_1 `riz +`/`tundere 80`; sel1_2 `riz -?`/`tundere -80`.
# scene-0182 【選択肢】→scene 182 -> menu -> converge; sel1_1 `tundere 60`; sel1_3 `tundere -60`.
# 【好感度】riz→update_sympathy(±10,char_key="louise"); tundere→tndl(±N); clamp inside; not separately ported.
# [TITLE title("『ドラゴンを探すの！』")] x3 -> ONE call overlay_screen K=160; "Find the Dragon!"; title-card internals not ported.
# BG/BGM/SE/sprite names symbolic PROVISIONAL (no numeric K; t{K-1} not applied; no id(K) invented).
# Speakers s/l/m/t/tf/il/th all defined in RENPY_GAME/game/characters.rpy. Nothing added.
# NOT ported: [LAYER...], [TRANS], SET 黒/allchar/stage/ev extras, [MOVIE], [COFFEE], item/battle*,
#   waitAction/waitSEStop/waitLoad/sync/create/setZoom/setRotate/setAffineOrigin/swapLayers/screenShow/msgon/msgoff/beginSkip/endSkip,
#   揺れ1/stopaction/savepoint/reset/nosync/hideall, sprite hide omitted, like-clamp, 好感度, ツンデレパラメータ clamp, dir/level/x/y.
# ============================================================

label ch15_2:

    call scene0180_ch15_2
    call scene0181_ch15_2
    call scene0182_ch15_2

    # part boundary 15_2 -> 15_3 (scene-0182 source `→ next scene 184`; synthetic part boundary `jump ch15_3`)
    jump ch15_3

    return

# ============================ scene 0180 ============================
label scene0180_ch15_2:
    # [TITLE title("『ドラゴンを探すの！』")]; one title-card per part; K=160
    call overlay_screen("酒場", "Find the Dragon!{#ch15_2_title}") from _call_overlay_screen_160
    $ fade_fx("flblack", hide=True)
    $ fade_fx("酒場 夕", new_music="bgmb09", hide=True)  # PROVISIONAL symbolic; no numeric K
    $ show_sprites("ティファニア 平常 ＲＰＧ服 ポーズＢ")
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    voice "ch15.2_tf_001"
    tf "……Welcome home."
    voice "ch15.2_s_001"
    s "Huh. Everyone's already back?"
    th "No, not everyone… or maybe they are…"
    th "Tabitha and Irukukuu are over there eating…"
    th "Tabitha's eating honeysuckle. Irukukuu is eating meat…"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    th "But there's no sign of Louise. Has she not come back from the mountain yet…?"
    voice "ch15.2_s_002"
    s "Is Louise not in the bathroom, by any chance?"
    # [SPRITE ティファニア hide]; omitted
    $ show_sprites("モンモランシー 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch15.2_m_001"
    m "No, she isn't. Isn't she still out looking for a dragon?"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")
    th "Has she not come back because she's still looking for a dragon? I'm a little worried…"
    th "Well, I'm more worried she ran into some bad person than into a dragon…"
    $ show_sprites("モンモランシー ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15.2_m_002"
    m "Honestly, how long will you make me wait? That's ten refills of tea already."
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15.2_s_003"
    s "Ten refills…? You're coming back too soon."
    voice "ch15.2_m_003"
    m "That's fine. There's no dragon anyway, so no point in looking seriously."
    $ show_sprites("サイト ＲＰＧ服 怒り ポーズＢ")
    voice "ch15.2_s_004"
    s "Momon, that's no good. At least pretend to be looking properly."
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch15.2_l_001"
    l "Heh… so you're pretending."
    $ show_sprites("サイト 笑い")
    voice "ch15.2_s_005"
    s "Yeah, that's right… L-Louise!?"
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")
    voice "ch15.2_l_002"
    l "From the looks of it, nobody's found a dragon."
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch15.2_l_003"
    l "Well, with that attitude, you'll never find it even if you look…"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")
    voice "ch15.2_s_006"
    s "No, everyone's looking with all their might. 'Pretending to look' is just a light joke. A Tristain joke."
    # [SPRITE ルイズ hide]; omitted
    $ show_sprites("モンモランシー 呆れ ＲＰＧ服 ポーズＢ")
    voice "ch15.2_m_004"
    m "I'm not looking with all my might."
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り")
    voice "ch15.2_s_007"
    s "H-Hey! Don't say true things!"
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("ルイズ ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15.2_l_004"
    l "Heh… truly."
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    th "Damn it! I totally slipped up!"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 笑い")
    voice "ch15.2_s_008"
    s "Ah, ahahahahahahahaha!"
    th "I'll get away with it by laughing!"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15.2_l_005"
    l "…{#ch15_2_dup1}"
    voice "ch15.2_s_009"
    s "Ah, ahaha…"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")
    th "Huh? It looks like she's about to cry"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch15.2_s_010"
    s "Um… Louise?"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch15.2_l_006"
    l "I admit that finding a dragon in the mountains is harder than I thought…"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch15.2_l_007"
    l "But… but! Put some spirit into it and look properly!"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15.2_l_008"
    l "It's not like I'm the only one really looking…!"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch15.2_l_009"
    l "Like that, even what's possible becomes impossible! Dummy!"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch15.2_s_011"
    s "…{#ch15_2_dup2}"
    th "When you say that with that face, it feels like I did something really bad"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15.2_s_012"
    s "Um… sorry. I'll do it properly tomorrow."
    # [SPRITE ルイズ hide]; omitted
    $ show_sprites("モンモランシー ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch15.2_m_005"
    m "I-I was wrong too."
    th "Momon seems to feel guilty, watching Louise get angry while half-crying"
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("ティファニア ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch15.2_tf_002"
    tf "Louise-san, I'll try even harder. So please don't cry."
    # [SPRITE サイト hide]; omitted
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")
    voice "ch15.2_l_010"
    l "I-I'm not crying or anything! But, if you understood, that's fine."
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch15.2_l_011"
    l "Well then… let's hurry back to the inn to prepare for tomorrow."
    stop sound
    stop music fadeout 2.0
    # [SE se stop=true]; [BGM bgm stop=2000]; scene-end black/crossfade not re-applied
    return

# ============================ scene 0181 ============================
label scene0181_ch15_2:
    # [TITLE ...]; title-card emitted once per part (K=160)
    $ fade_fx("flblack", hide=True)
    $ fade_fx("日本空 夜", new_music="bgm18", hide=True)  # PROVISIONAL symbolic
    voice "ch15.2_l_012"
    l "…{#ch15_2_dup3}"
    th "Since leaving the dining hall, Louise hasn't said a word. That's not a good sign. For now, should I say something…?"
    # black + ev hide + first CG (sprites hidden): fade_fx
    $ fade_fx("ev50", type="cg")  # [EVENT_CG event image=ev50]; PROVISIONAL symbolic; no id(K)
    voice "ch15.2_s_013"
    s "Louise, can I ask you one thing, is that okay?"
    voice "ch15.2_l_013"
    l "If it's a boring story, I won't answer anything."
    th "Her words are harsh. She's still angry, it seems."
    voice "ch15.2_s_014"
    s "Does Louise hate dragons?"
    voice "ch15.2_l_014"
    l "…Huh?{#ch15_2_huh}"
    voice "ch15.2_s_015"
    s "Sure, the mission is important, but the village's damage is just one livestock animal, right?"
    voice "ch15.2_l_015"
    l "…{#ch15_2_dup4}"
    voice "ch15.2_s_016"
    s "You're unusually eager about the mission, so maybe there's another reason. I just thought that…"
    voice "ch15.2_l_016"
    l "I see…{#ch15_2_isee}"
    voice "ch15.2_l_017"
    l "I didn't say it because I thought it would lower morale…"
    voice "ch15.2_l_018"
    l "I want to meet a dragon."
    voice "ch15.2_s_017"
    s "You want to meet a dragon? I can't quite see where this is going…"
    voice "ch15.2_l_019"
    l "That's…{#ch15_2_thats}"
    voice "ch15.2_s_018"
    s "Explain it so I can understand."
    voice "ch15.2_l_020"
    l "I can't understand without hearing it from the start… can I say."
    voice "ch15.2_s_019"
    s "Then tell me from the start."
    voice "ch15.2_l_021"
    l "…{#ch15_2_dup5}"
    voice "ch15.2_l_022"
    l "To be honest, it's not really something I'm good at rambling about… but no helping it."
    voice "ch15.2_l_023"
    l "The start of the story is my father. My father was a famous knight."
    voice "ch15.2_l_024"
    l "At the time, he was on a mission to defeat a certain dragon alone."
    voice "ch15.2_l_025"
    l "Father had cornered the dragon deep in an underground labyrinth, but at that moment, the dragon said."
    $ dissolve_fx("ev50a", type="cg")  # [EVENT_CG event image=ev50a]; PROVISIONAL symbolic
    voice "ch15.2_l_026"
    l "'As a reward for coming this far, I'll give you half the world,' or so…"
    $ dissolve_fx("ev50", type="cg")  # [EVENT_CG event image=ev50]; PROVISIONAL symbolic
    voice "ch15.2_l_027"
    l "Then, using magic, he stole away the power of my father, who had been a top-class knight."
    voice "ch15.2_l_028"
    l "I don't know what kind of magic it was, but my father's swordsmanship fell terribly, and it seems he couldn't even match a new recruit."
    voice "ch15.2_l_029"
    l "It seems his talent itself disappeared; no matter how much he trained, he couldn't get stronger."
    voice "ch15.2_l_030"
    l "Left with no choice, my father quit being a knight…"
    # non-voiced spoken (no [voice N] in source)
    s "…{#ch15_2_dup6}"
    voice "ch15.2_l_031"
    l "My mother had already died of illness, so my father and I lived quietly together in our hometown village."
    voice "ch15.2_l_032"
    l "Then, some years later, just before my father was about to die of an epidemic, he told me this…"
    voice "ch15.2_l_033"
    l "He said, 'I really did get half the world,' or so."
    voice "ch15.2_s_020"
    s "What do you mean? Did the dragon give him territory or something?"
    voice "ch15.2_l_034"
    l "No. A matter of the heart. For my father, my existence is half the world."
    voice "ch15.2_l_035"
    l "Because his power was stolen and he quit being a knight, he was able to spend precious time with me and noticed that…"
    $ dissolve_fx("ev50a", type="cg")  # [EVENT_CG event image=ev50a]; PROVISIONAL symbolic
    voice "ch15.2_l_036"
    l "He said, 'Now I'm grateful to the dragon,' or… and went to my mother."
    voice "ch15.2_l_037"
    l "I also think that being able to spend time with my father is thanks to the dragon. I'm grateful."
    voice "ch15.2_l_038"
    l "So I'll do the mission properly as a mission, but I want to meet a dragon."
    voice "ch15.2_l_039"
    l "And once I find a dragon, I intend to let it escape from this mountain. I'd like to report that it fled to another land."
    voice "ch15.2_s_021"
    s "…I see. You feel like Louise owes something to a dragon?"
    voice "ch15.2_s_022"
    s "But the dragon that took refuge in this mountain is different from that labyrinth dragon back then, right?"
    $ dissolve_fx("ev50", type="cg")  # [EVENT_CG event image=ev50]; PROVISIONAL symbolic
    voice "ch15.2_l_040"
    l "I know, but if I keep saying things like that, I can't do anything."
    voice "ch15.2_l_041"
    l "Maybe it's a child of that dragon…"
    voice "ch15.2_l_042"
    l "Anyway, I've decided to do what I can once I meet a dragon."
    menu:
        "There's a good side, isn't there?":
            # source →scene181 sel1_1
            voice "ch15.2_s_023"
            s "I see. There's a good side, isn't there?"
            # 【好感度】riz + -> +10 louise; tundere 80 -> tndl(80); clamp inside
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch15.2_l_043"
            l "Th-Is that so?"
            voice "ch15.2_s_024"
            s "Yeah, I think wanting to pay back a debt or gratitude is good."
            voice "ch15.2_s_025"
            s "But… your father's story is a bit absurd."
            voice "ch15.2_s_026"
            s "Is there really magic that makes someone lose their swordsmanship?{#ch15_2_magic1}"
            voice "ch15.2_l_044"
            l "…{#ch15_2_dup7}"
            # source →next scene 181 (goto *sel_join)
        "Is that story true?{#ch15_2_story1}":
            # source →scene181 sel1_2
            voice "ch15.2_s_027"
            s "Is that story true?{#ch15_2_story2}"
            # 【好感度】riz -? -> -10 louise; tundere -80 -> tndl(-80); clamp inside
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            voice "ch15.2_l_045"
            l "What do you mean!?"
            th "Maybe your dad's arm just dulled for some reason, and he blamed it on the dragon?"
            voice "ch15.2_s_028"
            s "Is there really magic that makes someone lose their swordsmanship?{#ch15_2_magic2}"
            voice "ch15.2_l_046"
            l "…{#ch15_2_dup8}"
            # source →next scene 181 (goto *sel_join)
        "The dragon just took your father's power, didn't it?":
            # source →scene181 sel1_3
            voice "ch15.2_s_029"
            s "The dragon just took your father's power, didn't it? I can't believe he'd go that far."
            voice "ch15.2_l_047"
            l "Wha…"
            voice "ch15.2_s_030"
            s "And is there really magic that makes someone lose their swordsmanship?"
            voice "ch15.2_l_048"
            l "…{#ch15_2_dup9}"
            voice "ch15.2_l_049"
            l "Hmph! I knew you wouldn't understand!"
            # source sel1_3 falls through to *sel_join
    # *sel_join (source `→ next scene 181` converge + `→ next scene 182`)
    $ fade_fx("flblack", hide=True)
    $ fade_fx("キャンプ場 夜", hide=True)  # [SET キャンプ場 夜]; PROVISIONAL symbolic; no new_music (music kept)
    $ show_sprites("シルフィード 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15.2_il_001"
    il "Wait, Louise. Irukukuu understands. It's a good story."
    $ show_sprites(None)  # [SPRITE allchar image=hide]
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    $ show_sprites("シルフィード")
    voice "ch15.2_s_031"
    s "Irukukuu? Were you listening?"
    $ show_sprites("シルフィード ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch15.2_il_002"
    il "Irukukuu… almost wanted to cry. It's that good a story."
    # [SPRITE サイト hide]; omitted
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")
    voice "ch15.2_l_050"
    l "Huh? You understand?"
    $ show_sprites("シルフィード ポーズＢ 悲しみ")
    voice "ch15.2_il_003"
    il "Surely, the dragon wanted Louise's father to return to Louise. To be happy."
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 笑い")
    voice "ch15.2_l_051"
    l "That's right. That's right. Thank you for understanding, Irukukuu."
    th "It seems a bond of trust has formed between Louise and Irukukuu…"
    $ show_sprites("シルフィード ＲＰＧ服 ポーズＢ 疑念")
    voice "ch15.2_il_004"
    il "People with a base heart can't understand a dragon's noble feelings."
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")
    voice "ch15.2_l_052"
    l "That's right. Saito is a person with a base heart!"
    $ show_sprites(None)  # [SPRITE allchar image=hide]
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 疑念")
    voice "ch15.2_s_032"
    s "Ah, is that so, is that so."
    stop sound
    stop music fadeout 2.0
    # [SE se stop=true]; [BGM bgm stop=2000]; → next scene 182; scene-end black/crossfade not re-applied
    return

# ============================ scene 0182 ============================
label scene0182_ch15_2:
    # [TITLE ...]; title-card emitted once per part (K=160)
    $ fade_fx("flblack", hide=True)
    $ fade_fx("ジャングル 夜", new_music="bgmb26", hide=True)  # PROVISIONAL symbolic; no numeric K; readable `[BG stage image=stage]` vs events_full `SET ジャングル 夜`
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    voice "ch15.2_s_033"
    s "Well…{#ch15_2_well}"
    voice "ch15.2_s_034"
    s "Once Louise has calmed down, we'll start the 'secret strategy meeting' as planned."
    $ show_sprites(None)  # [SPRITE allchar image=hide]
    $ show_sprites("シルフィード ポーズＡ ＲＰＧ服 疑念")
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    voice "ch15.2_il_005"
    il "Mumble mumble…"
    # [SPRITE サイト hide]; omitted
    $ show_sprites("タバサ ポーズＡ ＲＰＧ服 怒り")
    voice "ch15.2_t_001"
    t "I'm not sleeping."
    # VIBRATE vibrate(2) + SET 揺れ1 + [SE se stop=true]; [SE se play=seb20]
    $ shake_fx()  # PROVISIONAL; no ported screenshot effect args
    stop sound
    play sound seb20  # PROVISIONAL symbolic; no proven SE file; `seb*` no proven mapping; ???
    $ show_sprites("シルフィード ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch15.2_il_006"
    il "K-Kya, Onee-sama, that hurts!"
    # [SPRITE タバサ hide]; omitted
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15.2_s_035"
    s "Irukukuu, Louise will wake up, so be quiet."
    $ show_sprites("シルフィード 怒り ポーズＢ")
    voice "ch15.2_il_007"
    il "Hmm…"
    $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15.2_s_036"
    s "Anyway, one thing is clear from Louise's story."
    voice "ch15.2_s_037"
    s "It seems Louise's goal is to find a dragon and let it escape from this land."
    # [SPRITE シルフィード hide]; omitted
    $ show_sprites("タバサ 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15.2_t_002"
    t "But there's no dragon in this mountain."
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch15.2_s_038"
    s "Is that true?"
    $ show_sprites("タバサ ポーズＡ")
    voice "ch15.2_t_003"
    t "I checked just in case, but there were no dragon tracks or claw marks."
    th "So Tabitha really was looking for a dragon…"
    # [SPRITE タバサ hide]; omitted
    $ show_sprites("モンモランシー ＲＰＧ服 ポーズＢ 悲しみ")
    voice "ch15.2_m_006"
    m "Right. There's no way a dragon is in an ordinary mountain like this."
    th "I know it's not in the mountain, but unless we do something about the dragon, the story won't end…"
    th "What should we do…?"
    menu:
        "Just bring a dragon.":
            # source →scene182 sel1_1
            $ show_sprites("モンモランシー ポーズＡ 呆れ ＲＰＧ服")
            $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
            voice "ch15.2_s_039"
            s "Wouldn't it be enough to just bring a dragon?"
            # 【好感度】tundere 60 -> tndl(60); clamp inside
            $ tndl(60)
            voice "ch15.2_m_007"
            m "From where?"
            $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
            voice "ch15.2_s_040"
            s "That… I don't know, but."
            # source →next scene 182 (goto *sel_join)
        "Prepare something that looks like a dragon.":
            # source →scene182 sel1_2
            $ show_sprites(None)  # [SPRITE allchar image=hide]
            $ show_sprites("モンモランシー ポーズＡ 呆れ ＲＰＧ服")
            $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
            voice "ch15.2_s_041"
            s "Wouldn't it be enough to prepare 'something' that looks like a dragon?"
            voice "ch15.2_m_008"
            m "What do you mean, 'something' that looks like a dragon?"
            $ show_sprites("サイト ポーズＡ 悲しみ")
            voice "ch15.2_s_042"
            s "Isn't that what we'll figure out now?"
            # source →next scene 182 (goto *sel_join)
        "Lie to Louise.":
            # source →scene182 sel1_3
            $ show_sprites(None)  # [SPRITE allchar image=hide]
            $ show_sprites("モンモランシー ポーズＡ 呆れ ＲＰＧ服")
            $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
            voice "ch15.2_s_043"
            s "Wouldn't it be enough to lie to Louise? 'Found a dragon flying off from this mountain,' or something."
            # 【好感度】tundere -60 -> tndl(-60); clamp inside
            $ tndl(-60)
            $ show_sprites("モンモランシー 呆れ ポーズＢ")
            voice "ch15.2_m_009"
            m "Surely, Louise won't be convinced unless she sees it with her own eyes."
            $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")
            voice "ch15.2_s_044"
            s "I guess that's true…"
            # source sel1_3 falls through to *sel_join
    # *sel_join (source `→ next scene 182`×2 + `→ next scene 184`)
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("シルフィード ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15.2_il_008"
    il "Ko-hon!"
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    voice "ch15.2_s_045"
    s "What's with you, suddenly? Clearing your throat on purpose."
    $ show_sprites("シルフィード 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15.2_il_009"
    il "If you have no good idea, Irukukuu will lend a hand!"
    voice "ch15.2_s_046"
    s "Lend a hand? Where are you going in the middle of the night?"
    $ show_sprites("シルフィード ポーズＡ ＲＰＧ服 笑い")
    voice "ch15.2_il_010"
    il "To answer Louise's feelings toward a dragon!"
    $ show_sprites("サイト ＲＰＧ服 怒り ポーズＢ")
    voice "ch15.2_s_047"
    s "H-Hey!"
    # [SPRITE シルフィード hide]; omitted
    $ show_sprites("タバサ ＲＰＧ服 ポーズＢ 笑い")
    voice "ch15.2_t_004"
    t "You can trust Irukukuu."
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    voice "ch15.2_s_048"
    s "…Well, if Tabitha says so."
    # [SPRITE タバサ hide]; omitted
    $ show_sprites("モンモランシー ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15.2_m_010"
    m "Then, expecting Irukukuu to do something, shall we each wait in our own rooms?"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15.2_s_049"
    s "I-Is that okay?"
    # [SPRITE モンモランシー hide]; omitted
    $ show_sprites("シルフィード ＲＰＧ服 ポーズＢ 笑い")
    voice "ch15.2_il_011"
    il "Irukukuu will do her best!! Kyui kyui."
    stop sound
    stop music fadeout 2.0
    # [SE se stop=true]; [BGM bgm stop=2000]; scene-end black/crossfade not re-applied
    # source `→ next scene 184`, part boundary `jump ch15_3`; scene-0183 reachable separately in source order
    return
