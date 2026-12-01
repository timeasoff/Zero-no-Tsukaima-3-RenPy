# RENPY_GAME/game/chapters/13/script-ch13_1.rpy
# Part 13_1: canonical JA source chapter_13_scenes0152-0163.txt scenes 0152-0156
# (97 voices per AGENTS §3 window 90..140; strong boundary -> next scene 157).
# EN base from JA; JA/RU pairs live in tl/. Replaces the chapter-13 stub.
# PROVISIONAL: symbolic BG/BGM/SE names; no proven sprite tag->file mapping
# (no numeric image id in events_full); no invented tK. ??? see WORKFLOW/reports/ch13/1.md.
# Not ported (see report): [LAYER ...] scene-fade decorations, [TRANS crossfade],
# hideall, [msgon]/[msgoff], [savepoint], entryvoice 16428, bookdone, MOVIE/COFFEE,
# waitAction/waitSEStop/waitLoad/sync/create/setZoom/... per AGENTS §6.

label ch13:

label scene0152_ch13_1:
    call overlay_screen("title", "The Mystery Thief and the Officer") from _call_overlay_screen_152
    $ fade_fx("flblack", new_music="bgmb08")
    stop sound
    # symbolic BG 美術館外観 夕 (PROVISIONAL, no proven image name; source hides stage first)
    $ fade_fx("美術館外観 夕")
    $ show_sprites("サイト スーツ 平常 怒り ポーズＢ")
    voice "ch13_s_001"
    s "I'm Officer Saito!"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ スーツ ポーズＡ 怒り")
    $ update_sympathy(10, char_key="henrietta")
    voice "ch13_h_001"
    h "I'm Officer Henrietta. Glad to work with you."
    $ show_sprites(None)
    $ show_sprites("カトレア スーツ 平常 ポーズＡ")
    $ update_sympathy(10, char_key="cattleya")
    voice "ch13_c_001"
    c "I'm Officer Cattleya. I'm not great at running around, but…"
    voice "ch13_c_002"
    c "If you're looking for something, I'll do my best together with the animal helpers."
    $ show_sprites(None)
    $ show_sprites("シルフィード スーツ ポーズＡ 笑い")
    $ update_sympathy(10, char_key="sylphid")
    voice "ch13_il_001"
    il "Irukukuu, officer! It looks fun today! Whee! Kyui!"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ")
    voice "ch13_s_002"
    s "Everyone's here, Tabitha!"
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ 平常 ポーズＡ")
    $ update_sympathy(10, char_key="tabitha")
    voice "ch13_t_001"
    t "…Good work."
    th "Chief… that's Tabitha, surveying everyone."
    th "All of us who entered this book became policemen."
    th "And on top of that, our boss is Tabitha."
    th "Probably, if we solve the case, the book will be completed. Well, I wonder what kind of case it is…"
    voice "ch13_t_002"
    t "The reason I had everyone gather at this museum today is that a letter was sent from a mystery thief."
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＢ")
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch13_s_003"
    s "…A challenge letter from a mystery thief?"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ ポーズＢ 悲しみ")
    voice "ch13_h_002"
    h "Could it be, trying to break into this museum to steal!?"
    voice "ch13_t_003"
    t "That's right."
    $ show_sprites(None)
    $ show_sprites("シルフィード 怒り ポーズＢ")
    voice "ch13_il_002"
    il "What a reckless thing! Whoever it is, we'll catch 'em, squeeze 'em, and devour 'em!"
    $ show_sprites("タバサ ポーズＢ")
    voice "ch13_t_004"
    t "Don't eat."
    $ show_sprites("シルフィード ポーズＡ 笑い")
    voice "ch13_il_003"
    il "Okay~. Then just a taste!"
    $ show_sprites("タバサ 怒り")
    voice "ch13_t_005"
    t "Even tasting is forbidden."
    $ show_sprites("シルフィード 悲しみ")
    voice "ch13_il_004"
    il "Okay, then. Kyuikyui."
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch13_s_004"
    s "Eat…?"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ 呆れ ポーズＢ")
    voice "ch13_h_003"
    h "W-Well… that's, a bit much…"
    $ show_sprites(None)
    $ show_sprites("タバサ 平常 ポーズＡ")
    voice "ch13_t_006"
    t "Don't speak nonsense."
    $ show_sprites(None)
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch13_s_005"
    s "Y-Yes!"
    $ show_sprites(None)
    $ show_sprites("カトレア ポーズＢ 悲しみ")
    voice "ch13_c_003"
    c "That reminds me, what's that thief called, anyway?"
    $ show_sprites("タバサ ポーズＢ")
    voice "ch13_t_007"
    t "According to the letter… 'Mystery Thief Louise'."
    stop sound
    stop music fadeout 2.0
    # scene-end fade 黒 + [LAYER blackbase] + hideall + [TRANS crossfade 1000]: not ported

