# RENPY_GAME/game/chapters/5/script-ch5_3.rpy
# Part 5_3: canonical JA source chapter_05_scenes0046-0057.txt lines 919-1405
# inclusive (scenes 0051-0054, first branches). 134 utterances / 122 voices:
# 53 Louise, 47 Saito, 15 Irukukuu, 7 Henrietta. EN base written from JA;
# JA/RU pairs in tl/. Exact arguments: events_full scenes 0051-0054
# (events 3337-5062; utterances 3369-5057). Overlay K=52..55 (prev max=51).
# BG/CG/SPRITE/BGM/SE/LAYER/VIBRATE: no proven id->asset mapping -> PROVISIONAL,
# not ported (see WORKFLOW/reports/ch5/3.md); title cards only.
# JA 1406+ (third choice branch, *sel_join body) is outside this part -> 5_4.

label ch5_3:

    # JA 920 / events_full 3344: title card (scene 0051)
    call overlay_screen("title", "The Magical Girl Is Very Busy{#ch5_3_s51}") from _call_overlay_screen_52
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgm24")
    $ show_sprites(("ルイズ ポーズＡ 悲しみ 魔法少女",))
    voice "ch5.s_117"
    s "Tch. With the fire closing in on every side, it's hotter than I can stand.{#ch5_3_n001}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ",))
    voice "ch5.l_125"
    l "The building's about to collapse…. But I have to hold on until the fire engines get here.{#ch5_3_n002}"
    th "Ever since we came into this building, Louise has been running nonstop.{#ch5_3_n003}"
    th "And she went out of her way to save people who were trapped, so she must be exhausted.{#ch5_3_n004}"
    th "At a time like this, all I can do is tag along. It's frustrating beyond belief.{#ch5_3_n005}"
    $ show_sprites(("ルイズ ポーズＡ 悲しみ",))
    voice "ch5.l_126"
    l "Saito, don't you dare run out on me halfway, okay?{#ch5_3_n006}"
    voice "ch5.s_118"
    s "Who says I'd run? If I were the running type, I wouldn't have dived in here in the first place.{#ch5_3_n007}"
    voice "ch5.s_119"
    s "Besides, there's no way I could leave you behind and run, is there?{#ch5_3_n008}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_127"
    l "True. You're my familiar, so I won't forgive you for running off.{#ch5_3_n009}"
    voice "ch5.s_120"
    s "More importantly, Louise — are you all right? You're starting to look really worn out.{#ch5_3_n010}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_128"
    l "Can't be helped. I've been running around this whole time.{#ch5_3_n011}"
    voice "ch5.s_121"
    s "Louise, I hate to say it, but shouldn't we turn back for now?{#ch5_3_n012}"
    voice "ch5.s_122"
    s "If you get caught up in this yourself while trying to save everyone….{#ch5_3_n013}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_129"
    l "What are you saying? I'm a magical girl. I can't back down over something like this.{#ch5_3_n014}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_130"
    l "And you'll save me if I'm in danger, won't you?{#ch5_3_n015}"
    voice "ch5.s_123"
    s "Of course! If anything happens, I'll crawl to get you to safety, Louise.{#ch5_3_n016}"
    voice "ch5.l_131"
    l "Mm. I'm counting on it.{#ch5_3_n017}"
    th "　・　・　・{#ch5_3_n018}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ ポーズＢ 悲しみ 魔法少女",))
    voice "ch5.l_132"
    l "Hah… hah…. The flames have closed in. I can't go on….{#ch5_3_n019}"
    voice "ch5.s_124"
    s "Hang in there, Louise!{#ch5_3_n020}"
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.l_133"
    l "Mm, thank you, Saito.{#ch5_3_n021}"
    th "Damn it. All I can do is cheer her on — pathetic!{#ch5_3_n022}"
    voice "ch5.s_125"
    s "Louise, watch out!{#ch5_3_n023}"
    stop sound
    $ blow_fx()
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ show_sprites(None)
    voice "ch5.s_126"
    s "Whew, that was close….{#ch5_3_n024}"
    th "Barely in time — I rammed into Louise, and the falling pillar missed her.{#ch5_3_n025}"
    $ show_sprites(("ルイズ ポーズＡ 怒り 魔法少女",))
    voice "ch5.l_134"
    l "Ow… Hey, what did you do that for?!{#ch5_3_n026}"
    voice "ch5.s_127"
    s "I saved you, and you're still complaining?!{#ch5_3_n027}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ 魔法少女",))
    voice "ch5.l_135"
    l "Huh? …Ah. I-I'm sorry.{#ch5_3_n028}"
    voice "ch5.s_128"
    s "It's fine. I said I'd protect Louise. So that's all I did.{#ch5_3_n029}"
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.l_136"
    l "Mm, thank you, Saito.{#ch5_3_n030}"
    voice "ch5.s_129"
    s "Hey, I can hear voices over there!{#ch5_3_n031}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ 魔法少女",))
    voice "ch5.l_137"
    l "Tch, the fire's stronger than ever. What should I do…?{#ch5_3_n032}"
    voice "ch5.s_130"
    s "Louise, you're the magical girl who saves everyone, right? Then believe in yourself!{#ch5_3_n033}"
    $ show_sprites(("ルイズ 平常 ポーズＢ 魔法少女",))
    voice "ch5.l_138"
    l "Right. If I'm going to hesitate, I might as well try! Here goes!{#ch5_3_n034}"
    stop sound
    play sound seb17
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    voice "ch5.s_131"
    s "The fire went out!?{#ch5_3_n035}"
    th "Oh, right!! She used the explosion to suck the oxygen out of the air and put out the fire.{#ch5_3_n036}"
    th "Conveniently, everyone's alive — let's just say it's probably thanks to Louise's magic….{#ch5_3_n037}"
    $ show_sprites(("ルイズ ポーズＡ 悲しみ 魔法少女",))
    voice "ch5.l_139"
    l "Whew, somehow it worked out. I'm completely wiped….{#ch5_3_n038}"
    voice "ch5.s_132"
    s "You did great. But there are still people to save, you know?{#ch5_3_n039}"
    $ show_sprites(("ルイズ 平常 ポーズＢ 魔法少女",))
    voice "ch5.l_140"
    l "Right. Well then, let's go.{#ch5_3_n040}"

    # S9: when scene 0051 is played as the M01 移動 side trip, MAPDEST move()
    # returns to BK2B_03 (scene 0049) — end the trip here; the basic line
    # continues with 0049 -> 0050 -> this scene again.
    if ch5_move_chosen is not None:
        $ ch5_move_chosen = None
        return
    # JA 1060 / events_full 3852: next(BK2B_06.ks) -> scene 0052
    jump ch5_3_s52

