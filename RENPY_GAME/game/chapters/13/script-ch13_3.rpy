# RENPY_GAME/game/chapters/13/script-ch13_3.rpy
# Part 13_3: canonical JA source chapter_13_scenes0152-0163.txt scenes 0159-0162
# (115 voices per AGENTS 3 window 90..140; linear chain 0159->0160->0161->0162; scene-0162 -> jump ch13_4).
# EN base from JA; JA/RU pairs live in tl/. Replaces the PROVISIONAL ch13_3 stub.
# PROVISIONAL: symbolic BG/BGM names (no numeric +K in source events; no proven remaster image name);
#   sprite tags = tagname+true PS2 tokens excl. 出/消去 (image-naming), no proven sprite tag->file mapping;
#   no invented id(K)/tK; symbolic BGM `new_music` (ch13_1 convention, t{K-1} not applied, no numeric K).
#   Sympathy keys PROVISIONAL: tav->tabitha, anl->henrietta, cat->cattleya, tundere->tndl(+/-80);
#   -?->-10, +->+10 (scene-0162 `cat +`->+5 per events_full f.like_cat+=5); PS2 like_* clamp 0..255 vs project -100..100.
# Not ported (see report): [LAYER ...] scene-fade decorations incl. blackbase/flblack/flwhite, [TRANS crossfade],
#   hideall, [msgon]/[msgoff], [savepoint], [WAIT wact/waitTime], dellay, SET stage 揺れ１ stopaction, SET 黒/美術館*,
#   `bookdone`, `MAPDEST move`, `begintrans`/`endtrans`, `SET ev/allchar`, scene-end fades,
#   VIBRATE folded into shake_fx; SE `seb17` (no proven SE asset; no SE files installed), MOVIE/COFFEE, item/battle*,
#   per AGENTS 6. `VIBRATE vibrate(2)` -> shake_fx(strength=2).
#   `[BG stage image=stage]` (no remaster `stage` image proven) -> symbolic `stage` PROVISIONAL (ch13_2 convention).
# scene-0155 (ch13_1) 【移動】館内->scene0160/161/162_ch13_3 targets created here; scene-0163 in ch13_4.
# scene-0162 `→ next scene 163`; scene-0163 in ch13_4; part end `jump ch13_4` (scene0163_ch13_4 inside ch13_4).
# Scene-0159 `[TITLE title("『怪盗と警官』")]`...scene-0162 repeat chapter title; single overlay re-emitted for part start.

label ch13_3:

label scene0159_ch13_3:
    call overlay_screen("title", "The Mystery Thief and the Officer") from _call_overlay_screen_153
    # [BG stage hide]+[EVENT_CG hide]+[BGM stop=0]+[BGM play=bgma13]; scene fade/hideall/blackbase not ported.
    stop sound
    stop music
    $ fade_fx("美術館外観 夜", new_music="bgma13")  # symbolic BG 美術館外観 夜 PROVISIONAL
    $ show_sprites("タバサ スーツ 平常 ポーズＡ 左")  # [SPRITE タバサ image=スーツ,出,平常,ポーズＡ,左]
    $ show_sprites("シルフィード スーツ ポーズＢ 笑い 右")  # [SPRITE シルフィード...]; speaker イルククゥ
    voice "ch13.3_il_001"
    il "Good going, sis! The case is settled safely! Kyuikyui."
    $ show_sprites(None)  # [SPRITE シルフィード hide]
    $ show_sprites("カトレア スーツ ポーズＢ 笑い 右")  # [SPRITE カトレア image=スーツ,出,ポーズＢ,笑い,右]
    voice "ch13.3_c_001"
    c "Glad no one was hurt."
    $ show_sprites(None)  # [SPRITE カトレア hide]
    $ show_sprites("アンリエッタ スーツ ポーズＢ 悲しみ 右")  # [SPRITE アンリエッタ image=スーツ,出,ポーズＢ,悲しみ,右]
    voice "ch13.3_h_001"
    h "I'm so sorry... I let myself get caught..."
    $ show_sprites("タバサ ポーズＢ")  # [SPRITE タバサ image=ポーズＢ]
    voice "ch13.3_t_001"
    t "It's not your fault."
    $ show_sprites(None)  # [SPRITE アンリエッタ hide]
    $ show_sprites("サイト スーツ 平常 ポーズＡ 右")  # [SPRITE サイト image=スーツ,出,平常,ポーズＡ,右]
    th "Phew, so the case is solved... But..."  # （ふぅ、これで事件は解決か……。 でも……）
    $ show_sprites("サイト 悲しみ")  # [SPRITE サイト image=悲しみ]
    voice "ch13.3_s_001"
    s "But... Tabitha. I have one important question..."
    $ show_sprites("タバサ ポーズＡ")  # [SPRITE タバサ image=ポーズＡ]
    voice "ch13.3_t_002"
    t "What is it."
    $ show_sprites("サイト ポーズＢ 悲しみ")  # [SPRITE サイト image=ポーズＢ,悲しみ]
    voice "ch13.3_s_002"
    s "Why didn't you try to save me back then?"

    # 【選択肢】俺が嫌いですか？/俺を信じてましたか？/逮捕を優先したからですか？→scene159 + *sel_join
    menu:
        "Do you dislike me?":
            jump sel1_1_ch13_3
        "Did you believe in me?":
            jump sel1_2_ch13_3
        "Did you prioritize making the arrest?":
            jump sel1_3_ch13_3

