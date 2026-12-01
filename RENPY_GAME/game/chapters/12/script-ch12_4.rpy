# RENPY_GAME/game/chapters/12/script-ch12_4.rpy
# Part 12_4: canonical JA source chapter_12_scenes0138-0151.txt lines 1506-1963
# (scenes 0149-0151, 117 voices). End of chapter: jump ch13 (stub exists).
# Overlay K=149..151. Sprite tags from source [SPRITE]/SET flags (PROVISIONAL).
# 【移動】 targets scene0149/0150/0151_ch12_4 from 12_1: call+return with flag,
# each scene plays exactly once (side trip OR main line).

label ch12_4:
    # Main line from 12_3. Skip scenes already played via 【移動】 side trip.
    call scene0149_ch12_4 from _call_scene0149_from_ch12_4
    call scene0150_ch12_4 from _call_scene0150_from_ch12_4
    call scene0151_ch12_4 from _call_scene0151_from_ch12_4
    jump ch13

label scene0149_ch12_4:
    if ch12_move_state == "done9":
        return
    $ ch12_move_state = "done9"
    call overlay_screen("flblack", "The Moon's Blood and the Castle{#ch12_4_s001}") from _call_overlay_screen_149
    $ fade_fx("flblack", new_music="bgmb12")
    $ show_sprites("サイト スーツ 平常 ポーズＡ")
    th "I wonder if there's anyone over here…{#ch12_4_t001}"
    voice "ch12.4_tf_001"
    tf "Eeeek!{#ch12_4_n001}"
    $ show_sprites(None)
    $ show_sprites("ティファニア スーツ ポーズＢ 悲しみ")
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch12.4_s_001"
    s "Wah, Tefa!{#ch12_4_n002}"
    voice "ch12.4_s_002"
    s "Sorry—did I startle you?{#ch12_4_n003}"
    $ show_sprites("ティファニア 平常")
    $ update_sympathy(10, char_key="tiffania")
    voice "ch12.4_tf_002"
    tf "N-No… I'm sorry. It's so dark and creepy, and I'm scared….{#ch12_4_n004}"
    $ show_sprites("ティファニア ポーズＡ 悲しみ")
    voice "ch12.4_tf_003"
    tf "And if vampires really do exist… the more I think about it, the more scared I get. It just keeps coming on….{#ch12_4_n005}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch12.4_s_003"
    s "I know the feeling. This atmosphere is a little scary to me too.{#ch12_4_n006}"
    $ show_sprites("ティファニア ポーズＢ 悲しみ")
    voice "ch12.4_tf_004"
    tf "U-Um, Saito-san….{#ch12_4_n007}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch12.4_s_004"
    s "Hmm?{#ch12_4_n008}"
    $ show_sprites("ティファニア ポーズＡ 悲しみ")
    voice "ch12.4_tf_005"
    tf "Just for a little while… I'd like you to hold my hand. Would that… be all right?{#ch12_4_n009}"
    $ choice_result = None
    menu:
        "Comfort her{#ch12_4_c001}":
            $ choice_result = "c1"
        "Put my arm around her{#ch12_4_c002}":
            $ choice_result = "c2"
        "Hold her hand{#ch12_4_c003}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト ポーズＢ 悲しみ")
        th "I want to hold her hand, but for some reason… I feel guilty about it.{#ch12_4_t002}"
        $ show_sprites("サイト 平常")
        voice "ch12.4_s_005"
        s "You're scared of being alone, right? Then I'll stay with you until you calm down.{#ch12_4_n010}"
        $ show_sprites("ティファニア 呆れ ポーズＢ")
        $ update_sympathy(-10, char_key="tiffania")
        $ tndl(80)
        voice "ch12.4_tf_006"
        tf "Eh… y-yes… I suppose so….{#ch12_4_n011}"
        voice "ch12.4_tf_007"
        tf "I'm sorry.{#ch12_4_n012}"
        $ show_sprites("サイト ポーズＡ")
        voice "ch12.4_s_006"
        s "You've got nothing to apologize for. I'd rather be with someone than wander around alone.{#ch12_4_n013}"
        $ show_sprites("ティファニア 平常 ポーズＡ")
        voice "ch12.4_tf_008"
        tf "Is it really all right to enjoy ourselves when we're supposed to be hunting vampires?{#ch12_4_n014}"
        voice "ch12.4_s_007"
        s "If we're going to do it anyway, let's enjoy it.{#ch12_4_n015}"
        $ show_sprites("ティファニア ポーズＢ 笑い")
        voice "ch12.4_tf_009"
        tf "I suppose so. Hehe.{#ch12_4_n016}"
        jump sel_join_0149_ch12_4
    if choice_result == "c2":
        $ show_sprites("サイト 平常 ポーズＢ")
        voice "ch12.4_s_008"
        s "If that's all you need…{#ch12_4_n017}"
        th "Not just her hand, either… It's dark in here. There's no one else here but us.{#ch12_4_t003}"
        $ show_sprites("サイト 照れ")
        th "We're completely alone…!{#ch12_4_t004}"
        $ show_sprites("サイト 平常")
        voice "ch12.4_s_009"
        s "Tefa….{#ch12_4_n018}"
        th "I held her hand—no, not her hand. Her shoulder.{#ch12_4_t005}"
        $ show_sprites("ティファニア 照れ ポーズＢ")
        $ update_sympathy(10, char_key="tiffania")
        $ tndl(-80)
        voice "ch12.4_tf_010"
        tf "Ah…!{#ch12_4_n019}"
        th "Tiffania flinched, but she didn't push my hand away….{#ch12_4_t006}"
        th "Instead, she leaned closer to me…!{#ch12_4_t007}"
        $ show_sprites("サイト 照れ ポーズＡ")
        voice "ch12.4_s_010"
        s "Wah!?{#ch12_4_n020}"
        th "If I did that, this chest—this huge, enormous, tremendous, invincible, amazing thing—would sway and touch…!{#ch12_4_t008}"
        $ show_sprites("ティファニア 照れ ポーズＡ")
        voice "ch12.4_tf_011"
        tf "Saito-san….{#ch12_4_n021}"
        $ show_sprites("サイト 照れ ポーズＢ")
        voice "ch12.4_s_011"
        s "E-Eh, heh, hee hee hee…{#ch12_4_n022}"
        th "It's not just looking—at this distance, in this situation, I could touch her directly too…!{#ch12_4_t009}"
        th "Ah! My hand is moving on its own—toward the swell of her chest, toward a bouncy paradise!{#ch12_4_t010}"
        voice "ch12.4_unk_001"
        unk "Yooouuu stuuupid dooooog!{#ch12_4_n023}"
        $ show_sprites("サイト ポーズＡ 怒り")
        voice "ch12.4_s_012"
        s "Waaah!?{#ch12_4_n024}"
        $ show_sprites("ティファニア ポーズＡ 怒り")
        voice "ch12.4_tf_012"
        tf "What's wrong!?{#ch12_4_n025}"
        $ show_sprites("サイト 悲しみ")
        voice "ch12.4_s_013"
        s "I—I just heard a voice…!{#ch12_4_n026}"
        $ show_sprites("ティファニア ポーズＢ 悲しみ")
        voice "ch12.4_tf_013"
        tf "A voice!? No, don't say such scary things!{#ch12_4_n027}"
        $ show_sprites("サイト ポーズＢ 笑い")
        voice "ch12.4_s_014"
        s "It's fine, yeah, probably—I misheard, or it was my imagination… Ha ha… ah ha ha ha…{#ch12_4_n028}"
        $ show_sprites("サイト 呆れ")
        th "What was that voice just now—was I hearing things? It was so clear, and it was scary…{#ch12_4_t011}"
        jump sel_join_0149_ch12_4
    else:
        $ show_sprites("サイト 平常 ポーズＢ")
        voice "ch12.4_s_015"
        s "All right. If that's how you want it…{#ch12_4_n029}"
        $ show_sprites("ティファニア 照れ ポーズＢ")
        voice "ch12.4_tf_014"
        tf "Thank you.{#ch12_4_n030}"
        th "I held Tiffania's hand. It was cold, damp with a thin sweat….{#ch12_4_t012}"
        $ show_sprites("サイト 悲しみ")
        th "She really was terrified…{#ch12_4_t013}"
        $ show_sprites("ティファニア ポーズＡ")
        voice "ch12.4_tf_015"
        tf "Mm… it's warm…{#ch12_4_n031}"
        $ show_sprites("サイト 照れ ポーズＡ")
        voice "ch12.4_s_016"
        s "Your hand is warm too, Tefa.{#ch12_4_n032}"
        th "And so soft…{#ch12_4_t014}"

