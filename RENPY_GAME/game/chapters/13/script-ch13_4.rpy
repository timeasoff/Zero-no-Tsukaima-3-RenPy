 RENPY_GAME/game/chapters/13/script-ch13_4.rpy
# Part 13_4: canonical JA source chapter_13_scenes0152-0163.txt scene 0163
# (23 voices per AGENTS 3; scene-0163; end of chapter 13 -> next chapter).
# EN base from JA; JA/RU pairs live in tl/. Part 1-3 already written; not rewritten.
#
# CANON RECONCILIATION (JA-канон > task summary; logged in WORKFLOW/reports/log.md):
#   task text said scene-0163 has NO 【選択肢】/NO 【好感度】/NO [BGM play=+K]/speakers c/il/t/s;
#   actual canonical scene-0163 (events_full + readable JA) has:
#   speakers サイト(s) + イルククゥ(il) only, 23 voices, [TITLE 『怪盗と警官』],
#   [BG stage hide]+[EVENT_CG hide]+[BG allchar hide], [BGM stop=0]+[BGM play=bgmb13],
#   SET 美術館内２(夕) (symbolic, not rendered), 3-way 【選択肢】(*sel1_1/_2/_3 -> *sel_join),
#   【好感度】syl + / syl -? + 【好感度】tundere 80 / syl + + 【好感度】tundere -80,
#   scene-end [SE se stop=true]+[BGM stop=2000]+[LAYER blackbase]+SET 黒+hideall+TRANS crossfade+MAPDEST move.
#   Ported faithfully from canonical source; task's listed scene-0163 content matches scene-0159 (already in ch13_3).
#
# PROVISIONAL: symbolic names; no numeric +K / no proven image-name or sprite tag->file mapping;
#   no invented id(K)/tK; sprite tags = PS2 tagname+true tokens excl. service flags (出/消去), PROVISIONAL;
#   BGM symbolic `bgmb13` (no numeric K in events_full; t{K-1} not applied); BG 美術館内２(夕) symbolic not re-set;
#   sympathy 【好感度】syl -> update_sympathy(±10, char_key="sylphid") PROVISIONAL (syl->sylphid as ch13_1;
#     no canonical key in sympathy_characters; fallback `sylphid_sympathy`, no edits; clamp project -100..100 vs PS2 0..255);
#   【好感度】tundere ±80 -> tndl(±80) (ツンデレパラメータ; no canonical key; zero_tundele clamp 0..255);
#   title 『怪盗と警官』->"The Mystery Thief and the Officer"; `どうぞ` pun PROVISIONAL; `なの` not rendered;
#   `立派で大きくて偉そうで立派` redundancy preserved; `ぶー`->"Boo"/"Бу" PROVISIONAL; `いいもん` rendering PROVISIONAL.
# Not ported (see report; AGENTS 6 + ch13_1/13_3 convention): [LAYER blackbase/…] scene fades, flblack/flwhite,
#   blackbase opacity, [TRANS crossfade], hideall, SET 黒/美術館内２, [msgon]/[msgoff], [savepoint], [WAIT …],
#   dellay, SET ev/allchar/stage hide (shown as cleared), [BG stage hide]/[EVENT_CG hide] (no new image; not black-rendered),
#   scene-end fades, `MAPDEST move`, `bookdone`, `begintrans`/`endtrans`, entryvoice, MOVIE/COFFEE, item/battle*,
#   waitAction/waitSEStop/waitLoad/sync/create/setZoom/setRotate/setAffineOrigin/swapLayers/screenShow/beginSkip/endSkip.
# No [SE play=…] in scene-0163; [SE se stop=true]->stop sound; [BGM stop=2000]->stop music fadeout 2.0.
# Voice names `ch13.4_<spk>_<NNN>` (s / il), manifest voice_name,voice_id + audio_converter convert; .ogg not committed.

label ch13_4:

label scene0163_ch13_4:
    # [TITLE title("『怪盗と警官』")] chapter title; emitted once per project; already `old` in tl (not re-added).
    call overlay_screen("title", "The Mystery Thief and the Officer") from _call_overlay_screen_154
    # [EVENT_CG event hide]+[BG allchar hide]+[BG stage hide]; blackbase fade not ported; [BGM stop=0]; [BGM play=bgmb13].
    stop sound
    stop music
    $ show_sprites(None)
    play music bgmb13  # symbolic PROVISIONAL; no numeric K; no BGM file installed
    $ show_sprites("サイト スーツ 平常 ポーズＡ 中央")  # [SPRITE サイト image=スーツ,出,平常,ポーズＡ,中央]
    voice "ch13.4_s_001"
    s "Now then, around here… hmm."
    $ show_sprites("サイト 怒り ポーズＢ")  # [SPRITE サイト image=怒り,ポーズＢ]
    voice "ch13.4_s_002"
    s "Who!?"
    $ show_sprites(None)  # [SPRITE allchar image=hide]
    $ show_sprites("シルフィード スーツ ポーズＢ 悲しみ 左")  # [SPRITE シルフィード image=スーツ,出,ポーズＢ,悲しみ,左]
    $ show_sprites("サイト 右")  # [SPRITE サイト image=出,右]; `出` service flag dropped
    # 【好感度】syl +->+10 (events_full f.like_syl+=10, clamp 255 vs project -100..100); syl->sylphid PROVISIONAL
    $ update_sympathy(10, char_key="sylphid")
    voice "ch13.4_il_001"
    il "Don't shoot! Irukukuu!"
    $ show_sprites("サイト ポーズＡ 呆れ")  # [SPRITE サイト image=ポーズＡ,呆れ]
    voice "ch13.4_s_003"
    s "What, Irukukuu… Were you here? What's in here?"
    $ show_sprites("シルフィード ポーズＡ 笑い")  # [SPRITE シルフィード image=ポーズＡ,笑い]
    voice "ch13.4_il_002"
    il "Go ahead!"
    $ show_sprites("サイト ポーズＢ 笑い")  # [SPRITE サイト image=ポーズＢ,笑い]
    voice "ch13.4_s_004"
    s "Oh!"
    $ show_sprites("サイト ポーズＡ 呆れ")  # [SPRITE サイト image=ポーズＡ,呆れ]
    voice "ch13.4_s_005"
    s "What is it?"
    $ show_sprites("シルフィード 怒り ポーズＢ")  # [SPRITE シルフィード image=怒り,ポーズＢ]
    voice "ch13.4_il_003"
    il "That's why, go ahead!"
    voice "ch13.4_s_006"
    s "…Ah, I see, a statue."
    $ show_sprites("サイト 平常 ポーズＡ")  # [SPRITE サイト image=平常,ポーズＡ]
    th "That's misleading."
    $ show_sprites("シルフィード ポーズＡ 笑い")  # [SPRITE シルフィード image=ポーズＡ,笑い]
    voice "ch13.4_il_004"
    il "Apparently it's the world's most famous go ahead!"
    $ show_sprites("サイト 呆れ ポーズＢ")  # [SPRITE サイト image=呆れ,ポーズＢ]
    th "No, it's a statue, I said…"
    $ show_sprites("サイト 平常")  # [SPRITE サイト image=平常]
    voice "ch13.4_s_007"
    s "…Huh, this is… the world's best."
    $ show_sprites("シルフィード 平常")  # [SPRITE シルフィード image=平常]
    voice "ch13.4_il_005"
    il "Irukukuu has seen all the exhibits in this building."
    $ show_sprites("シルフィード ポーズＢ 笑い")  # [SPRITE シルフィード image=ポーズＢ,笑い]
    voice "ch13.4_il_006"
    il "Among them, this one was the most splendid, biggest, and most imposing!"
    voice "ch13.4_il_007"
    il "So if Louise is going to target something, it's this! Kyuikyui!"
    voice "ch13.4_s_008"
    s "I see."
    $ show_sprites("シルフィード ポーズＡ 笑い")  # [SPRITE シルフィード image=ポーズＡ,笑い]
    voice "ch13.4_il_008"
    il "It's also the heaviest!"
    $ show_sprites("サイト 呆れ")  # [SPRITE サイト image=呆れ]
    voice "ch13.4_s_009"
    s "Well, it is a sculpture… I feel like the judging criteria are way off, though. But… isn't it kind of big?"
    th "She says she's mystery thief Louise, so she's probably working alone…"
    th "This statue doesn't look like something one person can pull off."
    th "Or… could it be…"

    # 【選択肢】壊して運ぶ/丸ごと運ぶ/仲間と運ぶ -> *sel1_1/*sel1_2/*sel1_3 -> *sel_join (scene-0163; no extra scene)
    menu:
        "Break it apart and carry it out":
            jump sel1_1_ch13_4
        "Carry it whole":
            jump sel1_2_ch13_4
        "Carry it with companions":
            jump sel1_3_ch13_4