label ch5_3_s52:

    # JA 1062 / events_full 3860: title card (scene 0052)
    call overlay_screen("title", "The Magical Girl Is Very Busy{#ch5_3_s52}") from _call_overlay_screen_53
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgma17")
    $ show_sprites(("シルフィード 学生服 ポーズＢ 悲しみ",))
    voice "ch5.il_001"
    il "What to do, what to do! Why is this happening to Irukukuu?{#ch5_3_n041}"
    voice "ch5.il_002"
    il "It's nothing but fire all around, it's hot, and there's nowhere to run.{#ch5_3_n042}"
    $ show_sprites(("シルフィード ポーズＡ",))
    voice "ch5.il_003"
    il "I've been calling and calling, but nobody comes, and I can't find anyone else either.{#ch5_3_n043}"
    voice "ch5.il_004"
    il "Mother, Father… Irukukuu is going to become yakitori in a place beyond sight.{#ch5_3_n044}"
    $ show_sprites(("シルフィード ポーズＢ",))
    voice "ch5.il_005"
    il "And, big sister… Take pity on your little sister's short life. Squeak, squeak.{#ch5_3_n045}"
    voice "ch5.s_133"
    s "………{#ch5_3_n046}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ ポーズＡ 魔法少女 疑念",))
    voice "ch5.l_141"
    l "………{#ch5_3_n047}"
    voice "ch5.s_134"
    s "…Say, shouldn't we call out to her already?{#ch5_3_n048}"
    $ show_sprites(("ルイズ 平常 ポーズＢ 魔法少女",))
    voice "ch5.l_142"
    l "True. My ears are starting to hurt, too.{#ch5_3_n049}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ",))
    $ show_sprites(("シルフィード 平常",))
    voice "ch5.il_006"
    il "Eh… Huh? Did you come to save me?{#ch5_3_n050}"
    $ show_sprites(("ルイズ ポーズＡ 笑い",))
    voice "ch5.l_143"
    l "That's right. You're safe now.{#ch5_3_n051}"
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ show_sprites(("シルフィード ポーズＡ 笑い",))
    voice "ch5.il_007"
    il "Thank you, Saito!{#ch5_3_n052}"
    voice "ch5.s_135"
    s "Whoa, don't just hug me! …Ah, but maybe I don't mind.{#ch5_3_n053}"
    $ show_sprites(("シルフィード 悲しみ",))
    voice "ch5.il_008"
    il "Thank you, Saito! I was sooo scared!{#ch5_3_n054}"
    voice "ch5.s_136"
    s "There, there. It's all right now.{#ch5_3_n055}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_144"
    l "Hey, how long are you going to keep hugging him? Get away from Saito!{#ch5_3_n056}"
    voice "ch5.s_137"
    s "There, there. She was scared, so cut her some slack.{#ch5_3_n057}"
    $ show_sprites(("ルイズ ポーズＡ 怒り",))
    voice "ch5.l_145"
    l "Don't you dare mutter such nonsense with that lecherous grin on your face!{#ch5_3_n058}"
    $ show_sprites(("シルフィード 照れ ポーズＡ",))
    voice "ch5.il_009"
    il "Saito's all fluffy and feels nice. I want to touch him a little more.{#ch5_3_n059}"
    voice "ch5.s_138"
    s "Eh? Wait, no, not there… Man, that's bad!{#ch5_3_n060}"
    stop music fadeout 0.5
    play music bgma20
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_146"
    l "H-Hey! What do you think you're doing?!{#ch5_3_n061}"
    $ show_sprites(("シルフィード ポーズＢ",))
    voice "ch5.il_010"
    il "So fluffy and cute~{#ch5_3_n062}"
    voice "ch5.s_139"
    s "I said not there! Louise, help me!{#ch5_3_n063}"
    $ show_sprites(("ルイズ ポーズＡ 疑念",))
    voice "ch5.l_147"
    l "H-Heh… So that lecherous look is the face of a dog asking for help?{#ch5_3_n064}"
    voice "ch5.s_140"
    s "Hold on, that's not my fault!{#ch5_3_n065}"
    $ fade_fx("flblack")
    voice "ch5.l_148"
    l "Saito, you… idiooooot!{#ch5_3_n066}"
    stop sound
    play sound seb17
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    voice "ch5.il_011"
    il "Saito went somewhere. He became a star.{#ch5_3_n067}"
    $ fade_fx("flblack")
    $ show_sprites(("シルフィード 笑い",))
    $ show_sprites(("ルイズ ポーズＡ 魔法少女 疑念",))
    voice "ch5.l_149"
    l "Honestly, she's utterly shameless. Are you hurt, Irukukuu?{#ch5_3_n068}"
    voice "ch5.il_012"
    il "Mm. Thank you, Louise.{#ch5_3_n069}"
    $ show_sprites(("ルイズ 照れ ポーズＡ",))
    voice "ch5.l_150"
    l "I-It's not like I did anything worth thanking me for.{#ch5_3_n070}"
    $ show_sprites(("シルフィード 平常 ポーズＢ",))
    voice "ch5.il_013"
    il "No. If you hadn't saved me, who knows what would've become of me. Thank you, really!{#ch5_3_n071}"
    $ show_sprites(("ルイズ 照れ ポーズＢ",))
    voice "ch5.l_151"
    l "U-Um… N-Never mind, just go home already!{#ch5_3_n072}"
    $ show_sprites(("シルフィード 笑い",))
    voice "ch5.il_014"
    il "Okay. My big sister might be worried, so I'll go back soon. Thank you, Louise!{#ch5_3_n073}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ",))
    voice "ch5.l_152"
    l "Honestly, you don't have to say it over and over — I get it!{#ch5_3_n074}"
    $ show_sprites(("シルフィード 平常",))
    voice "ch5.il_015"
    il "Well then, bye-bye!{#ch5_3_n075}"
    stop music fadeout 0.5
    $ fade_fx("flblack", new_music="bgmb05")
    $ show_sprites(("ルイズ 平常",))
    voice "ch5.l_153"
    l "Whew, she's finally gone. Still, I'm glad she wasn't hurt.{#ch5_3_n076}"
    voice "ch5.s_141"
    s "Um… I'm seriously injured, you know.{#ch5_3_n077}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_154"
    l "You brought that on yourself.{#ch5_3_n078}"
    voice "ch5.s_142"
    s "Th-That's not fair… It wasn't even my fault.{#ch5_3_n079}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_155"
    l "Come on, what are you doing? Let's go home.{#ch5_3_n080}"
    voice "ch5.s_143"
    s "O-Okay.{#ch5_3_n081}"
    th "Well, at least that's one thing settled, I guess.{#ch5_3_n082}"

    # JA 1221 / events_full 4405: next(BK2B_07.ks) -> scene 0053
    jump ch5_3_s53