label sel1_1_ch13_3:
    $ show_sprites("サイト ポーズＡ 悲しみ")  # [SPRITE サイト image=ポーズＡ,悲しみ]
    voice "ch13.3_s_003"
    s "Could it be, you dislike me? If so, just say so plainly."
    voice "ch13.3_s_004"
    s "I'm used to being cursed at and called useless."
    $ show_sprites("タバサ ポーズＢ 悲しみ")  # [SPRITE タバサ image=ポーズＢ,悲しみ]
    # 【好感度】tav -?→-10 (events_full f.like_tav-=10, clamp 0); tundere 80
    $ update_sympathy(-10, char_key="tabitha")
    $ tndl(80)
    voice "ch13.3_t_003"
    t "That's not true."
    jump sel_join_ch13_3

label sel1_2_ch13_3:
    $ show_sprites("サイト 平常 ポーズＢ")  # [SPRITE サイト image=平常,ポーズＢ]
    voice "ch13.3_s_005"
    s "So I should take it that you believed in me... that's good, right?"
    voice "ch13.3_s_006"
    s "That you believed I'd manage... that you believed I could escape Louise on my own power, for sure."
    voice "ch13.3_t_004"
    t "Half, that's true."
    $ show_sprites("サイト ポーズＡ 笑い")  # [SPRITE サイト image=ポーズＡ,笑い]
    voice "ch13.3_s_007"
    s "Half, huh... But I trust you 100%, Tabitha."
    $ show_sprites("タバサ 照れ ポーズＢ")  # [SPRITE タバサ image=照れ,ポーズＢ]
    # 【好感度】tav +→+10 (events_full f.like_tav+=10, clamp 255); tundere -80
    $ update_sympathy(10, char_key="tabitha")
    $ tndl(-80)
    voice "ch13.3_t_005"
    t "…………。"
    $ show_sprites("タバサ 平常")  # [SPRITE タバサ image=平常]
    voice "ch13.3_t_006"
    t "But, half."
    $ show_sprites("サイト 平常")  # [SPRITE サイト image=平常]
    voice "ch13.3_s_008"
    s "Huh."
    jump sel_join_ch13_3

label sel1_3_ch13_3:
    voice "ch13.3_s_009"
    s "So you prioritized making the arrest?"
    jump sel_join_ch13_3

label sel_join_ch13_3:
    # `*sel_join` scene-0159; `→ next scene 159`=goto *sel_join returns here.
    $ show_sprites("タバサ 平常 ポーズＡ")  # [SPRITE タバサ image=平常,ポーズＡ]
    voice "ch13.3_t_007"
    t "Louise doesn't kill people. That was true outside the book too, and Louise herself said so inside it."
    $ show_sprites("サイト ポーズＢ 悲しみ")  # [SPRITE サイト image=ポーズＢ,悲しみ]
    voice "ch13.3_s_010"
    s "Hah... I see."
    $ show_sprites("サイト ポーズＡ 呆れ")  # [SPRITE サイト image=ポーズＡ,呆れ]
    voice "ch13.3_s_011"
    s "If that's how it is, then it means I didn't trust Louise. But I was so scared..."
    $ show_sprites("タバサ ポーズＢ")  # [SPRITE タバサ image=ポーズＢ]
    voice "ch13.3_t_008"
    t "You mustn't let your guard down."
    # scene-0159 `*sel_join` inside: [LAYER blackbase...]+[EVENT_CG hide]+hideall/crossfade not ported.
    stop sound
    $ show_sprites(None)  # [SPRITE allchar image=hide]+[EVENT_CG event hide]+hideall not ported
    voice "ch13.3_s_012"
    s "Huh?"
    # [SE se stop=true]+[SE se play=seb17, buf=0]; seb17 not ported (no proven SE asset); `stop sound`.
    stop sound
    $ shake_fx(strength=2)  # [VIBRATE vibrate(2)]; [BG stage image=stage] symbolic `stage` PROVISIONAL
    voice "ch13.3_s_013"
    s "Ugyaaaaah!?"
    $ show_sprites("カトレア ポーズＡ 怒り 左")  # [SPRITE カトレア image=出,ポーズＡ,怒り,左]
    $ show_sprites("シルフィード ポーズＡ 疑念 右")  # [SPRITE シルフィード image=出,ポーズＡ,疑念,右]
    voice "ch13.3_c_002"
    c "What's wrong!?"
    voice "ch13.3_il_002"
    il "This is... a time bomb, after all."
    $ show_sprites(None)  # [SPRITE カトレア hide]
    $ show_sprites("タバサ 呆れ左 ポーズＡ")  # [SPRITE タバサ image=出,呆れ左,ポーズＡ]
    voice "ch13.3_t_009"
    t "Louise doesn't kill people, I said that, but I didn't say she won't hurt anyone."
    voice "ch13.3_s_014"
    s "No way... haf..."
    $ show_sprites("シルフィード 笑い")  # [SPRITE シルフィード image=笑い]
    voice "ch13.3_il_003"
    il "Ahaha, Saito, your hair is all messy! Kyuikyui!"
    voice "ch13.3_s_015"
    s "Awful..."
    # scene-0159 ends `bookdone`+scene-end fade+[BGM stop=2000]+hideall+crossfade not ported; `MAPDEST`-n/a.
    stop sound
    stop music fadeout 2.0
    th "From far away, I could hear Louise's loud laugh..."  # （遠くから、ルイズの高笑いが聞こえた……）
    th "And then, Tabitha and Louise keep up their contest of wits, but that's for the next story..."  # （それからも、タバサとルイズの知恵比べが 続くのだが、それは次の物語にでも……）
    jump scene0160_ch13_3

