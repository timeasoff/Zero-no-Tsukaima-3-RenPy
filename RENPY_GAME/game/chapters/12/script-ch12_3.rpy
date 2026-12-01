# RENPY_GAME/game/chapters/12/script-ch12_3.rpy
# Part 12_3: canonical JA source chapter_12_scenes0138-0151.txt lines 922-1505
# (scenes 0146-0148, 125 voices). Line 1506 is the SCENE 0149 marker (not ported);
# line 1507 and beyond belong to part 12_4. EN base from JA; JA/RU pairs live in tl/.
# Overlay K=146..148. End of part: jump ch12_4 (stub explicitly marked).
# PROVISIONAL: sprite tags from source [SPRITE] flags; symbolic BGM/BG/CG/SE names;
# no invented tK. 【移動】 target scene0148_ch12_3 from 12_1 is a return-target.

label ch12_3:

label scene0146_ch12_3:
    call overlay_screen("flblack", "The Moon's Blood and the Castle{#ch12_3_s001}") from _call_overlay_screen_146
    $ fade_fx("flblack", new_music="bgma17")
    $ show_sprites("ルイズ スーツ 平常 ポーズＡ")
    $ show_sprites("サイト スーツ ポーズＡ 怒り")
    voice "ch12.3_s_001"
    s "W-What did you say!?{#ch12_3_n001}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch12.3_l_001"
    l "Didn't you hear me?{#ch12_3_n002}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch12.3_l_002"
    l "I'm the vampire you've all been looking for.{#ch12_3_n003}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch12.3_s_002"
    s "No way…!?{#ch12_3_n004}"
    voice "ch12.3_s_003"
    s "You're kidding, right? Right? You're just teasing me, aren't you?{#ch12_3_n005}"
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch12.3_l_003"
    l "Oh, you don't believe me? Why not?{#ch12_3_n006}"
    $ show_sprites("サイト 悲しみ")
    voice "ch12.3_s_004"
    s "But… she's so cute….{#ch12_3_n007}"
    $ show_sprites("ルイズ 照れ")
    voice "ch12.3_l_004"
    l "…{#ch12_3_n008}"
    voice "ch12.3_s_005"
    s "Her hand was a little cold, but when I held it, it warmed up…. And she doesn't look like she'd do anything bad at all….{#ch12_3_n009}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch12.3_s_006"
    s "Her hair is so beautiful, and her eyes too—they draw you in…. And yet she sucks people's blood? No way…!{#ch12_3_n010}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch12.3_l_005"
    l "…Thank you. You're kind, aren't you?{#ch12_3_n011}"
    $ show_sprites("サイト 照れ")
    th "Even though she's supposed to be a terrifying vampire, being told that made my heart pound with a bittersweet feeling…{#ch12_3_t001}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch12.3_l_006"
    l "Well then…. As a special favor—…. I'll leave you alone, just you.{#ch12_3_n012}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch12.3_s_007"
    s "Wha—!?{#ch12_3_n013}"
    $ show_sprites("サイト 悲しみ")
    th "Suddenly the atmosphere changed. The darkness around us grew even deeper—{#ch12_3_t002}"
    th "On Louise's grinning lips—unmistakable, sharp fangs—!{#ch12_3_t003}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch12.3_s_008"
    s "Ah…!?{#ch12_3_n014}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch12.3_l_007"
    l "Hehe… Hee hee….{#ch12_3_n015}"
    voice "ch12.3_l_008"
    l "Even like this, can you still say those words to me?{#ch12_3_n016}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch12.3_l_009"
    l "Even like this, do you still think I'm cute? Ahahahahaha…!{#ch12_3_n017}"
    play sound seb29  # PROVISIONAL: JA SE seb29
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch12.3_s_009"
    s "Eep!{#ch12_3_n018}"
    th "Wind… indoors!? But there's no mistaking it—black wind swirling and raging—!{#ch12_3_t004}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch12.3_l_010"
    l "See you, traveler! I'm glad you danced with me, even if it was brief! I doubt we'll ever meet again, but take care!{#ch12_3_n019}"
    $ show_sprites("サイト 悲しみ")
    voice "ch12.3_s_010"
    s "Ah, w-wait! Please!{#ch12_3_n020}"
    th "Her figure fades away…!{#ch12_3_t005}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch12.3_s_011"
    s "Wait, just one thing I want to ask—!{#ch12_3_n021}"
    $ choice_result = None
    menu:
        "Is it really true we'll never meet again?{#ch12_3_c001}":
            $ choice_result = "c1"
        "Are you really a vampire?{#ch12_3_c002}":
            $ choice_result = "c2"
        "What's your chest size?{#ch12_3_c003}":
            $ choice_result = "c3"

    if choice_result == "c1":
        $ show_sprites("サイト ポーズＢ 悲しみ")
        voice "ch12.3_s_012"
        s "Is it really true we'll never meet again? We'll meet again, right!?{#ch12_3_n022}"
        $ show_sprites("ルイズ ポーズＡ 呆れ")
        voice "ch12.3_l_011"
        l "You want to see me—a vampire? Not destroy me, not fight me?{#ch12_3_n023}"
        $ show_sprites("サイト 照れ")
        voice "ch12.3_s_013"
        s "Yeah, I want to see you! I want to dance again, like we did just now! And I want to talk with you too!{#ch12_3_n024}"
        $ show_sprites("ルイズ 照れ ポーズＢ")
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        voice "ch12.3_l_012"
        l "I'll… think about it.{#ch12_3_n025}"
        $ show_sprites("ルイズ 平常")
        voice "ch12.3_l_013"
        l "I'm a vampire, after all—a noble of darkness. Did you really think I'd show myself so easily?{#ch12_3_n026}"
        voice "ch12.3_l_014"
        l "If you absolutely must see me….{#ch12_3_n027}"
        $ show_sprites("サイト ポーズＡ 悲しみ")
        voice "ch12.3_s_014"
        s "If I must see you…?{#ch12_3_n028}"
        $ show_sprites("ルイズ ポーズＡ 笑い")
        voice "ch12.3_l_015"
        l "Become a finer gentleman and come again!{#ch12_3_n029}"
        $ show_sprites(None)
        $ show_sprites("サイト 怒り ポーズＢ")
        voice "ch12.3_s_015"
        s "Ah, wait, hey, please, wait…!{#ch12_3_n030}"
        $ show_sprites("サイト ポーズＡ 悲しみ")
        s "…{#ch12_3_n031}"
        th "She vanished….{#ch12_3_t006}"
        jump sel_join_0146_ch12_3
    if choice_result == "c2":
        $ show_sprites("サイト 怒り ポーズＢ")
        voice "ch12.3_s_016"
        s "Are you really a vampire!?{#ch12_3_n032}"
        voice "ch12.3_l_016"
        l "Hahaha… then, shall I attack you?{#ch12_3_n033}"
        $ show_sprites("ルイズ ポーズＡ 笑い")
        voice "ch12.3_l_017"
        l "Shall I drink every drop of your blood and make you one of my kind?{#ch12_3_n034}"
        $ show_sprites("サイト 悲しみ")
        voice "ch12.3_s_017"
        s "Ugh…!{#ch12_3_n035}"
        $ show_sprites("ルイズ 平常")
        voice "ch12.3_l_018"
        l "You understand now? I'm your enemy.{#ch12_3_n036}"
        $ show_sprites("ルイズ ポーズＢ 笑い")
        voice "ch12.3_l_019"
        l "I'm the very vampire you're looking for—the one who destroyed the kingdom!{#ch12_3_n037}"
        $ show_sprites("サイト ポーズＡ 怒り")
        voice "ch12.3_s_018"
        s "What did you say!?{#ch12_3_n038}"
        $ show_sprites("ルイズ 悲しみ")
        voice "ch12.3_l_020"
        l "So I won't show myself in front of you ever again. Thank you for dancing with me… it was fun. Well then… goodbye.{#ch12_3_n039}"
        $ show_sprites(None)
        $ show_sprites("サイト 怒り ポーズＢ")
        voice "ch12.3_s_019"
        s "Wait! Louise! Louiiise!!{#ch12_3_n040}"
        jump sel_join_0146_ch12_3
    else:
        $ show_sprites("サイト 怒り ポーズＢ")
        voice "ch12.3_s_020"
        s "Just one thing—I can't leave it like this, I won't be able to sleep at night! Tell me just this much!{#ch12_3_n041}"
        $ show_sprites("ルイズ ポーズＡ 呆れ")
        voice "ch12.3_l_021"
        l "…All right. What is it?{#ch12_3_n042}"
        $ show_sprites("サイト 悲しみ")
        voice "ch12.3_s_021"
        s "Are those breasts of yours bound with a corset or something? Or are you actually a boy, or what?{#ch12_3_n043}"
        voice "ch12.3_s_022"
        s "Like a plank floor, like a polished silver tray, like a windswept plain—.{#ch12_3_n044}"
        $ show_sprites("サイト ポーズＡ 怒り")
        voice "ch12.3_s_023"
        s "I want you to tell me whether that's really your chest!{#ch12_3_n045}"
        $ show_sprites("ルイズ ポーズＢ 疑念")
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        voice "ch12.3_l_022"
        l "…{#ch12_3_n046}"
        $ show_sprites("サイト 怒り ポーズＢ")
        voice "ch12.3_s_024"
        s "What's wrong? Louise! Answer me!{#ch12_3_n047}"
        $ show_sprites("ルイズ 平常")
        voice "ch12.3_l_023"
        l "Eoru Sunu Firu Yarunsaksa, osu sunu uryu ru Rado….{#ch12_3_n048}"
        $ show_sprites("サイト 呆れ")
        voice "ch12.3_s_025"
        s "Huh? That's Void magic? And an Explosion too!?{#ch12_3_n049}"
        $ show_sprites("ルイズ ポーズＡ 怒り")
        voice "ch12.3_l_024"
        l "Die, you stupid dog, stupid dog, stupid dog—!!{#ch12_3_n050}"
        $ flash_fx("flwhite", duration=1)
        $ blow_fx()  # JA seb17 + vibrate(3)
        $ shake_fx(strength=3)
        voice "ch12.3_s_026"
        s "Gyaaaaaaaaah!!!{#ch12_3_n051}"
        th "I was battered to pieces like trash and blown away…{#ch12_3_t007}"
        th "I have a feeling I was called ''stupid'' over and over and had my face stepped on—{#ch12_3_t008}"
        th "By the time the shock wore off, there was no sign of Louise—or of anyone else, for that matter.{#ch12_3_t009}"

