# RENPY_GAME/game/chapters/5/script-ch5_4.rpy
# Part 5_4: canonical JA source chapter_05_scenes0046-0057.txt lines 1406-1915
# inclusive (end of scene 0054, scenes 0055-0057). 125 utterances / 119 voices.
# EN base written from JA; JA/RU pairs in tl/. Exact arguments: events_full scenes
# 0054-0057 (events 5063-6800). Overlay K=56..58 (prev max=55).
# BG/CG/SPRITE/BGM/SE/LAYER/VIBRATE: no proven id->asset mapping -> PROVISIONAL,
# not ported (see WORKFLOW/reports/ch5/4.md); title cards only.
# End of chapter -> jump project_entry (PROVISIONAL, pending project decision).

# events_full 5063: label *sel1_3 (JA 1406+) — third branch of scene 0054
label ch5_4:

    voice "ch5.s_164"
    s "Well then, Louise, hang in there. I'm going to wander around outside for a bit.{#ch5_4_n001}"
    # JA 1409 / events_full 5075-5077: f.like_riz-=10 (clamp 0)
    $ update_sympathy(-10, char_key="louise")
    # JA 1410 / events_full 5079: ツンデレパラメータ -80 — tundere scale added ($ tndl)
    $ show_sprites(("ルイズ ポーズＡ 呆れ",))
    $ tndl(-80)
    voice "ch5.l_178"
    l "Hey, are you planning to run out on me!?{#ch5_4_n002}"
    voice "ch5.s_165"
    s "I'm not running. I'm a dog, so there's not much I can do, right?{#ch5_4_n003}"
    $ show_sprites(("ルイズ 怒り",))
    voice "ch5.l_179"
    l "Don't talk nonsense and get to work.{#ch5_4_n004}"
    voice "ch5.s_166"
    s "Ow! Stop pulling my ear!{#ch5_4_n005}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_180"
    l "Just think of something and help, would you?{#ch5_4_n006}"
    voice "ch5.s_167"
    s "All right, all right. You just want me to help, right!{#ch5_4_n007}"

    # events_full 5010/5062: branch 1-2 goto *sel_join; branch 3 falls through
    jump ch5_4_54_join