label sel_join_0149_ch12_4:
    th "A little later, Tiffania calmed down.{#ch12_4_t015}"
    $ show_sprites("ティファニア 平常 ポーズＡ")
    voice "ch12.4_tf_016"
    tf "I'm all right now.{#ch12_4_n033}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch12.4_s_017"
    s "Then I'll go check the other rooms.{#ch12_4_n034}"
    $ show_sprites("ティファニア 笑い")
    voice "ch12.4_tf_017"
    tf "All right. Please be careful.{#ch12_4_n035}"
    stop music fadeout 2.0
    $ fade_fx("flblack")
    return

label scene0150_ch12_4:
    if ch12_move_state == "done10":
        return
    $ ch12_move_state = "done10"
    call overlay_screen("flblack", "The Moon's Blood and the Castle{#ch12_4_s002}") from _call_overlay_screen_150
    $ fade_fx("flblack", new_music="bgmb11")
    $ show_sprites("サイト スーツ 平常 ポーズＡ")
    th "All right, let's see who's over here…{#ch12_4_t016}"
    voice "ch12.4_e_001"
    e "Who's there!?{#ch12_4_n036}"
    $ show_sprites(None)
    $ show_sprites("エレオノール スーツ ポーズＡ 怒り")
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch12.4_s_018"
    s "Wah!{#ch12_4_n037}"
    $ show_sprites("サイト 悲しみ")
    voice "ch12.4_s_019"
    s "Ah—so it was Sister after all….{#ch12_4_n038}"
    $ show_sprites("エレオノール 呆れ ポーズＢ")
    $ update_sympathy(5, char_key="eleonore")
    voice "ch12.4_e_002"
    e "Oh, it's you. How boring. I might as well burn you to a crisp.{#ch12_4_n039}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch12.4_s_020"
    s "W-Wait! Sister, wait, please! Aaah!{#ch12_4_n040}"
    $ show_sprites("エレオノール ポーズＡ 笑い")
    voice "ch12.4_e_003"
    e "I was joking.{#ch12_4_n041}"
    $ show_sprites("サイト 疑念")
    voice "ch12.4_s_021"
    s "U-Um, that look in your eyes didn't look like a joke at all… Y-Yes….{#ch12_4_n042}"
    $ show_sprites("エレオノール 呆れ ポーズＢ")
    voice "ch12.4_e_004"
    e "You're quite filthy, aren't you? Covered in dust.{#ch12_4_n043}"
    voice "ch12.4_e_005"
    e "For a vampire, you could at least keep your own castle clean. There's no sloppier creature.{#ch12_4_n044}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch12.4_s_022"
    s "W-Well, that's…{#ch12_4_n045}"
    $ choice_result = None
    menu:
        "Is it because there's no one here?{#ch12_4_c004}":
            $ choice_result = "c1"
        "Is it because you hate cleaning?{#ch12_4_c005}":
            $ choice_result = "c2"
        "Is this me cleaning?{#ch12_4_c006}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト 呆れ")
        voice "ch12.4_s_023"
        s "There's no one here, so what else can I do?{#ch12_4_n046}"
        $ show_sprites("エレオノール ポーズＡ 怒り")
        $ update_sympathy(10, char_key="eleonore")
        $ tndl(-80)
        voice "ch12.4_e_006"
        e "A vampire is a noble of darkness, isn't he? And yet you don't have a single servant. That's unthinkable.{#ch12_4_n047}"
        $ show_sprites("サイト ポーズＡ")
        voice "ch12.4_s_024"
        s "Hah….{#ch12_4_n048}"
        jump sel_join_0150_ch12_4
    if choice_result == "c2":
        $ show_sprites("サイト 呆れ")
        voice "ch12.4_s_025"
        s "You know, I don't think vampires like cleaning.{#ch12_4_n049}"
        $ show_sprites("サイト ポーズＡ 笑い")
        voice "ch12.4_s_026"
        s "I mean, can you imagine one sweeping with a broom? Ah ha, ha ha…{#ch12_4_n050}"
        $ show_sprites("エレオノール ポーズＡ 怒り")
        voice "ch12.4_e_007"
        e "…What's so funny? I'm sorry, but I don't understand.{#ch12_4_n051}"
        jump sel_join_0150_ch12_4
    else:
        $ show_sprites("サイト 笑い")
        voice "ch12.4_s_027"
        s "Actually, where I come from, I'm one of the tidier ones…{#ch12_4_n052}"
        $ show_sprites("サイト ポーズＡ 呆れ")
        voice "ch12.4_s_028"
        s "Where I lived, there were houses overflowing with trash—the whole house, even the yard, buried in garbage…{#ch12_4_n053}"
        $ show_sprites("エレオノール ポーズＡ 怒り")
        $ update_sympathy(-10, char_key="eleonore")
        $ tndl(80)
        voice "ch12.4_e_008"
        e "A garbage house!? H-Hey, you—go check the next room first!{#ch12_4_n054}"
        $ show_sprites("サイト 怒り ポーズＢ")
        voice "ch12.4_s_029"
        s "Why me!?{#ch12_4_n055}"
        voice "ch12.4_e_009"
        e "Never mind, hurry up!{#ch12_4_n056}"
        th "In the end, I ended up scouting three rooms ahead….{#ch12_4_t017}"