label scene0160_ch13_3:
    # [TITLE title("『怪盗と警官』")] chapter title repeats; not re-emitted.
    # scene-0155 【移動】館内->scene0160_ch13_3 target; reachable directly, no scene-0159 required.
    # [BG stage hide]+[BGM stop=0]+[BGM play=bgm07]; symbolic BG 美術館内１ 夕 PROVISIONAL.
    stop sound
    stop music
    $ fade_fx("美術館内１ 夕", new_music="bgm07")
    $ show_sprites("サイト スーツ 平常 ポーズＡ 中央")  # [SPRITE サイト image=スーツ,出,平常,ポーズＡ,中央]
    th "What about around here?"  # （この辺なんかどうかな）
    voice "ch13.3_s_016"
    s "Huh? Tabitha's here..."
    $ show_sprites(None)  # [SPRITE allchar image=hide]
    $ show_sprites("タバサ スーツ 平常 ポーズＡ 左")  # [SPRITE タバサ image=スーツ,出,平常,ポーズＡ,左]
    $ show_sprites("サイト 右")  # [SPRITE サイト image=出,右]
    # 【好感度】tav +→+10 (events_full f.like_tav+=10, clamp 255)
    $ update_sympathy(10, char_key="tabitha")
    voice "ch13.3_t_010"
    t "How's it going?"
    $ show_sprites("サイト 怒り ポーズＢ")  # [SPRITE サイト image=怒り,ポーズＢ]
    voice "ch13.3_s_017"
    s "Nothing out of the ordinary!"
    voice "ch13.3_t_011"
    t "Understood."
    $ show_sprites("サイト 悲しみ")  # [SPRITE サイト image=悲しみ]
    voice "ch13.3_s_018"
    s "Um..."
    $ show_sprites("タバサ ポーズＢ")  # [SPRITE タバサ image=ポーズＢ]
    voice "ch13.3_t_012"
    t "What?"
    $ show_sprites("サイト ポーズＡ 呆れ")  # [SPRITE サイト image=ポーズＡ,呆れ]
    voice "ch13.3_s_019"
    s "Do we know what we're supposed to protect? Even a hint would do, just tell us a little..."
    $ show_sprites("タバサ 怒り")  # [SPRITE タバサ image=怒り]
    voice "ch13.3_t_013"
    t "No."
    $ show_sprites("サイト 平常 ポーズＢ")  # [SPRITE サイト image=平常,ポーズＢ]
    voice "ch13.3_s_020"
    s "Why not?"

    # 【選択肢】他の人になら教えるんですか？/言えないようなものなんですか？/俺が信用できないんですか？→scene160 + *sel_join
    menu:
        "You'd tell anyone else, just not me?":
            jump sel1_1_ch13_3_s160
        "Is it something that can't be said?":
            jump sel1_2_ch13_3_s160
        "Don't you trust me?":
            jump sel1_3_ch13_3_s160

label sel1_1_ch13_3_s160:
    $ show_sprites("サイト 呆れ ポーズＢ")  # [SPRITE サイト image=呆れ,ポーズＢ]
    voice "ch13.3_s_021"
    s "Surely you're not being mean just to me...!? You're telling everyone else, leaving just me not knowing, right?"
    $ show_sprites("タバサ 平常 ポーズＡ")  # [SPRITE タバサ image=平常,ポーズＡ]
    # 【好感度】tav -?→-10 (events_full f.like_tav-=10, clamp 0); tundere 80
    $ update_sympathy(-10, char_key="tabitha")
    $ tndl(80)
    voice "ch13.3_t_014"
    t "That's not it. The reason's just as I explained before."
    jump sel_join_ch13_3_s160

