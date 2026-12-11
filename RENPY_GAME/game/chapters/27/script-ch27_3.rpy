# ============================================================
# Chapter 27, part 3 - script-ch27_3.rpy
# JA canon: chapter_27_scenes0292-0301.txt lines 900-1367;
#   scenes 0297 (34 voices) + 0298 (45) + 0299 (50) = 129 voices.
# label ch27_3 = scene 0297 (main line end -> return, NO jump ch28).
# scene0298_ch27_3 / scene0299_ch27_3 are sprite_choice targets from ch27_2;
#   scene0300_ch27_4 / scene0301_ch27_4 stay undefined until part 27_4.
# Naming: parts 2+ -> `ch27.3_<spk>_<NNN>`, tags `{#ch27_3_NNN}` /
#   `{#ch27_3_tNNN}`, manifest part = ch27_3 (underscore).
# Sympathy: no 【好感度】/like() in scenes 0297-0299 -> no update_sympathy.
# Not ported (see report ch27/3.md): [TITLE]×3, title-card LAYERs, WAIT/RESET er,
#   SKIP beginskip/endskip, stage SETs, crossfades, [SE] seb12 + mid-scene se-stops,
#   begintrans/hideall/endtrans, COFFEE (-> $ pause(1.0) not needed at scene end),
#   movie/item/battle*, unimplemented §6 calls.
# ============================================================

label ch27_3:

    # --- scene 0297 — Siesta says Louise has gone missing ---
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm26"  # symbolic BGM PROVISIONAL, no numeric K
    $ fade_fx("flblack")
    $ show_sprites("シエスタ_基本服_怒り_poseA_center")
    # [SE] stop+seb12 — not ported (USER DECISION open, see report)
    voice "ch27.3_si_001"
    si "Saito-san! Saito-san, are you there!?{#ch27_3_001}"
    $ show_sprites("allchar hide")
    $ show_sprites("シエスタ_left")
    $ show_sprites("テクスト_基本服_平常_poseA_right")
    voice "ch27.3_tex_001"
    tex "Oh, my lady. What has you so out of breath?{#ch27_3_002}"
    voice "ch27.3_si_002"
    si "It's just…… Haah, haah……{#ch27_3_003}"
    $ show_sprites("テクスト hide")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch27.3_s_001"
    s "First, take a deep breath and calm down. We can talk after that.{#ch27_3_004}"
    $ show_sprites("シエスタ_悲しみ")
    voice "ch27.3_si_003"
    si "Yes, I'm sorry……{#ch27_3_005}"
    $ show_sprites("シエスタ_平常")
    voice "ch27.3_si_004"
    si "……I've calmed down. Thank you.{#ch27_3_006}"
    voice "ch27.3_s_002"
    s "So, what on earth happened?{#ch27_3_007}"
    $ show_sprites("シエスタ_怒り")
    voice "ch27.3_si_005"
    si "Well, actually…… Louise-san isn't here.{#ch27_3_008}"
    $ show_sprites("サイト_怒り")
    voice "ch27.3_s_003"
    s "What!? Don't tell me she was kidnapped!?{#ch27_3_009}"
    $ show_sprites("シエスタ_悲しみ")
    voice "ch27.3_si_006"
    si "Um, actually…… I didn't want to worry you, Saito-san, so I kept quiet, but……{#ch27_3_010}"
    voice "ch27.3_si_007"
    si "Miss Vallière. Lately she's been going out at night quite often.{#ch27_3_011}"
    $ show_sprites("サイト_poseB")
    voice "ch27.3_s_004"
    s "Going out? Where?{#ch27_3_012}"
    $ show_sprites("シエスタ_呆れ")
    voice "ch27.3_si_008"
    si "I couldn't say…… She always came right back, though, so I didn't think much of it, but……{#ch27_3_013}"
    $ show_sprites("サイト hide")
    $ show_sprites("テクスト_悲しみ_right")
    voice "ch27.3_tex_002"
    tex "So today, for once, she hasn't come back.{#ch27_3_014}"
    voice "ch27.3_si_009"
    si "That's right. And so……{#ch27_3_015}"
    menu:
        "Blame Siesta harshly{#ch27_3_e01}":
            jump ch27_3_0297_a
        "Blame Siesta indirectly{#ch27_3_e02}":
            jump ch27_3_0297_b
        "Don't blame Siesta{#ch27_3_e03}":
            jump ch27_3_0297_c

