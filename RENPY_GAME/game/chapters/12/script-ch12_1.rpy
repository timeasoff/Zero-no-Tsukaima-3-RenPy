# RENPY_GAME/game/chapters/12/script-ch12_1.rpy
# Part 12_1: canonical JA source chapter_12_scenes0138-0151.txt lines 1-578
# (scenes 0138-0142, 98 voices). EN base from JA; JA/RU pairs live in tl/.
# Overlay K=138..142. End of part: jump ch12_2 (stub explicitly marked).
# PROVISIONAL: sprite tags from source [SPRITE] flags, symbolic BGM/BG/SE names;
# no invented tK. 【移動】 targets are real scene labels in later parts.
default ch12_move_state = None

label ch12:

label scene0138_ch12_1:
    call overlay_screen("title", "The Moon's Blood and the Castle{#ch12_1_s001}") from _call_overlay_screen_138
    $ fade_fx("flblack", new_music="bgmb08")
    $ show_sprites("ティファニア スーツ ポーズＢ 悲しみ")
    $ show_sprites("エレオノール スーツ 平常 ポーズＢ")
    play sound seb29  # PROVISIONAL: JA SE seb29
    $ update_sympathy(10, char_key="tiffania")
    voice "ch12_tf_001"
    tf "Ah… It's dark, isn't it…{#ch12_1_n001}"
    $ update_sympathy(5, char_key="eleonore")
    voice "ch12_e_001"
    e "It's night, so of course it is.{#ch12_1_n002}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ スーツ ポーズＡ 悲しみ")
    voice "ch12_g_001"
    g "It's eerie… Why do I feel so terribly uneasy?{#ch12_1_n003}"
    $ show_sprites("ギーシュ ポーズＢ")
    voice "ch12_g_002"
    g "Ah, is there no lovely woman to steady my trembling heart…?{#ch12_1_n004}"
    $ show_sprites(None)
    $ show_sprites("ティファニア ポーズＡ 疑念")
    voice "ch12_tf_002"
    tf "…{#ch12_1_n005}"
    $ show_sprites(None)
    $ show_sprites("キュルケ スーツ ポーズＢ 笑い")
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")
    voice "ch12_k_001"
    k "Ahh, Darling, it's dark and scary~. Why don't we find somewhere nearby and spend the night together until morning?{#ch12_1_n006}"
    voice "ch12_s_001"
    s "N-No, Kirche, don't!{#ch12_1_n007}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ")
    voice "ch12_g_003"
    g "No, it's fine. You aren't in this world. That's what's driving me mad.{#ch12_1_n008}"
    $ show_sprites("ギーシュ 平常")
    voice "ch12_g_004"
    g "Ah, after all, you're the only one for me, beautiful Montmorency!{#ch12_1_n009}"
    $ show_sprites("ギーシュ 照れ")
    voice "ch12_g_005"
    g "Once this journey is over, I swear my eternal love to you!{#ch12_1_n010}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 怒り ポーズＢ")
    voice "ch12_e_002"
    e "Everyone, please be quiet. We're nearly at our destination.{#ch12_1_n011}"
    $ show_sprites("エレオノール ポーズＡ 怒り")
    voice "ch12_e_003"
    e "And you, Mademoiselle Zerbst! Show a little more gravity, won't you!{#ch12_1_n012}"
    $ show_sprites(None)
    $ show_sprites("エレオノール")
    $ show_sprites("キュルケ ポーズＡ 笑い")
    voice "ch12_k_002"
    k "Yeees~.{#ch12_1_n013}"
    $ show_sprites("エレオノール 呆れ ポーズＢ")
    voice "ch12_e_004"
    e "Honestly, none of you understand how serious this is.{#ch12_1_n014}"
    $ show_sprites(None)
    $ show_sprites("サイト 平常 ポーズＢ")
    th "The five of us who'd been pulled into this book were, for some reason, walking this road as hunters.{#ch12_1_t001}"
    th "What we hunted was a creature of the night, a dreadful monster lurking in the dark—a vampire.{#ch12_1_t002}"
    $ show_sprites("サイト ポーズＡ")
    th "We'd come because we'd heard a vampire lived in the old castle deep in these mountains up ahead.{#ch12_1_t003}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch12_s_002"
    s "Tiffa, how are you holding up?{#ch12_1_n015}"
    $ show_sprites(None)
    $ show_sprites("ティファニア ポーズＢ 悲しみ")
    $ show_sprites("サイト")
    voice "ch12_tf_003"
    tf "So far, I don't sense anything…{#ch12_1_n016}"
    $ show_sprites(None)
    $ show_sprites("キュルケ 呆れ ポーズＢ")
    $ show_sprites("エレオノール 平常 ポーズＡ")
    voice "ch12_k_003"
    k "You're really telling me there's a vampire out here in the middle of nowhere?{#ch12_1_n017}"
    voice "ch12_e_005"
    e "That's what we're going to find out.{#ch12_1_n018}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ 平常 ポーズＢ")
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch12_s_003"
    s "What kind of vampire is it, according to the rumors?{#ch12_1_n019}"
    voice "ch12_g_006"
    g "Well, you see…{#ch12_1_n020}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