label scene0153_ch13_1:
    # symbolic BG 美術館外観 夕; scene starts from black + hideall + crossfade (not ported)
    $ dissolve_fx("美術館外観 夕", new_music="bgm26")
    stop sound
    $ show_sprites("サイト スーツ ポーズＡ 怒り")
    voice "ch13_s_006"
    s "What! Louise!?"
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")
    th "Is Louise a mystery thief!? That's another troublesome book."
    $ show_sprites(None)
    $ show_sprites("アンリエッタ スーツ 平常 ポーズＡ")
    $ show_sprites("サイト ポーズＢ")
    voice "ch13_h_004"
    h "Surely you mean the beautiful mystery thief Louise."
    voice "ch13_h_005"
    h "I've heard she only steals from the rich, and gives away everything she steals to people without reserve, a Robin Hood… That's what they say."
    $ show_sprites("サイト ポーズＢ")
    th "Would she call herself beautiful on her own? Usually not…"
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")
    th "Well, it wouldn't be strange if that Louise did…"
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ 平常 ポーズＡ")
    voice "ch13_t_008"
    t "…A Robin Hood or not, a thief is a thief. Nothing changes the fact that she's a criminal."
    $ show_sprites("タバサ スーツ ポーズＡ 怒り")
    voice "ch13_t_009"
    t "Our mission is to catch bad people. Everyone, tighten up and stand guard. That's all."
    voice "ch13_s_007"
    s "Understood!"
    stop sound
    stop music fadeout 2.0