label sel1_2_ch13_3_s160:
    $ show_sprites("サイト 呆れ ポーズＢ")  # [SPRITE サイト image=呆れ,ポーズＢ]
    voice "ch13.3_s_022"
    s "Surely it's not something that can't be said..."
    $ show_sprites("サイト ポーズＡ 怒り")  # [SPRITE サイト image=ポーズＡ,怒り]
    voice "ch13.3_s_023"
    s "Something forbidden that would cause an international incident if revealed, or top-secret documents that would reveal a dignitary's secret!"
    $ show_sprites("サイト 平常 ポーズＢ")  # [SPRITE サイト image=平常,ポーズＢ]
    voice "ch13.3_s_024"
    s "What do you think! Is that right!?"
    $ show_sprites("タバサ 平常 ポーズＡ")  # [SPRITE タバサ image=平常,ポーズＡ]
    voice "ch13.3_t_015"
    t "No comment."
    jump sel_join_ch13_3_s160

label sel1_3_ch13_3_s160:
    $ show_sprites("サイト 呆れ ポーズＢ")  # [SPRITE サイト image=呆れ,ポーズＢ]
    voice "ch13.3_s_025"
    s "Don't you trust me? No, I'm a dog, or a mole, or a microbe or something..."
    $ show_sprites("タバサ 平常 ポーズＡ")  # [SPRITE タバサ image=平常,ポーズＡ]
    # 【好感度】tav +→+10 (events_full f.like_tav+=10, clamp 255); tundere -80
    $ update_sympathy(10, char_key="tabitha")
    $ tndl(-80)
    voice "ch13.3_t_016"
    t "It's not that I don't trust you. But no means no."
    jump sel_join_ch13_3_s160

label sel_join_ch13_3_s160:
    # `→ next scene 160`=goto *sel_join; `*sel1_2` no sympathy; scene-0160 no riz/tundere in part3; verified events_full.
    $ show_sprites("サイト ポーズＢ 悲しみ")  # [SPRITE サイト image=ポーズＢ,悲しみ]
    voice "ch13.3_s_026"
    s "Is that so..."
    $ show_sprites("タバサ ポーズＢ 悲しみ")  # [SPRITE タバサ image=ポーズＢ,悲しみ]
    voice "ch13.3_t_017"
    t "Just one hint. An intruder isn't always from outside."
    $ show_sprites("サイト 平常 ポーズＡ")  # [SPRITE サイト image=平常,ポーズＡ]
    th "Huh... from outside... But you call it an intruder because it comes from outside..."  # （え……外からって……。 でも外から来るから 侵入者って言うんであって……）
    th "Could there really be an intruder that doesn't come from outside?"  # （外から来ない侵入者なんてのが ありえるのか？）
    $ show_sprites("サイト 呆れ ポーズＢ")  # [SPRITE サイト image=呆れ,ポーズＢ]
    voice "ch13.3_s_027"
    s "？？？"
    $ show_sprites("タバサ 平常 ポーズＡ")  # [SPRITE タバサ image=平常,ポーズＡ]
    voice "ch13.3_t_018"
    t "That's all from me. Continue your mission."
    $ show_sprites(None)  # [SPRITE allchar image=hide]
    $ show_sprites("サイト ポーズＡ 中央 悲しみ")  # [SPRITE サイト image=出,ポーズＡ,中央,悲しみ]
    voice "ch13.3_s_028"
    s "Yes..."
    th "That's what it means to have no safe footing. No helping it, guess I'll keep on with my mission..."  # （とりつく島もない、というやつだ。 仕方ない、任務を続けるか……）
    # scene-end [SE stop]+[BGM stop=2000]+[LAYER blackbase...]/hideall/crossfade not ported; scene-0160 `MAPDEST move` non-ported.
    stop sound
    stop music fadeout 2.0
    jump scene0161_ch13_3

