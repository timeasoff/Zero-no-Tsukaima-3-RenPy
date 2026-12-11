# ============================================================
# Chapter 27, part 2 - script-ch27_2.rpy
# JA canon: chapter_27_scenes0292-0301.txt, scenes 0294+0295+0296 = 113 voices.
# label ch27_2; jump ch27_3 (stub). JA verbatim from events_full.
# Naming per AGENTS.md §3: parts 2+ -> `ch27.2_<spk>_<NNN>`, tags
# `{#ch27_2_NNN}` / `{#ch27_2_tNNN}`; manifest part = ch27_2 (underscore).
# Sympathy: no 【好感度】/like() in scenes 0294-0296 -> no update_sympathy.
# Not ported (see report ch27/2.md): [TITLE]×3, WAIT, moveinit/moveadd/move,
# stage-SETs, RESET er, beginSkip/endSkip, begintrans/hideall/endtrans;
# SE seb11/seb12/seb13 + mid-scene se-stop (USER DECISION open).
# ============================================================

label ch27_2:

    # --- scene 0294 (town, day) — CG-only, no sprites ---
    # [EVENT_CG ev52] PROVISIONAL: symbolic PS2 resource name, no image-id mapping
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm29"  # symbolic BGM PROVISIONAL, no numeric K
    $ fade_fx("ev52", type="cg")
    voice "ch27.2_s_001"
    s "Whoa, there are quite a lot of people.{#ch27_2_001}"
    voice "ch27.2_l_001"
    l "Y-yes, that's right……{#ch27_2_002}"
    voice "ch27.2_df_001"
    df "Still as crowded as ever, wouldn't you say?{#ch27_2_003}"
    voice "ch27.2_s_002"
    s "Well, it is the castle town with Her Majesty the Queen here. If it weren't busy, I'd be worried.{#ch27_2_004}"
    voice "ch27.2_df_002"
    df "Well, I suppose that's true.{#ch27_2_005}"
    voice "ch27.2_l_002"
    l "…………{#ch27_2_006}"
    voice "ch27.2_s_003"
    s "Louise, what's wrong? Are you feeling sick?{#ch27_2_007}"
    voice "ch27.2_l_003"
    l "Eh!? Ah, yes, it's just…… Yes, that's right.{#ch27_2_008}"
    voice "ch27.2_s_004"
    s "Shall we head back to the castle?{#ch27_2_009}"
    voice "ch27.2_l_004"
    l "No, I'm fine……{#ch27_2_010}"
    th "Even though Louise says that, it's obvious she's shrinking into herself.{#ch27_2_t001}"
    voice "ch27.2_df_003"
    df "Say, is the lass scared of people?{#ch27_2_011}"
    voice "ch27.2_s_005"
    s "Huh, is that so?{#ch27_2_012}"
    voice "ch27.2_l_005"
    l "……Yes. There are nothing but strangers here, so I can't settle down.{#ch27_2_013}"
    voice "ch27.2_l_006"
    l "And besides, the town doesn't look familiar at all. Did I really live here?{#ch27_2_014}"
    voice "ch27.2_df_004"
    df "This is worse than I thought. Partner, you'd better be a little more careful, hm?{#ch27_2_015}"
    voice "ch27.2_s_006"
    s "You're right. Sorry, Louise.{#ch27_2_016}"
    voice "ch27.2_l_007"
    l "No, Saito-san, you mustn't apologize. It's my fault.{#ch27_2_017}"
    voice "ch27.2_s_007"
    s "No, it's not your fault, Louise. Besides, you weren't living here anyway.{#ch27_2_018}"
    voice "ch27.2_l_008"
    l "Then where was I living?{#ch27_2_019}"
    voice "ch27.2_s_008"
    s "You live in the dormitory at Tristain Academy of Magic, away from here.{#ch27_2_020}"
    voice "ch27.2_l_009"
    l "Is that so……{#ch27_2_021}"
    voice "ch27.2_s_009"
    s "We only come here when we have a special reason.{#ch27_2_022}"
    voice "ch27.2_df_005"
    df "That's about it. In that sense, this town might not leave much of an impression.{#ch27_2_023}"
    voice "ch27.2_l_010"
    l "I see. Perhaps I'm still worrying too much.{#ch27_2_024}"
    th "She must really be scared. She keeps clinging to me……{#ch27_2_t002}"
    voice "ch27.2_s_010"
    s "Louise, give me your hand.{#ch27_2_025}"
    voice "ch27.2_l_011"
    l "My hand? All right.{#ch27_2_026}"
    th "I gently took the hand she offered. For a moment Louise looked like she might pull away, but then she squeezed my hand back.{#ch27_2_t003}"
    voice "ch27.2_s_011"
    s "This way you won't get lost, right?{#ch27_2_027}"
    # [EVENT_CG ev52a] trans="eventTrans": CG crossfade (PROVISIONAL)
    $ dissolve_fx("ev52a", type="cg")
    voice "ch27.2_l_012"
    l "Yes. Thank you.{#ch27_2_028}"
    voice "ch27.2_s_012"
    s "If you don't like holding hands, just tell me anytime, okay?{#ch27_2_029}"
    voice "ch27.2_l_013"
    l "It's a little embarrassing…… but holding Saito-san's hand makes me feel safe.{#ch27_2_030}"
    th "Ugh, what a cute smile. Louise can make such an honest, gentle face too.{#ch27_2_t004}"
    th "That's right — even without her memories, Louise is still Louise. I have to protect her.{#ch27_2_t005}"
    voice "ch27.2_df_006"
    df "Ooh, getting hot in here, you two?{#ch27_2_031}"
    voice "ch27.2_l_014"
    l "Th-that's not what it looks like.{#ch27_2_032}"
    voice "ch27.2_s_013"
    s "Don't tease her so much, Derf.{#ch27_2_033}"
    voice "ch27.2_df_007"
    df "Hey hey. If I had legs of my own, I'd take my leave too, y'know.{#ch27_2_034}"
    voice "ch27.2_s_014"
    s "You can stop worrying about things that don't concern you.{#ch27_2_035}"
    voice "ch27.2_df_008"
    df "Is that so?{#ch27_2_036}"
    voice "ch27.2_s_015"
    s "Well then, shall we look around together?{#ch27_2_037}"
    voice "ch27.2_l_015"
    l "Yes! Please take good care of me.{#ch27_2_038}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    # 【移動】城内/市場/図書館/山道 -> scene 0298/0299/0300/0301 (later parts); moveinit/moveadd/move NOT ported
    $ sprite_choice([
        {"text": "Inside the castle", "target": "scene0298_ch27_3"},  # 城内 -> scene 0298
        {"text": "Market", "target": "scene0299_ch27_3"},              # 市場 -> scene 0299
        {"text": "The library", "target": "scene0300_ch27_4"},        # 図書館 -> scene 0300
        {"text": "Mountain road", "target": "scene0301_ch27_4"},      # 山道 -> scene 0301
    ])

    # --- scene 0295 (town, evening) ---
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm10"  # symbolic BGM PROVISIONAL, no numeric K
    $ fade_fx("flblack")
    $ show_sprites("ルイズ_基本服_悲しみ_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch27.2_s_016"
    s "The sun's going down. Shall we head back around here for today?{#ch27_2_039}"
    voice "ch27.2_l_016"
    l "I'm sorry I can't remember a thing.{#ch27_2_040}"
    voice "ch27.2_s_017"
    s "It's not something you need to apologize for. Let's take our time.{#ch27_2_041}"
    $ show_sprites("ルイズ_poseB")
    voice "ch27.2_l_017"
    l "Yes……{#ch27_2_042}"
    $ show_sprites("サイト_悲しみ")
    th "We went all sorts of places, but in the end I couldn't find any clue to bring back Louise's memories.{#ch27_2_t006}"
    $ show_sprites("ルイズ_平常_poseA")
    voice "ch27.2_l_018"
    l "Saito-san.{#ch27_2_043}"
    $ show_sprites("サイト_平常")
    voice "ch27.2_s_018"
    s "Hmm?{#ch27_2_044}"
    voice "ch27.2_l_019"
    l "Saito-san, do you think my memories will come back?{#ch27_2_045}"
    voice "ch27.2_s_019"
    s "What are you talking about? Of course they will.{#ch27_2_046}"
    $ show_sprites("ルイズ_poseB")
    voice "ch27.2_l_020"
    l "But we walked all day today and I didn't figure out anything, did I?{#ch27_2_047}"
    voice "ch27.2_s_020"
    s "Sure, but it's only the first day, isn't it? Something might trigger it and you'll remember everything.{#ch27_2_048}"
    $ show_sprites("ルイズ_悲しみ")
    voice "ch27.2_l_021"
    l "I suppose so……{#ch27_2_049}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27.2_s_021"
    s "Hmm?{#ch27_2_050}"
    voice "ch27.2_l_022"
    l "Saito-san has gone out of his way to help me this much, and yet……{#ch27_2_051}"
    voice "ch27.2_l_023"
    l "I feel terrible that I can't produce any results……{#ch27_2_052}"
    $ show_sprites("サイト_平常")
    voice "ch27.2_s_022"
    s "You're worrying too much. I'm only doing this because I like to.{#ch27_2_053}"
    $ show_sprites("ルイズ_照れ_poseA")
    voice "ch27.2_l_024"
    l "Wh-what did you say — 'because I like to'……!?{#ch27_2_054}"
    $ show_sprites("サイト_照れ_poseB")
    voice "ch27.2_s_023"
    s "Ah, no, I mean, you see……{#ch27_2_055}"
    voice "ch27.2_s_024"
    s "A hobby…… That's it! Helping people is my hobby!{#ch27_2_056}"
    voice "ch27.2_l_025"
    l "Is that so? That's an unusual hobby.{#ch27_2_057}"
    $ show_sprites("サイト_平常_poseA")
    voice "ch27.2_s_025"
    s "Yeah, that's right. I like seeing people happy.{#ch27_2_058}"
    $ show_sprites("ルイズ_平常_poseB")
    voice "ch27.2_l_026"
    l "I see. Saito-san, you really are a good person.{#ch27_2_059}"
    $ show_sprites("サイト_笑い")
    voice "ch27.2_s_026"
    s "Haha, it's embarrassing when you say it to my face.{#ch27_2_060}"
    $ show_sprites("ルイズ_照れ")
    voice "ch27.2_l_027"
    l "I shouldn't be the one to say this, but I'm a little embarrassed myself.{#ch27_2_061}"
    voice "ch27.2_s_027"
    s "Hah, we're even. But really, you don't have to worry.{#ch27_2_062}"
    $ show_sprites("ルイズ_笑い")
    voice "ch27.2_l_028"
    l "Yes. Thank you.{#ch27_2_063}"
    voice "ch27.2_s_028"
    s "Well then, shall we head back?{#ch27_2_064}"
    voice "ch27.2_l_029"
    l "Yes, let's.{#ch27_2_065}"
    $ fade_fx("flblack")  # scene blackout L2327-2336; default covering hides characters
    th "Today didn't yield any results, but maybe tomorrow I'll find something.{#ch27_2_t007}"
    voice "ch27.2_s_029"
    s "Let's do our best again tomorrow, Louise.{#ch27_2_066}"
    voice "ch27.2_s_030"
    s "……Huh? Louise?{#ch27_2_067}"
    $ fade_fx("flblack", hide=True)  # redundant no-op: screen already black (L2368-2377)
    # stage 街(夕) L2379 — not ported
    $ show_sprites("サイト_悲しみ_center")
    th "I thought Louise was right beside me, but she's gone. Where did she go?{#ch27_2_t008}"
    $ show_sprites("サイト_呆れ")
    voice "ch27.2_s_031"
    s "Louise, where did you……? Wait, you were there all along.{#ch27_2_068}"
    th "What? She hadn't moved an inch from where she was standing. I thought she'd vanished.{#ch27_2_t009}"
    th "Louise seems to be staring at something. I wonder what it is.{#ch27_2_t010}"
    $ show_sprites("allchar hide")
    $ show_sprites("ルイズ_平常_poseA_left")
    $ show_sprites("サイト_right")
    voice "ch27.2_l_030"
    l "Oh, Saito-san? Sorry. I was spacing out.{#ch27_2_069}"
    $ show_sprites("サイト_平常")
    voice "ch27.2_s_032"
    s "What's wrong, Louise?{#ch27_2_070}"
    voice "ch27.2_s_033"
    s "You looked like you were looking at something. Did something catch your eye?{#ch27_2_071}"
    voice "ch27.2_l_031"
    l "No, it's not that. Come on, let's go home.{#ch27_2_072}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27.2_s_034"
    s "Ah……{#ch27_2_073}"
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)
    # [EVENT_CG BGC02B] PROVISIONAL: library CG (L2494)
    $ dissolve_fx("BGC02B", type="cg")
    th "I looked in the direction Louise had been staring, and there was the library.{#ch27_2_t011}"
    th "Was Louise worried about the library? I can't quite tell……{#ch27_2_t012}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    # begintrans/hideall/endtrans (crossfade) + GOTO st08a_04.ks — not ported; 0296 follows in-file

    # --- scene 0296 (Henrietta's room, night) ---
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb20"  # symbolic BGM PROVISIONAL, no numeric K
    $ fade_fx("flblack")
    th "Phew…… Today was a bust too.{#ch27_2_t013}"
    th "These past few days I've taken Louise all sorts of places, but nothing worthwhile has come of it.{#ch27_2_t014}"
    th "We should have covered most of the town by now. Maybe I should think of a different approach starting tomorrow.{#ch27_2_t015}"
    th "Though that doesn't mean I have any brilliant ideas……{#ch27_2_t016}"
    th "Ugh, what am I supposed to do!?{#ch27_2_t017}"
    $ fade_fx("flblack", hide=True)  # redundant no-op: screen already black (L2618-2627)
    # stage アンリエッタの部屋(夜) L2629 — not ported
    $ show_sprites("サイト_基本服_悲しみ_poseA_right")
    $ show_sprites("デルフリンガー_基本服_poseA_left")
    voice "ch27.2_df_009"
    df "Partner, you've got a guest.{#ch27_2_074}"
    # [SE] stop+seb11 (knock) L2640-2641 — not ported (USER DECISION open)
    $ show_sprites("allchar hide")
    $ show_sprites("サイト_平常_center")
    voice "ch27.2_s_035"
    s "Hmm? Who would that be at this hour? Come in, it's open.{#ch27_2_075}"
    # [SE] stop+seb12 L2659-2660 — not ported (USER DECISION open)
    $ show_sprites("allchar hide")
    $ show_sprites("テクスト_基本服_平常_poseA_center")
    # [SE] seb13 L2666-2668 — not ported (USER DECISION open)
    voice "ch27.2_tex_001"
    tex "Mind if I come in, Saito-kun?{#ch27_2_076}"
    $ show_sprites("allchar hide")
    $ show_sprites("テクスト_left")
    $ show_sprites("デルフリンガー_基本服_笑い_poseA_right")
    voice "ch27.2_df_010"
    df "Well, well, if it isn't the penguin fellow.{#ch27_2_077}"
    $ show_sprites("デルフリンガー hide")
    $ show_sprites("サイト_right")
    voice "ch27.2_s_036"
    s "What's up, Tekst? At this hour.{#ch27_2_078}"
    voice "ch27.2_tex_002"
    tex "I felt like having a man-to-man talk. You don't mind, do you?{#ch27_2_079}"
    $ show_sprites("サイト_呆れ")
    voice "ch27.2_s_037"
    s "Could you put that a little more normally?{#ch27_2_080}"
    $ show_sprites("テクスト_笑い")
    voice "ch27.2_tex_003"
    tex "Hmm…… How about I say I came here to deepen our friendship?{#ch27_2_081}"
    $ show_sprites("サイト_poseB")
    voice "ch27.2_s_038"
    s "Somehow that doesn't sound any better to me.{#ch27_2_082}"
    $ show_sprites("テクスト_平常")
    voice "ch27.2_tex_004"
    tex "Well, setting Tristain jokes aside — I couldn't help wondering how things turned out after that.{#ch27_2_083}"
    $ show_sprites("サイト hide")
    $ show_sprites("デルフリンガー_平常_right")
    voice "ch27.2_df_011"
    df "You mean the nobleman's daughter?{#ch27_2_084}"
    voice "ch27.2_tex_005"
    tex "Yes. I've been worried about the lady.{#ch27_2_085}"
    $ show_sprites("デルフリンガー hide")
    $ show_sprites("サイト_平常_poseA_right")
    voice "ch27.2_s_039"
    s "Ah, she's doing well…… I'd like to say that, anyway……{#ch27_2_086}"
    $ show_sprites("サイト_悲しみ")
    voice "ch27.2_s_040"
    s "We can't find a single clue to get her memories back.{#ch27_2_087}"
    $ show_sprites("テクスト_悲しみ")
    voice "ch27.2_tex_006"
    tex "I see. That must be rough. I wish there'd been even a little progress.{#ch27_2_088}"
    $ show_sprites("サイト_平常")
    voice "ch27.2_s_041"
    s "You really are a good guy, you know.{#ch27_2_089}"
    $ show_sprites("テクスト_平常")
    voice "ch27.2_tex_007"
    tex "Give me a break. Worrying about the lady is only natural for a man, isn't it?{#ch27_2_090}"
    $ show_sprites("サイト hide")
    # L2828: SET デルフリンガー only has 出 — last known state restored (judgment call, see report)
    $ show_sprites("デルフリンガー_基本服_平常_poseA_right")
    voice "ch27.2_df_012"
    df "But if the penguin fellow came all this way, there's something you want to talk about, right?{#ch27_2_091}"
    $ show_sprites("デルフリンガー hide")
    $ show_sprites("サイト_right")
    voice "ch27.2_s_042"
    s "What's this about, then?{#ch27_2_092}"
    voice "ch27.2_tex_008"
    tex "It's about Master, actually.{#ch27_2_093}"
    $ show_sprites("サイト_怒り")
    voice "ch27.2_s_043"
    s "Did something happen?{#ch27_2_094}"
    $ show_sprites("テクスト_呆れ")
    voice "ch27.2_tex_009"
    tex "Master's been acting a little strange. Lately, once night falls, he just disappears without telling anyone.{#ch27_2_095}"
    $ show_sprites("サイト hide")
    $ show_sprites("デルフリンガー_右")
    voice "ch27.2_df_013"
    df "Hasn't that been going on for a while now?{#ch27_2_096}"
    $ show_sprites("テクスト_悲しみ")
    voice "ch27.2_tex_010"
    tex "I should probably say he's started avoiding me outright.{#ch27_2_097}"
    voice "ch27.2_tex_011"
    tex "I think he's in the library, but I can't find him anywhere.{#ch27_2_098}"
    $ show_sprites("デルフリンガー hide")
    $ show_sprites("サイト_悲しみ_right")
    voice "ch27.2_s_044"
    s "That makes it even more suspicious.{#ch27_2_099}"
    $ show_sprites("サイト hide")
    $ show_sprites("デルフリンガー_右")
    voice "ch27.2_df_014"
    df "But the whole book business is over and done with, isn't it?{#ch27_2_100}"
    $ show_sprites("テクスト_呆れ")
    voice "ch27.2_tex_012"
    tex "And yet her memories still haven't returned.{#ch27_2_101}"
    $ show_sprites("デルフリンガー hide")
    $ show_sprites("サイト_呆れ_right")
    voice "ch27.2_s_045"
    s "What do you mean?{#ch27_2_102}"
    voice "ch27.2_tex_013"
    tex "This is just a guess, mind you. But maybe part of Louise-kun's heart is still trapped inside that book.{#ch27_2_103}"
    voice "ch27.2_s_046"
    s "So that's why her memories won't come back?{#ch27_2_104}"
    voice "ch27.2_tex_014"
    tex "It's only a guess, like I said. Even if I pressed Master on it now, I doubt I'd get an answer.{#ch27_2_105}"
    $ show_sprites("サイト_怒り")
    voice "ch27.2_s_047"
    s "Damn it, what is Rivel thinking?{#ch27_2_106}"
    voice "ch27.2_tex_015"
    tex "I don't know. But there's going to be another upheaval. That much I'm sure of.{#ch27_2_107}"
    $ show_sprites("サイト_平常")
    voice "ch27.2_s_048"
    s "So you came to tell me that…… Thanks for coming all this way.{#ch27_2_108}"
    $ show_sprites("テクスト_笑い")
    voice "ch27.2_tex_016"
    tex "Think nothing of it. It's a promise between men.{#ch27_2_109}"
    voice "ch27.2_s_049"
    s "I don't know what's going to happen, but this time I'll protect Louise.{#ch27_2_110}"
    $ show_sprites("サイト hide")
    $ show_sprites("デルフリンガー_笑い_right")
    voice "ch27.2_df_015"
    df "Oh! That's my partner. Now that's a real man.{#ch27_2_111}"
    $ show_sprites("テクスト_平常")
    voice "ch27.2_tex_017"
    tex "That's all my business here. Well then, I'll be going.{#ch27_2_112}"
    $ show_sprites("デルフリンガー hide")
    $ show_sprites("サイト_笑い_right")
    voice "ch27.2_s_050"
    s "Ah, thank you.{#ch27_2_113}"
    $ fade_fx("flblack", hide=True)
    $ show_sprites(None)
    # [EVENT_CG BGA30C] PROVISIONAL: scene-end CG (L3081)
    $ dissolve_fx("BGA30C", type="cg")
    th "Something's going to happen…… Though if I had my way, nothing would happen at all……{#ch27_2_t018}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    # begintrans/hideall/endtrans (crossfade) + GOTO st08a_05.ks — not ported; next part handles scene 0297
    jump ch27_3
