# ============================================================
# Chapter 17, part 1 — script-ch17_1.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_17_scenes0204-0215.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_17_scenes0204-0215.txt
# Chapter 17 = source chapter_17 (scenes 0204..0215, 12 scenes, 352 voices total).
# Part 1 = scenes 0204 + 0205 + 0206 = 90 voices (+ thoughts + choices + title = strings).
# 17_1 = 0204-0206 (90), 17_2 = 0207-0209 (127), 17_3 = 0210-0214 (116), 17_4 = 0215 (19).
# 90+127+116+19 = 352 voices = chapter_stats.json key "17". label ch17.
# [TITLE title("『トラブルダンジョン』")] scene 0204 -> call overlay_screen("title", ... K=167) once;
#   repeated [TITLE] in 0205/0206 NOT ported (convention 16_1-16_4 / 15_*).
#   Title EN "Trouble Dungeon" PROVISIONAL; JA `トラブルダンジョン`; RU `Данж проблем`.
# 【選択肢】scene 0205 ×3 -> menu -> *sel1_1/1_2/1_3 -> *sel_join reconverge (all `→ next scene 205`).
#   `【好感度】riz -?`+`tundere -80` ONLY in *sel1_2 (`ルイズは間違ってる` voice 17026);
#   `【好感度】riz +`+`tundere 80` ONLY in *sel1_3 (`左でいいんじゃないか` voice 17027).
#   scene-0205 `→ next scene 205` inside sel = reconverge, NOT scene boundary. `→ next scene 206` scene-end.
# Sympathy 【好感度】 scene 0204-0206 (events_full): `syl +`->update_sympathy(10,sylphid);
#   `cat +`->update_sympathy(5,cattleya) (events_full f.like_cat+=5); `sie +`->update_sympathy(10,siesta);
#   `riz -?`->update_sympathy(-10,louise); `riz +`->update_sympathy(10,louise);
#   `tundere`->tndl(±); PS2 clamps f.like_X=0/255 NOT separate (inside update_sympathy); PROVISIONAL.
# Speakers s/l/g/si/c/il + unk(全員) + th; all defined in characters.rpy (not edited).
#   イルククゥ -> `il`, key sylphid (PROVISIONAL; disp シルフィード in scene 0204 not separate registered).
# Symbolic sprite tags PROVISIONAL (no proven image file); service flags 出/消去/左/右/中 dropped;
#   [SPRITE hide] omitted; allchar->show_sprites(None). Symbolic BG `stage`,`flblack`, CG `ev49`, BGM
#   `bgmb09`,`bgm17`,`bgm24`, SE `seb17`,`seb26`,`seb21`,`seb21`; no numeric +K -> no id(K)/t{K-1}.
# [LAYER]/opacity/time/hide, wait, msgon/msgoff, savepoint, scene-open book-title layer card,
#   [TRANS], black fades, scene-end fades not ported (convention). [BGM stop=N]->stop music fadeout;
#   [SE stop]->stop sound. Voice ch17_<spk>_<NNN>. part1 form (scene-0204..0206).
# Chapter-16 `return` PROVISIONAL -> this creates `label ch17`; ch16 NOT edited. jump ch17_2.
# ============================================================