label scene0161_ch13_3:
    # [TITLE title("『怪盗と警官』")] chapter title repeats; not re-emitted. scene-0155 【移動】館内->scene0161_ch13_3 target.
    # [BG stage hide]+[BGM stop=0]+[BGM play=bgm08]; symbolic BG 美術館内２ 夕 PROVISIONAL.
    stop sound
    stop music
    $ fade_fx("美術館内２ 夕", new_music="bgm08")
    $ show_sprites("サイト スーツ 平常 中央 ポーズＢ")  # [SPRITE サイト image=スーツ,出,平常,中央,ポーズＢ]
    voice "ch13.3_s_029"
    s "Let's see, this way is..."
    $ show_sprites(None)  # [SPRITE allchar image=hide]
    $ show_sprites("アンリエッタ スーツ 平常 ポーズＢ 左")  # [SPRITE アンリエッタ image=スーツ,出,平常,ポーズＢ,左]
    $ show_sprites("サイト スーツ 平常 ポーズＢ 右")  # [SPRITE サイト image=スーツ,出,平常,ポーズＢ,右]
    # 【好感度】anl +→+10 (events_full f.like_anl+=10, clamp 255); anl->henrietta PROVISIONAL
    $ update_sympathy(10, char_key="henrietta")
    voice "ch13.3_h_002"
    h "Ah, my familiar."
    voice "ch13.3_s_030"
    s "My princess... What's on display here?"
    $ show_sprites("アンリエッタ ポーズＡ 笑い")  # [SPRITE アンリエッタ image=ポーズＡ,笑い]
    voice "ch13.3_h_003"
    h "Here, they say the diamond said to be the world's best is on display."
    $ show_sprites("サイト 怒り")  # [SPRITE サイト image=怒り]
    voice "ch13.3_s_031"
    s "The world's best!"
    $ show_sprites("アンリエッタ 平常 ポーズＢ")  # [SPRITE アンリエッタ image=平常,ポーズＢ]
    voice "ch13.3_h_004"
    h "It's outside display hours now, so you can't see it because it's covered by a special cover."
    $ show_sprites("サイト 平常 ポーズＡ")  # [SPRITE サイト image=平常,ポーズＡ]
    voice "ch13.3_s_032"
    s "Huh..."
    $ show_sprites("アンリエッタ ポーズＡ 怒り")  # [SPRITE アンリエッタ image=ポーズＡ,怒り]
    voice "ch13.3_h_005"
    h "Ah, my familiar, don't touch the cover!"
    $ show_sprites("アンリエッタ 呆れ")  # [SPRITE アンリエッタ image=呆れ]
    voice "ch13.3_h_006"
    h "Just moving the cover a little sets off alarms across the whole museum."
    $ show_sprites("サイト 怒り ポーズＢ")  # [SPRITE サイト image=怒り,ポーズＢ]
    voice "ch13.3_s_033"
    s "Whoa, really!? Close call...!"
    $ show_sprites("アンリエッタ 平常 ポーズＢ")  # [SPRITE アンリエッタ image=平常,ポーズＢ]
    voice "ch13.3_h_007"
    h "Let's be careful. You'll get Tabitha-san angry."
    $ show_sprites("サイト 悲しみ")  # [SPRITE サイト image=悲しみ]
    th "Sure, if I make Tabitha angry, something huge will happen. Only because she's normally so docile..."  # （確かにタバサを怒らせたら、 すごいことになりそうだな。 普段おとなしいだけに……）
    $ show_sprites("サイト ポーズＡ")  # [SPRITE サイト image=ポーズＡ]
    th "But... the world's best diamond... Since no one's around now, it kind of makes you want to see it."  # （でも……世界一のダイヤモンドか……。 誰もいない今だからこそ、 見てみたくもなるよな）
    th "What kind of diamond is it..."  # （どんなダイヤモンドなんだろう……）

    # 【選択肢】高いよな/重そうだよな/綺麗だよな→scene161 + *sel_join
    menu:
        "It's expensive, huh.":
            jump sel1_1_ch13_3_s161
        "It's heavy, huh.":
            jump sel1_2_ch13_3_s161
        "It's pretty, huh.":
            jump sel1_3_ch13_3_s161

label sel1_1_ch13_3_s161:
    # [SPRITE サイト image=ポーズＡ,笑い]; `*sel1_1` 高いよな NO sympathy (events_full)
    $ show_sprites("サイト ポーズＡ 笑い")  # [SPRITE サイト image=ポーズＡ,笑い]
    voice "ch13.3_s_034"
    s "Must cost a fortune."
    $ show_sprites("アンリエッタ ポーズＢ 笑い")  # [SPRITE アンリエッタ image=ポーズＢ,笑い]
    voice "ch13.3_h_008"
    h "No. Not at all... You could buy a whole small country."
    $ show_sprites("サイト 怒り ポーズＢ")  # [SPRITE サイト image=怒り,ポーズＢ]
    voice "ch13.3_s_035"
    s "What, that much!"
    $ show_sprites("サイト 呆れ")  # [SPRITE サイト image=呆れ]
    voice "ch13.3_s_036"
    s "That's a problem... At that price, you couldn't sell it even if you got it."
    $ show_sprites("アンリエッタ ポーズＡ 呆れ")  # [SPRITE アンリエッタ image=ポーズＡ,呆れ]
    voice "ch13.3_h_009"
    h "Ah... maybe that's true too."
    $ show_sprites("サイト ポーズＡ 呆れ")  # [SPRITE サイト image=ポーズＡ,呆れ]
    voice "ch13.3_s_037"
    s "Hm? Princess, just now, your voice sounded like..."
    $ show_sprites("アンリエッタ ポーズＢ 笑い")  # [SPRITE アンリエッタ image=ポーズＢ,笑い]
    voice "ch13.3_h_010"
    h "A-Ahem. Oh? What's wrong?"
    $ show_sprites("サイト ポーズＢ 疑念")  # [SPRITE サイト image=ポーズＢ,疑念]
    voice "ch13.3_s_038"
    s "…………。"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # [SPRITE サイト image=ポーズＡ,悲しみ]
    th "Not really, nothing's wrong... For a moment it sounded like someone else, but I'm probably imagining it."  # （別に、どこもおかしくないよな……。 一瞬、別人みたいな声だったけど、 気のせいだよな）
    jump sel_join_ch13_3_s161