label sel_join_0150_ch12_4:
    $ show_sprites("エレオノール 平常 ポーズＢ")
    voice "ch12.4_e_010"
    e "Well, setting that aside… There's something I've been wondering about.{#ch12_4_n057}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch12.4_s_030"
    s "Yes?{#ch12_4_n058}"
    $ show_sprites("エレオノール ポーズＡ 呆れ")
    voice "ch12.4_e_011"
    e "Why do you call me Sister?{#ch12_4_n059}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch12.4_s_031"
    s "Now that you mention it, I guess I do… You're not really my sister.{#ch12_4_n060}"
    $ show_sprites("エレオノール 怒り")
    voice "ch12.4_e_012"
    e "Of course not!{#ch12_4_n061}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch12.4_s_032"
    s "But you're more of a Sister than Éléonore, somehow… Ah—maybe it's because you act like one…{#ch12_4_n062}"
    $ show_sprites("エレオノール 呆れ ポーズＢ")
    voice "ch12.4_e_013"
    e "…Saito.{#ch12_4_n063}"
    th "Killing intent!?{#ch12_4_t018}"
    voice "ch12.4_e_014"
    e "What's that supposed to mean—that I'm getting old? That I'm an old maid?{#ch12_4_n064}"
    $ show_sprites("エレオノール 怒り ポーズＢ")
    voice "ch12.4_e_015"
    e "Are you saying I'm not cute and that's why my marriage talks keep failing!?{#ch12_4_n065}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch12.4_s_033"
    s "I—I never said any such thing!{#ch12_4_n066}"
    voice "ch12.4_e_016"
    e "Silence! Stand up straight! I'll show you the heat of hellfire!!{#ch12_4_n067}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch12.4_s_034"
    s "Eeeeeek!{#ch12_4_n068}"
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＡ 怒り")
    voice "ch12.4_e_017"
    e "Don't run! If you move, you won't burn evenly!{#ch12_4_n069}"
    voice "ch12.4_s_035"
    s "That's absurd!{#ch12_4_n070}"
    $ fade_fx("flblack")
    voice "ch12.4_e_018"
    e "Burn, burn, burn!!{#ch12_4_n071}"
    $ blow_fx()  # JA seb17 + vibrate(2)
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    voice "ch12.4_s_036"
    s "Aaaagh!!{#ch12_4_n072}"
    th "And so…{#ch12_4_t019}"
    th "I fled the scene with scorch marks all over my clothes…{#ch12_4_t020}"
    stop music fadeout 2.0
    $ fade_fx("flblack")
    return