label scene0154_ch13_1:
    # symbolic BG 美術館内１ 夕 (not in canonical [BG]; from events_full symbolic set)
    $ dissolve_fx("美術館内１ 夕", new_music="bgm19")
    stop sound
    $ show_sprites("タバサ スーツ 平常 ポーズＡ")
    $ show_sprites("アンリエッタ スーツ ポーズＡ 悲しみ")
    voice "ch13_h_006"
    h "Ah, but, Chief. I have a question."
    voice "ch13_t_010"
    t "Go ahead."
    $ show_sprites("アンリエッタ ポーズＢ")
    voice "ch13_h_007"
    h "What is the beautiful mystery thief Louise after?"
    $ show_sprites(None)
    $ show_sprites("サイト スーツ ポーズＡ 悲しみ")
    voice "ch13_s_008"
    s "Come to think of it, I hadn't asked. What was written in the letter?"
    $ show_sprites(None)
    $ show_sprites("カトレア スーツ 平常 ポーズＢ")
    voice "ch13_c_004"
    c "There are lots of things in this museum that could be stolen."
    $ show_sprites("アンリエッタ スーツ ポーズＡ 悲しみ")
    voice "ch13_h_008"
    h "Even when told to protect this place, it's too vague which to protect; it's troubling which is which."
    voice "ch13_h_009"
    h "And besides, we're outsiders. I don't really know which is valuable."
    $ show_sprites("アンリエッタ スーツ ポーズＢ")
    voice "ch13_h_010"
    h "Couldn't you give us instructions on what to focus on protecting?"
    $ show_sprites(None)
    $ show_sprites("サイト 呆れ ポーズ")
    th "Certainly, I need to know what target to protect… Hmm, what's the target…"
    # scene 154 【選択肢】宝石だ！/美術品だ！/歴史的遺産だ！ → all scene 154 (ch13_1 scene0154_ch13_1 join point)
    $ choice_result = None
    menu:
        "It's jewels!":
            $ choice_result = "jewels"
        "It's art!":
            $ choice_result = "art"
        "It's historic artifacts!":
            $ choice_result = "artifacts"
    # source joins at *sel_join regardless of choice; no sympathy on any branch
    $ show_sprites("サイト スーツ 怒り ポーズＢ")
    if choice_result == "jewels":
        voice "ch13_s_009"
        s "Of course, it's jewels!"
        $ show_sprites("サイト スーツ 平常 ポーズＡ")
        voice "ch13_s_010"
        s "The diamonds, emeralds, sapphires, rubies kept in this museum."
        voice "ch13_s_011"
        s "And all the other sparkling jewels! Right!?"
        $ show_sprites(None)
        $ show_sprites("アンリエッタ ポーズＡ 笑い")
        $ show_sprites("サイト ポーズＢ")
        voice "ch13_h_011"
        h "I see, that's certainly what the beautiful mystery thief Louise would go after!"
        $ show_sprites("サイト 怒り ポーズＢ")
        voice "ch13_s_012"
        s "A mystery thief is still a woman. Then it's only natural she'd show interest in that sort of thing!"
        voice "ch13_s_013"
        s "What do you think, my deduction! You're convinced!?"
    elif choice_result == "art":
        voice "ch13_s_014"
        s "Of course, it's art!"
        $ show_sprites("サイト スーツ 平常 ポーズＡ")
        voice "ch13_s_015"
        s "They say huge art pieces are kept here that would fetch tens of millions, even billions if sold to the right people!"
        $ show_sprites("サイト スーツ ポーズＡ 怒り")
        voice "ch13_s_016"
        s "A mystery thief would naturally go for that! What do you think!?"
    else:
        voice "ch13_s_017"
        s "I see it's not jewels or art!"
        $ show_sprites("サイト スーツ 平常 ポーズＡ")
        voice "ch13_s_018"
        s "Plain-looking, old, doesn't seem valuable, but put in the right place, maniacs would pay a huge amount for historic relics!"
        $ show_sprites("サイト スーツ ポーズＡ 怒り")
        voice "ch13_s_019"
        s "That's what the mystery thief Louise truly goes after! Am I wrong!?"
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＢ 笑い")
    voice "ch13_t_011"
    t "…A secret."
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＡ")
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch13_s_020"
    s "Eh~. That can't be…!"
    $ show_sprites("タバサ 平常 ポーズＡ")
    voice "ch13_t_012"
    t "No need to tell you."
    voice "ch13_s_021"
    s "No way…"
    voice "ch13_t_013"
    t "To trick an enemy, first start with your own allies, as they say."
    $ show_sprites("タバサ ポーズＢ")
    voice "ch13_t_014"
    t "If we heavily guard one particular place, it would instantly be found out that what she's after is there."
    voice "ch13_t_015"
    t "And to prevent that, what's being targeted won't be told to you."
    $ show_sprites(None)
    $ show_sprites("アンリエッタ ポーズＢ 悲しみ")
    voice "ch13_h_012"
    h "No way…"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＢ")
    voice "ch13_c_005"
    c "If Tabitha says so, it can't be helped."
    $ show_sprites(None)
    $ show_sprites("シルフィード スーツ ポーズＡ 怒り")
    voice "ch13_il_005"
    il "I don't really get it, but anyway just catch the bad guy and taste 'em! Kyuikyui!"
    $ show_sprites(None)
    $ show_sprites("タバサ 怒り ポーズＢ")
    voice "ch13_t_016"
    t "Tasting is forbidden."
    $ show_sprites("シルフィード スーツ ポーズＢ 笑い")
    voice "ch13_il_006"
    il "Okay."
    $ show_sprites(None)
    $ show_sprites("アンリエッタ 平常 ポーズＡ")
    voice "ch13_h_013"
    h "Understood. Everyone, let's do our best with all our might."
    th "Well then, I wonder what will happen…"
    stop sound
    stop music fadeout 2.0