# events_full 5144: label *sel_join (JA 1425)
label ch5_4_54_join:

    $ show_sprites(("アンリエッタ 平常 ポーズＡ",))
    voice "ch5.h_008"
    h "Thank you, Louise — and you too, familiar.{#ch5_4_n008}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_181"
    l "Henrietta, there's no need to thank someone like him.{#ch5_4_n009}"
    voice "ch5.l_182"
    l "Saito is my familiar, so of course he obeys his master.{#ch5_4_n010}"
    $ show_sprites(("アンリエッタ 平常 ポーズＢ",))
    voice "ch5.h_009"
    h "Shall we get started, then?{#ch5_4_n011}"
    th "　・　・　・{#ch5_4_n012}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 平常 ポーズＢ 魔法少女",))
    $ show_sprites(("アンリエッタ 学生服 平常 ポーズＡ",))
    voice "ch5.l_183"
    l "Whew. Finally done.{#ch5_4_n013}"
    $ show_sprites(("アンリエッタ 学生服 ポーズＢ 笑い",))
    voice "ch5.h_010"
    h "Thanks, Louise. You saved me.{#ch5_4_n014}"
    $ show_sprites(("ルイズ 照れ",))
    voice "ch5.l_184"
    l "Not at all! I'm just glad I could be of help to you, Henrietta.{#ch5_4_n015}"
    voice "ch5.s_168"
    s "Even though you're only doing it because you'd be cursed if you didn't.{#ch5_4_n016}"
    $ show_sprites(("ルイズ ポーズＡ 怒り",))
    voice "ch5.l_185"
    l "Shut up. Say that again and I'll knock you flying.{#ch5_4_n017}"
    voice "ch5.s_169"
    s "Yeah, yeah.{#ch5_4_n018}"
    voice "ch5.s_170"
    s "Still, it looks like I was just helping with the paperwork, doesn't it?{#ch5_4_n019}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_186"
    l "What else would you do with a financial report? You just write it and help.{#ch5_4_n020}"
    voice "ch5.s_171"
    s "N-No, I mean… like, using magic or something.{#ch5_4_n021}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_187"
    l "Excuse me?{#ch5_4_n022}"
    voice "ch5.s_172"
    s "Ah, never mind! Look, there must still be lots of people in trouble in the city.{#ch5_4_n023}"
    $ show_sprites(("ルイズ ポーズＡ",))
    voice "ch5.l_188"
    l "Before that, I've got a punishment for you.{#ch5_4_n024}"
    voice "ch5.s_173"
    s "Eeeek!{#ch5_4_n025}"
    $ show_sprites(("アンリエッタ ポーズＢ 笑い",))
    voice "ch5.h_011"
    h "Heh, you two are as close as ever.{#ch5_4_n026}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ",))
    voice "ch5.l_189"
    l "Ah, I'm sorry you had to see that. Well then, goodbye.{#ch5_4_n027}"
    $ show_sprites(("アンリエッタ ポーズＡ 笑い",))
    voice "ch5.h_012"
    h "Yes. Keep up the good work.{#ch5_4_n028}"
    $ show_sprites(("ルイズ ポーズＢ 笑い",))
    voice "ch5.l_190"
    l "Yes, thank you! H-Hey, Saito, wait up!{#ch5_4_n029}"

    # S9: scene 0054 is the M00 移動 destination. As a side trip its MAPDEST
    # move() returns to BK2B_03 (scene 0049); the basic line continues normally.
    if ch5_move_chosen is not None:
        $ ch5_move_chosen = None
        return
    # events_full 5419: MAPDEST move -> scene 0055 (BK2B_01.ks, JA 1503)
    jump ch5_4_s55

# JA 1503 / events_full 5420-5427: scene 0055, title card
label ch5_4_s55:

    call overlay_screen("title", "The Magical Girl Is Very Busy{#ch5_4_s55}") from _call_overlay_screen_56
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgmb12")
    $ show_sprites(("ティファニア 学生服 ポーズＢ 悲しみ",))
    voice "ch5.tf_001"
    tf "Oh dear. What should I do?{#ch5_4_n030}"
    th "Hm? What I saw over there was… a chest!? No — it's Tiffania, isn't it!{#ch5_4_n031}"
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    stop sound
    $ hit_fx()
    voice "ch5.s_174"
    s "Ow!{#ch5_4_n032}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ ポーズＡ 魔法少女 疑念",))
    voice "ch5.l_191"
    l "You just thought something incredibly rude, didn't you?{#ch5_4_n033}"
    voice "ch5.s_175"
    s "No, I didn't! I saw a big chest— no, I just spotted someone in trouble!{#ch5_4_n034}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_192"
    l "Hmm. I'll let you get away with that.{#ch5_4_n035}"
    # JA 1537 / events_full 5526-5528: f.like_tef+=20 (clamp 255)
    $ update_sympathy(20, char_key="tiffania")
    $ show_sprites(None)
    $ show_sprites(("ルイズ",))
    $ show_sprites(("ティファニア 学生服 平常 ポーズＡ",))
    voice "ch5.tf_002"
    tf "Oh? Louise and Saito. Hello.{#ch5_4_n036}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_193"
    l "Hello, Tiffania. You look like you're in trouble.{#ch5_4_n037}"
    $ show_sprites(("ティファニア 悲しみ",))
    voice "ch5.tf_003"
    tf "Yes. I went shopping, and I ended up buying far too much….{#ch5_4_n038}"
    voice "ch5.s_176"
    s "Shopping? You mean those boxes at your feet? One, two, three, four… there are twenty of them!?{#ch5_4_n039}"
    $ show_sprites(("ティファニア ポーズＢ 悲しみ",))
    voice "ch5.tf_004"
    tf "That's right. I don't go into town very often, so I thought I'd buy everything at once….{#ch5_4_n040}"
    voice "ch5.s_177"
    s "I know that feeling. It's so easy to buy too much.{#ch5_4_n041}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_194"
    l "But carrying this many is going to be hard. We have to help.{#ch5_4_n042}"

    # JA 1560-1562 / events_full 5610-5613: seladd x3 + select
    $ choice_result = None
    menu:
        "I'll help{#ch5_4_c01}":
            $ choice_result = "ch5_4_55_help"
        "Louise, let's help her{#ch5_4_c02}":
            $ choice_result = "ch5_4_55_louise"
        "It's her own fault{#ch5_4_c03}":
            $ choice_result = "ch5_4_55_consequence"
    if choice_result == "ch5_4_55_help":
        jump ch5_4_55_help
    if choice_result == "ch5_4_55_louise":
        jump ch5_4_55_louise
    if choice_result == "ch5_4_55_consequence":
        jump ch5_4_55_consequence
    jump ch5_4_55_help