label sel_join_0146_ch12_3:
    $ fade_fx("flblack")
    voice "ch12.3_s_027"
    s "Ugh…!?{#ch12_3_n052}"
    th "And then… darkness wrapped around me… I couldn't see anything—not front or back, not even up or down…{#ch12_3_t010}"
    th "And then… my consciousness faded away…{#ch12_3_t011}"
    s "…{#ch12_3_n053}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

label scene0147_ch12_3:
    call overlay_screen("flblack", "The Moon's Blood and the Castle{#ch12_3_s002}") from _call_overlay_screen_147
    $ fade_fx("flblack", new_music="bgma11")
    voice "ch12.3_s_028"
    s "Mm….{#ch12_3_n054}"
    th "Huh…?{#ch12_3_t012}"
    th "It's bright…{#ch12_3_t013}"
    $ fade_fx("flblack")
    $ show_sprites("サイト スーツ ポーズＡ 悲しみ")
    voice "ch12.3_s_029"
    s "Ugh… ah?{#ch12_3_n055}"
    th "When I opened my eyes, I was in a forest.{#ch12_3_t014}"
    th "The sky was already bright, and the morning sun shone through the trees.{#ch12_3_t015}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch12.3_s_030"
    s "Huh… Louise… huh!?{#ch12_3_n056}"
    th "The castle? Why are we here?{#ch12_3_t016}"
    voice "ch12.3_g_001"
    g "Umm….{#ch12_3_n057}"
    voice "ch12.3_e_001"
    e "Mm….{#ch12_3_n058}"
    voice "ch12.3_tf_001"
    tf "Uu….{#ch12_3_n059}"
    voice "ch12.3_k_001"
    k "Oh, where is this….{#ch12_3_n060}"
    voice "ch12.3_s_031"
    s "Everyone!{#ch12_3_n061}"
    th "On the grass, in the shade of the trees—everyone was waking up here and there.{#ch12_3_t017}"
    $ show_sprites(None)
    $ show_sprites("キュルケ スーツ ポーズＡ 悲しみ")
    voice "ch12.3_k_002"
    k "Huh? Where's the castle?{#ch12_3_n062}"
    $ show_sprites(None)
    $ show_sprites("ティファニア スーツ ポーズＡ 悲しみ")
    voice "ch12.3_tf_002"
    tf "That's strange. We were in the castle just a moment ago.{#ch12_3_n063}"
    $ show_sprites(None)
    $ show_sprites("エレオノール スーツ ポーズＢ 悲しみ")
    voice "ch12.3_e_002"
    e "I remember my field of view going dark, but…{#ch12_3_n064}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ スーツ 怒り ポーズＢ")
    voice "ch12.3_g_002"
    g "I-I wasn't! I wasn't dozing off!{#ch12_3_n065}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ")
    $ show_sprites("エレオノール ポーズＡ 怒り")
    voice "ch12.3_e_003"
    e "Nobody asked you!{#ch12_3_n066}"
    $ show_sprites(None)
    $ show_sprites("ティファニア ポーズＢ 悲しみ")
    $ show_sprites("キュルケ 呆れ ポーズＢ")
    voice "ch12.3_tf_003"
    tf "But… something's wrong. Where did the castle go…?{#ch12_3_n067}"
    voice "ch12.3_k_003"
    k "Now that you mention it… Even if it was carried away, we should see it somewhere.{#ch12_3_n068}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＢ")
    voice "ch12.3_e_004"
    e "It might be hidden nearby, or just out of sight from here.{#ch12_3_n069}"
    $ show_sprites("エレオノール ポーズＡ")
    voice "ch12.3_e_005"
    e "There's no way an entire castle just vanished.{#ch12_3_n070}"
    $ fade_fx("flblack")
    $ fade_fx("BGA30A", type="cg")
    th "So those who could fly took to the air and looked around from high above—{#ch12_3_t018}"
    th "Not only was it not hidden—there wasn't even a trace that the castle had ever stood in these mountains.{#ch12_3_t019}"
    $ fade_fx("flblack")
    th "　・　・　・{#ch12_3_t020}"
    $ fade_fx("flblack")
    $ show_sprites("エレオノール 怒り ポーズＢ")
    voice "ch12.3_e_006"
    e "What do you mean—!?{#ch12_3_n071}"
    $ show_sprites(None)
    $ show_sprites("キュルケ ポーズＡ 悲しみ")
    voice "ch12.3_k_004"
    k "Maybe I was dreaming?{#ch12_3_n072}"
    $ show_sprites(None)
    $ show_sprites("ティファニア ポーズＡ 呆れ")
    $ show_sprites("ギーシュ ポーズＡ 呆れ")
    voice "ch12.3_tf_004"
    tf "But that castle really was there, wasn't it? We walked through it, touched the walls, even opened doors, didn't we!? Right!?{#ch12_3_n073}"
    voice "ch12.3_g_003"
    g "Th-then… the castle we saw was… a ghost!?{#ch12_3_n074}"
    $ show_sprites("ティファニア ポーズＢ 悲しみ")
    voice "ch12.3_tf_005"
    tf "No… scary!{#ch12_3_n075}"
    $ show_sprites("ギーシュ 怒り ポーズＢ")
    voice "ch12.3_g_004"
    g "Eeeeeeeek!!{#ch12_3_n076}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 疑念")
    th "Why am I afraid of ghosts when I'm hunting vampires!!{#ch12_3_t021}"
    $ show_sprites(None)
    $ show_sprites("キュルケ 呆れ ポーズＢ")
    $ show_sprites("エレオノール 怒り ポーズＢ")
    voice "ch12.3_k_005"
    k "Creepy, isn't it.{#ch12_3_n077}"
    voice "ch12.3_e_007"
    e "We'll analyze this matter again later, shall we!{#ch12_3_n078}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch12.3_s_032"
    s "But….{#ch12_3_n079}"
    $ show_sprites("サイト ポーズＡ")
    th "The others may be another matter, but I—{#ch12_3_t022}"
    th "I was certain that castle and that girl were no illusion.{#ch12_3_t023}"
    $ show_sprites(None)
    $ show_sprites("キュルケ 平常 ポーズＢ")
    $ show_sprites("サイト")
    voice "ch12.3_k_006"
    k "What's wrong, Saito? Staring at your hand?{#ch12_3_n080}"
    $ show_sprites("サイト 平常")
    voice "ch12.3_s_033"
    s "No… it's nothing.{#ch12_3_n081}"
    th "The small, slightly cold hand I held in mine.{#ch12_3_t024}"
    th "The girl I danced with—Louise. She's definitely no phantom.{#ch12_3_t025}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＡ")
    voice "ch12.3_e_008"
    e "All right, everyone, let's head back!{#ch12_3_n082}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ 平常 ポーズＡ")
    voice "ch12.3_g_005"
    g "Roger!{#ch12_3_n083}"
    $ show_sprites(None)
    $ show_sprites("キュルケ ポーズＢ 笑い")
    voice "ch12.3_k_007"
    k "Okaaay.{#ch12_3_n084}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＢ 悲しみ")
    s "…{#ch12_3_n085}"
    th "As I went down the mountain, I looked back over my shoulder just once.{#ch12_3_t026}"
    $ fade_fx("flblack")
    $ fade_fx("BGA30A", type="cg")
    th "I'll come again, Louise. Next time by myself…. And then—all night long—we'll dance to our heart's content.{#ch12_3_t027}"
    voice "ch12.3_l_025"
    l "I'm not expecting anything from you. Dancing all night would only tire you out. Honestly, you're so dense.{#ch12_3_n086}"
    voice "ch12.3_l_026"
    l "Even if you came alone, I wouldn't be happy—not one bit!{#ch12_3_n087}"
    voice "ch12.3_l_027"
    l "Got it? You… idiot.{#ch12_3_n088}"
    th "In the end, it would take another whole incident before I learned whether Louise really was a vampire—{#ch12_3_t028}"
    th "But that's a story for another time….{#ch12_3_t029}"
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call scene0148_ch12_3 from _call_scene0148_from0147_ch12_3
    jump ch12_4