label ch5_3_s53:

    # JA 1223 / events_full 4413: title card (scene 0053)
    call overlay_screen("title", "The Magical Girl Is Very Busy{#ch5_3_s53}") from _call_overlay_screen_54
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgma13")
    voice "ch5.l_156"
    l "Whew, I'm really tired today.{#ch5_3_n083}"
    voice "ch5.s_144"
    s "Good work today. You really did your best.{#ch5_3_n084}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 平常 ポーズＡ 貴族服",))
    voice "ch5.l_157"
    l "Really. We've been collecting points for ages, and today's the first time I actually helped anyone, isn't it?{#ch5_3_n085}"
    voice "ch5.s_145"
    s "So that means you weren't really helping seriously until now?{#ch5_3_n086}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_158"
    l "How rude. I've always done exactly the helping my points require.{#ch5_3_n087}"
    th "Is that so? Sounds fishy to me.{#ch5_3_n088}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_159"
    l "What's with that look? You're doubting me.{#ch5_3_n089}"
    voice "ch5.s_146"
    s "N-No, nothing at all. A familiar would never doubt his master, would he?{#ch5_3_n090}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_160"
    l "Really? Well, as long as you say so.{#ch5_3_n091}"
    voice "ch5.s_147"
    s "Phew….{#ch5_3_n092}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_161"
    l "But why did I help out so much today, I wonder?{#ch5_3_n093}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5.l_162"
    l "Until now, I hated helping with a passion.{#ch5_3_n094}"
    voice "ch5.s_148"
    s "You hated it that much?{#ch5_3_n095}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_163"
    l "Because it's a hassle. And helping wears me out. If it weren't for the curse, I'd never do it.{#ch5_3_n096}"
    $ show_sprites(("ルイズ 照れ ポーズＡ",))
    voice "ch5.l_164"
    l "And that outfit is embarrassing, too.{#ch5_3_n097}"
    voice "ch5.s_149"
    s "You think so? I thought it suited you, actually.{#ch5_3_n098}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_165"
    l "I-I wasn't asking for your opinion!{#ch5_3_n099}"
    voice "ch5.s_150"
    s "Hey, hey, whatever you say.{#ch5_3_n100}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_166"
    l "…But now it feels a little different.{#ch5_3_n101}"
    voice "ch5.s_151"
    s "Different? What do you mean?{#ch5_3_n102}"
    voice "ch5.l_167"
    l "I don't really know how to put it… but maybe it isn't so bad, or something.{#ch5_3_n103}"
    voice "ch5.s_152"
    s "Huh. That's quite a change of heart. Did something good happen?{#ch5_3_n104}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_168"
    l "Mm, I don't know. Maybe it's because Saito cheered me on. I felt a little happy then.{#ch5_3_n105}"
    th "I see. So even a dog like me can be of some use.{#ch5_3_n106}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_169"
    l "Well, whatever. I'm tired, so let's go to bed early, shall we?{#ch5_3_n107}"
    voice "ch5.s_153"
    s "Yeah, you're right.{#ch5_3_n108}"
    $ show_sprites(("ルイズ ポーズＢ 笑い",))
    voice "ch5.l_170"
    l "Come here, Saito. Sleep with me.{#ch5_3_n109}"
    voice "ch5.s_154"
    s "Seriously!? All right!{#ch5_3_n110}"
    $ fade_fx("flblack")
    voice "ch5.l_171"
    l "Honestly, I don't know what you're so happy about. Well, good night.{#ch5_3_n111}"
    voice "ch5.s_155"
    s "Good night, Louise.{#ch5_3_n112}"
    th "And later, Louise gets dragged into a magical duel with the world at stake — but that's a story for another time….{#ch5_3_n113}"

    # JA 1329 scene 0054 = BK2B_M00.KS, target of 5_2's 【移動】 M00.
    jump ch5_3_map_00