# events_full 5614: label *sel1_1 (shopping — I help)
label ch5_4_55_help:

    voice "ch5.s_178"
    s "I'll help. I can't let such a cute girl carry all this by herself.{#ch5_4_n043}"
    # JA 1567 / events_full 5628-5630: f.like_tef+=10 (clamp 255)
    $ update_sympathy(10, char_key="tiffania")
    # JA 1568 / events_full 5632: ツンデレパラメータ -80 — tundere scale added ($ tndl)
    $ show_sprites(("ティファニア 笑い",))
    $ tndl(-80)
    voice "ch5.tf_005"
    tf "Thank you, Saito! You're so kind.{#ch5_4_n044}"
    voice "ch5.s_179"
    s "Nah, it's nothing.{#ch5_4_n045}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_195"
    l "Hey, you're a dog, aren't you? There's no way you could carry that much.{#ch5_4_n046}"
    voice "ch5.s_180"
    s "…Ah. That's right.{#ch5_4_n047}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_196"
    l "Fine. I'll carry some too.{#ch5_4_n048}"
    # events_full 5683: goto *sel_join
    jump ch5_4_55_join

# events_full 5684: label *sel1_2 (Louise, help her)
label ch5_4_55_louise:

    voice "ch5.s_181"
    s "Louise, let me help. I'll carry some of it myself.{#ch5_4_n049}"
    # JA 1583 / events_full 5696-5698: f.like_riz+=10 (clamp 255)
    $ update_sympathy(10, char_key="louise")
    # JA 1584 / events_full 5700: ツンデレパラメータ 80 — tundere scale added ($ tndl)
    $ show_sprites(("ルイズ ポーズＢ 笑い",))
    $ tndl(80)
    voice "ch5.l_197"
    l "Thanks, Saito. In that case, I'll help carry the bags.{#ch5_4_n050}"
    # events_full 5715: goto *sel_join
    jump ch5_4_55_join

# events_full 5716: label *sel1_3 (consequences) — falls through to *sel_join
label ch5_4_55_consequence:

    voice "ch5.s_182"
    s "But it's Tiffania's own fault for buying more than she can carry.{#ch5_4_n051}"
    # JA 1592 / events_full 5728-5730: f.like_tef-=10 (clamp 0)
    $ update_sympathy(-10, char_key="tiffania")
    $ show_sprites(("ティファニア ポーズＡ 悲しみ",))
    voice "ch5.tf_006"
    tf "You're right. I'm sorry….{#ch5_4_n052}"
    # JA 1596 / events_full 5743-5745: f.like_riz-=10 (clamp 0)
    $ update_sympathy(-10, char_key="louise")
    # JA 1597 / events_full 5747: ツンデレパラメータ -80 — tundere scale added ($ tndl)
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    $ tndl(-80)
    voice "ch5.l_198"
    l "Hey, Saito! What do you mean, making a girl cry?{#ch5_4_n053}"
    voice "ch5.s_183"
    s "Ah, no, I didn't mean it that way….{#ch5_4_n054}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_199"
    l "Honestly… Come on, don't cry. I'll help you.{#ch5_4_n055}"