label scene0155_ch13_1:
    # symbolic BG 美術館内２ 夕 (not in canonical [BG]; from events_full symbolic set)
    $ dissolve_fx("美術館内２ 夕", new_music="bgmb08")
    stop sound
    $ show_sprites("タバサ スーツ 平常 ポーズＡ")
    voice "ch13_t_017"
    t "Until the time on the letter, each person, guard around your assigned spot."
    voice "ch13_t_018"
    t "The intrusion itself isn't necessarily done near the predicted time. Never let your guard down."
    voice "ch13_t_019"
    t "I'll also patrol inside the museum. If anything's wrong, blow the whistle at once. That's all, dismissed."
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＢ")
    $ show_sprites("サイト スーツ 平常 ポーズＡ")
    s "Yes!"
    # unvoiced in canonical; events_full entryvoice=16428 noted (not emitted; see report ???)
    $ show_sprites(None)
    $ show_sprites("サイト スーツ ポーズＡ 悲しみ")
    th "Phew… In the end, I never found out what I was supposed to guard."
    th "Is everything really okay like this?"
    $ show_sprites("サイト ポーズＢ")
    th "But, that's just Tabitha. Surely she has something in mind… Probably."
    $ show_sprites("サイト 平常 ポーズＡ")
    th "There's no use worrying. Maybe I'll just wander around a bit."
    stop sound
    stop music fadeout 2.0
    # scene-end fade 黒 + hideall + [TRANS crossfade]: not ported
    # 【移動】館内 scene-155 move block -> call targets in later parts; returns then scene0156
    $ sprite_choice([
        {"char": "saito", "text": "Inside the museum", "target": "scene0160_ch13_3"},
        {"char": "saito", "text": "Inside the museum", "target": "scene0161_ch13_3"},
        {"char": "saito", "text": "Inside the museum", "target": "scene0162_ch13_3"},
        {"char": "saito", "text": "Inside the museum", "target": "scene0163_ch13_4"},
    ])