label scene0139_ch12_1:
    call overlay_screen("title", "The Moon's Blood and the Castle{#ch12_1_s002}") from _call_overlay_screen_139
    $ fade_fx("flblack", new_music="bgmb24")
    $ show_sprites("ギーシュ スーツ 平常 ポーズＡ")
    voice "ch12_g_007"
    g "Long ago, there was a mighty kingdom in these parts.{#ch12_1_n021}"
    voice "ch12_g_008"
    g "The castle we're heading for was the seat of power where the conqueror who subdued the surrounding lands lived with his descendants.{#ch12_1_n022}"
    $ show_sprites("ギーシュ ポーズＢ 悲しみ")
    voice "ch12_g_009"
    g "But—history shifts. The mighty kingdom weakened before long, and new powers rose all around it…{#ch12_1_n023}"
    voice "ch12_g_010"
    g "And just as its ancestors had once done to others, it began to be squeezed by those very neighbors.{#ch12_1_n024}"
    $ show_sprites("ギーシュ ポーズＡ")
    voice "ch12_g_011"
    g "The pressure grew year by year, until the kingdom itself was driven to the brink…{#ch12_1_n025}"
    voice "ch12_g_012"
    g "Then the king of the time prayed and prayed. But he wasn't simply praying. And he wasn't praying to God.{#ch12_1_n026}"
    $ show_sprites("ギーシュ 呆れ ポーズＢ")
    voice "ch12_g_013"
    g "The one he prayed to was… a demon.{#ch12_1_n027}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ")
    $ show_sprites("サイト スーツ 呆れ ポーズＢ")
    voice "ch12_s_004"
    s "A demon!?{#ch12_1_n028}"
    $ show_sprites("ギーシュ ポーズＡ")
    voice "ch12_g_014"
    g "Aye, a demon. Ready to sell his soul, the king went on praying fervently.{#ch12_1_n029}"
    $ show_sprites("ティファニア スーツ ポーズＡ 呆れ")
    voice "ch12_tf_004"
    tf "And then…?{#ch12_1_n030}"
    $ show_sprites("ギーシュ 悲しみ")
    voice "ch12_g_015"
    g "Whether his fervor finally got through… or got through all too well…{#ch12_1_n031}"
    $ show_sprites("エレオノール スーツ ポーズＡ 怒り")
    voice "ch12_e_006"
    e "Stop keeping us in suspense and tell us already!{#ch12_1_n032}"
    $ show_sprites("ギーシュ 平常 ポーズＢ")
    voice "ch12_g_016"
    g "He summoned a real demon.{#ch12_1_n033}"
    $ show_sprites("ティファニア ポーズＢ 悲しみ")
    voice "ch12_tf_005"
    tf "No…!{#ch12_1_n034}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch12_s_005"
    s "Hey, now…{#ch12_1_n035}"
    $ show_sprites("ギーシュ ポーズＡ")
    voice "ch12_g_017"
    g "The king asked the demon he had summoned to protect the kingdom.{#ch12_1_n036}"
    $ show_sprites("ギーシュ 悲しみ")
    voice "ch12_g_018"
    g "But a demon is a demon after all. To grant his wish, it demanded a price.{#ch12_1_n037}"
    $ show_sprites("キュルケ スーツ ポーズＡ 悲しみ")
    voice "ch12_k_004"
    k "Surely not… his own life?{#ch12_1_n038}"
    $ show_sprites("ギーシュ ポーズＢ 悲しみ")
    voice "ch12_g_019"
    g "…You're too naive. That wasn't all.{#ch12_1_n039}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch12_s_006"
    s "Not just his life…?{#ch12_1_n040}"
    voice "ch12_g_020"
    g "The king had a daughter. And the demon did to the princess as well…{#ch12_1_n041}"
    $ show_sprites("ティファニア ポーズＡ 悲しみ")
    voice "ch12_tf_006"
    tf "Her life…!?{#ch12_1_n042}"
    $ show_sprites("ギーシュ ポーズＡ 悲しみ")
    voice "ch12_g_021"
    g "No, that's not it either. The king offered his own life to the demon. And his daughter—his princess—as well…{#ch12_1_n043}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch12_s_007"
    s "You can't mean…!?{#ch12_1_n044}"
    $ show_sprites("ギーシュ 呆れ ポーズＢ")
    voice "ch12_g_022"
    g "Oh, but I do. In exchange for his own life, the king turned his daughter into a vampire.{#ch12_1_n045}"
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＢ 悲しみ")
    $ show_sprites("ティファニア 呆れ ポーズＢ")
    voice "ch12_e_007"
    e "That's…!{#ch12_1_n046}"
    $ show_sprites("ティファニア 怒り")
    voice "ch12_tf_007"
    tf "How awful…!{#ch12_1_n047}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ ポーズＡ 悲しみ")
    voice "ch12_g_023"
    g "His wish was granted. The king died, and the princess became a vampire…{#ch12_1_n048}"
    voice "ch12_g_024"
    g "With the terrible power of a vampire, the invading armies were crushed and annihilated, every last one. A frightful storm of death swept the land…{#ch12_1_n049}"
    $ show_sprites("ギーシュ ポーズＢ 悲しみ")
    voice "ch12_g_025"
    g "That was a hundred years ago.{#ch12_1_n050}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