label scene0151_ch12_4:
    if ch12_move_state == "done11":
        return
    $ ch12_move_state = "done11"
    call overlay_screen("flblack", "The Moon's Blood and the Castle{#ch12_4_s003}") from _call_overlay_screen_151
    $ fade_fx("flblack", new_music="bgm09")
    th "All right, let's see what's over here…{#ch12_4_t021}"
    $ show_sprites("ギーシュ スーツ ポーズＡ 悲しみ")
    voice "ch12.4_g_001"
    g "W-Who's there!? Who's standing there!?{#ch12_4_n073}"
    voice "ch12.4_g_002"
    g "D-Do you know who I am—Guiche of the Gramont house, Guiche de Gramont!?{#ch12_4_n074}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ")
    $ show_sprites("サイト スーツ ポーズＡ 呆れ")
    voice "ch12.4_s_037"
    s "It's me.{#ch12_4_n075}"
    $ show_sprites("ギーシュ 呆れ ポーズＢ")
    voice "ch12.4_g_003"
    g "Wah… oh, it's just Saito.{#ch12_4_n076}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch12.4_s_038"
    s "Just Saito, indeed.{#ch12_4_n077}"
    voice "ch12.4_s_039"
    s "You looked pretty scared just now. Did something happen?{#ch12_4_n078}"
    $ show_sprites("ギーシュ ポーズＡ 怒り")
    voice "ch12.4_g_004"
    g "Me? Scared? Don't be ridiculous!{#ch12_4_n079}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch12.4_s_040"
    s "Hooooh.{#ch12_4_n080}"
    $ show_sprites("サイト 平常")
    voice "ch12.4_s_041"
    s "Well, you've seen this place already, so I'll be going elsewhere.{#ch12_4_n081}"
    $ show_sprites("ギーシュ 悲しみ")
    voice "ch12.4_g_005"
    g "Ugh… w-wait a moment.{#ch12_4_n082}"
    voice "ch12.4_s_042"
    s "What?{#ch12_4_n083}"
    $ show_sprites("ギーシュ ポーズＢ")
    voice "ch12.4_g_006"
    g "How does it feel in here, right now? Do you think there's really a vampire in this castle?{#ch12_4_n084}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch12.4_s_043"
    s "That's what we're looking for. See you.{#ch12_4_n085}"
    $ show_sprites("ギーシュ ポーズＡ")
    voice "ch12.4_g_007"
    g "Ah, wait a moment, Saito-kun. I'm not finished talking yet.{#ch12_4_n086}"
    $ show_sprites("サイト 疑念")
    th "Saito-kun? That's creepy.{#ch12_4_t022}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch12.4_s_044"
    s "You… are you scared?{#ch12_4_n087}"
    $ show_sprites("ギーシュ 怒り ポーズＢ")
    voice "ch12.4_g_008"
    g "Bah, don't be an idiot!{#ch12_4_n088}"
    voice "ch12.4_g_009"
    g "Me—afraid of searching a dark castle all by myself? Preposterous!{#ch12_4_n089}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch12.4_s_045"
    s "But still, it is a little creepy here, isn't it?{#ch12_4_n090}"
    voice "ch12.4_s_046"
    s "Maybe it's the size. The voice echoes strangely too…{#ch12_4_n091}"
    $ show_sprites("ギーシュ ポーズＡ 悲しみ")
    voice "ch12.4_g_010"
    g "R-Right? It's creepy, isn't it!{#ch12_4_n092}"
    voice "ch12.4_g_011"
    g "It was probably the ballroom… But so dilapidated and pitch-dark—there's nothing more unnerving.{#ch12_4_n093}"
    voice "ch12.4_g_012"
    g "I'd want to get out of a place like this as fast as possible.{#ch12_4_n094}"
    $ choice_result = None
    menu:
        "Oh, no, let's have more fun{#ch12_4_c007}":
            $ choice_result = "c1"
        "Ah, behind you!{#ch12_4_c008}":
            $ choice_result = "c2"
        "You're rather timid for Guiche{#ch12_4_c009}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト 呆れ ポーズＢ")
        voice "ch12.4_s_047"
        s "No, no, we've only just begun searching, haven't we?{#ch12_4_n095}"
        voice "ch12.4_s_048"
        s "We have to search every corner and make sure there's really no vampire here!{#ch12_4_n096}"
        $ tndl(-60)
        $ show_sprites("ギーシュ 怒り ポーズＢ")
        voice "ch12.4_g_013"
        g "Y-You like the dark that much!?{#ch12_4_n097}"
        $ show_sprites("サイト 平常")
        voice "ch12.4_s_049"
        s "Well, we are vampire hunters, aren't we?{#ch12_4_n098}"
        $ show_sprites("ギーシュ 悲しみ")
        voice "ch12.4_g_014"
        g "T-That's all well and good, but…{#ch12_4_n099}"
        $ show_sprites("サイト 笑い")
        th "He's scared, he's scared. How amusing.{#ch12_4_t023}"
        $ show_sprites("サイト 平常 ポーズＡ")
        th "Well, I suppose I shouldn't take it too far.{#ch12_4_t024}"
        jump sel_join_0151_ch12_4
    if choice_result == "c2":
        $ show_sprites("サイト 怒り ポーズＢ")
        voice "ch12.4_s_050"
        s "…A-Ah!{#ch12_4_n100}"
        $ show_sprites("ギーシュ ポーズＢ 悲しみ")
        voice "ch12.4_g_015"
        g "Wah!? W-What was that!?{#ch12_4_n101}"
        $ show_sprites("サイト ポーズＡ 怒り")
        voice "ch12.4_s_051"
        s "Just now, behind us—a white shadow!{#ch12_4_n102}"
        $ show_sprites("ギーシュ ポーズＡ 怒り")
        voice "ch12.4_g_016"
        g "Waaaaaaah!?{#ch12_4_n103}"
        $ show_sprites(None)
        $ show_sprites("サイト 呆れ ポーズＢ")
        voice "ch12.4_s_052"
        s "Hey, what are you doing hiding behind me!{#ch12_4_n104}"
        voice "ch12.4_g_017"
        g "Eeeeeek!{#ch12_4_n105}"
        $ show_sprites("サイト ポーズＡ")
        voice "ch12.4_s_053"
        s "This is hopeless… I scared him too much, didn't I.{#ch12_4_n106}"
        jump sel_join_0151_ch12_4
    else:
        $ show_sprites("サイト 呆れ ポーズＢ")
        voice "ch12.4_s_054"
        s "For Guiche, that's pretty timid, isn't it?{#ch12_4_n107}"
        voice "ch12.4_s_055"
        s "You'd think he'd be the first one charging in.{#ch12_4_n108}"
        $ tndl(60)
        $ show_sprites("ギーシュ 呆れ ポーズＢ")
        voice "ch12.4_g_018"
        g "H-Hmm, normally I wouldn't fear a bit of darkness like this—b-but…{#ch12_4_n109}"
        $ show_sprites("ギーシュ 悲しみ")
        voice "ch12.4_g_019"
        g "This place is different. It's the atmosphere, the presence… something about this castle…{#ch12_4_n110}"
        $ show_sprites("サイト 怒り")
        voice "ch12.4_s_056"
        s "H-Hey, stop it… now you're scaring me too!{#ch12_4_n111}"
        $ show_sprites("ギーシュ ポーズＡ 怒り")
        voice "ch12.4_g_020"
        g "Waaaaah!?{#ch12_4_n112}"
        $ show_sprites("サイト ポーズＡ 怒り")
        voice "ch12.4_s_057"
        s "Gyaaaaah!? What was that!{#ch12_4_n113}"
        $ show_sprites("ギーシュ ポーズＢ")
        voice "ch12.4_g_021"
        g "I-It was footsteps!{#ch12_4_n114}"
        $ show_sprites("サイト ポーズＢ")
        voice "ch12.4_s_058"
        s "Don't say that! Calm down!{#ch12_4_n115}"
        $ show_sprites("ギーシュ ポーズＡ")
        voice "ch12.4_g_022"
        g "Don't leave me! Don't leave me alone!{#ch12_4_n116}"
        voice "ch12.4_s_059"
        s "Don't cling to meeee!{#ch12_4_n117}"

label sel_join_0151_ch12_4:
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    stop music fadeout 2.0
    $ fade_fx("flblack")
    th "Somehow, I managed to calm Guiche down…{#ch12_4_t025}"
    th "Why must I end up alone with a man in a dark place!?{#ch12_4_t026}"
    th "Let's go somewhere else.{#ch12_4_t027}"
    $ fade_fx("flblack")
    return