label ch17:

    # ============================ SCENE 0204 ============================
    call overlay_screen("title", "Trouble Dungeon{#ch17_1_title}") from _call_overlay_screen_167
    # [LAYER book-title lay* flblack/BOOKTITLE_18 opacity time hide] not ported (title-card fades; convention)
    # [LAYER blackbase image=flblack opacity...] not ported
    $ show_sprites(None)  # [EVENT_CG event hide] / [BG stage hide] / [SPRITE allchar hide]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255] / blackbase level=7
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgmb09"  # symbolic BGM PROVISIONAL
    # [LAYER blackbase opacity=0]/[LAYER hide] not ported
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic (JA flags; [SPRITE...] dropped)
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic

    th "We're greeted by a vast, sprawling dungeon, upon entering the book's world.{#ch17_1_t001}"
    voice "ch17_g_001"
    g "Louise, which way is it down this fork?{#ch17_1_001}"
    voice "ch17_l_001"
    l "Um… left, I think.{#ch17_1_002}"
    $ show_sprites("ルイズ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_l_002"
    l "After that, there's a staircase going down, according to the map.{#ch17_1_003}"
    $ show_sprites("ギーシュ 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch17_g_002"
    g "I see. Left, then.{#ch17_1_004}"
    $ show_sprites("ギーシュ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_g_003"
    g "Huh? Wait a second. Did I just step on something?{#ch17_1_005}"
    th "Stepped on something? In a place like this…{#ch17_1_t002}"
    $ show_sprites("ルイズ hide")  # [SPRITE ルイズ hide] — hide omitted convention; marker retained
    $ show_sprites(None)  # [SPRITE ルイズ hide]; hide omitted; clear
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17_s_001"
    s "Ah!{#ch17_1_006}"
    $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_s_002"
    s "Guiche! It's a landmine! Stop moving your foot! I'm disarming it now!{#ch17_1_007}"
    $ show_sprites("ギーシュ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_g_004"
    g "What!? No, let go already…{#ch17_1_008}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    stop sound  # [SE se stop=true]
    play sound "seb17"  # [SE se play=seb17] symbolic PROVISIONAL
    $ fade_fx("stage")  # [BG stage image=stage level=200]; symbolic PROVISIONAL
    $ shake_fx()  # [VIBRATE vibrate(2)]
    $ fade_fx("stage")  # [BG stage image=stage level=200]; symbolic PROVISIONAL
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_g_005"
    g "Teehee…{#ch17_1_009}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("イルククゥ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    $ show_sprites("ギーシュ 右")  # PROVISIONAL symbolic (出/左/右 dropped); [SPRITE ギーシュ image=出,右]
    $ update_sympathy(10, char_key="sylphid")  # 【好感度】syl + (f.like_syl+=10); disp シルフィード->il PROVISIONAL
    voice "ch17_il_001"
    il "Ow, it hurts! Why did it explode!?{#ch17_1_010}"
    $ show_sprites("カトレア ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    $ update_sympathy(5, char_key="cattleya")  # 【好感度】cat + (events_full f.like_cat+=5)
    voice "ch17_c_001"
    c "A-Ah…{#ch17_1_011}"
    $ show_sprites("シエスタ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    $ update_sympathy(10, char_key="siesta")  # 【好感度】sie + (f.like_sie+=10)
    voice "ch17_si_001"
    si "Cough cough. Careful, Guiche-san…{#ch17_1_012}"
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17_g_006"
    g "It's not my fault! Louise is to blame!{#ch17_1_013}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_l_003"
    l "M-Me!? You're not walking straight!{#ch17_1_014}"
    $ show_sprites("ギーシュ 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_g_007"
    g "Then why are there landmines here at all!? It says on the map to walk straight, doesn't it?!{#ch17_1_015}"
    voice "ch17_l_004"
    l "T-There's no way something as fine a trap as this would be written on it! It can't possibly say something like that on a map you bought… Ah!?{#ch17_1_016}"
    $ show_sprites("ギーシュ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_g_008"
    g "…What's wrong?{#ch17_1_017}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_l_005"
    l "Um… it says it right there. S-Sorry!{#ch17_1_018}"
    $ show_sprites("ギーシュ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_g_009"
    g "Good grief… Luckily the mines are weak, but if it weren't, the party would be wiped out in no time at all, you know?{#ch17_1_019}"
    $ show_sprites("ルイズ ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17_l_006"
    l "Hmph! Well then you should just walk carefully, too!{#ch17_1_020}"
    $ show_sprites("ギーシュ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_g_010"
    g "I heard this isn't a dungeon whose terrain keeps changing every time you enter. It has a map, yet this happens.{#ch17_1_021}"
    voice "ch17_g_011"
    g "Did you really forget to bring your eyes? Just because there's a map…{#ch17_1_022}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_l_007"
    l "Ugh.{#ch17_1_023}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    th "We're playing adventurers. The goal is treasure, sleeping in the deepest part of the cave.{#ch17_1_t003}"
    th "And the party is made up of Guiche, me, Siesta, big sis Cattleya, Irukukuu…{#ch17_1_t004}"
    $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic
    th "…and Louise.{#ch17_1_t005}"
    th "Apparently, Louise is called a 'mapper', one who creates maps…{#ch17_1_t006}"
    th "Guiche and I are swordsmen. Siesta is a priest, big sis is a mage. Is Irukukuu just a bonus?{#ch17_1_t007}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    th "But with a party like this, Louise's mapping ability is too low, and injuries never stop.{#ch17_1_t008}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 怒り")  # PROVISIONAL symbolic
    $ show_sprites("サイト 悲しみ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_s_003"
    s "C-Calm down. It's Louise who's at fault, right?{#ch17_1_024}"
    $ show_sprites("ルイズ ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17_l_008"
    l "…Nnh!{#ch17_1_025}"
    voice "ch17_l_009"
    l "T-Thi-this… this…!{#ch17_1_026}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_s_004"
    s "This what?{#ch17_1_027}"
    $ show_sprites("ルイズ 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_l_010"
    l "This stupid dog!!{#ch17_1_028}"
    stop sound  # [SE se stop=true]
    play sound "seb17"  # [SE se play=seb17] symbolic PROVISIONAL
    $ fade_fx("stage")  # [BG stage image=stage level=200]; symbolic PROVISIONAL
    $ shake_fx()  # [VIBRATE vibrate(2)]
    $ fade_fx("stage")  # [BG stage image=stage level=200]; symbolic PROVISIONAL
    $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_s_005"
    s "Guh!{#ch17_1_029}"
    $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    th "W-Why is she attacking me…?{#ch17_1_t009}"
    $ show_sprites("ルイズ ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17_l_011"
    l "That's fine. If you're there, you're in the wrong!{#ch17_1_030}"
    $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
    $ show_sprites("シエスタ ＲＰＧ服 ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17_si_002"
    si "Ah! Saito-san's status display turned bright red! He's on the brink of death!{#ch17_1_031}"
    $ show_sprites("シエスタ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_si_003"
    si "I need to cast a spell…{#ch17_1_032}"
    $ show_sprites(None)  # [SPRITE ルイズ hide]; hide omitted; clear
    $ show_sprites("カトレア ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_c_002"
    c "Ah… it's you… Something's not sitting right if you touch this arrow…{#ch17_1_033}"
    stop sound  # [SE se stop=true]
    play sound "seb26"  # [SE se play=seb26] symbolic PROVISIONAL
    $ show_sprites(None)  # [SPRITE カトレア hide]; hide omitted; clear
    $ show_sprites("ギーシュ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_g_012"
    g "Hey! Miss Cattleya has gone down! Heal her first.{#ch17_1_034}"
    $ show_sprites(None)  # [SPRITE シエスタ hide]; hide omitted; clear
    $ show_sprites("イルククゥ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_il_002"
    il "Irukukuu has no strength left either, from that earlier explosion. Please heal us quickly!{#ch17_1_035}"
    $ show_sprites(None)  # [SPRITE シエスタ hide]; hide omitted; clear
    $ show_sprites("シエスタ ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    voice "ch17_si_004"
    si "In that case, I'll restore everyone's HP with a group spell.{#ch17_1_036}"
    $ show_sprites("ギーシュ 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch17_g_013"
    g "Yeah, I'm counting on you.{#ch17_1_037}"
    $ show_sprites("シエスタ 照れ ポーズＡ")  # PROVISIONAL symbolic
    voice "ch17_si_005"
    si "Love, love… love love, Saito-san…{#ch17_1_038}"
    $ show_sprites(None)  # [SPRITE ギーシュ hide]; hide omitted; clear
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17_l_012"
    l "H-Hold on! What are you muttering!?{#ch17_1_039}"
    $ show_sprites("シエスタ 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_si_006"
    si "Please don't interfere with my spell, Louise-san.{#ch17_1_040}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_l_013"
    l "B-But…{#ch17_1_041}"
    voice "ch17_si_007"
    si "Priests cast spells through love. So chanting the name of someone you love is only natural.{#ch17_1_042}"
    voice "ch17_l_014"
    l "T-That's ridiculous…{#ch17_1_043}"
    $ show_sprites("シエスタ ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17_si_008"
    si "I'm not joking. Don't you want Louise-san to heal everyone and give them back their vigor?{#ch17_1_044}"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_l_015"
    l "But Saito is my…{#ch17_1_045}"
    $ show_sprites("シエスタ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_si_009"
    si "Yours, what?{#ch17_1_046}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_l_016"
    l "…………{#ch17_1_047}"
    voice "ch17_si_010"
    si "There seems to be nothing. Well then…{#ch17_1_048}"
    $ show_sprites("シエスタ 照れ ポーズＡ")  # PROVISIONAL symbolic
    voice "ch17_si_011"
    si "Love, love… love love, Saito-san… Love-love, Saito-san!{#ch17_1_049}"
    stop sound  # [SE se stop=true]
    play sound "seb21"  # [SE se play=seb21] symbolic PROVISIONAL
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("サイト 中央 ポーズＢ 疑念")  # PROVISIONAL symbolic
    th "Does she say this every time she heals? Thinking about it, it's really embarrassing…{#ch17_1_t010}"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255]; scene-end fade
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    # [LAYER blackbase hide] not ported

    # ============================ SCENE 0205 ============================
    # [TITLE] repeat — not ported (convention 16_1-16_4 / 15_*)
    # [LAYER blackbase...] / scene-open black fades not ported
    $ show_sprites(None)  # [EVENT_CG event hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgm17"  # symbolic BGM PROVISIONAL
    # [LAYER blackbase opacity=0]/[LAYER hide] not ported
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    th "Right, we've reached basement floor 11. We don't have maps for beyond here. It's a real adventure from here on.{#ch17_1_t011}"
    th "Even without a map, if there's a 'mapper', you won't get lost.{#ch17_1_t012}"
    $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic
    th "With that special sense, fully grasping geography and the ability to detect traps…{#ch17_1_t013}"
    $ show_sprites("サイト ポーズＢ 笑い")  # PROVISIONAL symbolic
    th "Even though you can't be pure combat power, it's that amazing ability that makes a 'mapper'!{#ch17_1_t014}"
    $ show_sprites("サイト ポーズＡ 呆れ")  # PROVISIONAL symbolic
    th "And yet, apparently, I expected too much of a 'mapper' with such an amazing ability…{#ch17_1_t015}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    $ show_sprites("サイト 右")  # PROVISIONAL symbolic (出/左/右 dropped)
    voice "ch17_l_017"
    l "I was just not in good shape until now.{#ch17_1_050}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    th "Even so, with a map, Louise is one you can't rely on when she gets lost.{#ch17_1_t016}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_l_018"
    l "Ahead is to the left! Go left! My trustworthy intuition says left!{#ch17_1_051}"
    th "She's making a strong case, pointing to the left at the fork ahead, but… can I believe it?{#ch17_1_t017}"
    $ show_sprites(None)  # [SPRITE ルイズ hide]; hide omitted; clear
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 呆れ")  # PROVISIONAL symbolic
    voice "ch17_g_014"
    g "Hmm. What do you think, Saito?{#ch17_1_052}"
    $ show_sprites("サイト ポーズＡ 呆れ")  # PROVISIONAL symbolic
    voice "ch17_s_006"
    s "Yeah…{#ch17_1_053}"
    $ show_sprites("ギーシュ hide")  # [SPRITE ギーシュ hide] — hide omitted convention; marker retained
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_l_019"
    l "W-What!? You don't believe me!?{#ch17_1_054}"
    $ show_sprites(None)  # [SPRITE ルイズ hide]; hide omitted; clear
    $ show_sprites("ギーシュ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_g_015"
    g "Just to be sure. No need to get angry.{#ch17_1_055}"
    $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
    $ show_sprites("シエスタ ＲＰＧ服 ポーズＢ 疑念")  # PROVISIONAL symbolic
    voice "ch17_si_012"
    si "Even with a map, you got the way wrong so many times…{#ch17_1_056}"
    $ show_sprites(None)  # [SPRITE ギーシュ hide]; hide omitted; clear
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17_l_020"
    l "D-Did I say something!?{#ch17_1_057}"
    $ show_sprites("シエスタ 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch17_si_013"
    si "No, nothing. Surely Saito-san will show the way too, right?{#ch17_1_058}"
    $ show_sprites("ルイズ 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch17_l_021"
    l "W-Well, fine. I'll listen to your opinion, Saito. What do you think?{#ch17_1_059}"
    # [LAYER blackbase...] / scene segment black fades not ported
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    $ fade_fx("ev49")  # [EVENT_CG event image=ev49]; symbolic PROVISIONAL
    th "In a game, one of these three forks always has a trap…{#ch17_1_t018}"
    th "I feel like the middle is safe, but should I let Louise keep face here?{#ch17_1_t019}"
    th "Maybe Louise's instinct is actually right…{#ch17_1_t020}"
    voice "ch17_s_007"
    s "…………{#ch17_1_060}"
    th "Wait. I recall hearing in some manga that when there's no information, people tend to pick left.{#ch17_1_t021}"
    th "What if a trap is laid expecting that?{#ch17_1_t022}"
    th "…What should I do?{#ch17_1_t023}"

    # 【選択肢】scene 0205 ×3 -> menu; all `→ next scene 205` reconverge; `【好感度】` per branch.
    menu:
        "Right{#ch17_1_c01}":
            # [LAYER blackbase...] / scene segment black fades not ported
            $ show_sprites(None)  # [EVENT_CG event hide]; cleared
            $ show_sprites("ルイズ 左")  # PROVISIONAL symbolic (出/左 dropped)
            $ show_sprites("サイト 悲しみ ポーズＢ")  # PROVISIONAL symbolic (出/右 dropped)
            voice "ch17_s_008"
            s "Right, maybe…{#ch17_1_061}"
            th "The right, which neither Louise nor I picked, might actually be the safest.{#ch17_1_t024}"
            $ show_sprites("ルイズ 怒り ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17_l_022"
            l "Hmph! I can't believe an opinion with such little confidence!{#ch17_1_062}"
            $ show_sprites(None)  # [SPRITE ルイズ hide]; hide omitted; clear
            $ show_sprites("ギーシュ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch17_g_016"
            g "Saito? Are you not confident in 'right'?{#ch17_1_063}"
            $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17_s_009"
            s "…Yeah, not that confident.{#ch17_1_064}"
            $ show_sprites(None)  # [SPRITE ギーシュ hide]; hide omitted; clear
            $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 怒り")  # PROVISIONAL symbolic
            voice "ch17_l_023"
            l "Then!{#ch17_1_065}"
            $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
            $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 悲しみ")  # PROVISIONAL symbolic
            voice "ch17_g_017"
            g "…Well then, shall we trust Louise's instinct?{#ch17_1_066}"
            jump ch17_1_0205_join
        "Middle{#ch17_1_c02}":
            # [LAYER blackbase...] / scene segment black fades not ported
            $ show_sprites(None)  # [EVENT_CG event hide]; cleared
            $ show_sprites("ルイズ 左")  # PROVISIONAL symbolic (出/左 dropped)
            $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic (出/右 dropped)
            voice "ch17_s_010"
            s "Louise is wrong! I think the middle is right!{#ch17_1_067}"
            $ show_sprites("ルイズ 怒り ポーズＢ")  # PROVISIONAL symbolic
            $ update_sympathy(-10, char_key="louise")  # 【好感度】riz -? ONLY *sel1_2 (f.like_riz-=10)
            $ tndl(-80)  # 【好感度】tundere -80 ONLY *sel1_2
            voice "ch17_l_024"
            l "W-What did you say!?{#ch17_1_068}"
            voice "ch17_l_025"
            l "I'm not wrong! Definitely left! Left!{#ch17_1_069}"
            $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
            $ show_sprites("ギーシュ 平常 ＲＰＧ服 ポーズＡ")  # PROVISIONAL symbolic
            voice "ch17_g_018"
            g "Surely then, trust Louise?{#ch17_1_070}"
            $ show_sprites("ルイズ 平常 ポーズＡ")  # PROVISIONAL symbolic
            voice "ch17_l_026"
            l "You know, soon you'll see I'm right.{#ch17_1_071}"
            jump ch17_1_0205_join
        "Left{#ch17_1_c03}":
            # [LAYER blackbase...] / scene segment black fades not ported
            $ show_sprites(None)  # [EVENT_CG event hide]; cleared
            $ show_sprites("ルイズ 左")  # PROVISIONAL symbolic (出/左 dropped)
            $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic (出/右 dropped)
            voice "ch17_s_011"
            s "Left should be fine, right?{#ch17_1_072}"
            $ show_sprites("ルイズ ポーズＢ 笑い")  # PROVISIONAL symbolic
            $ update_sympathy(10, char_key="louise")  # 【好感度】riz + ONLY *sel1_3 (f.like_riz+=10)
            $ tndl(80)  # 【好感度】tundere 80 ONLY *sel1_3
            voice "ch17_l_027"
            l "Of course. Obviously. No need to even ask.{#ch17_1_073}"
            $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
            $ show_sprites("ギーシュ 平常 ＲＰＧ服 ポーズＡ")  # PROVISIONAL symbolic
            # events_full: voice 4080 is inside *sel1_3 (before *sel_join label 1609)
            voice "ch17_g_019"
            g "Anyway, that settles it.{#ch17_1_074}"
            # *sel1_3 falls through / reconverge at *sel_join

    # ---------- *sel_join (→ next scene 205 converge) ----------
    label ch17_1_0205_join:

    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＢ 怒り")  # PROVISIONAL symbolic (events_full ギーシュ 出/中央/怒り/ポーズＢ)
    voice "ch17_g_020"
    g "Let's go left! Follow me!{#ch17_1_076}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    stop sound  # [SE se stop=true]
    play sound "seb17"  # [SE se play=seb17] symbolic PROVISIONAL
    $ fade_fx("stage")  # [BG stage image=stage level=200]; symbolic PROVISIONAL
    $ shake_fx()  # [VIBRATE vibrate(3)]
    $ fade_fx("stage")  # [BG stage image=stage level=200]; symbolic PROVISIONAL
    # 全員 voice 21151; `unk` PROVISIONAL
    voice "ch17_unk_001"
    unk "Kyaaaaaaaaaaaaaaaaaaaaaaaaa!{#ch17_1_077}"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255]; scene-end fade
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    # [LAYER blackbase hide] not ported

    # ============================ SCENE 0206 ============================
    # [TITLE] repeat — not ported (convention 16_1-16_4 / 15_*)
    # [LAYER blackbase...] / scene-open black fades not ported
    $ show_sprites(None)  # [EVENT_CG event hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgm24"  # symbolic BGM PROVISIONAL
    # [LAYER blackbase opacity=0]/[LAYER hide] not ported
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_g_022"
    g "I-I thought I'd die…{#ch17_1_078}"
    th "Caught in a landmine, we really were that close to dying…{#ch17_1_t025}"
    $ show_sprites(None)  # [SPRITE ギーシュ hide]; hide omitted; clear
    $ show_sprites("シエスタ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch17_si_014"
    si "A shame, but Louise-san's intuition failed, didn't it.{#ch17_1_079}"
    $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch17_il_003"
    il "Louise is a lousy mapper! Start over making maps of town shopping streets! Kyui kyui!{#ch17_1_080}"
    $ show_sprites(None)  # [SPRITE シエスタ hide]; hide omitted; clear
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_l_028"
    l "…nh.{#ch17_1_081}"
    $ show_sprites(None)  # [SPRITE シルフィード hide]; hide omitted; clear; disp シルフィード->il PROVISIONAL
    $ show_sprites("カトレア 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_c_003"
    c "Louise, you weren't in good shape, were you? Try harder next time.{#ch17_1_082}"
    $ show_sprites(None)  # [SPRITE カトレア hide]; hide omitted; clear
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    th "Big sis Cattleya, trying to shield Louise…{#ch17_1_t026}"
    th "She got reduced to HP 1 by the explosion, yet she manages to be so kind.{#ch17_1_t027}"
    $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    th "Well, in this case, I feel like that kindness is backfiring…{#ch17_1_t028}"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_l_029"
    l "…………{#ch17_1_083}"
    th "She really is down.{#ch17_1_t029}"
    $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
    $ show_sprites("シエスタ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_si_015"
    si "Saito-san. There's almost no magic left after that healing spell.{#ch17_1_084}"
    $ show_sprites(None)  # [SPRITE ルイズ hide]; hide omitted; clear
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_g_023"
    g "That's a problem. If magic hits zero, it's a big pinch next time.{#ch17_1_085}"
    $ show_sprites(None)  # [SPRITE シエスタ hide]; hide omitted; clear
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_s_012"
    s "Shall we head back to the surface for now?{#ch17_1_086}"
    $ show_sprites("ギーシュ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_g_024"
    g "No, if we turn back here, another party will get ahead of us. Let's make camp here and take a break.{#ch17_1_087}"
    $ show_sprites(None)  # [SPRITE ギーシュ hide]; hide omitted; clear
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch17_il_004"
    il "Ehh! I don't want to relax in such a narrow place!{#ch17_1_088}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17_s_013"
    s "Well then, Irukukuu doesn't want the treasure, then?{#ch17_1_089}"
    voice "ch17_s_014"
    s "You said you'd come back with treasure and eat your fill of meat, didn't you?{#ch17_1_090}"
    $ show_sprites("イルククゥ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17_il_005"
    il "M-Meat! Right! It can't be helped, I'll put up with it…{#ch17_1_091}"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255]; scene-end fade
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    # [LAYER blackbase hide] not ported
    # `→ next scene 207` — part boundary; `jump ch17_2` (scene 0207 in part 17_2). scene-end.

    jump ch17_2