label sel1_2_ch13_3_s161:
    $ show_sprites("サイト ポーズＡ 笑い")  # [SPRITE サイト image=ポーズＡ,笑い]
    voice "ch13.3_s_039"
    s "But if it's that big, it'd be heavy even as a ring."
    $ show_sprites("アンリエッタ 呆れ ポーズＢ")  # [SPRITE アンリエッタ image=呆れ,ポーズＢ]
    # 【好感度】anl -?→-10 (events_full f.like_anl-=10, clamp 0); tundere 80
    $ update_sympathy(-10, char_key="henrietta")
    $ tndl(80)
    voice "ch13.3_h_011"
    h "Well, that's true, but... don't you think it lacks dreams?"
    $ show_sprites("サイト ポーズＢ 悲しみ")  # [SPRITE サイト image=ポーズＢ,悲しみ]
    voice "ch13.3_s_040"
    s "Y-You're right. Sorry. That's just how I am."
    jump sel_join_ch13_3_s161

label sel1_3_ch13_3_s161:
    $ show_sprites("サイト ポーズＡ 笑い")  # [SPRITE サイト image=ポーズＡ,笑い]
    voice "ch13.3_s_041"
    s "Diamonds, no matter how small, are sparkling and pretty, right?"
    $ show_sprites("サイト ポーズＢ 笑い")  # [SPRITE サイト image=ポーズＢ,笑い]
    voice "ch13.3_s_042"
    s "Then, if the world's best diamond is hundreds, thousands of times that... wouldn't it be thousands of times prettier?"
    $ show_sprites("アンリエッタ ポーズＢ 笑い")  # [SPRITE アンリエッタ image=ポーズＢ,笑い]
    # 【好感度】anl +→+10 (events_full f.like_anl+=10, clamp 255); tundere -80
    $ update_sympathy(10, char_key="henrietta")
    $ tndl(-80)
    voice "ch13.3_h_012"
    h "My familiar, you were thinking the same thing as me."
    $ show_sprites("サイト 平常")  # [SPRITE サイト image=平常]
    voice "ch13.3_s_043"
    s "Huh, really?"
    $ show_sprites("アンリエッタ 照れ ポーズＢ")  # [SPRITE アンリエッタ image=照れ,ポーズＢ]
    voice "ch13.3_h_013"
    h "Ufufu. Actually, I was thinking the same."
    $ show_sprites("サイト ポーズＡ 笑い")  # [SPRITE サイト image=ポーズＡ,笑い]
    voice "ch13.3_s_044"
    s "Ahaha. I guess everyone thinks so."
    $ show_sprites("アンリエッタ ポーズＡ 笑い")  # [SPRITE アンリエッタ image=ポーズＡ,笑い]
    voice "ch13.3_h_014"
    h "A diamond seen under moonlight is far prettier than in daylight, and surely far more mysterious."
    $ show_sprites("サイト 照れ ポーズＡ")  # [SPRITE サイト image=照れ,ポーズＡ]
    th "Henrietta-san, speaking enchanted... You're far more wonderful than any jewel."  # （うっとり言うアンリエッタさん……。 あなたの方が、宝石よりもずっと素敵ですよ）
    $ show_sprites("サイト 呆れ")  # [SPRITE サイト image=呆れ]
    th "I'd love to say something like that, but if I slip up once I'm a smooth-talker, worse than Guiche."  # （なあんてこと、言えたらいいんだけど、 ひとつ間違えたらキザ男だ、 ギーシュ以下だ）
    jump sel_join_ch13_3_s161

label sel_join_ch13_3_s161:
    # `→ next scene 161`=goto *sel_join scene-0161.
    $ show_sprites("サイト 平常 ポーズＢ")  # [SPRITE サイト image=平常,ポーズＢ]
    voice "ch13.3_s_045"
    s "Well then. I'll check other places."
    $ show_sprites("アンリエッタ 平常 ポーズＢ")  # [SPRITE アンリエッタ image=平常,ポーズＢ]
    voice "ch13.3_h_015"
    h "Yes. Leave this place to me."
    # scene-end [SE stop]+[BGM stop=2000]+[LAYER blackbase...]/hideall/crossfade not ported; scene-0161 `MAPDEST move` non-ported.
    stop sound
    stop music fadeout 2.0
    jump scene0162_ch13_3