label ch27_3_0297_a:

    $ show_sprites("テクスト hide")
    $ show_sprites("サイト_怒り_poseA_right")
    voice "ch27.3_s_005"
    s "Siesta, why didn't you tell me at a time like that?{#ch27_3_016}"
    voice "ch27.3_s_006"
    s "If you had, maybe something like today wouldn't have happened!{#ch27_3_017}"
    $ show_sprites("シエスタ_悲しみ_poseB")
    voice "ch27.3_si_010"
    si "I'm sorry, Saito-san. She always came back right away, so I thought she'd just gone for a walk or something.{#ch27_3_018}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("テクスト_呆れ_left")
    voice "ch27.3_tex_003"
    tex "Saito, you shouldn't blame the lady like that.{#ch27_3_019}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27.3_s_007"
    s "Ah, sorry. I took it out on you.{#ch27_3_020}"
    $ show_sprites("サイト_怒り")
    voice "ch27.3_s_008"
    s "When I think about it, I'm the one to blame for not noticing Louise's change.{#ch27_3_021}"
    $ show_sprites("テクスト_平常")
    voice "ch27.3_tex_004"
    tex "Well, that's enough moping. There's something else to think about now, isn't there?{#ch27_3_022}"
    $ show_sprites("allchar hide")
    $ show_sprites("デルフリンガー_基本服_平常_poseA_center")
    voice "ch27.3_df_001"
    df "What to do about the nobleman's daughter who's gone missing, I take it.{#ch27_3_023}"
    jump ch27_3_0297_join

label ch27_3_0297_b:

    $ show_sprites("テクスト hide")
    $ show_sprites("サイト_怒り_poseA_right")
    voice "ch27.3_s_009"
    s "If I'd noticed sooner, maybe I could have done something before it came to this.{#ch27_3_024}"
    $ show_sprites("シエスタ_悲しみ_poseA")
    voice "ch27.3_si_011"
    si "I'm sorry. I thought it wasn't something worth telling you about.{#ch27_3_025}"
    $ show_sprites("allchar hide")
    $ show_sprites("デルフリンガー_基本服_平常_poseA_center")
    voice "ch27.3_df_002"
    df "Partner, what's done is done. What matters more is what we do from here on.{#ch27_3_026}"
    jump ch27_3_0297_join

label ch27_3_0297_c:

    $ show_sprites("テクスト hide")
    $ show_sprites("サイト_悲しみ_poseB")
    th "Blaming Siesta here won't accomplish anything.{#ch27_3_t001}"
    $ show_sprites("シエスタ_悲しみ_poseA")
    voice "ch27.3_si_012"
    si "Um…… Aren't you angry with me, Saito-san?{#ch27_3_027}"
    $ show_sprites("サイト_平常_poseA")
    voice "ch27.3_s_010"
    s "Siesta, it's not your fault. If anything, I'm the one to blame for not noticing even that much.{#ch27_3_028}"
    $ show_sprites("シエスタ_照れ")
    voice "ch27.3_si_013"
    si "Saito-san……{#ch27_3_029}"
    $ show_sprites("allchar hide")
    $ show_sprites("デルフリンガー_基本服_平常_poseA_center")
    voice "ch27.3_df_003"
    df "So, what's the plan, partner?{#ch27_3_030}"

label ch27_3_0297_join:

    $ show_sprites("allchar hide")
    $ show_sprites("テクスト_left")
    $ show_sprites("サイト_怒り_poseA_right")
    voice "ch27.3_s_011"
    s "Right. I'll go into town and look for Louise!{#ch27_3_031}"
    voice "ch27.3_tex_005"
    tex "I'll help too. I can't just leave the lady to fend for herself.{#ch27_3_032}"
    $ show_sprites("テクスト hide")
    $ show_sprites("シエスタ_怒り_poseB_left")
    voice "ch27.3_si_014"
    si "I'll come and look with you too! I can't just sit around waiting.{#ch27_3_033}"
    voice "ch27.3_s_012"
    s "Ah, that helps. All right, let's go!{#ch27_3_034}"
    # [BGM stop=1000] + title-card LAYERs + COFFEE — not ported (AGENTS §6)
    stop music fadeout 1.0
    # [SE stop] + [BGM stop=2000] + black layer — scene close
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    # Scene 0297 ends the main line — return (no jump ch28).
    return