label scene0148_ch12_3:
    # 【移動】 target from part 12_1: sprite_choice uses renpy.call -> return.
    if ch12_move_state == "done8":
        return
    $ ch12_move_state = "done8"
    call overlay_screen("flblack", "The Moon's Blood and the Castle{#ch12_3_s003}") from _call_overlay_screen_148
    $ fade_fx("flblack", new_music="bgm06")
    $ show_sprites("サイト スーツ 平常 ポーズＡ")
    voice "ch12.3_s_034"
    s "This is… hmm.{#ch12_3_n089}"
    $ show_sprites(None)
    $ show_sprites("キュルケ スーツ 平常 ポーズＡ")
    $ show_sprites("サイト")
    voice "ch12.3_k_008"
    k "Oh, Darling.{#ch12_3_n090}"
    $ show_sprites("サイト 呆れ")
    voice "ch12.3_s_035"
    s "Eep!? It's just Kirche… you startled me.{#ch12_3_n091}"
    $ show_sprites("キュルケ ポーズＢ")
    voice "ch12.3_k_009"
    k "Did I scare you? Sorry.{#ch12_3_n092}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch12.3_s_036"
    s "Did you find anything?{#ch12_3_n093}"
    $ show_sprites("キュルケ ポーズＡ 呆れ")
    voice "ch12.3_k_010"
    k "No, nothing. But I did find that there's ''nothing'' here.{#ch12_3_n094}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch12.3_s_037"
    s "…Huh? What do you mean?{#ch12_3_n095}"
    $ show_sprites("キュルケ ポーズＢ 笑い")
    voice "ch12.3_k_011"
    k "There's no one here and nothing at all—so no one will interrupt us.{#ch12_3_n096}"
    $ show_sprites("キュルケ 照れ")
    voice "ch12.3_k_012"
    k "Hehe… Darling… it's just the two of us…. Shall we do something fun?{#ch12_3_n097}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch12.3_s_038"
    s "Ah! Eeh!?{#ch12_3_n098}"
    $ choice_result = None
    menu:
        "Gladly!{#ch12_3_c004}":
            $ choice_result = "c1"
        "This isn't the time!{#ch12_3_c005}":
            $ choice_result = "c2"
        "What do you mean by ''fun''…?{#ch12_3_c006}":
            $ choice_result = "c3"

    if choice_result == "c1":
        $ show_sprites("サイト 照れ ポーズＢ")
        voice "ch12.3_s_039"
        s "W-Well, if that's what you want, gladly!{#ch12_3_n099}"
        $ show_sprites("キュルケ ポーズＡ 笑い")
        $ tndl(-60)
        voice "ch12.3_k_013"
        k "Hehe. I like eager people….{#ch12_3_n100}"
        $ show_sprites("キュルケ 照れ")
        voice "ch12.3_k_014"
        k "Come. A hot night in an old castle isn't bad, is it?{#ch12_3_n101}"
        voice "ch12.3_s_040"
        s "Of course it is! Well then…!{#ch12_3_n102}"
        voice "ch12.3_unk_001"
        unk "Yooouuu stuuupid dooooog!{#ch12_3_n103}"
        $ show_sprites("サイト ポーズＡ 怒り")
        $ fade_fx("stage")
        $ shake_fx(strength=1)
        $ fade_fx("stage")
        voice "ch12.3_s_041"
        s "Waaah!!{#ch12_3_n104}"
        $ show_sprites("キュルケ 呆れ")
        voice "ch12.3_k_015"
        k "Eek!? What's wrong?{#ch12_3_n105}"
        $ show_sprites("サイト 悲しみ")
        voice "ch12.3_s_042"
        s "D-Did you hear Louise's voice just now…?{#ch12_3_n106}"
        voice "ch12.3_k_016"
        k "I didn't hear anything, though….{#ch12_3_n107}"
        $ show_sprites("サイト ポーズＢ 悲しみ")
        voice "ch12.3_s_043"
        s "Y-Yeah, of course. Well… I'll go now. If you find anything, tell me, okay?{#ch12_3_n108}"
        $ show_sprites("キュルケ 平常 ポーズＢ")
        voice "ch12.3_k_017"
        k "Oh, what a shame.{#ch12_3_n109}"
        jump sel_join_0148_ch12_3
    if choice_result == "c2":
        $ show_sprites("サイト 呆れ ポーズＢ")
        voice "ch12.3_s_044"
        s "Wh-What are you thinking!? This isn't the time!{#ch12_3_n110}"
        $ show_sprites("キュルケ ポーズＡ 笑い")
        $ tndl(60)
        voice "ch12.3_k_018"
        k "Hehe… you know what, Darling?{#ch12_3_n111}"
        $ show_sprites("キュルケ ポーズＢ 笑い")
        voice "ch12.3_k_019"
        k "You see, being a vampire doesn't mean you're happy just drinking any old blood.{#ch12_3_n112}"
        voice "ch12.3_k_020"
        k "Even if someone offered me their throat and said ''go ahead'', it wouldn't make me happy at all.{#ch12_3_n113}"
        $ show_sprites("サイト ポーズＡ 悲しみ")
        voice "ch12.3_s_045"
        s "S-So what is it…?{#ch12_3_n114}"
        th "Kirche edges closer and closer; I retreat by exactly the same amount…{#ch12_3_t030}"
        $ show_sprites("キュルケ 照れ")
        voice "ch12.3_k_021"
        k "To catch a frightened opponent and sink my fangs into that white throat… That's the greatest joy, the greatest pleasure!{#ch12_3_n115}"
        th "My back hit the wall. I couldn't retreat any further.{#ch12_3_t031}"
        $ show_sprites("サイト ポーズＢ 悲しみ")
        voice "ch12.3_s_046"
        s "E-Er, so what you mean is…?{#ch12_3_n116}"
        $ show_sprites("キュルケ ポーズＡ 悲しみ")
        voice "ch12.3_k_022"
        k "What I mean is that it's more fun to go after someone who resists!{#ch12_3_n117}"
        $ show_sprites("サイト ポーズＡ 怒り")
        voice "ch12.3_s_047"
        s "Whoa—wait! I'm glad, but… maybe later!{#ch12_3_n118}"
        play sound seb36  # PROVISIONAL: JA SE seb36
        $ show_sprites("サイト")
        $ show_sprites(None)
        $ show_sprites("キュルケ 呆れ ポーズＢ")
        voice "ch12.3_k_023"
        k "Ugh, really… you're so cold.{#ch12_3_n119}"
        $ fade_fx("flblack")
        $ show_sprites("サイト ポーズＡ 悲しみ")
        jump sel_join_0148_ch12_3
    else:
        $ show_sprites("サイト 照れ ポーズＢ")
        voice "ch12.3_s_048"
        s "S-So, what's this ''fun'' thing?{#ch12_3_n120}"
        $ show_sprites("キュルケ 笑い")
        voice "ch12.3_k_024"
        k "Why, something very fun, of course.{#ch12_3_n121}"
        voice "ch12.3_s_049"
        s "That's not an answer….{#ch12_3_n122}"
        $ show_sprites("キュルケ ポーズＡ")
        voice "ch12.3_k_025"
        k "Don't worry. I'll teach you hand over hand—just hold still….{#ch12_3_n123}"
        $ show_sprites("サイト ポーズＡ")
        voice "ch12.3_s_050"
        s "I-I'll hold still if you say so….{#ch12_3_n124}"
        th "Ah, Kirche is coming closer—her lush body, her warm skin—!{#ch12_3_t032}"
        voice "ch12.3_unk_002"
        unk "Saaaitooo!{#ch12_3_n125}"
        $ show_sprites("サイト 怒り ポーズＢ")
        voice "ch12.3_s_051"
        s "Waaaaah!!{#ch12_3_n126}"
        play sound seb36  # PROVISIONAL: JA SE seb36
        $ show_sprites("サイト")
        $ show_sprites(None)
        $ show_sprites("キュルケ ポーズＢ 悲しみ")
        voice "ch12.3_k_026"
        k "Ah! Hey! Why are you running away!? It's scary, isn't it, Darling! Wait!{#ch12_3_n127}"
        $ fade_fx("flblack")
        $ show_sprites("サイト ポーズＡ 悲しみ")
        voice "ch12.3_s_052"
        s "Haa, haa, haa….{#ch12_3_n128}"
        th "W-Why can I hear Louise's voice…?{#ch12_3_t033}"
        th "Well, never mind. I'll think about it later.{#ch12_3_t034}"

label sel_join_0148_ch12_3:
    th "I'll try somewhere else.{#ch12_3_t035}"
    stop music fadeout 2.0
    $ fade_fx("flblack")
    return