# events_full 5783: label *sel_join
label ch5_4_55_join:

    $ show_sprites(("ティファニア ポーズＡ 笑い",))
    voice "ch5.tf_007"
    tf "Thank you, Louise!{#ch5_4_n056}"
    $ show_sprites(("ルイズ 照れ ポーズＢ",))
    voice "ch5.l_200"
    l "I-It's not like I did it for thanks. Here, Saito, you take some too.{#ch5_4_n057}"
    voice "ch5.s_184"
    s "Sure. Put it on my back.{#ch5_4_n058}"
    th "　・　・　・{#ch5_4_n059}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    $ show_sprites(("ティファニア 学生服 平常 ポーズＢ",))
    voice "ch5.tf_008"
    tf "Now I can carry these home. Thank you so much.{#ch5_4_n060}"
    $ show_sprites(("ティファニア ポーズＡ 笑い",))
    voice "ch5.tf_009"
    tf "If I ever stock up like this again, please help me, all right?{#ch5_4_n061}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_201"
    l "Hey, you shouldn't stock up like that at all.{#ch5_4_n062}"
    $ show_sprites(("ティファニア 平常 ポーズＢ",))
    voice "ch5.tf_010"
    tf "Would it be better if I didn't?{#ch5_4_n063}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_202"
    l "Ugh, whatever. Do as you like.{#ch5_4_n064}"
    th "But Louise, all you did was hold it in your hand. It looked like you were only pretending to help….{#ch5_4_n065}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_203"
    l "Saito, what are you doing? I'm leaving without you, you know.{#ch5_4_n066}"
    voice "ch5.s_185"
    s "Hey, don't leave me behind!{#ch5_4_n067}"

    # events_full 5965: MAPDEST move -> scene 0056 (BK2B_M02.ks, JA 1664)
    # This is the real target of 5_2's ch5_2_map_02 (in front of the school).
    jump ch5_4_map_02

# JA 1664 / events_full 5966-5973: scene 0056, title card (5_2 M02 target)
label ch5_4_map_02:

    call overlay_screen("title", "The Magical Girl Is Very Busy{#ch5_4_s56}") from _call_overlay_screen_57
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgmb13")
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.l_204"
    l "We came here on a whim, but it looks like nobody's around after all.{#ch5_4_n068}"
    voice "ch5.s_186"
    s "Well, it's Sunday. Of course nobody's here.{#ch5_4_n069}"
    voice "ch5.il_016"
    il "…Squeak, squeak.{#ch5_4_n070}"
    $ show_sprites(("ルイズ ポーズＢ",))
    voice "ch5.l_205"
    l "Hm? Did I just hear something?{#ch5_4_n071}"
    voice "ch5.s_187"
    s "I heard it too. It's over there — let's go check.{#ch5_4_n072}"
    $ fade_fx("flblack")
    $ show_sprites(("シルフィード 学生服 ポーズＡ 悲しみ",))
    voice "ch5.il_017"
    il "Oh no. This is hopeless. It just won't finish.{#ch5_4_n073}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード",))
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.l_206"
    l "There's someone in trouble!{#ch5_4_n074}"
    # JA 1702 / events_full 6079-6081: f.like_syl+=20 (clamp 255)
    $ update_sympathy(20, char_key="sylphid")
    $ show_sprites(("シルフィード 平常 ポーズＢ",))
    voice "ch5.il_018"
    il "Ah, Louise and Saito! What are you doing here?{#ch5_4_n075}"
    voice "ch5.s_188"
    s "Irukukuu!? What are you doing here yourself?{#ch5_4_n076}"
    $ show_sprites(("シルフィード 悲しみ",))
    voice "ch5.il_019"
    il "I need someone to listen! Squeak.{#ch5_4_n077}"
    $ show_sprites(("シルフィード ポーズＡ",))
    voice "ch5.il_020"
    il "My grades are terrible, so my big sister called me in for extra lessons on Sunday.{#ch5_4_n078}"
    voice "ch5.il_021"
    il "She said I can't go home until I finish this homework…. But I don't understand any of it, so I can't leave.{#ch5_4_n079}"
    $ show_sprites(("シルフィード 怒り ポーズＢ",))
    voice "ch5.il_022"
    il "It's not like I need to study anyway…. And I'm starving!!{#ch5_4_n080}"
    voice "ch5.s_189"
    s "I see. So that's why you're in trouble.{#ch5_4_n081}"
    $ show_sprites(("ルイズ ポーズＢ 魔法少女",))
    voice "ch5.l_207"
    l "Studying, is it? Well, I suppose I can help.{#ch5_4_n082}"

    # JA 1726-1728 / events_full 6171-6174: seladd x3 + select
    $ choice_result = None
    menu:
        "I'll help too{#ch5_4_c04}":
            $ choice_result = "ch5_4_56_help"
        "Can Louise even study?{#ch5_4_c05}":
            $ choice_result = "ch5_4_56_doubt"
        "It's not helping Irukukuu{#ch5_4_c06}":
            $ choice_result = "ch5_4_56_nohelp"
    if choice_result == "ch5_4_56_help":
        jump ch5_4_56_help
    if choice_result == "ch5_4_56_doubt":
        jump ch5_4_56_doubt
    if choice_result == "ch5_4_56_nohelp":
        jump ch5_4_56_nohelp
    jump ch5_4_56_help