label scene0156_ch13_1:
    # symbolic BG 美術館内１ 夜; scene starts from black + hideall + crossfade (not ported)
    $ dissolve_fx("美術館内１ 夜", new_music="bgm30")
    stop sound
    th "And, as I wander around here and there, time passes moment by moment…"
    th "Finally, there are thirty minutes left until the time Louise predicted."
    th "So far, nothing unusual. If nothing happens and it stays like this…"
    # scene-fade 黒 + [LAYER blackbase] + hideall + crossfade: not ported
    # symbolic BG 美術館内２ 夜
    $ dissolve_fx("美術館内２ 夜")
    $ show_sprites("シルフィード スーツ 平常 ポーズＡ")
    voice "ch13_il_007"
    il "Your sister is calling you~! Everyone gather~!"
    $ show_sprites(None)
    $ show_sprites("サイト スーツ 怒り ポーズＢ")
    voice "ch13_s_022"
    s "W-No way."
    th "We're right at the predicted time, aren't we? Is it okay if security is let down?"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    th "But, well, Tabitha is calling everyone; something must have come up."
    $ show_sprites("サイト 平常 ポーズＢ")
    th "Shall I gather…"
    # scene-fade 黒 + hideall + crossfade: not ported
    th "　・　・　・"
    # symbolic BG 美術館内２ 夜 stays; scene-fade 黒 not ported
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ 平常 ポーズＡ")
    voice "ch13_t_020"
    t "Situation report."
    $ show_sprites(None)
    $ show_sprites("カトレア スーツ 平常 ポーズＡ")
    voice "ch13_c_006"
    c "Nothing unusual."
    $ show_sprites(None)
    $ show_sprites("アンリエッタ スーツ 平常 ポーズＢ")
    voice "ch13_h_014"
    h "Over here too, nothing unusual."
    $ show_sprites(None)
    $ show_sprites("シルフィード スーツ 平常 ポーズＢ")
    voice "ch13_il_008"
    il "Nothing in particular's wrong, kyuikyui."
    $ show_sprites(None)
    $ show_sprites("サイト スーツ ポーズＢ 悲しみ")
    voice "ch13_s_023"
    s "My side too, nothing…"
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＢ")
    $ show_sprites("サイト ポーズＢ")
    voice "ch13_t_021"
    t "Understood."
    $ show_sprites("サイト 呆れ")
    voice "ch13_s_024"
    s "But, Tabitha. Why, right at the predicted time, did you gather everyone?"
    $ show_sprites("タバサ 笑い")
    voice "ch13_t_022"
    t "Because I've caught the criminal."
    $ show_sprites(None)
    $ show_sprites("アンリエッタ ポーズＡ 呆れ")
    voice "ch13_h_015"
    h "What?"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch13_s_025"
    s "Criminal, you've already caught her?"
    $ show_sprites("タバサ 平常 ポーズＡ")
    voice "ch13_t_023"
    t "Right. Actually, the letter says this is what's targeted."
    $ show_sprites("サイト 平常 ポーズＢ")
    th "What Tabitha took out was a giant diamond."
    th "Certainly, with this diamond, breaking in wouldn't be strange."
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch13_s_026"
    s "And, where is Louise, the criminal?"
    $ show_sprites("タバサ ポーズＢ")
    voice "ch13_t_024"
    t "Before explaining that, I'll show everyone one magic trick."
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch13_s_027"
    s "Magic!?"
    $ show_sprites("タバサ ポーズＡ")
    voice "ch13_t_025"
    t "Officer Saito, you stand there. Irukukuu, stand over there."
    $ show_sprites(None)
    $ show_sprites("シルフィード ポーズＢ 笑い")
    voice "ch13_il_009"
    il "Okay~♪"
    voice "ch13_t_026"
    t "Officer Cattleya, stand on the opposite side from Officer Saito, back to the wall."
    $ show_sprites(None)
    $ show_sprites("カトレア ポーズＢ 通常")
    voice "ch13_c_007"
    c "Yes, then…"
    th "I'm trying to surround the princess and arrange everyone in a star shape…"
    voice "ch13_t_027"
    t "And, Officer Henrietta is--"
    $ show_sprites(None)
    $ show_sprites("アンリエッタ 平常 ポーズＡ")
    voice "ch13_h_016"
    h "Yes."
    voice "ch13_t_028"
    t "…Put out your hand."
    $ show_sprites("アンリエッタ 呆れ ポーズＢ")
    voice "ch13_h_017"
    h "Huh?"
    th "Having been offered a hand, Tabitha grabs it… and quickly pulls out handcuffs!?"
    $ show_sprites("タバサ 怒り")
    voice "ch13_t_029"
    t "…………"
    # [BGM stop=500] + scene-fade 黒 + hideall + [CG ev44a -> ev44] transitions: not ported
    $ fade_fx("ev44a", type="cg", new_music="bgma18")
    # symbolic CG ev44a -> ev44; no proven image name (PROVISIONAL)
    stop sound
    voice "ch13_h_018"
    h "Ah…!"
    voice "ch13_t_030"
    t "Everyone, stay where you are."
    voice "ch13_h_019"
    h "Ugh…!"
    th "Tabitha, are you sane!? What are you going to do catching the princess!?"
    voice "ch13_c_008"
    c "Um, Tabitha-san, what's this…?"
    voice "ch13_s_028"
    s "Tabitha, why!?"
    # [CG ev44a -> ev44] swap: not ported beyond initial CG; symbolic ev44
    $ dissolve_fx("ev44", type="cg")
    voice "ch13_h_020"
    h "Why did you find out?"
    voice "ch13_s_029"
    s "Huh? Find out? What?"
    voice "ch13_h_021"
    h "That my 'true identity' is!"
    stop sound
    stop music fadeout 2.0
    # scene-end fade 黒 + [LAYER blackbase] + hideall + [TRANS crossfade]: not ported

    jump ch13_2
