# ============================================================
# Chapter 17, part 2 — script-ch17_2.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_17_scenes0204-0215.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_17_scenes0204-0215.txt
# Chapter 17 = source chapter_17 (scenes 0204..0215, 12 scenes, 352 voices total).
# Part 2 = scenes 0207 + 0208 + 0209 = 127 voices (+ thoughts + choices + title + null = strings).
# 17_1 = 0204-0206 (90), 17_2 = 0207-0209 (127), 17_3 = 0210-0214 (116), 17_4 = 0215 (19).
# 90+127+116+19 = 352 voices = chapter_stats.json key "17". label ch17_2.
# [TITLE title("『トラブルダンジョン』")] scene 0207 -> call overlay_screen("title", ... K=168) once;
#   repeated [TITLE] in 0208/0209 NOT ported. Title EN "Trouble Dungeon" PROVISIONAL; JA `トラブルダンジョン`.
# 【選択肢】scene 0207 ×3 -> menu -> *sel1_1/1_2/1_3 -> *sel_join reconverge (all `→ next scene 207`).
#   `【好感度】riz -?`+`tundere -80` ONLY in *sel1_2 (`叱咤する` s voice 17042);
#   `【好感度】riz +`+`tundere 80` ONLY in *sel1_3 (`茶化す` s voices 17043/17044);
#   `励ます` *sel1_1 no sympathy. scene-0207 `→ next scene 207` inside sel = reconverge. `→ next scene 208` scene-end.
# Sympathy 【好感度】 scene 0207 (events_full): `riz -?`->update_sympathy(-10,louise); `riz +`->update_sympathy(10,louise);
#   `tundere`->tndl(±80); PS2 clamps f.like_X=0/255 NOT separate (inside update_sympathy); PROVISIONAL.
# scene 0208 `【移動】神殿→scene 212/213/214/215` -> PROVISIONAL move targets scene0212_ch17_3..scene0215_ch17_4;
#   NOT scene boundary; `→ next scene 210` scene-0209 end -> `jump ch17_3`. moveinit/move not ported. `【移動】` in log.
# `null：　・・・` (scene 0208/0209, no voice) -> `th "…"` PROVISIONAL no voice; `null`->th. symbolic transition.
# Speakers s/l/g/si/c/il + th; all defined in characters.rpy (not edited). イルククゥ->`il`, syl->sylphid PROVISIONAL.
# Symbolic sprite tags PROVISIONAL; service flags dropped; [SPRITE hide] omitted; allchar->show_sprites(None).
# Symbolic BG `stage`,`flblack`, CG `ev49a`, BGM `bgm10`,`bgmb09`,`bgmb23`, SE `seb28`; no id(K)/t{K-1}.
# [LAYER]/opacity/time/hide, wait, msgon/msgoff, savepoint, scene-open book-title layer, [TRANS], black fades,
#   [BGM stop=N]->stop music fadeout; [SE stop]->stop sound; scene-end fades not ported (convention).
# Voice ch17.2_<spk>_<NNN> (part 2+ form). 127 voices. NOT chapter-17 part1 `ch17_*`.
# ============================================================