# events_full 6175: label *sel1_1 (I help too)
label ch5_4_56_help:

    voice "ch5.s_190"
    s "I'll help too. Though I don't know if I'll be any use at it.{#ch5_4_n083}"
    # JA 1732 / events_full 6187-6189: f.like_syl+=10 (clamp 255)
    $ update_sympathy(10, char_key="sylphid")
    # JA 1733 / events_full 6191: ツンデレパラメータ -80 — tundere scale added ($ tndl)
    $ show_sprites(("ルイズ ポーズＡ 魔法少女",))
    $ tndl(-80)
    voice "ch5.l_208"
    l "Fine by me. I can handle homework this easy on my own.{#ch5_4_n084}"
    voice "ch5.l_209"
    l "Still, that won't help her. I'll stay right beside you and teach you.{#ch5_4_n085}"
    # events_full 6216: goto *sel_join
    jump ch5_4_56_join

# events_full 6217: label *sel1_2 (can Louise study?)
label ch5_4_56_doubt:

    voice "ch5.s_191"
    s "Louise, can you even study?{#ch5_4_n086}"
    # JA 1742 / events_full 6227-6229: f.like_riz-=10 (clamp 0)
    $ update_sympathy(-10, char_key="louise")
    # JA 1743 / events_full 6231: ツンデレパラメータ -80 — tundere scale added ($ tndl)
    $ show_sprites(("ルイズ 呆れ ポーズＢ 魔法少女",))
    $ tndl(-80)
    voice "ch5.l_210"
    l "How rude. This much is no problem at all.{#ch5_4_n087}"
    $ show_sprites(("シルフィード 平常",))
    voice "ch5.il_023"
    il "Hey, Louise. I don't get this part.{#ch5_4_n088}"
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.l_211"
    l "Hmph, this is nothing. Just move the X over to the left… See? Like this.{#ch5_4_n089}"
    $ show_sprites(("シルフィード 笑い",))
    voice "ch5.il_024"
    il "Oh! That's so easy to understand!{#ch5_4_n090}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ 魔法少女",))
    voice "ch5.l_212"
    l "Honestly, you should pay attention in class. I'll teach you the rest too.{#ch5_4_n091}"
    $ show_sprites(("シルフィード 平常",))
    voice "ch5.il_025"
    il "Okay, I will.{#ch5_4_n092}"
    # events_full 6299: goto *sel_join
    jump ch5_4_56_join

