# RENPY_GAME/game/chapters/11/script-ch11_3.rpy
# Part 11_3: canonical JA source chapter_11_scenes0126-0137.txt lines 897-1395
# (scenes 0131-0133 up to the end of scene 0133; 109 voices). EN base from JA.
# JA/RU pairs live in tl/. Overlay K=131..133. End of part: jump ch11_4 (часть 11_4).
# PROVISIONAL by AGENTS 6: sprite tags from source tokens (tagname + true
# flags except 出/消去/左/右/中/中央); symbolic BGM/CG/BG names, no invented tK.
# Duplicated voice ids 8105-8110 / 16138-16142 are separate utterances.

label ch11_3:
label scene0131_ch11_3:
    call overlay_screen("title", "The Princess Who Never Laughs{#ch11_3_s01}") from _call_overlay_screen_131
    $ fade_fx("flblack", new_music="bgma09")  # PROVISIONAL: JA BGM bgma09, no numeric K
    th "After that, Louise's story went on and on. She was all worked up over things that really didn't matter at all…{#ch11_3_t001}"
    $ fade_fx("flblack")
    $ show_sprites("ルイズ ポーズＡ 貴族服 通常")
    $ show_sprites("サイト ポーズＡ 呆れ 貴族服")
    voice "ch11.3_unk_001"
    unk "So, what do you think?{#ch11_3_n001}"
    voice "ch11.3_s_001"
    s "Well, I'd be irritated too, I guess.{#ch11_3_n002}"
    $ show_sprites("ルイズ ポーズＡ 笑い")
    voice "ch11.3_unk_002"
    unk "Wait — do you actually understand how I feel?{#ch11_3_n003}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch11.3_s_002"
    s "Yeah, I understand the feeling. There's no shortage of irritating things in this world.{#ch11_3_n004}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch11.3_unk_003"
    unk "Y-Yes, exactly!{#ch11_3_n005}"
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch11.3_unk_004"
    unk "Hmph. Commoners spend the whole day looking carefree and happy, don't they!{#ch11_3_n006}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch11.3_unk_005"
    unk "Nobles have to watch everyone's faces every day and follow all these ridiculous rules. It's hard on us all the time!!{#ch11_3_n007}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch11.3_unk_006"
    unk "I'm irritated all the time, and that's putting it mildly.{#ch11_3_n008}"
    voice "ch11.3_s_003"
    s "……{#ch11_3_n009}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    th "The Louise in this book seems never to have set foot outside…{#ch11_3_t002}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch11.3_unk_007"
    unk "W-What's with you! Going quiet all of a sudden! Are you saying I'm wrong?{#ch11_3_n010}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch11.3_s_004"
    s "No, that's not it at all. It's perfectly natural for you to be irritated.{#ch11_3_n011}"
    voice "ch11.3_s_005"
    s "But everyone has their own share of worries and irritations.{#ch11_3_n012}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch11.3_s_006"
    s "Commoners have commoner's problems, nobles have noble's problems. Everyone's got something.{#ch11_3_n013}"
    voice "ch11.3_s_007"
    s "You'd do better to stop convincing yourself that you're the unluckiest person in the world.{#ch11_3_n014}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch11.3_s_008"
    s "I think it'd be better to think about something more fun instead.{#ch11_3_n015}"
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch11.3_unk_008"
    unk "T-That's… You look so carefree. Do you get irritated every day too?{#ch11_3_n016}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch11.3_s_009"
    s "Oh, of course. Just now, before we got into this castle, we were kept waiting, and I was irritated the whole time.{#ch11_3_n017}"
    voice "ch11.3_unk_009"
    unk "What? You got irritated from being kept waiting? That's such a small thing…{#ch11_3_n018}"
    $ show_sprites("ルイズ 平常")
    voice "ch11.3_unk_010"
    unk "……{#ch11_3_n019}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch11.3_s_010"
    s "……Hm?{#ch11_3_n020}"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch11.3_unk_011"
    unk "I see… So my troubles seem small to other people too, just like that…{#ch11_3_n021}"
    voice "ch11.3_unk_012"
    unk "I certainly thought I was the unluckiest person in the world, but maybe I was wrong…{#ch11_3_n022}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch11.3_unk_013"
    unk "Everyone in the world has worries that irritate them. And some people can't even complain about them…{#ch11_3_n023}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch11.3_unk_014"
    unk "……{#ch11_3_n024}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    th "H-Huh? She looks really sad.{#ch11_3_t003}"
    th "She thought she was the most unfortunate person in the world, but when she finds out it's not such a big deal, she gets depressed rather than relieved…{#ch11_3_t004}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    th "I blew it. I didn't mean to bring her down…{#ch11_3_t005}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch11.3_s_011"
    s "S-So, um. You don't have to think about it so hard.{#ch11_3_n025}"
    voice "ch11.3_s_012"
    s "If something irritates you, you can complain. You can even think of yourself as unfortunate.{#ch11_3_n026}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch11.3_s_013"
    s "But if you think there are other people who are unhappy just like you, maybe you can live a little easier, without so much tension in your shoulders?{#ch11_3_n027}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch11.3_s_014"
    s "And if you don't mind, whenever something irritates you, I'll listen.{#ch11_3_n028}"
    $ fade_fx("flblack")
    th "　・　・　・{#ch11_3_t006}"
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "The Princess Who Never Laughs{#ch11_3_s02}") from _call_overlay_screen_132
    $ fade_fx("flblack", new_music="bgmb07")  # PROVISIONAL: JA BGM bgmb07, no numeric K
    $ show_sprites("ルイズ 呆れ ポーズＢ 貴族服")
    $ show_sprites("サイト 平常 ポーズＢ 貴族服")
    voice "ch11.3_unk_015"
    unk "What? You got irritated from being kept waiting? That's such a small thing…{#ch11_3_n029}"
    $ show_sprites("ルイズ 平常")
    voice "ch11.3_unk_016"
    unk "……{#ch11_3_n030}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch11.3_s_015"
    s "……Hm?{#ch11_3_n031}"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch11.3_unk_017"
    unk "I see… So my troubles seem small to other people too, just like that…{#ch11_3_n032}"
    voice "ch11.3_unk_018"
    unk "I certainly thought I was the unluckiest person in the world, but maybe I was wrong…{#ch11_3_n033}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch11.3_unk_019"
    unk "Everyone in the world has worries that irritate them. And some people can't even complain about them…{#ch11_3_n034}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch11.3_unk_020"
    unk "……{#ch11_3_n035}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    th "H-Huh? She looks really sad.{#ch11_3_t007}"
    th "She thought she was the most unfortunate person in the world, but when she finds out it's not such a big deal, she gets depressed rather than relieved…{#ch11_3_t008}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    th "I blew it. I didn't mean to bring her down…{#ch11_3_t009}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch11.3_s_016"
    s "S-So, um. You don't have to think about it so hard.{#ch11_3_n036}"
    voice "ch11.3_s_017"
    s "If something irritates you, you can complain. You can even think of yourself as unfortunate.{#ch11_3_n037}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch11.3_s_018"
    s "But if you think there are other people who are unhappy just like you, maybe you can live a little easier, without so much tension in your shoulders?{#ch11_3_n038}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch11.3_s_019"
    s "And if you don't mind, whenever something irritates you, I'll listen.{#ch11_3_n039}"
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "The Princess Who Never Laughs{#ch11_3_s03}") from _call_overlay_screen_133
    $ fade_fx("flblack", new_music="bgma02")  # PROVISIONAL: JA BGM bgma02, no numeric K
    $ show_sprites("ルイズ 呆れ ポーズＢ 貴族服")
    $ show_sprites("サイト ポーズＢ 笑い 貴族服")
    voice "ch11.3_unk_021"
    unk "The story…{#ch11_3_n040}"
    $ show_sprites("サイト 平常 ポーズＢ")
    s "……{#ch11_3_n041}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    th "…She's still wearing that sulky face.{#ch11_3_t010}"
    th "What should I do? Should I apologize and cheer her up?{#ch11_3_t011}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    th "At this rate, she'll never take me to the audience hall…{#ch11_3_t012}"
    $ choice_result = None
    menu:
        "Apologize{#ch11_3_c01}":
            $ choice_result = "c1"
        "Encourage her{#ch11_3_c02}":
            $ choice_result = "c2"
        "Say nothing{#ch11_3_c03}":
            $ choice_result = "c3"

    if choice_result == "c1":
        $ show_sprites("サイト ポーズＡ 悲しみ")
        voice "ch11.3_s_020"
        s "Sorry. I was doing all the talking, wasn't I?{#ch11_3_n042}"
        $ update_sympathy(-10, char_key="louise")  # JA "-?"; events_full: f.like_riz-=10
        $ tndl(-80)
        jump sel_join_0133_ch11_3
    elif choice_result == "c2":
        th "Apologizing isn't the right move.{#ch11_3_t013}"
        th "I should encourage her so she can do better from here on.{#ch11_3_t014}"
        $ show_sprites("サイト 平常 ポーズＡ")
        voice "ch11.3_s_021"
        s "Anyway, what matters is what happens next. If you regret it, you can use that to grow.{#ch11_3_n043}"
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        jump sel_join_0133_ch11_3
    else:
        $ show_sprites("サイト ポーズＡ 悲しみ")
        th "I didn't say anything wrong. I'm not going to suck up to her.{#ch11_3_t015}"
        stop music fadeout 0.5
        $ show_sprites("ルイズ ポーズＡ 笑い")
        play music bgma03  # PROVISIONAL: JA BGM bgma03, no numeric K

label sel_join_0133_ch11_3:
    voice "ch11.3_unk_022"
    unk "…Pff.{#ch11_3_n044}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch11.3_s_022"
    s "Pff?{#ch11_3_n045}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch11.3_unk_023"
    unk "Ehehe! Ahahahahahahahahaha! Hahahahahahahahahaha!{#ch11_3_n046}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    th "Huh? What's gotten into her all of a sudden?{#ch11_3_t016}"
    th "Don't tell me she lost her mind?{#ch11_3_t017}"
    voice "ch11.3_unk_024"
    unk "H-Hahahaha… I-I'm sorry.{#ch11_3_n047}"
    $ show_sprites("ルイズ 照れ ポーズＡ")
    voice "ch11.3_unk_025"
    unk "U-Um…{#ch11_3_n048}"
    $ show_sprites("ルイズ ポーズＡ 笑い")
    voice "ch11.3_unk_026"
    unk "You said you'd listen to me whenever I was irritated… and I was happy.{#ch11_3_n049}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch11.3_unk_027"
    unk "And then I realized something. Having someone to complain to means you're happy…{#ch11_3_n050}"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch11.3_unk_028"
    unk "I was happy all along… And then the irritation just suddenly left me…{#ch11_3_n051}"
    voice "ch11.3_unk_029"
    unk "I suddenly felt so happy… and the laughter welled up inside me…{#ch11_3_n052}"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch11.3_unk_030"
    unk "Ahaha! Ahahahahahahahahaha.{#ch11_3_n053}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch11.3_s_023"
    s "……{#ch11_3_n054}"
    th "…I don't get it, but something must have clicked for her.{#ch11_3_t018}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch11.3_s_024"
    s "Um, so where is the audience hall…?{#ch11_3_n055}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 怒り ポーズＢ 貴族服")
    voice "ch11.3_e_001"
    e "Saito! What are you doing in a place like this?{#ch11_3_n056}"
    $ show_sprites(None)
    $ show_sprites("エレオノール")
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch11.3_s_025"
    s "Ah, Sister!? And Kirche and Tabitha.{#ch11_3_n057}"
    voice "ch11.3_s_026"
    s "If you're all here, does that mean the audience with the princess is over?{#ch11_3_n058}"
    $ show_sprites(None)
    $ show_sprites("キュルケ 呆れ ポーズＢ 貴族服")
    voice "ch11.3_k_001"
    k "The princess never showed up, so the audience was canceled. Honestly, what was that about?{#ch11_3_n059}"
    $ show_sprites("キュルケ 平常 ポーズＡ")
    voice "ch11.3_k_002"
    k "Wait, hold on. That's not the princess.{#ch11_3_n060}"
    $ show_sprites(None)
    $ show_sprites("タバサ 平常 ポーズＢ 貴族服")
    voice "ch11.3_t_001"
    t "That's right. Princess Louise.{#ch11_3_n061}"
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch11.3_s_027"
    s "Princess Louise…{#ch11_3_n062}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch11.3_s_028"
    s "Ehhhh!?{#ch11_3_n063}"
    $ show_sprites("サイト ポーズＢ 疑念")
    th "If Louise was the princess, you could have told me from the start!!{#ch11_3_t019}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch11.3_l_001"
    l "…I see. So you all came here to make me laugh.{#ch11_3_n064}"
    $ show_sprites("サイト 平常 ポーズＡ")
    th "Ooh, her attitude just changed.{#ch11_3_t020}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch11.3_l_002"
    l "This boy made me laugh beautifully. See to it that he gets a reward.{#ch11_3_n065}"
    $ show_sprites(None)
    $ show_sprites("キュルケ ポーズＢ 笑い")
    $ show_sprites("サイト")
    voice "ch11.3_k_003"
    k "Really!? That's my Darling for you.{#ch11_3_n066}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    th "I'm happy about the reward, but I feel like I shouldn't take it here…{#ch11_3_t021}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch11.3_s_029"
    s "Princess Louise, I don't need a reward.{#ch11_3_n067}"
    voice "ch11.3_s_030"
    s "If I take it, everything I just told Princess Louise here would turn into a lie, I feel.{#ch11_3_n068}"
    $ show_sprites("キュルケ ポーズＡ 怒り")
    voice "ch11.3_k_004"
    k "W-What are you saying!? You don't want the reward?{#ch11_3_n069}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch11.3_s_031"
    s "Sorry, Kirche.{#ch11_3_n070}"
    voice "ch11.3_s_032"
    s "But I didn't know this girl was the princess, and I didn't make her laugh on purpose.{#ch11_3_n071}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch11.3_s_033"
    s "Even so, taking the prize money feels like cheating.{#ch11_3_n072}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch11.3_l_003"
    l "It's not cheating.{#ch11_3_n073}"
    voice "ch11.3_l_004"
    l "You certainly made me laugh. If I don't reward you, I can't repay the favor.{#ch11_3_n074}"
    $ show_sprites("サイト 平常 ポーズＢ")
    th "I guess so. In that case…{#ch11_3_t022}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch11.3_s_034"
    s "Princess Louise, I think you're cuter when you're smiling than when you're all prickly.{#ch11_3_n075}"
    $ show_sprites("ルイズ 照れ ポーズＡ")
    voice "ch11.3_l_005"
    l "Eh!? W-What's with you all of a sudden!{#ch11_3_n076}"
    $ show_sprites("サイト ポーズＡ 笑い")
    voice "ch11.3_s_035"
    s "I'll take being the first one to see such a cute smile as my reward.{#ch11_3_n077}"
    $ show_sprites("ルイズ 照れ ポーズＢ")
    voice "ch11.3_l_006"
    l "Y-You idiot! What a humiliating thing to say…{#ch11_3_n078}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch11.3_s_036"
    s "Don't say it's embarrassing. …I'm serious too, you know…{#ch11_3_n079}"
    $ show_sprites("ルイズ 照れ ポーズＡ")
    voice "ch11.3_l_007"
    l "……{#ch11_3_n080}"
    voice "ch11.3_l_008"
    l "So… what's your name?{#ch11_3_n081}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch11.3_s_037"
    s "My name? Did I never tell you?{#ch11_3_n082}"
    $ show_sprites("サイト ポーズＡ 笑い")
    voice "ch11.3_s_038"
    s "My name's Saito.{#ch11_3_n083}"
    $ show_sprites("ルイズ 照れ ポーズＢ")
    voice "ch11.3_l_009"
    l "Saito…{#ch11_3_n084}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch11.3_l_010"
    l "Saito, everything you just told me was true, wasn't it?{#ch11_3_n085}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch11.3_s_039"
    s "Yeah, it's true. I just said what I always think.{#ch11_3_n086}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch11.3_l_011"
    l "Then you really will listen to me when I'm irritated, won't you?{#ch11_3_n087}"
    $ show_sprites("サイト ポーズＡ 笑い")
    voice "ch11.3_s_040"
    s "Huh? Well… yeah, I guess.{#ch11_3_n088}"
    $ show_sprites("ルイズ 照れ ポーズＢ")
    voice "ch11.3_l_012"
    l "I see…{#ch11_3_n089}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch11.3_l_013"
    l "Then serve at my side.{#ch11_3_n090}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch11.3_s_041"
    s "Huh?{#ch11_3_n091}"
    $ show_sprites(None)
    $ show_sprites("キュルケ ポーズＡ 怒り")
    voice "ch11.3_k_005"
    k "W-What's that supposed to mean!?{#ch11_3_n092}"
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch11.3_l_014"
    l "Hmm? And what are you to Saito?{#ch11_3_n093}"
    $ show_sprites("キュルケ 照れ ポーズＢ")
    voice "ch11.3_k_006"
    k "Eh? I'm… I'm Darling's girlfriend. Darling and I are very, very close.{#ch11_3_n094}"
    $ show_sprites(None)
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch11.3_s_042"
    s "N-No! We're not close! And Kirche isn't my girlfriend!{#ch11_3_n095}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch11.3_l_015"
    l "I see. Then there's no problem. I'll take Saito for myself.{#ch11_3_n096}"
    $ show_sprites(None)
    $ show_sprites("キュルケ ポーズＡ 怒り")
    voice "ch11.3_k_007"
    k "W-Wait a moment!{#ch11_3_n097}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch11.3_l_016"
    l "Oh, that's right. Since Saito doesn't need a reward, I'll give one to you, his former companions.{#ch11_3_n098}"
    th "That's obviously a payoff to make him leave. Surely they'll turn it down…{#ch11_3_t023}"
    $ show_sprites("キュルケ ポーズＢ 笑い")
    voice "ch11.3_k_008"
    k "Eh? Well, if that's the case…{#ch11_3_n099}"
    $ show_sprites(None)
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch11.3_s_043"
    s "…Eh!?{#ch11_3_n100}"
    $ show_sprites("サイト ポーズＡ 疑念")
    th "How heartless can you get…!{#ch11_3_t024}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch11.3_s_044"
    s "Sister! Isn't this human trafficking…?{#ch11_3_n101}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 呆れ ポーズＢ")
    voice "ch11.3_e_002"
    e "……{#ch11_3_n102}"
    $ show_sprites("エレオノール 平常 ポーズＡ")
    voice "ch11.3_e_003"
    e "I don't know what you said to the princess, but you brought this on yourself.{#ch11_3_n103}"
    $ show_sprites("サイト ポーズＢ 疑念")
    th "There was a moment's pause before she answered. She weighed me against the prize money, didn't she?{#ch11_3_t025}"
    th "And the scales tipped toward the prize money!{#ch11_3_t026}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch11.3_s_045"
    s "Tabitha!{#ch11_3_n104}"
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＢ 笑い")
    voice "ch11.3_t_002"
    t "I'll use the reward to buy dinner…{#ch11_3_n105}"
    $ show_sprites("サイト ポーズＢ 疑念")
    th "Are you serious!? Did they just abandon me?{#ch11_3_t027}"
    $ fade_fx("flblack")
    $ fade_fx("ev41a", type="cg")  # PROVISIONAL: JA CG ev41a
    voice "ch11.3_l_017"
    l "Hehehe. Now there's no problem, is there?{#ch11_3_n106}"
    $ dissolve_fx("ev41b", type="cg")  # PROVISIONAL: JA CG ev41b
    voice "ch11.3_s_046"
    s "There is a problem. My will is— hey, why are you pulling my hand?{#ch11_3_n107}"
    voice "ch11.3_l_018"
    l "We're having a wedding so you can never escape from me!!{#ch11_3_n108}"
    $ dissolve_fx("ev41", type="cg")  # PROVISIONAL: JA CG ev41
    th "Y-You're kidding…?!{#ch11_3_t028}"
    voice "ch11.3_l_019"
    l "Come on, let's go!!{#ch11_3_n109}"
    voice "ch11.3_s_047"
    s "H-Hiiiiiiiiiiiiiiiiii!{#ch11_3_n110}"
    $ fade_fx("flblack")
    th "After that, Louise and I got married and ended up with a castle…{#ch11_3_t029}"
    th "But that's a story for another time…{#ch11_3_t030}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

    jump ch11_4  # часть 11_4: строки 1396-1812 (сцены 0134-0137)