label scene0162_ch13_3:
    # [TITLE title("『怪盗と警官』")] chapter title repeats; not re-emitted. scene-0155 【移動】館内->scene0162_ch13_3 target.
    # [BG stage hide]+[BGM stop=0]+[BGM play=bgmb10]; symbolic BG 美術館内２ 夕 PROVISIONAL.
    stop sound
    stop music
    $ fade_fx("美術館内２ 夕", new_music="bgmb10")
    $ show_sprites("サイト スーツ 平常 中央 ポーズＢ")  # [SPRITE サイト image=スーツ,出,平常,中央,ポーズＢ]
    voice "ch13.3_s_046"
    s "Now then, this side is..."
    $ show_sprites("カトレア スーツ 平常 ポーズＡ 左")  # [SPRITE カトレア image=スーツ,出,平常,ポーズＡ,左]
    $ show_sprites("サイト 出 右")  # [SPRITE サイト image=出,右]; `出` PROVISIONAL flag noted
    # 【好感度】cat +→+5 (events_full f.like_cat+=5, clamp 255); cat->cattleya PROVISIONAL
    $ update_sympathy(5, char_key="cattleya")
    voice "ch13.3_c_003"
    c "Oh, Saito-san."
    $ show_sprites("サイト ポーズＡ")  # [SPRITE サイト image=ポーズＡ]
    voice "ch13.3_s_047"
    s "Older sister. What's on display here?"
    voice "ch13.3_c_004"
    c "Paintings."
    $ show_sprites("サイト ポーズＡ 笑い")  # [SPRITE サイト image=ポーズＡ,笑い]
    voice "ch13.3_s_048"
    s "Whoa... it's a big painting."
    $ show_sprites("サイト 呆れ ポーズＢ")  # [SPRITE サイト image=呆れ,ポーズＢ]
    th "That's all I can say."  # （それぐらいしか言えない）
    th "Abstract art, I guess. Not that nothing can be seen as a shape... lines and shapes all tangled together."  # （抽象画、ってやつだな。 何かの形に見えないこともない、 線や図形が複雑に絡み合ってるやつ）
    $ show_sprites("サイト ポーズＡ 疑念")  # [SPRITE サイト image=ポーズＡ,疑念]
    th "Honestly, I don't really get it."  # （正直、よくわからん）
    $ show_sprites("カトレア ポーズＢ 笑い")  # [SPRITE カトレア image=ポーズＢ,笑い]
    voice "ch13.3_c_005"
    c "The most famous painting in this world. They say you could buy a whole castle for its price."
    voice "ch13.3_c_006"
    c "But there are plenty of people worldwide who'd pay even more than that."
    $ show_sprites("サイト ポーズＡ 呆れ")  # [SPRITE サイト image=ポーズＡ,呆れ]
    voice "ch13.3_s_049"
    s "Hah... it's that amazing a painting, huh."
    $ show_sprites("サイト 平常 ポーズＢ")  # [SPRITE サイト image=平常,ポーズＢ]
    voice "ch13.3_s_050"
    s "But then, surely a mystery thief named Louise would go after it."
    $ show_sprites("カトレア 平常 ポーズＢ")  # [SPRITE カトレア image=平常,ポーズＢ]
    voice "ch13.3_c_007"
    c "Yes. That's why I'm here, thinking so too."
    voice "ch13.3_c_008"
    c "And..."
    voice "ch13.3_s_051"
    s "And?"
    $ show_sprites("カトレア 照れ ポーズＡ")  # [SPRITE カトレア image=照れ,ポーズＡ]
    voice "ch13.3_c_009"
    c "Even without that, I wanted to see this painting... Ufufu."
    $ show_sprites("サイト 呆れ ポーズＢ")  # [SPRITE サイト image=呆れ,ポーズＢ]
    voice "ch13.3_s_052"
    s "Hah..."
    $ show_sprites("カトレア 平常 ポーズＢ")  # [SPRITE カトレア image=平常,ポーズＢ]
    voice "ch13.3_c_010"
    c "Hey, Saito-san. Do you know what this painting depicts?"
    $ show_sprites("サイト ポーズＡ 疑念")  # [SPRITE サイト image=ポーズＡ,疑念]
    th "Even asked what it depicts, honestly it's an incomprehensible painting..."  # （何を描いているのかって言われても、 正直意味不明な絵なんですが……）

    # 【選択肢】沢山の人/沢山の物/カトレア→scene162 + *sel_join
    menu:
        "Lots of people.":
            jump sel1_1_ch13_3_s162
        "Lots of things.":
            jump sel1_2_ch13_3_s162
        "Cattleya.":
            jump sel1_3_ch13_3_s162

label sel1_1_ch13_3_s162:
    $ show_sprites("サイト ポーズＡ 呆れ")  # [SPRITE サイト image=ポーズＡ,呆れ]
    voice "ch13.3_s_053"
    s "Lots of... people, all making a racket?"
    $ show_sprites("カトレア 平常 ポーズＡ")  # [SPRITE カトレア image=平常,ポーズＡ]
    # 【好感度】cat -?→-10 (events_full f.like_cat-=10, clamp 0); tundere 80
    $ update_sympathy(-10, char_key="cattleya")
    $ tndl(80)
    voice "ch13.3_c_011"
    c "Well, in a sense, you're partly right."
    jump sel_join_ch13_3_s162