label scene0140_ch12_1:
    call overlay_screen("title", "The Moon's Blood and the Castle{#ch12_1_s003}") from _call_overlay_screen_140
    $ fade_fx("flblack", new_music="bgm18")
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")
    th "Even for a storybook, that's one awful parent…{#ch12_1_t004}"
    $ show_sprites(None)
    $ show_sprites("キュルケ スーツ ポーズＡ 悲しみ")
    $ show_sprites("エレオノール スーツ 怒り ポーズＢ")
    voice "ch12_k_005"
    k "…What a terrible story.{#ch12_1_n051}"
    voice "ch12_e_008"
    e "If it's a made-up tale, it's in poor taste; if it's true, it's even worse.{#ch12_1_n052}"
    $ show_sprites("ティファニア スーツ ポーズＡ 悲しみ")
    voice "ch12_tf_008"
    tf "Even if he'd only sacrificed himself, but his daughter too…{#ch12_1_n053}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch12_s_008"
    s "So that's the vampire waiting for us in the castle up ahead, is it…?{#ch12_1_n054}"
    $ choice_result = None
    menu:
        "How scary.{#ch12_1_c001}":
            $ choice_result = "c1"
        "I kind of feel sorry for her.{#ch12_1_c002}":
            $ choice_result = "c2"
        "I wonder if it's true.{#ch12_1_c003}":
            $ choice_result = "c3"

    if choice_result == "c1":
        $ show_sprites("サイト ポーズＡ 呆れ")
        voice "ch12_s_009"
        s "It's scary…{#ch12_1_n055}"
        $ show_sprites("ギーシュ スーツ 平常 ポーズＡ")
        voice "ch12_g_026"
        g "My, my. Are you frightened?{#ch12_1_n056}"
        $ show_sprites("ギーシュ 笑い")
        voice "ch12_g_027"
        g "Not me! Whatever kind of vampire it is, I'll fight with all my strength—in the name of a hunter!{#ch12_1_n057}"
        $ show_sprites("キュルケ 平常 ポーズＢ")
        voice "ch12_k_006"
        k "Ah, there it is!{#ch12_1_n058}"
        $ show_sprites("ギーシュ 怒り ポーズＢ")
        $ fade_fx("stage")
        $ shake_fx(strength=2)
        $ fade_fx("stage")
        voice "ch12_g_028"
        g "Waaaaaaah!? H-Help me!{#ch12_1_n059}"
        $ show_sprites("キュルケ 笑い")
        voice "ch12_k_007"
        k "Ahahaha! If you're fine, why are you so frightened?{#ch12_1_n060}"
        $ show_sprites("ギーシュ ポーズＡ 怒り")
        voice "ch12_g_029"
        g "S-Shut up! I wasn't scared. I was just startled!{#ch12_1_n061}"
        jump sel_join_0140_ch12_1
    if choice_result == "c2":
        $ show_sprites("サイト ポーズＡ 悲しみ")
        $ tndl(80)
        voice "ch12_s_010"
        s "But, you know… hearing only that, I feel sorry for the princess too.{#ch12_1_n062}"
        $ show_sprites("サイト ポーズＢ")
        voice "ch12_s_011"
        s "She didn't ask for any of it, and yet she was made a vampire, wasn't she?{#ch12_1_n063}"
        $ show_sprites("エレオノール 怒り ポーズＢ")
        voice "ch12_e_009"
        e "That's no excuse. A vampire is a vampire!{#ch12_1_n064}"
        voice "ch12_s_012"
        s "Well, I suppose so, but…{#ch12_1_n065}"
        jump sel_join_0140_ch12_1
    else:
        $ show_sprites("サイト ポーズＡ 呆れ")
        $ tndl(-80)
        voice "ch12_s_013"
        s "It's an incredible story, but… do you think it's really true?{#ch12_1_n066}"
        $ show_sprites("ギーシュ スーツ ポーズＡ 怒り")
        voice "ch12_g_030"
        g "What? Are you saying you don't believe the legend I went to such trouble to gather?{#ch12_1_n067}"
        $ show_sprites("サイト ポーズＢ 悲しみ")
        voice "ch12_s_014"
        s "No, I'm not denying what Guiche said.{#ch12_1_n068}"
        $ show_sprites("サイト 呆れ ポーズＢ")
        voice "ch12_s_015"
        s "Legends always grow a tail or two, don't they? Whether it even exists is doubtful.{#ch12_1_n069}"

