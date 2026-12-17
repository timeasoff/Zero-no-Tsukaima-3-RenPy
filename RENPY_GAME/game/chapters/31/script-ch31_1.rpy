# ============================================================
# Chapter 31, part 1 - script-ch31_1.rpy
# JA canon: chapter_31_scenes0332-0341.txt, scenes 0332+0333+0334+0335.
# 129 talk() (all voiced) + 21 thoughts + 1 menu (3 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM/CG, title tags K=210..213.
# ============================================================

label ch31_1:

    call overlay_screen("title", "A Serious Consultation{#ch31_1_title1}") from _call_overlay_screen_210
    $ fade_fx("控え室２ 昼", hide=True, new_music="bgmb03")  # symbolic BG/BGM PROVISIONAL
    $ dissolve_fx("ev00B", type="cg")  # PROVISIONAL symbolic CG
    voice "ch31_l_001"
    l "Suu… suu…{#ch31_1_n001}"
    voice "ch31_s_001"
    s "Phew. Seeing her sleeping like this is just like before, though.{#ch31_1_n002}"
    th "A lot happened, but now that she remembers her name, Louise seems calmer.{#ch31_1_t001}"
    th "Her distant attitude toward me has been slowly returning to normal lately.{#ch31_1_t002}"
    th "She hasn't regained all her spiritual power from the old book, but apparently enough to recover on her own.{#ch31_1_t003}"
    th "That's what Texte said, but it's a penguin talking. I don't know if it's true.{#ch31_1_t004}"
    th "Still, hearing it puts me at ease.{#ch31_1_t005}"
    th "Since Louise is getting better, Guiche, Montmorency, and the older girls decided to return to the academy.{#ch31_1_t006}"
    th "Guiche and Monmon apparently get a lot of grief from their parents for missing so many classes.{#ch31_1_t007}"
    th "I'm grateful they helped this much. Yes, yes.{#ch31_1_t008}"
    $ fade_fx("空 夜", hide=True, new_music="bgmb03")  # symbolic BG/BGM PROVISIONAL
    th "And the older girls said that as teachers, they can't take much time off.{#ch31_1_t009}"
    th "They must worry about Louise, but they have duties to fulfill… Being a noble is hard.{#ch31_1_t010}"
    th "Tiffania, Siesta, Kirche, Tabitha, and Irukukuu are still here with us.{#ch31_1_t011}"
    th "Louise sure is lucky to have everyone worrying about her.{#ch31_1_t012}"

    call overlay_screen("title", "A Serious Consultation{#ch31_1_title2}") from _call_overlay_screen_211
    $ fade_fx("控え室２ 昼", hide=True, new_music="bgmb02")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("si_基本服_平常_poseA_left")
    $ show_sprites("tf_基本服_poseA_悲しみ_right")
    voice "ch31_si_001"
    si "Saito-san, Miss Valliere. Good morning.{#ch31_1_n003}"
    voice "ch31_tf_001"
    tf "……{#ch31_1_n004}"
    $ show_sprites("tf hide")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch31_s_002"
    s "Ah, morning, Siesta, Tiffa.{#ch31_1_n005}"
    voice "ch31_si_002"
    si "Oh? Is Miss Valliere still asleep?{#ch31_1_n006}"
    voice "ch31_s_003"
    s "Hmm? Ah, sort of. She was up late last night…{#ch31_1_n007}"
    $ show_sprites("si_怒り_poseB")
    voice "ch31_si_003"
    si "Saito-san!{#ch31_1_n008}"
    $ show_sprites("s_poseB_悲しみ")
    voice "ch31_s_004"
    s "Huh?{#ch31_1_n009}"
    voice "ch31_si_004"
    si "I'm holding a frying pan right now. You should watch what you say, okay?{#ch31_1_n010}"
    voice "ch31_si_005"
    si "Depending on what you say, I might not be able to stop myself.{#ch31_1_n011}"
    $ show_sprites("s_poseA_笑い")
    voice "ch31_s_005"
    s "W-What are you saying? Nothing like you're imagining happened.{#ch31_1_n012}"
    $ show_sprites("s_呆れ")
    voice "ch31_s_006"
    s "And Louise is still ill!? Do I look like that kind of guy?{#ch31_1_n013}"
    $ show_sprites("si_疑念")
    voice "ch31_si_006"
    si "Hee~? So if she weren't ill, it'd be okay?{#ch31_1_n014}"
    $ show_sprites("s_怒り_poseB")
    voice "ch31_s_007"
    s "Hey, hey, hey! Stop, you're making this complicated. Come on, Tiffa, say something!{#ch31_1_n015}"
    $ show_sprites("si hide")
    $ show_sprites("tf_出_poseB_悲しみ_left")
    voice "ch31_tf_002"
    tf "……{#ch31_1_n016}"
    $ show_sprites("s_悲しみ")
    voice "ch31_s_008"
    s "Tiffa?{#ch31_1_n017}"
    $ show_sprites("tf_平常_poseA")
    voice "ch31_tf_003"
    tf "Eh? Ah, sorry. I think apple jam would be good.{#ch31_1_n018}"
    $ show_sprites("s hide")
    $ show_sprites("si_出_poseA_疑念_right")
    voice "ch31_si_007"
    si "Jam?{#ch31_1_n019}"
    $ show_sprites("si hide")
    $ show_sprites("s_出_poseA_疑念_right")
    voice "ch31_s_009"
    s "Apple?{#ch31_1_n020}"
    $ show_sprites("tf_悲しみ")
    voice "ch31_tf_004"
    tf "Eh, ah, sorry. Was it orange jam…?{#ch31_1_n021}"
    $ show_sprites("s_平常")
    voice "ch31_s_010"
    s "What's wrong? You look gloomy.{#ch31_1_n022}"
    $ show_sprites("s hide")
    $ show_sprites("si_出_平常_right")
    voice "ch31_si_008"
    si "Yes, she's been like that all morning. What on earth happened?{#ch31_1_n023}"
    voice "ch31_tf_005"
    tf "……{#ch31_1_n024}"
    $ show_sprites("si hide")
    $ show_sprites("s_出_怒り_poseB_right")
    voice "ch31_s_011"
    s "Hah!? Don't tell me…!?{#ch31_1_n025}"
    $ choice_result = None
    menu:
        "Hit on by Texte{#ch31_1_e01}":
            $ choice_result = "c1"
        "Manhandled by Siesta{#ch31_1_e02}":
            $ choice_result = "c2"
        "Revolution!?{#ch31_1_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("s_poseA_呆れ")
        voice "ch31_s_012"
        s "No way — did Texte hit on you?{#ch31_1_n026}"
        $ show_sprites("tf_poseB_悲しみ")
        voice "ch31_tf_006"
        tf "Eh? Ah…{#ch31_1_n027}"
        $ show_sprites("s_怒り")
        voice "ch31_s_013"
        s "No good! No matter what nice things he says, he's just a penguin!{#ch31_1_n028}"
        voice "ch31_s_014"
        s "Penguins are terrible!? They don't mind the cold, and they can't even fly!{#ch31_1_n029}"
        $ show_sprites("tf hide")
        $ show_sprites("si_出_left_疑念")
        voice "ch31_si_009"
        si "Why are you so insistent, Saito-san?{#ch31_1_n030}"
        $ show_sprites("s_poseB_悲しみ")
        voice "ch31_s_015"
        s "Eh? Ah, no, it's nothing…{#ch31_1_n031}"
        jump sel_join_333_ch31_1
    elif choice_result == "c2":
        $ show_sprites("s_poseA_呆れ")
        voice "ch31_s_016"
        s "Surely Siesta didn't do anything strange to you?{#ch31_1_n032}"
        $ show_sprites("tf hide")
        $ show_sprites("si_出_poseA_怒り_left")
        voice "ch31_si_010"
        si "No way! That's rude, Saito-san! I did nothing.{#ch31_1_n033}"
        jump sel_join_333_ch31_1
    else:
        $ show_sprites("s_poseA_呆れ")
        voice "ch31_s_017"
        s "Could Revolution have… revolutionized again?{#ch31_1_n034}"
        $ show_sprites("tf_poseB_悲しみ")
        voice "ch31_tf_007"
        tf "Revoluuution?{#ch31_1_n035}"
        $ show_sprites("s_平常")
        voice "ch31_s_018"
        s "Ah, no, never mind.{#ch31_1_n036}"
        $ show_sprites("tf hide")
        $ show_sprites("si_出_平常_poseA_left")
        voice "ch31_si_011"
        si "What does 'revolution' mean?{#ch31_1_n037}"
        $ show_sprites("s_poseB_悲しみ")
        voice "ch31_s_019"
        s "N-No… it's nothing.{#ch31_1_n038}"
        jump sel_join_333_ch31_1