# events_full 6300: label *sel1_3 (not helping Irukukuu) — falls through
label ch5_4_56_nohelp:

    voice "ch5.s_192"
    s "Louise, this is going too far. It's not helping Irukukuu.{#ch5_4_n093}"
    # JA 1765 / events_full 6312-6314: f.like_syl-=10 (clamp 0)
    $ update_sympathy(-10, char_key="sylphid")
    # JA 1766 / events_full 6316: ツンデレパラメータ 80 — tundere scale added ($ tndl)
    $ show_sprites(("シルフィード 悲しみ",))
    $ tndl(80)
    voice "ch5.il_026"
    il "Ehh, no way! At this rate I'll never get to go home!{#ch5_4_n094}"
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.l_213"
    l "True. But if nobody teaches her, that's a problem too.{#ch5_4_n095}"
    $ show_sprites(("ルイズ 平常 ポーズＢ 魔法少女",))
    voice "ch5.l_214"
    l "I'll teach you, so work it out yourself. That's fair, isn't it?{#ch5_4_n096}"
    $ show_sprites(("シルフィード 平常",))
    voice "ch5.il_027"
    il "Got it. Squeak.{#ch5_4_n097}"

# events_full 6366: label *sel_join
label ch5_4_56_join:

    th "　・　・　・{#ch5_4_n098}"
    $ fade_fx("flblack")
    $ show_sprites(("シルフィード 学生服 平常 ポーズＡ",))
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.l_215"
    l "There. That's the last of it.{#ch5_4_n099}"
    $ show_sprites(("シルフィード 照れ ポーズＢ",))
    voice "ch5.il_028"
    il "Phew, thank goodness. But I studied so much my head is spinning….{#ch5_4_n100}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_216"
    l "Whew… I'm worn out from teaching too. Well, see you.{#ch5_4_n101}"
    $ show_sprites(("シルフィード ポーズＡ 笑い",))
    voice "ch5.il_029"
    il "Okay. Bye-bye.{#ch5_4_n102}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.s_193"
    s "Amazing. How did you manage to teach every subject?{#ch5_4_n103}"
    $ show_sprites(("ルイズ ポーズＢ",))
    voice "ch5.l_217"
    l "Well… I do pay attention in class, you know.{#ch5_4_n104}"
    voice "ch5.s_194"
    s "But you didn't use magic or anything, did you?{#ch5_4_n105}"
    $ show_sprites(("ルイズ 怒り",))
    voice "ch5.l_218"
    l "What? Did you say something?{#ch5_4_n106}"
    voice "ch5.s_195"
    s "Ah, no. I said nothing.{#ch5_4_n107}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_219"
    l "Well, Irukukuu's gone home. Let's move on!{#ch5_4_n108}"

    # S9: scene 0056 is the M02 移動 destination. As a side trip its MAPDEST
    # move() returns to BK2B_03 (scene 0049); the basic line continues normally.
    if ch5_move_chosen is not None:
        $ ch5_move_chosen = None
        return
    # events_full 6546: MAPDEST move -> scene 0057 (BK2B_M03.ks, JA 1841)
    # This is the real target of 5_2's ch5_2_map_03 (in front of the station).
    jump ch5_4_map_03

# JA 1841 / events_full 6547-6554: scene 0057, title card (5_2 M03 target)
label ch5_4_map_03:

    call overlay_screen("title", "The Magical Girl Is Very Busy{#ch5_4_s57}") from _call_overlay_screen_58
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgm04")
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.l_220"
    l "There doesn't seem to be anyone in trouble here.{#ch5_4_n109}"
    voice "ch5.s_196"
    s "I'm the one in trouble, being a dog.{#ch5_4_n110}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_221"
    l "What exactly is troubling you?{#ch5_4_n111}"

    # JA 1859-1861 / events_full 6597-6600: seladd x3 + select
    $ choice_result = None
    menu:
        "Walking on four legs{#ch5_4_c07}":
            $ choice_result = "ch5_4_57_walk"
        "My eyes are low to the ground{#ch5_4_c08}":
            $ choice_result = "ch5_4_57_sight"
        "My body is small{#ch5_4_c09}":
            $ choice_result = "ch5_4_57_small"
    if choice_result == "ch5_4_57_walk":
        jump ch5_4_57_walk
    if choice_result == "ch5_4_57_sight":
        jump ch5_4_57_sight
    if choice_result == "ch5_4_57_small":
        jump ch5_4_57_small
    jump ch5_4_57_walk