label scene0298_ch27_3:

    # --- scene 0298 — Henrietta / the castle ---
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm08"  # symbolic BGM PROVISIONAL, no numeric K
    $ fade_fx("flblack")
    $ show_sprites("アンリエッタ_基本服_平常_poseA_center")
    voice "ch27.3_h_001"
    h "Oh, Louise and her familiar.{#ch27_3_035}"
    $ show_sprites("アンリエッタ hide")
    $ show_sprites("ルイズ_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch27.3_s_013"
    s "Ah, Your Highness.{#ch27_3_036}"
    voice "ch27.3_l_001"
    l "Her Majesty the Queen, it's good to see you.{#ch27_3_037}"
    $ show_sprites("サイト hide")
    $ show_sprites("アンリエッタ_笑い_right")
    voice "ch27.3_h_002"
    h "There's no need to be so formal. You and I are friends, after all.{#ch27_3_038}"
    voice "ch27.3_l_002"
    l "I'm sorry. I have no memory of that……{#ch27_3_039}"
    $ show_sprites("アンリエッタ_平常_poseB")
    voice "ch27.3_h_003"
    h "Ah, that's right. But just because you've lost your memories doesn't mean our friendship has disappeared.{#ch27_3_040}"
    voice "ch27.3_l_003"
    l "I don't deserve such kindness.{#ch27_3_041}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("サイト_呆れ_left")
    voice "ch27.3_s_014"
    s "That princess — I don't think it's a good idea to bring up how things used to be right now.{#ch27_3_042}"
    $ show_sprites("アンリエッタ_poseA")
    voice "ch27.3_h_004"
    h "Oh, is that so?{#ch27_3_043}"
    voice "ch27.3_s_015"
    s "I think for Louise as she is now, it would only be a burden.{#ch27_3_044}"
    $ show_sprites("アンリエッタ_悲しみ")
    voice "ch27.3_h_005"
    h "I see…… I'll be careful from now on.{#ch27_3_045}"
    $ show_sprites("サイト_平常_poseB")
    voice "ch27.3_s_016"
    s "That would be a great help.{#ch27_3_046}"
    $ show_sprites("アンリエッタ_平常_poseB")
    voice "ch27.3_h_006"
    h "Now that you mention it, why are you here? I heard you took Louise out into the town.{#ch27_3_047}"
    $ show_sprites("サイト_poseA")
    voice "ch27.3_s_017"
    s "Ah, well, we're just wandering around freely at the moment.{#ch27_3_048}"
    voice "ch27.3_s_018"
    s "We were strolling along, hoping we might find some clue to bring her memories back, and before I knew it we ended up at the castle.{#ch27_3_049}"
    $ show_sprites("アンリエッタ_poseA")
    voice "ch27.3_h_007"
    h "I see…… I hope you find something.{#ch27_3_050}"
    voice "ch27.3_s_019"
    s "Yes……{#ch27_3_051}"
    $ show_sprites("アンリエッタ_笑い")
    voice "ch27.3_h_008"
    h "You too, Mister Familiar — take this chance to enjoy the town at your leisure.{#ch27_3_052}"
    $ show_sprites("サイト_平常_poseB")
    voice "ch27.3_s_020"
    s "Y-yes. We'll take our time and enjoy it.{#ch27_3_053}"
    $ show_sprites("サイト hide")
    $ show_sprites("ルイズ_悲しみ_left")
    voice "ch27.3_l_004"
    l "…………{#ch27_3_054}"
    $ show_sprites("アンリエッタ hide")
    $ show_sprites("サイト_poseA_right")
    voice "ch27.3_s_021"
    s "Hmm? What's wrong, Louise?{#ch27_3_055}"
    $ show_sprites("ルイズ_平常_poseB")
    voice "ch27.3_l_005"
    l "No, it's nothing.{#ch27_3_056}"
    $ show_sprites("サイト hide")
    $ show_sprites("アンリエッタ_平常_poseB_right")
    voice "ch27.3_h_009"
    h "Oh, it seems I've put Louise in a bad mood.{#ch27_3_057}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch27.3_l_006"
    l "N-no, that's not it. It can't be……{#ch27_3_058}"
    $ show_sprites("アンリエッタ hide")
    $ show_sprites("サイト_悲しみ_right")
    voice "ch27.3_s_022"
    s "Why are you angry?{#ch27_3_059}"
    $ show_sprites("ルイズ_怒り")
    voice "ch27.3_l_007"
    l "I'm not angry.{#ch27_3_060}"
    $ show_sprites("サイト_平常")
    voice "ch27.3_s_023"
    s "You're angry, I tell you. Ah, maybe……{#ch27_3_061}"
    menu:
        "Because I'm chatting with the princess{#ch27_3_e04}":
            jump ch27_3_0298_a
        "Because you're left out of the conversation{#ch27_3_e05}":
            jump ch27_3_0298_b
        "Because you're not feeling well{#ch27_3_e06}":
            jump ch27_3_0298_c

label ch27_3_0298_a:

    $ show_sprites("サイト_笑い_poseA")
    voice "ch27.3_s_024"
    s "Are you jealous because I was chatting with the princess?{#ch27_3_062}"
    $ show_sprites("ルイズ_照れ_poseA")
    voice "ch27.3_l_008"
    l "N-no, that's not it! ……Probably.{#ch27_3_063}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27.3_s_025"
    s "You say probably — you can't tell yourself?{#ch27_3_064}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch27.3_l_009"
    l "Yes…… Watching you two together makes my chest ache…… But it seems to have stopped now……{#ch27_3_065}"
    jump ch27_3_0298_join

label ch27_3_0298_b:

    $ show_sprites("サイト_平常")
    voice "ch27.3_s_026"
    s "Are you sulking because you're left out of the conversation?{#ch27_3_066}"
    $ show_sprites("ルイズ_悲しみ_poseA")
    voice "ch27.3_l_010"
    l "No, I don't think that's it. I myself don't quite know what to call it.{#ch27_3_067}"
    $ show_sprites("ルイズ_平常")
    voice "ch27.3_l_011"
    l "It's just that, for some reason, my chest started aching…… It doesn't hurt anymore now.{#ch27_3_068}"
    jump ch27_3_0298_join

label ch27_3_0298_c:

    $ show_sprites("サイト_悲しみ")
    voice "ch27.3_s_027"
    s "Could it be that you're not feeling well?{#ch27_3_069}"
    $ show_sprites("ルイズ_悲しみ_poseA")
    voice "ch27.3_l_012"
    l "I wonder? I don't understand it myself.{#ch27_3_070}"
    voice "ch27.3_l_013"
    l "A moment ago, when I was watching Saito-san, my chest began to ache.{#ch27_3_071}"
    $ show_sprites("ルイズ_平常")
    voice "ch27.3_l_014"
    l "But it doesn't hurt at all now. Maybe it's healed.{#ch27_3_072}"
    $ show_sprites("サイト hide")
    $ show_sprites("アンリエッタ_悲しみ_poseB_right")
    voice "ch27.3_h_010"
    h "If you're not feeling well, perhaps you should return to your room?{#ch27_3_073}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch27.3_l_015"
    l "No — Saito-san is taking the trouble to walk with me. I'd like to stroll a little longer.{#ch27_3_074}"
    $ show_sprites("アンリエッタ_平常_poseA")
    voice "ch27.3_h_011"
    h "Very well. But please don't overdo it.{#ch27_3_075}"
    $ show_sprites("ルイズ_平常_poseB")
    voice "ch27.3_l_016"
    l "Yes. Thank you for your concern.{#ch27_3_076}"
    $ show_sprites("アンリエッタ hide")
    $ show_sprites("サイト_平常_poseA_right")
    voice "ch27.3_s_028"
    s "Well then, shall we try somewhere else?{#ch27_3_077}"
    voice "ch27.3_l_017"
    l "Yes. Then, Your Majesty, we shall take our leave.{#ch27_3_078}"
    $ show_sprites("サイト hide")
    $ show_sprites("アンリエッタ_笑い_poseB_right")
    voice "ch27.3_h_012"
    h "See you again, Louise.{#ch27_3_079}"

label ch27_3_0298_join:

    # [SE stop] + [BGM stop=2000] + black layer — scene close; sprite_choice returns to ch27_2
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    return


label scene0299_ch27_3:

    # --- scene 0299 — the town market ---
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm29"  # symbolic BGM PROVISIONAL, no numeric K
    $ fade_fx("flblack")
    $ show_sprites("ルイズ_基本服_悲しみ_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch27.3_l_018"
    l "Where are we……?{#ch27_3_080}"
    voice "ch27.3_s_029"
    s "This is the town market. There certainly are a lot of people.{#ch27_3_081}"
    $ show_sprites("ルイズ_平常_poseB")
    voice "ch27.3_l_019"
    l "Yes. Just looking at it is overwhelming.{#ch27_3_082}"
    $ show_sprites("サイト_poseB")
    voice "ch27.3_s_030"
    s "If you got lost in a place like this, it'd be a real pain to find you. Don't let go of my hand.{#ch27_3_083}"
    $ show_sprites("ルイズ_poseA")
    voice "ch27.3_l_020"
    l "Yes. I'm holding on tight, so it's fine.{#ch27_3_084}"
    $ show_sprites("サイト_悲しみ_poseA")
    th "She says she's holding on tight, but she isn't putting much strength into it.{#ch27_3_t002}"
    $ show_sprites("サイト_平常")
    th "There's something so innocent about it that it makes me want to protect her all the more.{#ch27_3_t003}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch27.3_l_021"
    l "Um, is there something on my face?{#ch27_3_085}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27.3_s_031"
    s "Huh? What's wrong?{#ch27_3_086}"
    $ show_sprites("ルイズ_poseB")
    voice "ch27.3_l_022"
    l "No, it's just that you were staring at my face. Is there something strange about it?{#ch27_3_087}"
    $ show_sprites("サイト_平常")
    voice "ch27.3_s_032"
    s "Ah, sorry. I was lost in thought for a moment. More importantly, let's look around.{#ch27_3_088}"
    $ show_sprites("ルイズ_平常_poseA")
    voice "ch27.3_l_023"
    l "Yes, let's.{#ch27_3_089}"
    voice "ch27.3_s_033"
    s "Hey, does that look familiar? It's a fruit stall you often see at markets.{#ch27_3_090}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch27.3_l_024"
    l "……I'm sorry, it doesn't ring a bell.{#ch27_3_091}"
    voice "ch27.3_s_034"
    s "I see. Well, how about that shop over there?{#ch27_3_092}"
    $ show_sprites("ルイズ_poseB")
    voice "ch27.3_l_025"
    l "Ah, please don't pull me so hard.{#ch27_3_093}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27.3_s_035"
    s "Sorry, I fell into my usual pace without thinking.{#ch27_3_094}"
    $ show_sprites("ルイズ_呆れ_poseA")
    voice "ch27.3_l_026"
    l "Um…… Can I ask you something?{#ch27_3_095}"
    $ show_sprites("サイト_平常_poseB")
    voice "ch27.3_s_036"
    s "Hmm? What is it?{#ch27_3_096}"
    $ show_sprites("ルイズ_poseB")
    voice "ch27.3_l_027"
    l "Normally…… Did I always walk hand in hand with Saito-san?{#ch27_3_097}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27.3_s_037"
    s "Eh? Ah…… No, we didn't……{#ch27_3_098}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch27.3_l_028"
    l "I see.{#ch27_3_099}"
    $ show_sprites("ルイズ_照れ")
    voice "ch27.3_l_029"
    l "……So we didn't always do such embarrassing things, did we?{#ch27_3_100}"
    $ show_sprites("ルイズ_呆れ")
    voice "ch27.3_l_030"
    l "If we did, my heart would feel like it was bursting……{#ch27_3_101}"
    $ show_sprites("サイト_平常_poseA")
    voice "ch27.3_s_038"
    s "I heard you, you know.{#ch27_3_102}"
    $ show_sprites("ルイズ_照れ_poseA")
    voice "ch27.3_l_031"
    l "F-forget you heard that!{#ch27_3_103}"
    voice "ch27.3_s_039"
    s "If Louise says so, then we'll say that's how it is.{#ch27_3_104}"
    $ show_sprites("ルイズ_poseB")
    voice "ch27.3_l_032"
    l "I'm sorry……{#ch27_3_105}"
    voice "ch27.3_s_040"
    s "More importantly, is there anything you want? I have some money on me, so I'll buy you something.{#ch27_3_106}"
    $ show_sprites("ルイズ_平常")
    voice "ch27.3_l_033"
    l "No, I couldn't let you do that, Saito-san……{#ch27_3_107}"
    voice "ch27.3_s_041"
    s "Don't worry about it. I'd rather you let yourself rely on me a little.{#ch27_3_108}"
    voice "ch27.3_s_042"
    s "Now then…… what would be good?{#ch27_3_109}"
    menu:
        "Buy new clothes{#ch27_3_e07}":
            jump ch27_3_0299_a
        "Buy food{#ch27_3_e08}":
            jump ch27_3_0299_b
        "Buy a house{#ch27_3_e09}":
            jump ch27_3_0299_c

label ch27_3_0299_a:

    voice "ch27.3_s_043"
    s "Hey, how about buying you some clothes? You'd get tired of wearing the same thing, wouldn't you?{#ch27_3_110}"
    $ show_sprites("ルイズ_悲しみ_poseA")
    voice "ch27.3_l_034"
    l "Isn't clothing expensive?{#ch27_3_111}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27.3_s_044"
    s "Hard to say. Noble clothes might be expensive, but commoner's clothes shouldn't cost all that much, right?{#ch27_3_112}"
    $ show_sprites("ルイズ_poseB")
    voice "ch27.3_l_035"
    l "I think I'll pass. I wouldn't even know what kind to pick……{#ch27_3_113}"
    $ show_sprites("サイト_平常_poseA")
    voice "ch27.3_s_045"
    s "I see. I won't force you, of course.{#ch27_3_114}"
    jump ch27_3_0299_join

label ch27_3_0299_b:

    voice "ch27.3_s_046"
    s "Hey, I'll go buy us something to eat.{#ch27_3_115}"
    $ show_sprites("ルイズ_平常_poseA")
    voice "ch27.3_l_036"
    l "No, it's fine, really.{#ch27_3_116}"
    voice "ch27.3_s_047"
    s "Don't worry. There's some pretty good food here.{#ch27_3_117}"
    voice "ch27.3_l_037"
    l "But I just ate, so I don't have room for any more.{#ch27_3_118}"
    $ show_sprites("サイト_悲しみ_poseB")
    voice "ch27.3_s_048"
    s "Ah, right. Come to think of it, we just ate, didn't we?{#ch27_3_119}"
    voice "ch27.3_l_038"
    l "I'm sorry, after Saito-san so kindly offered.{#ch27_3_120}"
    $ show_sprites("サイト_平常")
    voice "ch27.3_s_049"
    s "No, no, no, don't worry about it.{#ch27_3_121}"
    voice "ch27.3_l_039"
    l "If you'd like, at least you go ahead and eat.{#ch27_3_122}"
    voice "ch27.3_s_050"
    s "I'm not hungry either, so it's fine.{#ch27_3_123}"
    $ show_sprites("ルイズ_悲しみ_poseB")
    voice "ch27.3_l_040"
    l "I'm sorry for making you worry about me.{#ch27_3_124}"
    jump ch27_3_0299_join

label ch27_3_0299_c:

    $ show_sprites("サイト_笑い_poseA")
    voice "ch27.3_s_051"
    s "How about a house?{#ch27_3_125}"
    $ show_sprites("ルイズ_疑念")
    voice "ch27.3_l_041"
    l "Saito-san, I appreciate the thought, but it isn't very funny.{#ch27_3_126}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27.3_s_052"
    s "S-sorry……{#ch27_3_127}"
    $ show_sprites("サイト_平常")
    voice "ch27.3_s_053"
    s "Well then, shall we head somewhere else……?{#ch27_3_128}"
    $ show_sprites("ルイズ_平常_poseA")
    voice "ch27.3_l_042"
    l "Yes. That would be a great help.{#ch27_3_129}"
    th "Being in a crowd seems to tire her out. Let's go somewhere else.{#ch27_3_t004}"

label ch27_3_0299_join:

    # [SE stop] + [BGM stop=2000] + black layer — scene close; sprite_choice returns to ch27_2
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    return
