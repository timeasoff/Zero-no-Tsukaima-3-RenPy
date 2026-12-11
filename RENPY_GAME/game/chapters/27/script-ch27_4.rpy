# ============================================================
# Chapter 27, part 4 - script-ch27_4.rpy (final part of chapter 27)
# JA canon: chapter_27_scenes0292-0301.txt lines 1368-1588;
#   scenes 0300 (28 voices) + 0301 (35) = 63 voices.
# `label ch27_4` = stub: main line already ended with `return` in ch27_3;
#   scenes 0300/0301 are sprite_choice side excursions called from ch27_2
#   (`scene0300_ch27_4` / `scene0301_ch27_4`), both end with `return`.
# Chapter end -> `return` PROVISIONAL; NO invented `jump ch28`
#   (precedent ch17/18/20/21/26).
# Naming: parts 2+ -> `ch27.4_<spk>_<NNN>`, tags `{#ch27_4_NNN}` /
#   `{#ch27_4_tNNN}`, `{#ch27_4_eNN}`, manifest part = ch27_4 (underscore).
# Sympathy: no 【好感度】/like() in scenes 0300-0301 -> no update_sympathy.
# Not ported (see report ch27/4.md): [TITLE]×2, title-card LAYERs, WAIT/RESET er,
#   SKIP beginskip/endskip, stage SETs, crossfades, SE seb*/mid-scene se-stops,
#   movie/item/battle*, unimplemented §6 calls.
# ============================================================

label ch27_4:
    # Main line of chapter 27 ended with `return` in ch27_3 (scene 0297).
    # Scenes 0300/0301 are reached only via sprite_choice from ch27_2.
    return