label ch5_3_map_00:

    # JA 1330 / events_full 4801: title card (scene 0054)
    call overlay_screen("title", "The Magical Girl Is Very Busy{#ch5_3_s54}") from _call_overlay_screen_55
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgm08")
    $ show_sprites(("アンリエッタ 学生服 ポーズＢ 悲しみ",))
    voice "ch5.h_001"
    h "Oh dear. This is a problem.{#ch5_3_n114}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ",))
    $ show_sprites(("ルイズ 平常 ポーズＡ 魔法少女",))
    voice "ch5.l_172"
    l "Henrietta! You look troubled. Let the magical girl Louise lend you a hand!{#ch5_3_n115}"
    # JA 1352 / events_full 4850-4852: f.like_anl+=20 (clamp 255)
    $ update_sympathy(20, char_key="henrietta")
    $ show_sprites(("アンリエッタ 平常 ポーズＡ",))
    voice "ch5.h_002"
    h "Oh, Louise. And hello to you too, familiar.{#ch5_3_n116}"
    voice "ch5.s_156"
    s "What's the point of a magical girl whose identity is already blown?{#ch5_3_n117}"
    $ show_sprites(("アンリエッタ ポーズＢ",))
    voice "ch5.h_003"
    h "Now, now, familiar. You shouldn't fret over small details.{#ch5_3_n118}"
    voice "ch5.s_157"
    s "I-Is that so?{#ch5_3_n119}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5.l_173"
    l "Hey, you stupid dog. Don't get so familiar with Henrietta.{#ch5_3_n120}"
    voice "ch5.s_158"
    s "Why not? Besides, the princess looks pretty cute in that uniform.{#ch5_3_n121}"
    $ show_sprites(("アンリエッタ 照れ ポーズＡ",))
    voice "ch5.h_004"
    h "Oh my. Honestly, familiar…{#ch5_3_n122}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5.l_174"
    l "What's with that moony look…? A-Anyway, Henrietta, what seems to be the trouble?{#ch5_3_n123}"
    $ show_sprites(("アンリエッタ 平常 ポーズＡ",))
    voice "ch5.h_005"
    h "The fact is, I'm putting together the student council's financial report.{#ch5_3_n124}"
    $ show_sprites(("アンリエッタ ポーズＡ 悲しみ",))
    voice "ch5.h_006"
    h "But there's so much paperwork that I don't think I can finish it in time as things stand.{#ch5_3_n125}"
    $ show_sprites(("ルイズ ポーズＢ",))
    voice "ch5.l_175"
    l "Leave it to me, Henrietta! The magical girl Louise will help you!{#ch5_3_n126}"
    $ show_sprites(("アンリエッタ ポーズＢ 笑い",))
    voice "ch5.h_007"
    h "Oh, thank you, Louise!{#ch5_3_n127}"
    voice "ch5.s_159"
    s "What should I do, then?{#ch5_3_n128}"

    # JA 1386-1388 / events_full 4988-4991: seladd x3 + select
    $ choice_result = None
    menu:
        "I'll help too{#ch5_3_c01}":
            $ choice_result = "ch5_3_54_help"
        "I'll cheer Louise and the others on{#ch5_3_c02}":
            $ choice_result = "ch5_3_54_cheer"
        "I'll go kill some time{#ch5_3_c03}":
            $ choice_result = "ch5_3_54_pass"
    if choice_result == "ch5_3_54_help":
        jump ch5_3_54_help
    if choice_result == "ch5_3_54_cheer":
        jump ch5_3_54_cheer
    if choice_result == "ch5_3_54_pass":
        jump ch5_3_54_pass
    jump ch5_3_54_help