label ch17_2:

    # ============================ SCENE 0207 ============================
    call overlay_screen("title", "Trouble Dungeon{#ch17_2_title}") from _call_overlay_screen_168
    # [LAYER blackbase...] / scene-open black fades / book-title layer not ported
    $ show_sprites(None)  # [EVENT_CG event hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgm10"  # symbolic BGM PROVISIONAL
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 呆れ")  # PROVISIONAL symbolic
    th "Where did that Louise guy go?{#ch17_2_t001}"
    $ show_sprites("サイト ポーズＡ 怒り")  # PROVISIONAL symbolic
    th "She knows it's dangerous to leave the monster-repelling formation set up at the camp, doesn't she?{#ch17_2_t002}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    $ show_sprites("サイト 右")  # PROVISIONAL symbolic (出 dropped)
    voice "ch17.2_l_001"
    l "…………{#ch17_2_001}"
    $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic
    th "Oh, she's actually close.{#ch17_2_t003}"
    voice "ch17.2_s_001"
    s "Hey, Louise. What are you doing?{#ch17_2_002}"
    voice "ch17.2_l_002"
    l "…………{#ch17_2_003}"
    $ show_sprites("サイト 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch17.2_s_002"
    s "What do you do when a monster shows up? Come, let's go back to camp.{#ch17_2_004}"
    voice "ch17.2_l_003"
    l "I'm fine being defeated by a monster, you know…{#ch17_2_005}"
    $ show_sprites("サイト ポーズＡ 呆れ")  # PROVISIONAL symbolic
    voice "ch17.2_s_003"
    s "Hey, now. Don't say such pathetic things.{#ch17_2_006}"
    voice "ch17.2_s_004"
    s "Get up. We're going.{#ch17_2_007}"
    $ show_sprites("ルイズ 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_l_004"
    l "L-Let go of me! Leave me alone!{#ch17_2_008}"
    $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_s_005"
    s "Hey, you get it, don't you? Sulking like that is being selfish too.{#ch17_2_009}"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_l_005"
    l "Just leave me alone already…{#ch17_2_010}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    th "If she makes a sad face, I can't just leave her be…{#ch17_2_t004}"

    # 【選択肢】scene 0207 ×3 -> menu; all `→ next scene 207` reconverge; `【好感度】` per branch.
    menu:
        "Encourage her{#ch17_2_c01}":
            $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.2_s_006"
            s "Hey, Louise. If you're not well today, you can try tomorrow, right?{#ch17_2_011}"
            $ show_sprites("ルイズ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch17.2_l_006"
            l "Tomorrow will probably be no good either.{#ch17_2_012}"
            voice "ch17.2_s_007"
            s "If tomorrow is no good, the day after.{#ch17_2_013}"
            voice "ch17.2_l_007"
            l "The day after that will be no good too.{#ch17_2_014}"
            voice "ch17.2_s_008"
            s "Then the day after that.{#ch17_2_015}"
            voice "ch17.2_l_008"
            l "The day after that is no good too.{#ch17_2_016}"
            $ show_sprites("サイト ポーズＡ 怒り")  # PROVISIONAL symbolic
            voice "ch17.2_s_009"
            s "Then the day after that…{#ch17_2_017}"
            $ show_sprites("サイト ポーズＡ 疑念")  # PROVISIONAL symbolic
            th "Even saying that, it's just futile…{#ch17_2_t005}"
            $ show_sprites("ルイズ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
            voice "ch17.2_l_009"
            l "…………{#ch17_2_018}"
            $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
            th "That's a serious injury…{#ch17_2_t006}"
            jump ch17_2_0207_join
        "Scold her{#ch17_2_c02}":
            $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            th "In cases like this, gentle encouragement is useless. You have to scold strictly.{#ch17_2_t007}"
            th "But strictly scolding, what should I do?{#ch17_2_t008}"
            s "…………"
            $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
            th "Well, whatever. Just say it with momentum!{#ch17_2_t009}"
            $ show_sprites("サイト ポーズＡ 怒り")  # PROVISIONAL symbolic
            voice "ch17.2_s_010"
            s "Don't say whiny things! This stupid Louise!!{#ch17_2_019}"
            $ show_sprites("ルイズ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            $ update_sympathy(-10, char_key="louise")  # 【好感度】riz -? ONLY *sel1_2 (f.like_riz-=10)
            $ tndl(-80)  # 【好感度】tundere -80 ONLY *sel1_2
            voice "ch17.2_l_010"
            l "…………{#ch17_2_020}"
            $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            th "Oh no. Even as a joke, it's a subtle feeling, neither joke nor serious…{#ch17_2_t010}"
            jump ch17_2_0207_join
        "Tease her{#ch17_2_c03}":
            $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic
            th "Right. Here, don't be so serious, just tease her.{#ch17_2_t011}"
            $ show_sprites("サイト 平常 ポーズＡ")  # PROVISIONAL symbolic
            voice "ch17.2_s_011"
            s "You didn't like being sarcastic, huh…{#ch17_2_021}"
            voice "ch17.2_s_012"
            s "Sorry. It's just, I like you, so I ended up teasing you.{#ch17_2_022}"
            $ show_sprites("ルイズ 照れ ポーズＢ")  # PROVISIONAL symbolic
            $ update_sympathy(10, char_key="louise")  # 【好感度】riz + ONLY *sel1_3 (f.like_riz+=10)
            $ tndl(80)  # 【好感度】tundere 80 ONLY *sel1_3
            voice "ch17.2_l_011"
            l "W-w-wha…! What are you saying!? I-It's not like I like you at all…{#ch17_2_023}"
            $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.2_s_013"
            s "No, no, wait, it's a joke. Why are you turning bright red?{#ch17_2_024}"
            $ show_sprites("ルイズ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch17.2_l_012"
            l "…………{#ch17_2_025}"
            # `→ next scene 207` reconverge; *sel1_3 falls through / reconverge

    # ---------- *sel_join (→ next scene 207 converge) ----------
    label ch17_2_0207_join:

    $ show_sprites("サイト 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch17.2_s_014"
    s "Anyway, cheer up. Being depressed doesn't help.{#ch17_2_026}"
    voice "ch17.2_s_015"
    s "If you're frustrated, you can always get back at them later.{#ch17_2_027}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_l_013"
    l "Saito can't understand. My intuition is always wrong.{#ch17_2_028}"
    $ show_sprites("ルイズ ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17.2_l_014"
    l "I've always been laughed at for it, and it's all so annoying!{#ch17_2_029}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_s_016"
    s "Annoyed? Then what, aren't you going to face it?{#ch17_2_030}"
    $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_s_017"
    s "Right now, Louise is just running away from what she hates, turning her back!{#ch17_2_031}"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_l_015"
    l "Turning back… running away?{#ch17_2_032}"
    voice "ch17.2_l_016"
    l "…………{#ch17_2_033}"
    $ show_sprites("ルイズ 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch17.2_l_017"
    l "I… don't want to run away. Then I choose death.{#ch17_2_034}"
    $ show_sprites("サイト 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch17.2_s_018"
    s "Then you know what to do, don't you?{#ch17_2_035}"
    voice "ch17.2_l_018"
    l "…………{#ch17_2_036}"
    voice "ch17.2_s_019"
    s "Louise.{#ch17_2_037}"
    $ show_sprites("ルイズ 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_l_019"
    l "A-Alright already! Just go back to everyone!{#ch17_2_038}"
    $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic
    th "Her tone is rough. She's back to her usual Louise.{#ch17_2_t012}"
    $ show_sprites("ルイズ 平常 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch17.2_l_020"
    l "…Saito.{#ch17_2_039}"
    voice "ch17.2_s_020"
    s "What's wrong?{#ch17_2_040}"
    voice "ch17.2_l_021"
    l "You have a bad mouth, but you're always encouraging me, aren't you.{#ch17_2_041}"
    $ show_sprites("サイト ポーズＡ 呆れ")  # PROVISIONAL symbolic
    voice "ch17.2_s_021"
    s "Th-That's… not sure about that.{#ch17_2_042}"
    $ show_sprites("ルイズ 照れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_l_022"
    l "…You're not honest.{#ch17_2_043}"
    voice "ch17.2_s_022"
    s "Louise?{#ch17_2_044}"
    $ show_sprites("ルイズ ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17.2_l_023"
    l "W-Well then, I'm heading back first!{#ch17_2_045}"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255]; scene-end fade
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    # [LAYER blackbase hide] not ported

    # ============================ SCENE 0208 ============================
    # [TITLE] repeat — not ported (convention 16_1-16_4 / 15_* / ch17_1)
    $ show_sprites(None)  # [EVENT_CG event hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgmb09"  # symbolic BGM PROVISIONAL
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    voice "ch17.2_s_023"
    s "So this is basement floor 13…{#ch17_2_046}"
    th "Left camp, and in half a day, we've come this far.{#ch17_2_t013}"
    # [LAYER blackbase...] / scene segment black fades not ported
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    $ fade_fx("ev49a")  # [EVENT_CG event image=ev49a]; symbolic PROVISIONAL
    voice "ch17.2_l_024"
    l "This is right, so… left is this corridor.{#ch17_2_047}"
    th "Louise isn't being pushy; she's making a map.{#ch17_2_t014}"
    th "There's a lot that she must have thought about, but secretly, because Louise behaved, the adventure went smoothly.{#ch17_2_t015}"
    # [LAYER blackbase...] / scene segment black fades not ported
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic (出 dropped)
    voice "ch17.2_g_001"
    g "By the story, this is the deepest part, but it's not much different from the floors above…{#ch17_2_048}"
    voice "ch17.2_s_024"
    s "That's so. But don't let your guard down.{#ch17_2_049}"
    $ show_sprites("ギーシュ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch17.2_g_002"
    g "Yeah. I get it. Now, let's head for the treasure!{#ch17_2_050}"
    $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
    $ show_sprites("イルククゥ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch17.2_il_001"
    il "Ooh!{#ch17_2_051}"
    stop music fadeout 0.5  # [BGM bgm stop=500]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255]; scene segment fade
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    th "…………"  # [null：・・・] PROVISIONAL no voice; symbolic transition
    # [LAYER blackbase hide] not ported; scene segment fade
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgmb23"  # symbolic BGM PROVISIONAL
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 笑い")  # PROVISIONAL symbolic
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 笑い")  # PROVISIONAL symbolic (出 dropped)
    th "Oh! Isn't this a fitting place!{#ch17_2_t016}"
    voice "ch17.2_g_003"
    g "Is this… a shrine!?{#ch17_2_052}"
    $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
    $ show_sprites("シエスタ ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    voice "ch17.2_si_001"
    si "…Yes, it seems so. I feel a holy presence.{#ch17_2_053}"
    voice "ch17.2_si_002"
    si "In here… there are probably no monsters.{#ch17_2_054}"
    $ show_sprites("ギーシュ 平常 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_g_004"
    g "Really? Was a midboss waiting, I thought… it's anticlimactic.{#ch17_2_055}"
    $ show_sprites(None)  # [SPRITE シエスタ hide]; hide omitted; clear
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 平常")  # PROVISIONAL symbolic
    voice "ch17.2_s_025"
    s "That's just as good, isn't it? So no other party gets ahead, let's split up and search.{#ch17_2_056}"
    th "Splitting up? I think it's dangerous once everyone's alone…{#ch17_2_t017}"
    $ show_sprites(None)  # [SPRITE ギーシュ hide]; hide omitted; clear
    $ show_sprites("イルククゥ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch17.2_il_002"
    il "A competition to see who finds the treasure!{#ch17_2_057}"
    $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
    $ show_sprites("カトレア ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch17.2_c_001"
    c "Ufufu, sounds fun.{#ch17_2_058}"
    $ show_sprites(None)  # [SPRITE シルフィード hide]; hide omitted; clear; disp シルフィード->il PROVISIONAL
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 平常")  # PROVISIONAL symbolic
    voice "ch17.2_l_025"
    l "…If I find it first, I can get back at them.{#ch17_2_059}"
    $ show_sprites(None)  # [SPRITE カトレア hide]; hide omitted; clear
    $ show_sprites("シエスタ ＲＰＧ服 ポーズＡ 笑い")  # PROVISIONAL symbolic
    voice "ch17.2_si_003"
    si "I'll wait here. Everyone, do your best.{#ch17_2_060}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    th "No objection to splitting up seems to be raised…{#ch17_2_t018}"
    $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic
    th "I want to find the treasure quickly and end the story too… well, whatever.{#ch17_2_t019}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("ギーシュ ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    $ show_sprites("サイト 左")  # PROVISIONAL symbolic (出/左 dropped)
    voice "ch17.2_g_005"
    g "If you find the treasure, shout to let everyone know.{#ch17_2_061}"
    $ show_sprites(None)  # [SPRITE サイト hide]; hide omitted; clear
    $ show_sprites("カトレア ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    voice "ch17.2_c_002"
    c "Yes.{#ch17_2_062}"
    $ show_sprites(None)  # [SPRITE ギーシュ hide]; hide omitted; clear
    $ show_sprites("イルククゥ ＲＰＧ服 ポーズＢ 平常")  # PROVISIONAL symbolic
    voice "ch17.2_il_003"
    il "Got it.{#ch17_2_063}"
    $ show_sprites(None)  # [SPRITE カトレア hide]; hide omitted; clear
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic (出/左 dropped)
    voice "ch17.2_s_026"
    s "Understood.{#ch17_2_064}"
    th "…Well, where should I search?{#ch17_2_t020}"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255]; scene-end fade
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    # [LAYER blackbase hide] not ported
    # scene 0208 `【移動】神殿→scene 212/213/214/215`: PROVISIONAL targets scene0212_ch17_3..scene0215_ch17_4; NOT scene boundary;
    #   `→ next scene 210` scene-0209 end -> `jump ch17_3`. moveinit/move not ported. scene-end.

    # ============================ SCENE 0209 ============================
    # [TITLE] repeat — not ported (convention 16_1-16_4 / 15_* / ch17_1 / ch17_2)
    $ show_sprites(None)  # [EVENT_CG event hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgmb09"  # symbolic BGM PROVISIONAL
    voice "ch17.2_l_026"
    l "A-Aaah! Found it! Found it!{#ch17_2_065}"
    voice "ch17.2_l_027"
    l "Someone! Found it! Found it!{#ch17_2_066}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17.2_s_027"
    s "Hm?{#ch17_2_067}"
    th "Is that voice Louise? Treasure found!?{#ch17_2_t021}"
    $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_s_028"
    s "Louise, where!{#ch17_2_068}"
    voice "ch17.2_l_028"
    l "Saito? Over here!{#ch17_2_069}"
    th "The direction Louise's voice comes from… right, it's this way!{#ch17_2_t022}"
    # [LAYER blackbase...] / scene segment black fades not ported
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    th "…………"  # [null：・・・] PROVISIONAL no voice; symbolic transition
    $ show_sprites("サイト ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17.2_s_029"
    s "Hey! Are you in this room?{#ch17_2_070}"
    voice "ch17.2_l_029"
    l "Yes, just come in!{#ch17_2_071}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    th "What a small entrance, good that I found it.{#ch17_2_t023}"
    voice "ch17.2_s_030"
    s "Here goes…{#ch17_2_072}"
    stop music fadeout 0.5  # [BGM bgm stop=500]
    # [LAYER blackbase...] / scene segment black fades not ported
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    stop music fadeout 0.0  # [BGM bgm stop=0]
    play music "bgmb23"  # symbolic BGM PROVISIONAL
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 笑い")  # PROVISIONAL symbolic
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 呆れ")  # PROVISIONAL symbolic (出 dropped)
    voice "ch17.2_s_031"
    s "…Huh? Nothing here?{#ch17_2_073}"
    voice "ch17.2_l_030"
    l "Over here. Look. This golden statue!{#ch17_2_074}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch17.2_s_032"
    s "O… ooooooooooohhh!!{#ch17_2_075}"
    th "It wasn't a room sleeping with gold and silver treasure like expected, but even just one, that surely fetches a good price!{#ch17_2_t024}"
    voice "ch17.2_s_033"
    s "We did it, Louise!{#ch17_2_076}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch17.2_l_031"
    l "Mm, mm! Right now, my heart is really pounding.{#ch17_2_077}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch17.2_l_032"
    l "I'll take it right away.{#ch17_2_078}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch17.2_s_034"
    s "What!? W-Wait! There might be a trap…! Don't lift it!{#ch17_2_079}"
    stop sound  # [SE se stop=true]
    play sound "seb28"  # [SE se play=seb28] symbolic PROVISIONAL
    $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_s_035"
    s "────!?{#ch17_2_080}"
    $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_s_036"
    s "W-What? Did any trap activate…! Ah!?{#ch17_2_081}"
    $ show_sprites("サイト ポーズＡ 怒り")  # PROVISIONAL symbolic
    voice "ch17.2_s_037"
    s "H-Hey! The door closed!{#ch17_2_082}"
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_l_033"
    l "What!? So we're locked in!?{#ch17_2_083}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_s_038"
    s "…Well, that's how it is.{#ch17_2_084}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_l_034"
    l "W-What do we do?{#ch17_2_085}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    th "Hmm. The moment we moved the golden statue, the door closed…{#ch17_2_t025}"
    voice "ch17.2_s_039"  # [voice 17071]
    s "…………{#ch17_2_086}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    voice "ch17.2_s_040"
    s "Lend me that golden statue for a bit.{#ch17_2_087}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_l_035"
    l "No! This golden statue is mine!{#ch17_2_088}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 疑念")  # PROVISIONAL symbolic
    th "What, are you charmed by the treasure?{#ch17_2_t026}"
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_s_041"
    s "Then, with Louise's hand, put the statue back where it was.{#ch17_2_089}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 疑念")  # PROVISIONAL symbolic
    voice "ch17.2_l_036"
    l "…………{#ch17_2_090}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch17.2_s_042"
    s "I won't take it.{#ch17_2_091}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_l_037"
    l "…Alright.{#ch17_2_092}"
    stop sound  # [SE se stop=true]
    play sound "seb28"  # [SE se play=seb28] symbolic PROVISIONAL
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    voice "ch17.2_s_043"
    s "It seems, moving this golden statue from here closes the door.{#ch17_2_093}"
    $ show_sprites("ルイズ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch17.2_l_038"
    l "Then, put something of the same weight in its place?{#ch17_2_094}"
    voice "ch17.2_s_044"
    s "Right. There's a leather bag here, so let's fill it with sand…{#ch17_2_095}"
    voice "ch17.2_s_045"
    s "Once more, take the golden statue… and lift it.{#ch17_2_096}"
    $ show_sprites("ルイズ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_l_039"
    l "Mm, yeah.{#ch17_2_097}"
    stop sound  # [SE se stop=true]
    play sound "seb28"  # [SE se play=seb28] symbolic PROVISIONAL
    voice "ch17.2_s_046"
    s "The door closes, huh.{#ch17_2_098}"
    voice "ch17.2_s_047"
    s "And so… put this weight on…{#ch17_2_099}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    s "…………"
    voice "ch17.2_s_048"
    s "No reaction.{#ch17_2_100}"
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_l_040"
    l "…Isn't the weight different?{#ch17_2_101}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    voice "ch17.2_s_049"
    s "Then, Louise, you try it.{#ch17_2_102}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    voice "ch17.2_l_041"
    l "Well, the golden statue is about this heavy… add a bit more sand to the bag…{#ch17_2_103}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch17.2_l_042"
    l "How about this!{#ch17_2_104}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    s "…………"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_l_043"
    l "…………{#ch17_2_105}"
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    th "The door doesn't budge at all…{#ch17_2_t027}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_s_050"
    s "Something seems to trigger on sensing some magic attached to this golden statue.{#ch17_2_106}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_l_044"
    l "Then, can't anything be done?{#ch17_2_107}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch17.2_s_051"
    s "You think anything can be done?{#ch17_2_108}"
    voice "ch17.2_g_006"
    g "Louise! Saito! Are you in here?{#ch17_2_109}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＡ 平常")  # PROVISIONAL symbolic
    voice "ch17.2_s_052"
    s "Oh, everyone's come. Let's all think about it.{#ch17_2_110}"
    $ show_sprites("ルイズ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_l_045"
    l "…Yeah.{#ch17_2_111}"
    voice "ch17.2_g_007"
    g "It won't open from this side?{#ch17_2_112}"
    voice "ch17.2_s_053"
    s "We found this golden statue over here, but moving it shuts it.{#ch17_2_113}"
    voice "ch17.2_g_008"
    g "Golden statue? Found treasure?{#ch17_2_114}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_s_054"
    s "Yeah. But to take it out…{#ch17_2_115}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch17.2_l_046"
    l "That's right! Can't we destroy the door from the other side!?{#ch17_2_116}"
    voice "ch17.2_g_009"
    g "Destroy?{#ch17_2_117}"
    voice "ch17.2_c_003"
    c "Louise, you shouldn't.{#ch17_2_118}"
    voice "ch17.2_c_004"
    c "This area can't be called unbreakable. If you apply shock, the whole room might collapse.{#ch17_2_119}"
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_s_055"
    s "Seems hard to take back. At worst, we might have to give up.{#ch17_2_120}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_l_047"
    l "N-No way!{#ch17_2_121}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_l_048"
    l "I mapped carefully, examined thoroughly, found there's a space here, found the hidden room…!{#ch17_2_122}"
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.2_l_049"
    l "The map was useful! And I finally got my hands on it!{#ch17_2_123}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch17.2_l_050"
    l "So, definitely! I don't want to give up!{#ch17_2_124}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_s_056"
    s "I'd take it back too if I could.{#ch17_2_125}"
    th "Otherwise, this book won't end.{#ch17_2_t028}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 平常")  # PROVISIONAL symbolic
    voice "ch17.2_s_057"
    s "Anyway, let's regroup. Put the statue back where it was.{#ch17_2_126}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch17.2_l_051"
    l "…Got it.{#ch17_2_127}"
    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack opacity=255]; scene-end fade
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    # [LAYER blackbase hide] not ported
    # `→ next scene 210` — part boundary; `jump ch17_3` (scene 0210 in part 17_3). scene-end.

    jump ch17_3