label scene0300_ch27_4:

    # --- scene 0300 — Rivel at the library ---
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb18"  # symbolic BGM PROVISIONAL, no numeric K
    $ fade_fx("flblack")
    $ show_sprites("リーヴル_基本服_平常_poseA_center")
    voice "ch27.4_riv_001"
    riv "Oh, Louise and Saito-san.{#ch27_4_001}"
    $ show_sprites("allchar hide")
    $ show_sprites("ルイズ_基本服_悲しみ_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch27.4_s_001"
    s "Ah, Rivel.{#ch27_4_002}"
    $ show_sprites("ルイズ_poseB")
    voice "ch27.4_l_001"
    l "…………{#ch27_4_003}"
    voice "ch27.4_s_002"
    s "What's wrong, Louise?{#ch27_4_004}"
    voice "ch27.4_l_002"
    l "No, it's just……{#ch27_4_005}"
    th "Louise is still hiding behind my back and won't come out. She must dislike Rivel.{#ch27_4_t001}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("リーヴル_悲しみ_poseB_left")
    voice "ch27.4_riv_002"
    riv "It seems Louise-san has grown to dislike me quite a bit.{#ch27_4_006}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27.4_s_003"
    s "Sorry about that.{#ch27_4_007}"
    $ show_sprites("ルーブル_平常_poseA")
    voice "ch27.4_riv_003"
    riv "So, what brings you here today?{#ch27_4_008}"
    $ show_sprites("サイト_平常")
    voice "ch27.4_s_004"
    s "Ah, we didn't come here with any particular purpose.{#ch27_4_009}"
    voice "ch27.4_s_005"
    s "We're just wandering around outside for now, hoping it might trigger her memories.{#ch27_4_010}"
    voice "ch27.4_riv_004"
    riv "I see…… So how is Louise-san doing?{#ch27_4_011}"
    menu:
        "I think she's doing well{#ch27_4_e01}":
            jump ch27_4_0300_a
        "Maybe not so well{#ch27_4_e02}":
            jump ch27_4_0300_b
        "You can see for yourself{#ch27_4_e03}":
            jump ch27_4_0300_c

label ch27_4_0300_a:

    voice "ch27.4_s_006"
    s "I think she's doing well. She can go out now, at least.{#ch27_4_012}"
    voice "ch27.4_riv_005"
    riv "That's good to hear.{#ch27_4_013}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("ルイズ_poseA_left")
    voice "ch27.4_l_003"
    l "……Squeeze.{#ch27_4_014}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27.4_s_007"
    s "Hmm? What was that, Louise?{#ch27_4_015}"
    $ show_sprites("ルイズ_poseB")
    voice "ch27.4_l_004"
    l "It's…… nothing.{#ch27_4_016}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("リーヴル_left")
    jump ch27_4_0300_join

label ch27_4_0300_b:

    $ show_sprites("サイト_悲しみ")
    voice "ch27.4_s_008"
    s "Maybe not so well. Well, I'd say she's not doing badly, at least.{#ch27_4_017}"
    voice "ch27.4_riv_006"
    riv "Indeed. It seems she dislikes me quite a lot, after all.{#ch27_4_018}"
    $ show_sprites("サイト_呆れ")
    voice "ch27.4_s_009"
    s "You'll have to forgive her for that. It's like being alone in a strange town. She's still full of anxiety, I suppose.{#ch27_4_019}"
    jump ch27_4_0300_join

label ch27_4_0300_c:

    voice "ch27.4_s_010"
    s "You can see for yourself.{#ch27_4_020}"
    voice "ch27.4_riv_007"
    riv "I see. Unfortunately, it seems there was no trigger for her memories here.{#ch27_4_021}"
    voice "ch27.4_l_005"
    l "…………{#ch27_4_022}"
    voice "ch27.4_s_011"
    s "Maybe so.{#ch27_4_023}"
    $ show_sprites("サイト_平常")
    voice "ch27.4_s_012"
    s "Well then, we'll be going.{#ch27_4_024}"
    $ show_sprites("リーヴル_平常")
    voice "ch27.4_riv_008"
    riv "Very well. If anything comes up on our end, we'll let you know.{#ch27_4_025}"
    voice "ch27.4_s_013"
    s "Ah…… Let's go, Louise.{#ch27_4_026}"
    $ show_sprites("サイト hide")
    $ show_sprites("ルイズ_poseA_right")
    voice "ch27.4_l_006"
    l "Yes. Then, we'll take our leave.{#ch27_4_027}"
    voice "ch27.4_riv_009"
    riv "Goodbye.{#ch27_4_028}"

label ch27_4_0300_join:

    # [SE stop] + [BGM stop=2000] + black layer — scene close; sprite_choice returns to ch27_2
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    return


label scene0301_ch27_4:

    # --- scene 0301 — the mountain road ---
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm04"  # symbolic BGM PROVISIONAL, no numeric K
    $ fade_fx("flblack")
    $ show_sprites("ルイズ_基本服_笑い_poseA_left")
    $ show_sprites("サイト_基本服_悲しみ_poseA_right")
    voice "ch27.4_s_014"
    s "Was this really a good place to come?{#ch27_4_029}"
    voice "ch27.4_l_007"
    l "Yes. Walking like this feels nice.{#ch27_4_030}"
    th "Louise invited me to walk the mountain road, but there's nothing around here.{#ch27_4_t002}"
    $ show_sprites("サイト_平常")
    voice "ch27.4_s_015"
    s "Careful — it's slippery there. Want a hand?{#ch27_4_031}"
    $ show_sprites("ルイズ_poseB")
    voice "ch27.4_l_008"
    l "Yes, thank you.{#ch27_4_032}"
    voice "ch27.4_l_009"
    l "Oop. Walking the mountain road is fun, isn't it?{#ch27_4_033}"
    voice "ch27.4_s_016"
    s "Ah, yes, I suppose so.{#ch27_4_034}"
    th "I don't know if walking the mountain road is fun, but seeing Louise smile makes me happy.{#ch27_4_t003}"
    $ show_sprites("ルイズ_poseA")
    voice "ch27.4_l_010"
    l "Wow, you can see the town really well from here.{#ch27_4_035}"
    voice "ch27.4_s_017"
    s "Yeah, it's a nice view.{#ch27_4_036}"
    voice "ch27.4_l_011"
    l "We've come quite a ways, haven't we?{#ch27_4_037}"
    voice "ch27.4_s_018"
    s "Are your feet tired?{#ch27_4_038}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch27.4_l_012"
    l "I'd like to say I'm fine, but actually I'm a little tired.{#ch27_4_039}"
    th "But she looks like she's having a lot of fun.{#ch27_4_t004}"
    $ show_sprites("サイト_笑い")
    voice "ch27.4_s_019"
    s "Then let's take a little break.{#ch27_4_040}"
    $ show_sprites("ルイズ_笑い")
    voice "ch27.4_l_013"
    l "Yes. Let's sit over there.{#ch27_4_041}"
    # black transition; null：・… (no voice) -> th, PROVISIONAL (precedent ch27_1 t900)
    $ fade_fx("flblack")
    th "・　・　・{#ch27_4_t900}"
    $ fade_fx("flblack", hide=True)
    $ show_sprites("ルイズ_基本服_笑い_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch27.4_l_014"
    l "This is a nice spot. It's relaxing.{#ch27_4_042}"
    voice "ch27.4_s_020"
    s "I'm glad. And Louise looks brighter, too.{#ch27_4_043}"
    $ show_sprites("ルイズ_poseB")
    voice "ch27.4_l_015"
    l "Oh, you can tell? Yes, I feel better here than in town.{#ch27_4_044}"
    voice "ch27.4_s_021"
    s "……So that means……{#ch27_4_045}"
    menu:
        "Because I'm here with you?{#ch27_4_e04}":
            jump ch27_4_0301_a
        "Because there's no one around?{#ch27_4_e05}":
            jump ch27_4_0301_b
        "Because the air is fresh?{#ch27_4_e06}":
            jump ch27_4_0301_c

label ch27_4_0301_a:

    $ show_sprites("サイト_照れ")
    voice "ch27.4_s_022"
    s "Could it be because it's just the two of us…… or something?{#ch27_4_046}"
    $ show_sprites("ルイズ_平常")
    voice "ch27.4_l_016"
    l "But you're often alone with me, Saito-san.{#ch27_4_047}"
    $ show_sprites("サイト_笑い")
    voice "ch27.4_s_023"
    s "Ahaha, now that you mention it, yes.{#ch27_4_048}"
    $ show_sprites("サイト_呆れ")
    th "Dog, you were getting carried away.{#ch27_4_t005}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch27.4_l_017"
    l "In a crowd I always get nervous. Here I can relax.{#ch27_4_049}"
    $ show_sprites("サイト_平常")
    voice "ch27.4_s_024"
    s "Ah, I see.{#ch27_4_050}"
    jump ch27_4_0301_join

label ch27_4_0301_b:

    $ show_sprites("サイト_平常")
    voice "ch27.4_s_025"
    s "Could it be because there aren't many people around?{#ch27_4_051}"
    $ show_sprites("ルイズ_平常")
    voice "ch27.4_l_018"
    l "Yes. Here I don't have to be so tense.{#ch27_4_052}"
    jump ch27_4_0301_join

label ch27_4_0301_c:

    $ show_sprites("サイト_平常")
    voice "ch27.4_s_026"
    s "Because the air is fresh?{#ch27_4_053}"
    voice "ch27.4_l_019"
    l "That's part of it, too. When the air is fresh, it calms my heart.{#ch27_4_054}"
    voice "ch27.4_s_027"
    s "So there's some other reason, then?{#ch27_4_055}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch27.4_l_020"
    l "It is because there's no one around, after all. With a lot of people, I always get nervous.{#ch27_4_056}"
    voice "ch27.4_s_028"
    s "Ah, now that you mention it, yes.{#ch27_4_057}"

label ch27_4_0301_join:

    $ show_sprites("サイト_笑い")
    voice "ch27.4_s_029"
    s "Well, I'm glad you're feeling even a little better.{#ch27_4_058}"
    $ show_sprites("ルイズ_平常_poseB")
    voice "ch27.4_l_021"
    l "Thank you, Saito-san.{#ch27_4_059}"
    $ show_sprites("サイト_平常_poseB")
    voice "ch27.4_s_030"
    s "I didn't do anything. I only came along with you.{#ch27_4_060}"
    voice "ch27.4_l_022"
    l "That's exactly what I need right now.{#ch27_4_061}"
    voice "ch27.4_s_031"
    s "Well then, shall we head back down?{#ch27_4_062}"
    $ show_sprites("ルイズ_笑い")
    voice "ch27.4_l_023"
    l "Yes!{#ch27_4_063}"
    # [SE stop] + [BGM stop=2000] + black layer — end of chapter 27; return (no jump ch28)
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    return