# events_full 4992: label *sel1_1
label ch5_3_54_help:

    voice "ch5.s_160"
    s "I'll help too. Though I'm a dog, so I don't know what I can do.{#ch5_3_n129}"
    # JA 1391-1392 / events_full 5003-5007: f.like_riz+=10 (clamp 255);
    # ツンデレパラメータ 80 — tundere scale added ($ tndl)
    $ update_sympathy(10, char_key="louise")
    $ tndl(80)
    # events_full 5010: goto *sel_join
    jump ch5_3_54_join

# events_full 5011: label *sel1_2
label ch5_3_54_cheer:

    voice "ch5.s_161"
    s "I can't be of use the way I am. At least I can cheer you on.{#ch5_3_n130}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ",))
    voice "ch5.l_176"
    l "What are you talking about? You're helping too.{#ch5_3_n131}"
    voice "ch5.s_162"
    s "Hah? How?{#ch5_3_n132}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5.l_177"
    l "Figure that much out for yourself.{#ch5_3_n133}"
    voice "ch5.s_163"
    s "O-Okay. Then allow me to help.{#ch5_3_n134}"
    # events_full 5062: goto *sel_join
    jump ch5_3_54_join

# events_full 5063: label *sel1_3 — its dialogue starts at JA 1406 (outside part)
label ch5_3_54_pass:

    # PROVISIONAL: third branch and its -10/tundere -80 (events 5075-5079)
    # are in 5_4 (JA 1406+); hand off without inventing a target scene.
    jump ch5_4

# events_full 5144: label *sel_join — body after JA 1405, in 5_4.
# S4 fixed this hand-off: the join body is ch5_4_54_join, not the third branch ch5_4.
label ch5_3_54_join:

    jump ch5_4_54_join