label sel_join_0140_ch12_1:
    voice "ch12_s_016"
    s "It's certainly the key to finishing the book, but I'd rather nothing dangerous happened.{#ch12_1_n070}"
    $ show_sprites("ギーシュ 怒り ポーズＢ")
    voice "ch12_g_031"
    g "Y-You… what a spineless coward!{#ch12_1_n071}"
    $ show_sprites(None)
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch12_s_017"
    s "Anyway, let's hurry. They say vampires hide away once dawn breaks.{#ch12_1_n072}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＡ")
    voice "ch12_e_010"
    e "Right. Let's hurry.{#ch12_1_n073}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

label scene0141_ch12_1:
    call overlay_screen("title", "The Moon's Blood and the Castle{#ch12_1_s004}") from _call_overlay_screen_141
    $ fade_fx("flblack", new_music="bgma17")
    th "A little while later, we found the old castle standing in the mountains.{#ch12_1_t005}"
    th "It was surprisingly well-kept for an old castle.{#ch12_1_t006}"
    $ show_sprites("キュルケ スーツ ポーズＢ 悲しみ")
    $ show_sprites("エレオノール スーツ ポーズＡ 呆れ")
    voice "ch12_k_008"
    k "There's no sign of anyone.{#ch12_1_n074}"
    voice "ch12_e_011"
    e "Do you really think a vampire lives in a place like this?{#ch12_1_n075}"
    $ show_sprites(None)
    $ show_sprites("サイト スーツ 平常 ポーズＢ")
    voice "ch12_s_018"
    s "Finding out is our job, isn't it?{#ch12_1_n076}"
    $ show_sprites(None)
    $ show_sprites("ティファニア スーツ ポーズＡ 悲しみ")
    $ show_sprites("サイト")
    voice "ch12_tf_009"
    tf "It's dark, and I'm scared… Saito-san, may I come closer?{#ch12_1_n077}"
    $ show_sprites("サイト 照れ")
    th "Before our hands even touched, I felt something—squishy, or maybe soft—the most wonderful sensation!{#ch12_1_t007}"
    $ show_sprites("キュルケ スーツ ポーズＡ 笑い")
    voice "ch12_k_009"
    k "Ahh, I'm scared too~ ♪{#ch12_1_n078}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 怒り ポーズＢ")
    voice "ch12_e_012"
    e "You two! What are you doing, carrying on like that? Get on with the job.{#ch12_1_n079}"
    $ show_sprites(None)
    $ show_sprites("エレオノール")
    $ show_sprites("キュルケ 呆れ ポーズＢ")
    voice "ch12_k_010"
    k "Oh, honestly, you have no romance at all. That's why… you know.{#ch12_1_n080}"
    $ show_sprites("エレオノール ポーズＡ 怒り")
    voice "ch12_e_013"
    e "What? What is it? If you have something to say, say it plainly!{#ch12_1_n081}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch12_s_019"
    s "C-Come on, we don't have time to argue over something like this, do we!?{#ch12_1_n082}"
    $ show_sprites("エレオノール 平常 ポーズＢ")
    voice "ch12_e_014"
    e "I-Indeed… Let's split up and search, then.{#ch12_1_n083}"
    $ show_sprites(None)
    $ show_sprites("サイト 平常 ポーズＢ")
    th "Everyone scattered in different directions.{#ch12_1_t008}"
    th "Now, where should I search?{#ch12_1_t009}"
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ ch12_move_state = None
    $ sprite_choice([
        {"char": "saito", "text": "Room{#ch12_1_c004}", "target": "scene0148_ch12_3"},
        {"char": "saito", "text": "Corridor{#ch12_1_c005}", "target": "scene0149_ch12_4"},
        {"char": "saito", "text": "Room{#ch12_1_c006}", "target": "scene0150_ch12_4"},
        {"char": "saito", "text": "Great Hall{#ch12_1_c007}", "target": "scene0151_ch12_4"}
    ])

