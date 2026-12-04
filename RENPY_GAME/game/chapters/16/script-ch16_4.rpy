# ============================================================
# Chapter 16, part 4 — script-ch16_4.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_16_scenes0190-0203.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_16_scenes0190-0203.txt
# Chapter 16 = source chapter_16 (scenes 0190..0203, 14 scenes, 432 voices total).
# Part 4 = scenes 0200 + 0201 + 0202 + 0203 = 113 voices (+ 12 unvoiced thoughts
#   + 3 unvoiced `サイト：‥‥‥‥。` + 12 choices + 1 title = 141 translatable strings).
# 16_1 = 0190-0192 (120), 16_2 = 0193-0196 (94), 16_3 = 0197-0199 (105) — NOT rewritten.
# Total 120+94+105+113 = 432 voices = chapter_stats.json key "16". label ch16_4.
# [TITLE] scene 0200 -> call overlay_screen("title", ... K=166) once; repeated [TITLE]
#   in 0201/0202/0203 NOT ported (convention 16_1/16_2/16_3).
# 【選択肢】each scene -> menu: (three branches -> *sel_join reconverge); exact texts
#   from events_full seladd. 【好感度】values from events_full eval(): anl +/-10,
#   ere +5/-10/+10, riz +/-10, tundere -80/+80/-60/+60 -> tndl(). PS2 clamps
#   f.like_X=0/255 NOT separate (inside update_sympathy); PROVISIONAL as in 16_1-16_3.
# Voices ch16.4_<spk>_<NNN> (per-speaker from 001; s=53 h=17 e=16 l=13 k=14; part 2+ form).
# Symbolic sprite tags PROVISIONAL (no proven image file); service flags 出/左/右/中央
#   dropped; [SPRITE hide] omitted; allchar->show_sprites(None).
# Symbolic BGM/SE/CG names PROVISIONAL (bgm08/bgmb11/bgm04/bgm06, seb27, flblack);
#   no numeric +K -> no id(K), no t{K-1} invented.
# [LAYER]/opacity/time/hide, wait, msgon/msgoff, savepoint, etc. not ported (convention).
# Speakers s/l/k/e/h + th all defined in characters.rpy (not edited).
# END OF CHAPTER 16: `return` PROVISIONAL — label ch17 NOT created; `jump ch17`
#   would be E7; no scene 0204 invented. See WORKFLOW/reports/log.md.
# ============================================================