label sel_join_333_ch31_1:
    $ show_sprites("s_平常_poseA")
    voice "ch31_s_020"
    s "So what happened to you, Tiffa?{#ch31_1_n039}"
    $ show_sprites("si hide")
    $ show_sprites("tf_出_poseA_悲しみ_left")
    voice "ch31_tf_008"
    tf "It's nothing, really… Truly.{#ch31_1_n040}"
    voice "ch31_s_021"
    s "Then fine. But if something's wrong, tell me without hesitation, okay?{#ch31_1_n041}"
    voice "ch31_tf_009"
    tf "…Yes. Thank you.{#ch31_1_n042}"
    $ show_sprites("tf hide")
    $ show_sprites("si_出_poseB_悲しみ_left")
    voice "ch31_si_012"
    si "Saito-san, may I say something?{#ch31_1_n043}"
    $ show_sprites("s_呆れ")
    voice "ch31_s_022"
    s "Huh? Why are you asking here, Siesta-san?{#ch31_1_n044}"
    $ show_sprites("si_怒り")
    voice "ch31_si_013"
    si "Answer me. Is it really okay to ask anything?{#ch31_1_n045}"
    $ show_sprites("s_poseB_悲しみ")
    voice "ch31_s_023"
    s "W-Well, if it's something I can do? Anything, I guess?{#ch31_1_n046}"
    $ show_sprites("si_照れ_poseB")
    voice "ch31_si_014"
    si "Then would you listen to me? Actually, I…{#ch31_1_n047}"
    $ show_sprites("si hide")
    $ show_sprites("tf_出_poseB_悲しみ_left")
    voice "ch31_tf_010"
    tf "Saito-san, I'm going back to my room. Bye.{#ch31_1_n048}"
    $ show_sprites("s_出_poseA_center_怒り")
    voice "ch31_s_024"
    s "Ah, hey, wait, Tiffa!{#ch31_1_n049}"
    $ show_sprites("si_出_照れ_poseA_center")
    voice "ch31_si_015"
    si "So, even while sleeping at the inn, I couldn't rest.{#ch31_1_n050}"
    $ show_sprites("si_笑い")
    voice "ch31_si_016"
    si "Ah, when I say 'monmon', I don't mean Miss Montmorency, okay?{#ch31_1_n051}"
    $ show_sprites("si_怒り")
    voice "ch31_si_017"
    si "Wait, you're both gone!? I thought this was my chance…{#ch31_1_n052}"
    voice "ch31_l_002"
    l "A chance for what?{#ch31_1_n053}"
    $ dissolve_fx("ev00a", type="cg")  # PROVISIONAL symbolic CG
    voice "ch31_si_018"
    si "Eek! M-Miss Valliere!? Were you awake!?{#ch31_1_n054}"
    voice "ch31_l_003"
    l "Huh? Oh, I thought Saito was here a moment ago…{#ch31_1_n055}"
    voice "ch31_l_004"
    l "Where did he go?{#ch31_1_n056}"
    voice "ch31_si_019"
    si "Well… where did he go? He vanished while I was briefly in the other world.{#ch31_1_n057}"
    voice "ch31_l_005"
    l "The other world?{#ch31_1_n058}"
    voice "ch31_si_020"
    si "Ah, no, no, it's nothing!{#ch31_1_n059}"
    voice "ch31_si_021"
    si "Sigh… Where did Saito-san go?{#ch31_1_n060}"

    call overlay_screen("title", "A Serious Consultation{#ch31_1_title3}") from _call_overlay_screen_212
    $ fade_fx("図書館外観 昼", hide=True, new_music="bgmb16")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("s_基本服_poseA_呆れ_center")
    voice "ch31_s_025"
    s "Huh, where did Tiffa go…?{#ch31_1_n061}"
    th "That look… She was clearly acting odd. If something's bothering her, I wish she'd tell me.{#ch31_1_t013}"
    $ show_sprites("df_基本服_平常_poseA_left")
    $ show_sprites("s_出_right")
    voice "ch31_df_001"
    df "Well, well, partner! Up to your bad habits again?{#ch31_1_n062}"
    $ show_sprites("s_poseB")
    voice "ch31_s_026"
    s "What do you mean, bad habits, Derf? I'm not…{#ch31_1_n063}"
    voice "ch31_s_027"
    s "Besides, if a friend is worried, of course you listen, right?{#ch31_1_n064}"
    voice "ch31_df_002"
    df "Hmm, well, yes. Wow, you're something, partner! Derf is impressed!{#ch31_1_n065}"
    $ show_sprites("s_平常_poseA")
    voice "ch31_s_028"
    s "So, that's that. You're my partner, right, Derf?{#ch31_1_n066}"
    $ show_sprites("df_照れ")
    voice "ch31_df_003"
    df "Aw, come on, saying it now. Hearing it again makes me blush.{#ch31_1_n067}"
    voice "ch31_s_029"
    s "So I'm asking you, Derf. What's Tiffa worried about? Could it be…?{#ch31_1_n068}"
    $ show_sprites("df_悲しみ")
    voice "ch31_df_004"
    df "…Heh, heh. I figured it'd be something like that.{#ch31_1_n069}"
    $ show_sprites("df_平常")
    voice "ch31_df_005"
    df "I know what you're trying to say, partner. That elf girl is a void user too.{#ch31_1_n070}"
    voice "ch31_df_006"
    df "She's worried about that power, isn't she?{#ch31_1_n071}"
    voice "ch31_s_030"
    s "Yeah, pretty much. She's kind, so I figured she wouldn't be like Louise.{#ch31_1_n072}"
    voice "ch31_df_007"
    df "Well, there's one thing I do know right now.{#ch31_1_n073}"
    $ show_sprites("s_poseB_笑い")
    voice "ch31_s_031"
    s "Oh, what is it? Spit it out! That's the legendary sword for you!{#ch31_1_n074}"
    $ show_sprites("df_笑い")
    voice "ch31_df_008"
    df "That I don't know a damn thing.{#ch31_1_n075}"
    $ show_sprites("s_疑念")
    voice "ch31_s_032"
    s "…You're something, you know that?{#ch31_1_n076}"
    $ show_sprites("df_平常")
    voice "ch31_df_009"
    df "Of course. I can talk a bit and I've lived a long time. That's all I am — just a sword.{#ch31_1_n077}"
    voice "ch31_df_010"
    df "How could someone like me read a girl's feelings?{#ch31_1_n078}"
    voice "ch31_df_011"
    df "Naturally, you won't know what matters until you hear it from her, right? Am I wrong, partner?{#ch31_1_n079}"
    $ show_sprites("s_平常_poseA")
    voice "ch31_s_033"
    s "…Yeah, you're right. All right, I'll find Tiffa and talk to her.{#ch31_1_n080}"

    call overlay_screen("title", "A Serious Consultation{#ch31_1_title4}") from _call_overlay_screen_213
    $ fade_fx("図書館内部 昼", hide=True, new_music="bgm27")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("df_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_poseA_呆れ_right")
    voice "ch31_s_034"
    s "Hmm, she's nowhere again… I thought I searched pretty hard.{#ch31_1_n081}"
    voice "ch31_df_012"
    df "Oh, partner! Isn't that the elf girl standing over there!?{#ch31_1_n082}"
    voice "ch31_s_035"
    s "Hmm? Ah!{#ch31_1_n083}"
    $ show_sprites("s_笑い")
    voice "ch31_s_036"
    s "No mistake! It's Tiffa!{#ch31_1_n084}"
    voice "ch31_s_037"
    s "Hey, Tiffa! You were here all along?{#ch31_1_n085}"
    $ fade_fx("図書館２Ｆ 夜", hide=True, new_music="bgm27")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("tf_基本服_poseA_悲しみ_left")
    $ show_sprites("s_出_right")
    voice "ch31_tf_011"
    tf "Ah… Saito-san…{#ch31_1_n086}"
    $ show_sprites("s_平常")
    voice "ch31_s_038"
    s "Man, I looked all over for you.{#ch31_1_n087}"
    $ show_sprites("tf_poseB")
    voice "ch31_tf_012"
    tf "Me? Why?{#ch31_1_n088}"
    $ show_sprites("s_poseB")
    voice "ch31_s_039"
    s "Well, I was worried. You were acting strange earlier, right?{#ch31_1_n089}"
    voice "ch31_tf_013"
    tf "……{#ch31_1_n090}"
    voice "ch31_s_040"
    s "You've got something on your mind, don't you? If you'd like, tell me — if I'm okay, that is.{#ch31_1_n091}"
    $ show_sprites("tf_poseA")
    voice "ch31_tf_014"
    tf "…Yes. Thank you. *sniff*{#ch31_1_n092}"
    $ show_sprites("s_悲しみ")
    voice "ch31_s_041"
    s "H-Hey? Don't cry! Is it really that serious!?{#ch31_1_n093}"
    $ show_sprites("tf_平常")
    voice "ch31_tf_015"
    tf "No, that's not it. I'm just happy that someone cares about me so much…{#ch31_1_n094}"
    voice "ch31_s_042"
    s "Of course. We're friends, aren't we?{#ch31_1_n095}"
    voice "ch31_tf_016"
    tf "Mm!{#ch31_1_n096}"
    $ show_sprites("s_poseA_笑い")
    voice "ch31_s_043"
    s "Now then, milady. Will you confide your troubles in me?{#ch31_1_n097}"
    voice "ch31_s_044"
    s "Then, anything but money and savings — I'll listen to it all.{#ch31_1_n098}"
    $ show_sprites("tf_悲しみ")
    voice "ch31_tf_017"
    tf "Mm… Um. I… I still think I'm strange…{#ch31_1_n099}"
    $ show_sprites("s_poseB_悲しみ")
    voice "ch31_s_045"
    s "Strange?{#ch31_1_n100}"
    $ show_sprites("s_poseA")
    th "Ah, right. Tiffa's half elf, half human.{#ch31_1_t014}"
    th "She lived in the forest until now, but since coming to the city with us, she's started noticing how she differs from humans.{#ch31_1_t015}"
    $ show_sprites("s_平常")
    voice "ch31_s_046"
    s "No, don't say that. You're normal, Tiffa. There's nothing strange about you.{#ch31_1_n101}"
    voice "ch31_tf_018"
    tf "Do you think so? But when I compare myself, I feel completely different from everyone else.{#ch31_1_n102}"
    voice "ch31_s_047"
    s "It's just your imagination.{#ch31_1_n103}"
    voice "ch31_tf_019"
    tf "But mine is bigger than Siesta's or Kirche's, isn't it?{#ch31_1_n104}"
    $ show_sprites("s_呆れ_poseB")
    voice "ch31_s_048"
    s "Bigger than Siesta or Kirche…? What are you talking about?{#ch31_1_n105}"
    $ show_sprites("tf_照れ")
    voice "ch31_tf_020"
    tf "So… um… lend me your ear. You see?{#ch31_1_n106}"
    $ show_sprites("s_照れ")
    voice "ch31_s_049"
    s "Mm, are we talking about chests!?{#ch31_1_n107}"
    voice "ch31_tf_021"
    tf "Saito-san, keep your voice down!{#ch31_1_n108}"
    $ show_sprites("s_呆れ")
    voice "ch31_s_050"
    s "Ah, s-sorry. But… so… chest, huh.{#ch31_1_n109}"
    $ show_sprites("s_平常_poseA")
    th "Tiffa certainly is… well-endowed. No, even saying that is rude.{#ch31_1_t016}"
    th "A bust revolution — nothing else describes it.{#ch31_1_t017}"
    voice "ch31_s_051"
    s "……{#ch31_1_n110}"
    $ show_sprites("tf_悲しみ")
    voice "ch31_tf_022"
    tf "U-Um… S-Saito-san? If you stare so much… I…{#ch31_1_n111}"
    $ show_sprites("s_poseB")
    voice "ch31_s_052"
    s "Ah, sorry! But you shouldn't worry so much. Having a big chest is a good thing, right?{#ch31_1_n112}"
    voice "ch31_tf_023"
    tf "Maybe so… But it's still abnormal. I compare myself every time I meet another woman.{#ch31_1_n113}"
    $ show_sprites("s_疑念")
    th "You were doing that?{#ch31_1_t018}"
    voice "ch31_tf_024"
    tf "Even so, they're too big. Too big. Honestly, abnormally big…{#ch31_1_n114}"
    $ show_sprites("s_悲しみ")
    th "So that's what she was worried about… In a way, that's a luxury problem.{#ch31_1_t019}"
    $ show_sprites("s_poseA")
    th "If Louise heard that, she'd faint from shock. The rich and the poor. Life is so complicated…{#ch31_1_t020}"
    voice "ch31_tf_025"
    tf "A-And Louise… well, she barely has any.{#ch31_1_n115}"
    $ show_sprites("s_怒り")
    voice "ch31_s_053"
    s "Whoa!?{#ch31_1_n116}"
    $ show_sprites("tf_呆れ_poseB")
    voice "ch31_tf_026"
    tf "What's wrong, Saito-san? Looking around all of a sudden.{#ch31_1_n117}"
    $ show_sprites("s_poseB")
    voice "ch31_s_054"
    s "Comrade Tiffa, that remark is far too dangerous! You'll be arrested for counter-revolutionary thought!{#ch31_1_n118}"
    $ show_sprites("tf_poseA_悲しみ")
    voice "ch31_tf_027"
    tf "C-Counter-revolution? Ah, sorry. I don't really understand.{#ch31_1_n119}"
    $ show_sprites("s_悲しみ")
    voice "ch31_s_055"
    s "Ah. Ah, s-sorry, I got carried away. Forgive me, Comrade Tiffa.{#ch31_1_n120}"
    voice "ch31_tf_028"
    tf "What's with this 'comrade' thing you've been saying?{#ch31_1_n121}"
    $ show_sprites("s_poseA")
    voice "ch31_s_056"
    s "Well, don't sweat the details. But chests differ from person to person. Stop worrying about it, Tiffa.{#ch31_1_n122}"
    voice "ch31_tf_029"
    tf "Mm… Maybe so… but… *sigh*{#ch31_1_n123}"
    th "Hmm, she's really worried. And it's something I, a guy, can't understand. Hmm, in that case…{#ch31_1_t021}"
    $ show_sprites("s_平常")
    voice "ch31_s_057"
    s "Say, Tiffa. If it bothers you so much, why not ask another girl?{#ch31_1_n124}"
    voice "ch31_tf_030"
    tf "Eh?{#ch31_1_n125}"
    voice "ch31_s_058"
    s "This is something you should ask the other girls rather than me. I'll come with you.{#ch31_1_n126}"
    $ show_sprites("tf_平常_poseB")
    voice "ch31_tf_031"
    tf "M-Mm, yes. Sorry for making it weird.{#ch31_1_n127}"
    voice "ch31_s_059"
    s "No, it's fine. Louise has calmed down too. Well, let's go.{#ch31_1_n128}"
    voice "ch31_tf_032"
    tf "Mm!{#ch31_1_n129}"

    # scene 0335 end: 【移動】 控え室→0338 / 図書館１Ｆ→0339 /
    #   図書館２Ｆ→0340 / 城内→0341 (hub targets in 31_2/31_3).
    # moveinit/moveadd/move not ported; sprite_choice leads to those labels.
    $ sprite_choice([
        {"text": "The waiting room", "target": "scene0338_ch31_2"},
        {"text": "Library, 1st floor", "target": "scene0339_ch31_3"},
        {"text": "Library, 2nd floor", "target": "scene0340_ch31_3"},
        {"text": "Inside the castle", "target": "scene0341_ch31_3"},
    ])


    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    jump ch31_2


# PROVISIONAL E7 stub - removed when part 31_2 is ported.
label ch31_2:
    return