label scene0142_ch12_1:
    call overlay_screen("title", "The Moon's Blood and the Castle{#ch12_1_s005}") from _call_overlay_screen_142
    $ fade_fx("flblack", new_music="bgmb09")
    $ show_sprites("サイト スーツ 平常 ポーズＢ")
    th "Everyone's searching everywhere else… so I'll go where nobody's gone.{#ch12_1_t010}"
    th "This way, surely. Nobody's been here yet.{#ch12_1_t011}"
    $ show_sprites("サイト ポーズＡ")
    th "The end of this corridor…{#ch12_1_t012}"
    th "　・　・　・{#ch12_1_t013}"
    play sound seb37  # PROVISIONAL: JA SE seb37
    $ show_sprites("サイト 悲しみ")
    th "…{#ch12_1_t014}"
    th "We moved through the dark, relying only on a dim light.{#ch12_1_t015}"
    voice "ch12_s_020"
    s "This is one long corridor.{#ch12_1_n084}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    th "Whoa… if I make a sound, it echoes… That's scary!{#ch12_1_t016}"
    $ show_sprites("サイト 平常")
    th "No. Keep going, that's all…{#ch12_1_t017}"
    th "　・　・　・{#ch12_1_t018}"
    play sound seb37  # PROVISIONAL: JA SE seb37
    $ show_sprites("サイト ポーズＡ 悲しみ")
    th "…{#ch12_1_t019}"
    voice "ch12_s_021"
    s "It's so long, this corridor… How far does it go? I feel like I've been walking forever…{#ch12_1_n085}"
    th "　・　・　・{#ch12_1_t020}"
    play sound seb37  # PROVISIONAL: JA SE seb37
    $ show_sprites("サイト 怒り ポーズＢ")
    th "…{#ch12_1_t021}"
    voice "ch12_s_022"
    s "Something's wrong! I know something's wrong!{#ch12_1_n086}"
    th "After walking this far, we should be well outside the castle by now!{#ch12_1_t022}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch12_s_023"
    s "No way… This is… could it be!?{#ch12_1_n087}"
    voice "ch12_unk_001"
    unk "Ufufu.{#ch12_1_n088}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch12_s_024"
    s "Eh!? D-Did someone just laugh?{#ch12_1_n089}"
    voice "ch12_unk_002"
    unk "Kusukusu. Ahahaha.{#ch12_1_n090}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    th "This time I heard it clearly—laughter coming from right behind me…{#ch12_1_t023}"
    $ show_sprites("サイト 怒り")
    voice "ch12_s_025"
    s "Who's there!{#ch12_1_n091}"
    $ show_sprites(None)
    $ show_sprites("ルイズ スーツ ポーズＡ 笑い")
    th "I turned around, and there—!{#ch12_1_t024}"
    $ show_sprites("ルイズ スーツ ポーズＢ 笑い")
    voice "ch12_unk_003"
    unk "Fufu…{#ch12_1_n092}"
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch12_s_026"
    s "Wha…!?{#ch12_1_n093}"
    $ show_sprites("サイト 怒り")
    voice "ch12_s_027"
    s "L-Louise!!{#ch12_1_n094}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch12_l_001"
    l "You… how do you know my name?{#ch12_1_n095}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch12_s_028"
    s "N-No, it's just… I think it's a coincidence.{#ch12_1_n096}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch12_l_002"
    l "…Hmm…{#ch12_1_n097}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    th "She looked me up and down without a trace of restraint…{#ch12_1_t025}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch12_s_029"
    s "U-Um… that is…?{#ch12_1_n098}"
    $ show_sprites("サイト 怒り")
    th "N-No way…?! She appeared behind me out of nowhere, in this endless corridor…{#ch12_1_t026}"
    $ show_sprites("サイト ポーズＡ 怒り")
    th "Could it be that Louise lives in this castle… that she's the princess-turned-vampire from the legend Guiche told us…!?{#ch12_1_t027}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

    jump ch12_2
    return