# events_full 6601: label *sel1_1 (walking on four legs)
label ch5_4_57_walk:

    voice "ch5.s_197"
    s "Walking on four legs takes some getting used to, you know….{#ch5_4_n112}"
    $ show_sprites(("ルイズ ポーズＡ 悲しみ",))
    voice "ch5.l_222"
    l "You're a dog, so that hardly applies to you.{#ch5_4_n113}"
    # events_full 6621: goto *sel_join
    jump ch5_4_57_join

# events_full 6622: label *sel1_2 (low gaze)
label ch5_4_57_sight:

    voice "ch5.s_198"
    s "Or the fact that my eyes are low to the ground. I mean, from down there you can see up under skirts….{#ch5_4_n114}"
    # JA 1871 / events_full 6636-6638: f.like_riz-=10 (clamp 0)
    $ update_sympathy(-10, char_key="louise")
    # JA 1872 / events_full 6640: ツンデレパラメータ -80 — tundere scale added ($ tndl)
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    $ tndl(-80)
    voice "ch5.l_223"
    l "What!? You stupid dog!!{#ch5_4_n115}"
    stop sound
    $ hit_fx()
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    voice "ch5.s_199"
    s "N-No, I didn't see anything!{#ch5_4_n116}"
    $ show_sprites(("ルイズ ポーズＡ",))
    voice "ch5.l_224"
    l "Don't talk back! Just looking at your master like that is a problem!{#ch5_4_n117}"
    # events_full 6687: goto *sel_join
    jump ch5_4_57_join

# events_full 6688: label *sel1_3 (small body) — falls through
label ch5_4_57_small:

    voice "ch5.s_200"
    s "Being small is inconvenient, you know.{#ch5_4_n118}"
    $ show_sprites(("ルイズ ポーズＢ",))
    voice "ch5.l_225"
    l "So what? Small is cute.{#ch5_4_n119}"
    voice "ch5.s_201"
    s "Hey. I'm your familiar, remember? What use am I in an emergency?{#ch5_4_n120}"
    # JA 1894 / events_full 6721-6723: f.like_riz+=10 (clamp 255)
    $ update_sympathy(10, char_key="louise")
    # JA 1895 / events_full 6725: ツンデレパラメータ 80 — tundere scale added ($ tndl)
    $ show_sprites(("ルイズ 照れ ポーズＡ",))
    $ tndl(80)
    voice "ch5.l_226"
    l "Saito…. I-It's not as if you're useless the way you are now.{#ch5_4_n121}"
    voice "ch5.s_202"
    s "Really? Then I'm glad.{#ch5_4_n122}"

# events_full 6750: label *sel_join; events_full 6800 MAPDEST move -> chapter end
label ch5_4_57_join:

    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_227"
    l "If there's nobody in trouble, there's nothing to be done. Let's try elsewhere.{#ch5_4_n123}"
    voice "ch5.s_203"
    s "Yes, yes….{#ch5_4_n124}"
    th "After all, I'm still a dog.{#ch5_4_n125}"

    # JA 1907-1915: SE stop, BGM stop=2000, blackbase flblack.
    $ fade_fx("flblack")
    stop music fadeout 2.0
    # S9: scene 0057 is the M03 移動 destination. As a side trip its MAPDEST
    # move() returns to BK2B_03 (scene 0049); the basic line continues normally.
    if ch5_move_chosen is not None:
        $ ch5_move_chosen = None
        return
    # Etalon: end of chapter 5 -> next chapter.
    jump ch6

# Конец главы: переход к следующей главе. Реальный `label ch6:` живёт в
# RENPY_GAME/game/chapters/6/script-ch6_1.rpy (временная точка входа до порта).