label ch16_4:

    # ============================ SCENE 0200 ============================
    call overlay_screen("title", "The World of Eternity{#ch16_4_title}") from _call_overlay_screen_166
    # [LAYER blackbase image=flblack, opacity=...] not ported (black fade via flblack below)
    $ show_sprites(None)  # [EVENT_CG event hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM stop=0]
    play music "bgm08"  # symbolic BGM PROVISIONAL
    # [LAYER blackbase opacity=0]/[LAYER hide] not ported
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    th "That's… the princess over there.{#ch16_4_001}"
    voice "ch16.4_s_001"
    s "What are you doing here? In a place like this?{#ch16_4_002}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("アンリエッタ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    $ show_sprites("サイト")  # PROVISIONAL symbolic (出/右 dropped)
    $ update_sympathy(10, char_key="henrietta")  # 【好感度】anl + (f.like_anl+=10)
    voice "ch16.4_h_001"
    h "I'm surveying the plants in this area.{#ch16_4_003}"
    $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.4_s_002"
    s "Is that so… Plants are peaceful and nice, aren't they?{#ch16_4_004}"
    $ show_sprites("アンリエッタ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.4_h_002"
    h "But plants fight too, you know? To get more sunlight, they grow taller than other plants, spread their leaves…{#ch16_4_005}"
    voice "ch16.4_s_003"
    s "That's not a pointless fight, is it?{#ch16_4_006}"
    $ show_sprites("アンリエッタ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_h_003"
    h "…{#ch16_4_007}"
    $ show_sprites("アンリエッタ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_h_004"
    h "What you're trying to say is that Louise and the others' fight is pointless, isn't it?{#ch16_4_008}"
    $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_s_004"
    s "Yes. That's why I want to stop the duel. Won't you help me?{#ch16_4_009}"
    $ show_sprites("アンリエッタ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_h_005"
    h "I see…{#ch16_4_010}"
    voice "ch16.4_h_006"
    h "Miss Éléonore said the same thing — if you have grievances, maybe it's better to get them out, whether through a duel or anything else.{#ch16_4_011}"
    $ show_sprites("アンリエッタ ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_h_007"
    h "Don't you think so, familiar?{#ch16_4_012}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_s_005"
    s "But if someone gets hurt, that would be terrible.{#ch16_4_013}"
    voice "ch16.4_h_008"
    h "We're both professionals. No mistakes will happen.{#ch16_4_014}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.4_s_006"
    s "Ugh…{#ch16_4_015}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_s_007"
    s "So you won't help me stop the duel?{#ch16_4_016}"
    voice "ch16.4_s_008"
    s "I think Louise would listen if the princess told her…{#ch16_4_017}"
    $ show_sprites("アンリエッタ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_h_009"
    h "…{#ch16_4_018}"
    $ show_sprites("アンリエッタ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_h_010"
    h "If you feel that strongly, I suppose I could lend a hand…{#ch16_4_019}"
    voice "ch16.4_h_011"
    h "Why do you want to stop the duel so badly?{#ch16_4_020}"
    $ show_sprites("アンリエッタ ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_h_012"
    h "I'm sure there are many reasons, but tell me the strongest one.{#ch16_4_021}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_s_009"
    s "That's…{#ch16_4_022}"

    # 【選択肢】scene 0200 (all -> *sel_join; reconverge)
    menu:
        "Because I'm worried about Louise.{#ch16_4_c01}":
            $ show_sprites("サイト 平常 ポーズＡ")  # PROVISIONAL symbolic
            voice "ch16.4_s_010"
            s "I guess it's because I'm worried about Louise…{#ch16_4_023}"
            $ show_sprites("アンリエッタ 照れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            $ update_sympathy(10, char_key="henrietta")  # 【好感度】anl +
            $ tndl(-80)  # 【好感度】tundere -80
            voice "ch16.4_h_013"
            h "Well, you went and gushed about her, didn't you?{#ch16_4_024}"
            $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch16.4_s_011"
            s "Ah, I didn't mean it that way…{#ch16_4_025}"
            jump ch16_4_0200_join
        "Because I'm worried about Kirche.{#ch16_4_c02}":
            $ show_sprites("サイト 平常 ポーズＡ")  # PROVISIONAL symbolic
            voice "ch16.4_s_012"
            s "I guess it's because I'm worried about Kirche…{#ch16_4_026}"
            $ show_sprites("アンリエッタ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch16.4_h_014"
            h "Oh, was that it? I was quite sure that…{#ch16_4_027}"
            $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
            th "Quite sure of what?{#ch16_4_028}"
            jump ch16_4_0200_join
        "Because I'm worried about both of them.{#ch16_4_c03}":
            $ show_sprites("サイト ポーズＡ 怒り")  # PROVISIONAL symbolic
            voice "ch16.4_s_013"
            s "Of course it's because I'm worried about both of them! If they get hurt, there's no doctor nearby, is there?{#ch16_4_029}"
            $ show_sprites("アンリエッタ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            $ update_sympathy(-10, char_key="henrietta")  # 【好感度】anl -?
            $ tndl(80)  # 【好感度】tundere 80
            voice "ch16.4_h_015"
            h "I see. You're a kind familiar, aren't you?{#ch16_4_030}"
            $ show_sprites("サイト 照れ ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch16.4_s_014"
            s "Ah, no…{#ch16_4_031}"
            $ show_sprites("アンリエッタ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch16.4_h_016"
            h "In any case, I understand how you feel. But I don't think they'll stop just because I tell them to.{#ch16_4_032}"
            voice "ch16.4_h_017"
            h "I'll think of a way, but you should think of some other means of stopping them too, familiar.{#ch16_4_033}"
            $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch16.4_s_015"
            s "Right. I understand.{#ch16_4_034}"
            # *sel1_3 falls through into *sel_join (no `→ next` in source)

    # ---------- *sel_join ----------
    label ch16_4_0200_join:

    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack, opacity=255]
    $ show_sprites(None)  # [EVENT_CG event hide]
    # [LAYER blackbase hide] not ported

    # ============================ SCENE 0201 ============================
    # [TITLE] repeat — not ported (convention 16_1/16_2/16_3)
    # [LAYER blackbase image=flblack, opacity=...] not ported
    $ show_sprites(None)  # [EVENT_CG hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM stop=0]
    play music "bgmb11"  # symbolic BGM PROVISIONAL
    # [LAYER blackbase opacity=0]/[LAYER hide] not ported
    $ show_sprites("エレオノール 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.4_s_016"
    s "Huh? Only big sister is here?{#ch16_4_035}"
    $ update_sympathy(5, char_key="eleonore")  # 【好感度】ere + (f.like_ere+=5)
    voice "ch16.4_e_001"
    e "Yes, only me. I didn't want to get caught up in that stupid duel fuss.{#ch16_4_036}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.4_s_017"
    s "If you think it's stupid, then stop the duel fuss, please.{#ch16_4_037}"
    $ show_sprites("エレオノール 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.4_e_002"
    e "Huh? What were you listening to? I said I didn't want to be 'caught up' in it.{#ch16_4_038}"
    voice "ch16.4_e_003"
    e "And that girl in this book is terribly stubborn, too. Really, I wonder who she takes after.{#ch16_4_039}"
    $ show_sprites("エレオノール ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.4_e_004"
    e "In any case! I have no intention of getting involved in anything pointless!{#ch16_4_040}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_s_018"
    s "Can't you make an exception?{#ch16_4_041}"
    voice "ch16.4_s_019"
    s "I think Louise will listen if big sister tells her.{#ch16_4_042}"
    $ show_sprites("エレオノール 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.4_e_005"
    e "…{#ch16_4_043}"
    $ show_sprites("エレオノール 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.4_e_006"
    e "Well. If you put it that way, I suppose I could consider it…{#ch16_4_044}"
    $ show_sprites("エレオノール 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.4_e_007"
    e "If I stopped the duel, what would you do for me?{#ch16_4_045}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    th "Is she saying this is a trade?{#ch16_4_046}"
    voice "ch16.4_s_020"
    s "That's…{#ch16_4_047}"

    # 【選択肢】scene 0201 (all -> *sel_join; reconverge)
    menu:
        "I'll be your assistant.{#ch16_4_c04}":
            $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_021"
            s "I'll be your assistant.{#ch16_4_048}"
            $ show_sprites("エレオノール 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.4_e_008"
            e "And what exactly would you do as my assistant?{#ch16_4_049}"
            $ show_sprites("エレオノール 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.4_e_009"
            e "Do you really think you could help me?{#ch16_4_050}"
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_022"
            s "Well… no, I can't.{#ch16_4_051}"
            $ show_sprites("エレオノール 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch16.4_e_010"
            e "At least you know that much. Then the deal is off.{#ch16_4_052}"
            jump ch16_4_0201_join
        "What do you want me to do?{#ch16_4_c05}":
            $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_023"
            s "On the contrary — what would you like me to do?{#ch16_4_053}"
            $ show_sprites("エレオノール 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            $ update_sympathy(-10, char_key="eleonore")  # 【好感度】ere -?
            $ tndl(80)  # 【好感度】tundere 80
            voice "ch16.4_e_011"
            e "Don't answer a question with a question. That's rude.{#ch16_4_054}"
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_024"
            s "I'm… sorry. I just didn't know what of big sister's work I should help with…{#ch16_4_055}"
            $ show_sprites("エレオノール 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch16.4_e_012"
            e "So you couldn't think of anything, then. In that case, the deal is off.{#ch16_4_056}"
            jump ch16_4_0201_join
        "There's nothing I can do.{#ch16_4_c06}":
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_025"
            s "There's nothing I can do, is there?{#ch16_4_057}"
            th "I can't imagine being of any use to big sister.{#ch16_4_058}"
            $ show_sprites("エレオノール ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
            $ update_sympathy(10, char_key="eleonore")  # 【好感度】ere +
            $ tndl(-80)  # 【好感度】tundere -80
            voice "ch16.4_e_013"
            e "You know your place. That's a good thing.{#ch16_4_059}"
            $ show_sprites("エレオノール 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch16.4_e_014"
            e "I say it's a good thing, but that means the deal is off, doesn't it?{#ch16_4_060}"
            $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            # サイト：‥‥‥‥。 — no [voice] in source
            s "…{#ch16_4_061}"
            voice "ch16.4_e_015"
            e "Negotiations broke down, then.{#ch16_4_062}"
            $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
            th "There's no point asking any more, is there…{#ch16_4_063}"
            $ show_sprites("エレオノール 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.4_e_016"
            e "It seems you have no more need of me. There's something I want to check, so I'll go on ahead.{#ch16_4_064}"
            $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.4_s_026"
            s "I see. Take care.{#ch16_4_065}"
            # *sel1_3 falls through into *sel_join (no `→ next` in source)

    # ---------- *sel_join ----------
    label ch16_4_0201_join:

    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack, opacity=255]
    $ show_sprites(None)  # [EVENT_CG event hide]
    # [LAYER blackbase hide] not ported

    # ============================ SCENE 0202 ============================
    # [TITLE] repeat — not ported (convention 16_1/16_2/16_3)
    # [LAYER blackbase image=flblack, opacity=...] not ported
    $ show_sprites(None)  # [EVENT_CG hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM stop=0]
    play music "bgm04"  # symbolic BGM PROVISIONAL
    # [LAYER blackbase opacity=0]/[LAYER hide] not ported
    $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    stop sound  # [SE se stop=true]
    play sound "seb27"  # [SE se play=seb27] symbolic PROVISIONAL
    voice "ch16.4_l_001"
    l "Hyah! Hyah! Hyah!{#ch16_4_066}"
    th "Louise is practicing swings. She's raring to go… This is bad.{#ch16_4_067}"
    $ show_sprites(None)  # [SPRITE allchar hide]
    $ show_sprites("ルイズ")  # PROVISIONAL symbolic (出/左 dropped)
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.4_s_027"
    s "You're really putting your heart into it, Louise.{#ch16_4_068}"
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    $ update_sympathy(10, char_key="louise")  # 【好感度】riz + (f.like_riz+=10)
    voice "ch16.4_l_002"
    l "Of course. What matters in a duel is spirit.{#ch16_4_069}"
    $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.4_s_028"
    s "U-um, about that duel… won't you call it off?{#ch16_4_070}"
    $ show_sprites("ルイズ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.4_l_003"
    l "…Did the other side say they want to stop?{#ch16_4_071}"
    voice "ch16.4_s_029"
    s "Not exactly, but…{#ch16_4_072}"
    $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
    voice "ch16.4_l_004"
    l "Then I can't possibly stop! I did nothing wrong, and yet I was insulted! I absolutely can't back down!{#ch16_4_073}"
    $ show_sprites("サイト ポーズＡ 呆れ")  # PROVISIONAL symbolic
    th "She's upset about being insulted, isn't she…{#ch16_4_074}"
    th "But I shouldn't point that out. She'd stop listening to me altogether.{#ch16_4_075}"
    $ show_sprites("サイト ポーズＡ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_s_030"
    s "But if you get hurt out here, that'd be terrible, wouldn't it?{#ch16_4_076}"
    voice "ch16.4_s_031"
    s "Isn't looking after the squad's health part of the captain's job?{#ch16_4_077}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_l_005"
    l "That's true, but…{#ch16_4_078}"
    th "She's wavering. I might have hit a good point.{#ch16_4_079}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_s_032"
    s "There's no doctor here to treat you if you get hurt. So…{#ch16_4_080}"
    $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.4_l_006"
    l "Wait a moment. Something occurred to me — which one do you think will get hurt, Saito?{#ch16_4_081}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.4_s_033"
    s "…Eh?{#ch16_4_082}"

    # 【選択肢】scene 0202 (all -> *sel_join; reconverge)
    menu:
        "Louise.{#ch16_4_c07}":
            $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_034"
            s "I'm worried about you getting hurt, Louise.{#ch16_4_083}"
            $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
            $ update_sympathy(-10, char_key="louise")  # 【好感度】riz -?
            $ tndl(-80)  # 【好感度】tundere -80
            voice "ch16.4_l_007"
            l "Thanks for worrying about me. But if you think I'll get hurt, that means you think I'll lose…{#ch16_4_084}"
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_035"
            s "Ah…{#ch16_4_085}"
            $ show_sprites("サイト 怒り ポーズＢ")  # PROVISIONAL symbolic
            th "I blew it! She trapped me!{#ch16_4_086}"
            jump ch16_4_0202_join
        "Kirche.{#ch16_4_c08}":
            $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_036"
            s "I'm worried about Kirche getting hurt.{#ch16_4_087}"
            $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
            $ update_sympathy(10, char_key="louise")  # 【好感度】riz +
            $ tndl(80)  # 【好感度】tundere 80
            voice "ch16.4_l_008"
            l "You think I'll win, don't you?{#ch16_4_088}"
            $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch16.4_s_037"
            s "Y-yes. That's right.{#ch16_4_089}"
            $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_l_009"
            l "But you're not worried about me getting hurt, are you?{#ch16_4_090}"
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_038"
            s "Ugh…{#ch16_4_091}"
            jump ch16_4_0202_join
        "Both.{#ch16_4_c09}":
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
            voice "ch16.4_s_039"
            s "Both of you! That's obvious, isn't it?!{#ch16_4_092}"
            $ show_sprites("ルイズ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_l_010"
            l "That's right…{#ch16_4_093}"
            $ show_sprites("ルイズ 平常 ポーズＡ ＲＰＧ服")  # PROVISIONAL symbolic
            voice "ch16.4_l_011"
            l "In any case, I understand how you feel. But no.{#ch16_4_094}"
            $ show_sprites("ルイズ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.4_l_012"
            l "If you want me to stop, go to Kirche and convince her to apologize to me!{#ch16_4_095}"
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_040"
            s "T-that's unreasonable!{#ch16_4_096}"
            $ show_sprites("ルイズ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.4_l_013"
            l "If it's unreasonable, then the conversation is over. Go away — I want to concentrate.{#ch16_4_097}"
            $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
            # サイト：‥‥‥‥。 — no [voice] in source
            s "…{#ch16_4_098}"
            # *sel1_3 falls through into *sel_join (no `→ next` in source)

    # ---------- *sel_join ----------
    label ch16_4_0202_join:

    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack, opacity=255]
    $ show_sprites(None)  # [EVENT_CG event hide]
    # [LAYER blackbase hide] not ported

    # ============================ SCENE 0203 ============================
    # [TITLE] repeat — not ported (convention 16_1/16_2/16_3)
    # [LAYER blackbase image=flblack, opacity=...] not ported
    $ show_sprites(None)  # [EVENT_CG hide] / [BG stage hide]
    stop music fadeout 0.0  # [BGM stop=0]
    play music "bgm06"  # symbolic BGM PROVISIONAL
    # [LAYER blackbase opacity=0]/[LAYER hide] not ported
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    stop sound  # [SE se stop=true]
    play sound "seb27"  # [SE se play=seb27] symbolic PROVISIONAL
    voice "ch16.4_k_001"
    k "Huh! Huh! Taaah!{#ch16_4_099}"
    th "That's… Kirche's voice. She seems to be swinging her sword.{#ch16_4_100}"
    $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    $ show_sprites("サイト")  # PROVISIONAL symbolic (出/右 dropped)
    voice "ch16.4_k_002"
    k "Oh, darling. How's my swordwork?{#ch16_4_101}"
    $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.4_s_041"
    s "Y-yes. Magnificent.{#ch16_4_102}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    voice "ch16.4_s_042"
    s "…But you didn't hone that swordwork to fight one of your own, did you?{#ch16_4_103}"
    voice "ch16.4_s_043"
    s "So won't you call off the duel with Louise?{#ch16_4_104}"
    $ show_sprites("キュルケ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.4_k_003"
    k "…Did she say she wants to stop?{#ch16_4_105}"
    $ show_sprites("サイト ポーズＡ 呆れ")  # PROVISIONAL symbolic
    voice "ch16.4_s_044"
    s "Not exactly, but…{#ch16_4_106}"
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.4_k_004"
    k "Then I absolutely cannot stop.{#ch16_4_107}"
    $ show_sprites("キュルケ ＲＰＧ服 怒り ポーズＢ")  # PROVISIONAL symbolic
    voice "ch16.4_k_005"
    k "Without even considering my feelings, a duel…? She's the one in the wrong!{#ch16_4_108}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
    th "I feel it's mutual, but I'll agree with her here.{#ch16_4_109}"
    voice "ch16.4_s_045"
    s "Well, yes… But look, even without fighting, the result is obvious, isn't it?{#ch16_4_110}"
    $ show_sprites("キュルケ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
    voice "ch16.4_k_006"
    k "Obvious? Which one do you think will win, Saito?{#ch16_4_111}"
    voice "ch16.4_s_046"
    s "Eh? That's…{#ch16_4_112}"

    # 【選択肢】scene 0203 (all -> *sel_join; reconverge)
    menu:
        "Kirche will win.{#ch16_4_c10}":
            $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.4_s_047"
            s "I think you'll win, Kirche.{#ch16_4_113}"
            $ tndl(-60)  # 【好感度】tundere -60
            $ show_sprites("キュルケ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
            voice "ch16.4_k_007"
            k "Thanks.{#ch16_4_114}"
            jump ch16_4_0203_join
        "Louise will win.{#ch16_4_c11}":
            $ show_sprites("サイト 平常 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.4_s_048"
            s "Won't Louise win?{#ch16_4_115}"
            $ tndl(60)  # 【好感度】tundere 60
            $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_k_008"
            k "Are you saying I'll lose?{#ch16_4_116}"
            $ show_sprites("サイト ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_049"
            s "Yeah, that's right. I can see conceit in you, Kirche.{#ch16_4_117}"
            $ show_sprites("キュルケ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.4_k_009"
            k "Conceit? So that means I'll lose?{#ch16_4_118}"
            voice "ch16.4_s_050"
            s "Yeah.{#ch16_4_119}"
            $ show_sprites("キュルケ ポーズＡ 呆れ")  # PROVISIONAL symbolic
            voice "ch16.4_k_010"
            k "Maybe that's true…{#ch16_4_120}"
            jump ch16_4_0203_join
        "A draw.{#ch16_4_c12}":
            $ show_sprites("サイト 呆れ ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.4_s_051"
            s "It's a draw. When a match like this has no winner, it's bound to end in vain.{#ch16_4_121}"
            $ show_sprites("キュルケ 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch16.4_k_011"
            k "True. Maybe so.{#ch16_4_122}"
            $ show_sprites("キュルケ ポーズＡ ＲＰＧ服 怒り")  # PROVISIONAL symbolic
            voice "ch16.4_k_012"
            k "But you never know how a match will go until you try. So I won't stop the duel.{#ch16_4_123}"
            $ show_sprites("サイト ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_052"
            s "Kirche…{#ch16_4_124}"
            $ show_sprites("キュルケ ポーズＡ 呆れ")  # PROVISIONAL symbolic
            voice "ch16.4_k_013"
            k "If you really want to stop the duel, convince Louise to come here and apologize to me.{#ch16_4_125}"
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_s_053"
            s "T-that's unreasonable!{#ch16_4_126}"
            $ show_sprites("キュルケ ＲＰＧ服 ポーズＢ 悲しみ")  # PROVISIONAL symbolic
            voice "ch16.4_k_014"
            k "If it's unreasonable, then we're done talking. Leave me alone — I want to concentrate.{#ch16_4_127}"
            $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
            # サイト：‥‥‥‥。 — no [voice] in source
            s "…{#ch16_4_128}"
            # *sel1_3 falls through into *sel_join (no `→ next` in source)

    # ---------- *sel_join / END OF CHAPTER 16 ----------
    label ch16_4_0203_join:

    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase image=flblack, opacity=255]
    $ show_sprites(None)  # [EVENT_CG event hide]
    # [LAYER blackbase hide] not ported

    # END OF CHAPTER 16 (last scene 0203). PROVISIONAL: label ch17 is NOT created;
    # `jump ch17` would be E7 (no label), and no scene 0204 is invented. The
    # transition to the next mode is left to the caller. See WORKFLOW/reports/log.md.
    return