label sel1_1_ch13_4:
    # *sel1_1; 【好感度】syl -?->-10 (events_full f.like_syl-=10, clamp 0); 【好感度】tundere 80
    $ update_sympathy(-10, char_key="sylphid")
    $ tndl(80)
    th "Break it, tear it apart, and carry it out… but wait, if it's broken, it's pointless."
    th "It has value because it's a sculpture; smash it to bits and it's worth peanuts."
    jump sel_join_ch13_4

label sel1_2_ch13_4:
    # *sel1_2; 【好感度】syl +->+10 (events_full f.like_syl+=10, clamp 255); 【好感度】tundere -80
    $ update_sympathy(10, char_key="sylphid")
    $ tndl(-80)
    th "Carry it out whole… but that's impossible, which is why I'm thinking like this."
    th "No matter how you look at it, one person can't do it."
    jump sel_join_ch13_4

label sel1_3_ch13_4:
    # *sel1_3; no sympathy change
    th "So she has companions?"
    th "I thought mystery thief Louise was working alone, but if she has companions, that's trouble!"
    jump sel_join_ch13_4

label sel_join_ch13_4:
    # *sel_join
    $ show_sprites("サイト 悲しみ")  # [SPRITE サイト image=悲しみ]
    voice "ch13.4_s_010"
    s "Hmm, I don't really get it."
    $ show_sprites("シルフィード 平常")  # [SPRITE シルフィード image=平常]
    voice "ch13.4_il_009"
    il "Saito thinks too hard! Kyuikyui."
    $ show_sprites("サイト 平常 ポーズＡ")  # [SPRITE サイト image=平常,ポーズＡ]
    voice "ch13.4_s_011"
    s "You don't think enough."
    $ show_sprites("シルフィード 怒り ポーズＢ")  # [SPRITE シルフィード image=怒り,ポーズＢ]
    voice "ch13.4_il_010"
    il "Boo. Saito's rude!"
    $ show_sprites("シルフィード ポーズＡ")  # [SPRITE シルフィード image=ポーズＡ]
    voice "ch13.4_il_011"
    il "It's fine. Irukukuu. I'm staying here for good!"
    $ show_sprites("サイト 呆れ ポーズＢ")  # [SPRITE サイト image=呆れ,ポーズＢ]
    voice "ch13.4_s_012"
    s "Sure, sure."
    th "I'll leave this to Irukukuu and go somewhere else…"

    # scene-end [SE se stop=true]+[BGM stop=2000]; [LAYER blackbase…]+SET 黒+hideall+TRANS crossfade+MAPDEST move not ported.
    stop sound
    stop music fadeout 2.0  # [BGM bgm stop=2000]
    $ show_sprites(None)  # [SPRITE allchar image=hide]+SET allchar hide+hideall
    # END OF CHAPTER 13. Intended next chapter = source chapter_14 scenes 0164+ -> project `label ch14` not yet ported.
    # canonical scene-0163 has NO explicit next target (ends MAPDEST move + crossfade, not ported);
    # `jump ch14` would break E7 (no `label ch14`) -> `return` placeholder; PROVISIONAL + log (task allows `jump ch14` once ch14 ported).
    return