label sel1_2_ch13_3_s162:
    $ show_sprites("サイト ポーズＡ 呆れ")  # [SPRITE サイト image=ポーズＡ,呆れ]
    voice "ch13.3_s_054"
    s "Lots of... things, all sorts laid out...?"
    $ show_sprites("カトレア 平常 ポーズＡ")  # [SPRITE カトレア image=平常,ポーズＡ]
    voice "ch13.3_c_012"
    c "Close. It's certainly things, but..."
    jump sel_join_ch13_3_s162

label sel1_3_ch13_3_s162:
    $ show_sprites("サイト 照れ ポーズＡ")  # [SPRITE サイト image=照れ,ポーズＡ]
    voice "ch13.3_s_055"
    s "Maybe older sister."
    $ show_sprites("カトレア 照れ ポーズＡ")  # [SPRITE カトレア image=照れ,ポーズＡ]
    # 【好感度】cat +→+10 (events_full f.like_cat+=10, clamp 255); tundere -80
    $ update_sympathy(10, char_key="cattleya")
    $ tndl(-80)
    voice "ch13.3_c_013"
    c "Well, Saito-san, if that were true, I'd be happy... Ufufu, too bad."
    jump sel_join_ch13_3_s162

label sel_join_ch13_3_s162:
    # `→ next scene 162`=goto *sel_join scene-0162.
    $ show_sprites("カトレア 平常 ポーズＡ")  # [SPRITE カトレア image=平常,ポーズＡ]
    voice "ch13.3_c_014"
    c "This is motivated by the birth and growth of the world."
    $ show_sprites("サイト 平常 ポーズＢ")  # [SPRITE サイト image=平常,ポーズＢ]
    voice "ch13.3_s_056"
    s "Huh..."
    th "Even said that, I don't understand at all..."  # （そう言われても、 さっぱりわからないな……）
    th "Art's art. Deep."  # （さすが、芸術だ。 奥が深い）
    $ show_sprites("カトレア 平常 ポーズＢ")  # [SPRITE カトレア image=平常,ポーズＢ]
    voice "ch13.3_c_015"
    c "Saito-san, do you like paintings?"
    $ show_sprites("サイト ポーズＡ 呆れ")  # [SPRITE サイト image=ポーズＡ,呆れ]
    voice "ch13.3_s_057"
    s "Honestly, I don't know. Even seeing amazing paintings, I often think a kid could draw that."
    $ show_sprites("カトレア ポーズＡ 笑い")  # [SPRITE カトレア image=ポーズＡ,笑い]
    voice "ch13.3_c_016"
    c "Ufufu, honest. But I think that's fine. Art is truth as you feel it."
    $ show_sprites("カトレア 平常 ポーズＡ")  # [SPRITE カトレア image=平常,ポーズＡ]
    voice "ch13.3_c_017"
    c "But it's also true that there are many who think this kind of painting is wonderful."
    $ show_sprites("カトレア 照れ ポーズＢ")  # [SPRITE カトレア image=照れ,ポーズＢ]
    voice "ch13.3_c_018"
    c "Surely, a painting that makes many people think many things... is a good painting, isn't it?"
    $ show_sprites("サイト 照れ ポーズＢ")  # [SPRITE サイト image=照れ,ポーズＢ]
    th "No, it's you who's inflaming many people's hearts... Cattleya-san..."  # （いえ、たくさんの人を想い焦がせて いるのはあなたです、 カトレアさん……）
    $ show_sprites("サイト 呆れ ポーズＢ")  # [SPRITE サイト image=呆れ,ポーズＢ]
    th "Or I'd like to say something smooth like that, but I'm not really that kind of character..."  # （とか、キザっぽく言ってみたいけど、 俺って、そういうキャラじゃないよな……）
    $ show_sprites("カトレア ポーズＡ 呆れ")  # [SPRITE カトレア image=ポーズＡ,呆れ]
    voice "ch13.3_c_019"
    c "What's wrong, Saito-san. You have a daydreaming face."
    $ show_sprites("サイト 平常 ポーズＡ")  # [SPRITE サイト image=平常,ポーズＡ]
    voice "ch13.3_s_058"
    s "Ah, no no no. More than that, being together would mean guard duty has no point, right?"
    voice "ch13.3_s_059"
    s "I'll check other places. See you."
    $ show_sprites("カトレア 平常 ポーズＢ")  # [SPRITE カトレア image=平常,ポーズＢ]
    voice "ch13.3_c_020"
    c "Take care."
    # scene-0162 `→ next scene 163`; `MAPDEST move`(non-ported)+scene-end fade; part end -> jump ch13_4.
    # scene-0163 in ch13_4 (`scene0163_ch13_4`); `jump ch13_4` per part boundary.
    stop sound
    stop music fadeout 2.0  # [SE se stop=true]+[BGM bgm stop=2000]
    jump ch13_4
