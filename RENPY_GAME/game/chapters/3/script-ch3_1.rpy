# RENPY_GAME/game/chapters/3/script-ch3_1.rpy
# Part 3_1: canonical JA source chapter_03_scenes0022-0033.txt lines 1-408
# (scenes 0022-0023, 138 voices). EN base written from JA; JA/RU live in tl/.
# Choice targets/sympathy deltas: events_full chapter_03_scenes0022-0033.txt
# (seladd 1406-1408; f.like_anl/syl/tef/riz +=10 at 129/143/166/1499).
# BG/CG/sprites/BGM/SE/LAYER: no proven id-to-asset mapping -> PROVISIONAL,
# not ported (see WORKFLOW/reports/ch3/1.md). Title cards only.

label ch3:

    call overlay_screen("title", "The Solitary Island in the South Seas{#ch3_1_s22}") from _call_overlay_screen_23
    s "……{#ch3_1_001}"
    $ fade_fx("flblack")
    $ fade_fx("flblack")
    voice "ch3_s_001"
    s "Ugh…{#ch3_1_002}"
    $ fade_fx("flblack", new_music="bgmb09")
    $ show_sprites(("サイト 出 水着 ポーズＡ 呆れ 中央",))
    voice "ch3_s_002"
    s "Huh? Where… where am I?{#ch3_1_003}"
    th "The feel of soil against my back… Is the ceiling made of rock?{#ch3_1_004}"
    th "What is this… It's like a cave…{#ch3_1_005}"
    $ show_sprites(("サイト 怒り ポーズＢ",))
    voice "ch3_s_003"
    s "Huh?! A cave!? Why am I in a place like this?!{#ch3_1_006}"
    # JA line 57 【好感度】anl +; events_full f.like_anl+=10 -> canonical key henrietta
    $ update_sympathy(10, char_key="henrietta")
    $ show_sprites(None)
    $ show_sprites(("サイト 出 左",))
    $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＡ 右",))
    voice "ch3_h_001"
    h "Ah, you're awake?{#ch3_1_007}"
    # JA line 61 【好感度】syl +; events_full f.like_syl+=10 -> key sylphid (PROVISIONAL)
    $ update_sympathy(10, char_key="sylphid")
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 平常 水着 ポーズＡ 右",))
    voice "ch3_il_001"
    il "Honestly, you're such a sleepyhead.{#ch3_1_008}"
    $ show_sprites(("サイト ポーズＡ 悲しみ",))
    voice "ch3_s_004"
    s "Princess… Irukukuu…{#ch3_1_009}"
    # JA line 67 【好感度】tef +; events_full f.like_tef+=10 -> canonical key tiffania
    $ update_sympathy(10, char_key="tiffania")
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 水着 ポーズＡ 悲しみ 右",))
    voice "ch3_tf_001"
    tf "Saito-san, are you all right? Are you feeling unwell anywhere?{#ch3_1_010}"
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3_s_005"
    s "Tefa… Well, my body seems fine.{#ch3_1_011}"
    $ show_sprites(("ティファニア 平常 ポーズＢ",))
    voice "ch3_tf_002"
    tf "Good. You were the only one who didn't wake up, so I was worried.{#ch3_1_012}"
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3_s_006"
    s "…This is inside the book… right?{#ch3_1_013}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＢ 右",))
    voice "ch3_h_002"
    h "Yes…{#ch3_1_014}"
    $ show_sprites(("サイト 呆れ",))
    voice "ch3_s_007"
    s "Why is everyone in swimsuits?{#ch3_1_015}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 平常 水着 ポーズＢ 右",))
    voice "ch3_tf_003"
    tf "Aren't you in a swimsuit too, Saito-san?{#ch3_1_016}"
    $ show_sprites(("サイト 平常",))
    voice "ch3_s_008"
    s "Well, maybe… but what on earth is going on here?{#ch3_1_017}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 平常 水着 ポーズＢ 右",))
    voice "ch3_il_002"
    il "…There seem to be all sorts of circumstances.{#ch3_1_018}"
    voice "ch3_s_009"
    s "Circumstances?{#ch3_1_019}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＢ 右",))
    voice "ch3_h_003"
    h "Yes… We need to explain everything, Louise included.{#ch3_1_020}"
    th "Something tells me this is going to be troublesome.{#ch3_1_021}"
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＡ",))
    voice "ch3_h_004"
    h "First, the setting of this book… or rather, how we ended up like this…{#ch3_1_022}"
    voice "ch3_h_005"
    h "Our ship was wrecked, and we washed up on this island.{#ch3_1_023}"
    voice "ch3_h_006"
    h "So, to improve our situation, we began exploring the island…{#ch3_1_024}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 平常 水着 ポーズＢ 右",))
    voice "ch3_il_003"
    il "Something unbelievable happened right away, didn't it?{#ch3_1_025}"
    $ show_sprites(("サイト 呆れ",))
    voice "ch3_s_010"
    s "An unbelievable event?{#ch3_1_026}"
    $ show_sprites(("シルフィード ポーズＡ",))
    voice "ch3_il_004"
    il "We were attacked by a monster! Kyuikyu!{#ch3_1_027}"
    $ show_sprites(("サイト 呆れ",))
    voice "ch3_s_011"
    s "A monster!?{#ch3_1_028}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＡ 右",))
    voice "ch3_h_007"
    h "A monster… More like a huge animal, really.{#ch3_1_029}"
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＢ",))
    voice "ch3_h_008"
    h "In any case, we were attacked as soon as we entered the jungle.{#ch3_1_030}"
    $ show_sprites(("サイト 平常",))
    voice "ch3_s_012"
    s "S-so then… What happened after you were attacked?{#ch3_1_031}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 水着 ポーズＡ 悲しみ",))
    voice "ch3_tf_004"
    tf "We ran for our lives… And Louise…{#ch3_1_032}"
    $ show_sprites(("サイト ポーズＢ 悲しみ",))
    voice "ch3_s_013"
    s "…Huh? You don't mean Louise isn't here now…{#ch3_1_033}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 水着 ポーズＢ 悲しみ 右",))
    voice "ch3_h_009"
    h "……{#ch3_1_034}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 水着 ポーズＡ 悲しみ 右",))
    voice "ch3_tf_005"
    tf "……{#ch3_1_035}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 水着 ポーズＡ 悲しみ 右",))
    voice "ch3_il_005"
    il "……{#ch3_1_036}"
    voice "ch3_s_014"
    s "N-no way… You're kidding, right?{#ch3_1_037}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 水着 ポーズＡ 悲しみ 右",))
    voice "ch3_tf_006"
    tf "Sadly… yes.{#ch3_1_038}"
    voice "ch3_s_015"
    s "Louise… Louise, something like that…{#ch3_1_039}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 水着 ポーズＡ 悲しみ 右",))
    voice "ch3_il_006"
    il "We were no match for it.{#ch3_1_040}"
    voice "ch3_il_007"
    il "There was nothing we could do against it.{#ch3_1_041}"
    voice "ch3_s_016"
    s "Even so… Louise dead, of all things…{#ch3_1_042}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 水着 ポーズＢ 疑念 右",))
    voice "ch3_h_010"
    h "Eh!? Ah, no — Louise is alive.{#ch3_1_043}"
    $ show_sprites(("サイト 疑念",))
    voice "ch3_s_017"
    s "…Huh?{#ch3_1_044}"
    $ show_sprites(("アンリエッタ 平常",))
    voice "ch3_h_011"
    h "She was captured, but her life isn't in danger.{#ch3_1_045}"
    $ show_sprites(("サイト 悲しみ",))
    voice "ch3_s_018"
    s "Is… that so?{#ch3_1_046}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 平常 水着 ポーズＡ 右",))
    voice "ch3_tf_007"
    tf "Yes. I've gone to check on her several times, and they don't seem to want to hurt her.{#ch3_1_047}"
    voice "ch3_tf_008"
    tf "But they don't intend to let her go either…{#ch3_1_048}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 平常 水着 ポーズＡ 右",))
    voice "ch3_il_008"
    il "If you get too close, it attacks. Thanks to that, my clothes are in tatters…{#ch3_1_049}"
    $ show_sprites(("サイト 照れ",))
    voice "ch3_s_019"
    s "…So that's why everyone's in swimsuits.{#ch3_1_050}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 水着 照れ ポーズＡ 右",))
    voice "ch3_h_012"
    h "Yes…{#ch3_1_051}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 水着 ポーズＡ 疑念 右",))
    voice "ch3_il_009"
    il "Anyway, never mind the swimsuits. Right now we need to decide what to do about Louise! Kyu!{#ch3_1_052}"
    $ show_sprites(("サイト 平常",))
    voice "ch3_s_020"
    s "Right. We have to get Louise out somehow. The monster is in the jungle, right?{#ch3_1_053}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＡ 右",))
    voice "ch3_h_013"
    h "That's true, but…{#ch3_1_054}"
    $ show_sprites(("サイト ポーズＢ",))
    voice "ch3_s_021"
    s "All right. I'm going.{#ch3_1_055}"
    voice "ch3_h_014"
    h "Going where… You mean to rescue Louise!?{#ch3_1_056}"
    voice "ch3_s_022"
    s "Yes. She may be fine now, but we never know what they'll do to her.{#ch3_1_057}"
    voice "ch3_s_023"
    s "We have to hurry!{#ch3_1_058}"
    $ show_sprites(("アンリエッタ ポーズＢ 悲しみ",))
    voice "ch3_h_015"
    h "No! Even knowing it's dangerous, to go out of your way like that…{#ch3_1_059}"
    voice "ch3_s_024"
    s "Even so, I can't just leave things as they are.{#ch3_1_060}"
    voice "ch3_s_025"
    s "Right now, I think Louise is the one suffering the most.{#ch3_1_061}"
    voice "ch3_s_026"
    s "And yet… I can't just leave her be.{#ch3_1_062}"
    $ show_sprites(("アンリエッタ ポーズＡ",))
    voice "ch3_h_016"
    h "……{#ch3_1_063}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 平常 水着 ポーズＡ 右",))
    voice "ch3_tf_009"
    tf "Your Majesty, I understand how you feel, but I think Saito-san is right.{#ch3_1_064}"
    voice "ch3_tf_010"
    tf "Staying here won't solve anything either…{#ch3_1_065}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 水着 ポーズＢ 笑い 右",))
    voice "ch3_il_010"
    il "Saito's awake now too. If we all work together, I'm sure it'll be fine!{#ch3_1_066}"
    voice "ch3_s_027"
    s "Princess…{#ch3_1_067}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＢ 右",))
    voice "ch3_h_017"
    h "…I understand.{#ch3_1_068}"
    voice "ch3_h_018"
    h "Louise is a dear friend to me too. We'll save her, no matter what.{#ch3_1_069}"
    voice "ch3_h_019"
    h "Besides, if her familiar is with us, I feel we might manage somehow…{#ch3_1_070}"
    $ show_sprites(("サイト ポーズＡ",))
    voice "ch3_s_028"
    s "…Huh?{#ch3_1_071}"
    $ show_sprites(("アンリエッタ 照れ",))
    voice "ch3_h_020"
    h "N-no, it's nothing.{#ch3_1_072}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 平常 水着 ポーズＢ 右",))
    voice "ch3_tf_011"
    tf "Then let's go. I'll show you the way.{#ch3_1_073}"
    $ show_sprites(("サイト ポーズＢ",))
    voice "ch3_s_029"
    s "Ah, sure…{#ch3_1_074}"
    th "Hang in there, Louise…{#ch3_1_075}"

    # events_full 863: next(storage=BK1C_01.ks) -> scene 0023
label ch3_1_s23:

    call overlay_screen("title", "The Solitary Island in the South Seas{#ch3_1_s23}") from _call_overlay_screen_24
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgmb04")
    $ show_sprites(("サイト 出 水着 呆れ 中央 ポーズＢ",))
    voice "ch3_s_030"
    s "Man… what a jungle.{#ch3_1_076}"
    th "Running around a place like this, of course my clothes would tear…{#ch3_1_077}"
    $ show_sprites(None)
    $ show_sprites(("サイト 出 左",))
    $ show_sprites(("シルフィード 出 水着 ポーズＡ 呆れ 右",))
    voice "ch3_il_011"
    il "This was beyond a disaster, wasn't it?{#ch3_1_078}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 水着 ポーズＡ 悲しみ 右",))
    voice "ch3_tf_012"
    tf "I thought I was used to forests, but this is a bit much even for me…{#ch3_1_079}"
    $ show_sprites(("サイト ポーズＡ 呆れ",))
    voice "ch3_s_031"
    s "What kind of animal has Louise been caught by?{#ch3_1_080}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＢ 右",))
    voice "ch3_h_021"
    h "That's… We're almost there. You'll see when we get there.{#ch3_1_081}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 平常 水着 ポーズＢ 右",))
    voice "ch3_il_012"
    il "I don't think they'll notice us, but we should keep our voices down from here on.{#ch3_1_082}"
    voice "ch3_s_032"
    s "Ah, ah…{#ch3_1_083}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 出 平常 水着 ポーズＡ 右",))
    voice "ch3_tf_013"
    tf "…I can see it.{#ch3_1_084}"
    $ show_sprites(("サイト 呆れ ポーズＢ",))
    voice "ch3_s_033"
    s "You can see it — you mean that clearing up ahead?{#ch3_1_085}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 出 平常 水着 ポーズＡ 右",))
    voice "ch3_h_022"
    h "Yes… A little further and you'll see the creature too.{#ch3_1_086}"
    $ show_sprites(("サイト ポーズＢ 悲しみ",))
    voice "ch3_s_034"
    s "……{#ch3_1_087}"
    voice "ch3_s_035"
    s "…Louise.{#ch3_1_088}"
    th "Please stay safe.{#ch3_1_089}"
    $ show_sprites(("サイト ポーズＡ 悲しみ",))
    $ show_sprites(None)
    $ show_sprites(("シルフィード 出 水着 怒り ポーズＢ 右",))
    voice "ch3_il_013"
    il "…There it is!{#ch3_1_090}"
    $ show_sprites(("サイト 呆れ",))
    voice "ch3_s_036"
    s "…Huh!?{#ch3_1_091}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    $ fade_fx("ev30a", type="cg", new_music="bgm25")
    voice "ch3_s_037"
    s "Wh-what the heck is that!!{#ch3_1_092}"
    voice "ch3_tf_014"
    tf "That's the monster that caught Louise.{#ch3_1_093}"
    voice "ch3_s_038"
    s "A monster? It's a monkey!{#ch3_1_094}"
    voice "ch3_il_014"
    il "Even so, if it's that huge, it's a monster enough.{#ch3_1_095}"
    voice "ch3_s_039"
    s "I mean, maybe… but something like this… Something more… A dragon or something…{#ch3_1_096}"
    voice "ch3_h_023"
    h "Don't say such things to us…{#ch3_1_097}"
    voice "ch3_s_040"
    s "…I know, I know.{#ch3_1_098}"
    th "I felt my tension drain away… Or rather, it was too cliché, if anything…{#ch3_1_099}"
    voice "ch3_tf_015"
    tf "More importantly, we need to do something about Louise.{#ch3_1_100}"
    voice "ch3_s_041"
    s "Oh! Right. So, the important part — Louise is…{#ch3_1_101}"
    voice "ch3_h_024"
    h "Over there.{#ch3_1_102}"
    $ dissolve_fx("ev29a", type="cg")
    voice "ch3_s_042"
    s "…Wow, she's really caught.{#ch3_1_103}"
    voice "ch3_il_015"
    il "What are you so calm about? Hurry up and save her!{#ch3_1_104}"
    voice "ch3_l_001"
    l "…Ah! Saito!!{#ch3_1_105}"
    voice "ch3_s_043"
    s "Yikes! We've been spotted!{#ch3_1_106}"
    voice "ch3_tf_016"
    tf "…It's almost as if she didn't want to be found.{#ch3_1_107}"
    voice "ch3_s_044"
    s "We hid so carefully, and being spotted by that monkey makes it pointless.{#ch3_1_108}"
    voice "ch3_tf_017"
    tf "Ah…{#ch3_1_109}"
    voice "ch3_l_002"
    l "Hey! What are you whispering about? Hurry up and help me!{#ch3_1_110}"
    voice "ch3_s_045"
    s "Idiot! Don't shout like that…{#ch3_1_111}"
    $ dissolve_fx("ev29", type="cg")
    voice "ch3_mk_001"
    mk "Keeki!{#ch3_1_112}"
    voice "ch3_il_016"
    il "We've been spotted!{#ch3_1_113}"
    voice "ch3_s_046"
    s "Oh, come on! You stupid Louise!!{#ch3_1_114}"
    voice "ch3_l_003"
    l "What!? Stupid, did you say!? You, a mere servant, have some nerve!!{#ch3_1_115}"
    voice "ch3_s_047"
    s "You're in a position where a mere monkey caught you — that's what I call stupid!{#ch3_1_116}"
    voice "ch3_l_004"
    l "Mm… m-m-maaaaah!!{#ch3_1_117}"
    voice "ch3_h_025"
    h "F-familiar, calm down.{#ch3_1_118}"
    voice "ch3_tf_018"
    tf "Right? Weren't you going to save Louise?{#ch3_1_119}"
    voice "ch3_s_048"
    s "Ah, ah… Right. I got carried away as usual…{#ch3_1_120}"
    voice "ch3_il_017"
    il "I'm seriously worried whether we can really leave this to Saito.{#ch3_1_121}"
    voice "ch3_mk_002"
    mk "Grrrr…{#ch3_1_122}"
    voice "ch3_h_026"
    h "It's still very much on guard, isn't it?{#ch3_1_123}"
    voice "ch3_s_049"
    s "It is…{#ch3_1_124}"
    voice "ch3_tf_019"
    tf "Saito-san, what will you do?{#ch3_1_125}"
    voice "ch3_s_050"
    s "Mm… In this case…{#ch3_1_126}"

    # events_full 1406-1409: select 3 options; option targets *sel1_1/*sel1_2/*sel1_3
    $ choice_result = None
    menu:
        "Have Louise distract the monkey for me{#ch3_1_c01}":
            $ choice_result = "ch3_1_distract"
        "We'll just have to force our way through!{#ch3_1_c02}":
            $ choice_result = "ch3_1_force"
        "Or maybe Louise should escape on her own…{#ch3_1_c03}":
            $ choice_result = "ch3_1_escape"
    if choice_result == "ch3_1_distract":
        jump ch3_1_distract
    elif choice_result == "ch3_1_force":
        jump ch3_1_force
    else:
        # third branch (*sel1_3) begins in part 3_2 (JA line 409)
        jump ch3_2

label ch3_1_distract:
    # events_full 1410: label *sel1_1
    voice "ch3_s_051"
    s "How about having Louise distract the monkey, then we grab her in the opening?{#ch3_1_127}"
    voice "ch3_h_027"
    h "It's not a bad idea… but…{#ch3_1_128}"
    voice "ch3_tf_020"
    tf "Are you sure that's really safe?{#ch3_1_129}"
    voice "ch3_s_052"
    s "Huh?{#ch3_1_130}"
    voice "ch3_h_028"
    h "Even if its attention isn't on us, it's focused on Louise, isn't it?{#ch3_1_131}"
    voice "ch3_h_029"
    h "Then how could you take her back from it?{#ch3_1_132}"
    voice "ch3_s_053"
    s "…Ah.{#ch3_1_133}"
    voice "ch3_tf_021"
    tf "……{#ch3_1_134}"
    voice "ch3_h_030"
    h "……{#ch3_1_135}"
    voice "ch3_il_018"
    il "…Worried, are we?{#ch3_1_136}"

    # events_full 1497: goto *sel_join; target lives in part 3_2 — PROVISIONAL
    jump ch3_2

label ch3_1_force:
    # events_full 1498-1503: label *sel1_2; f.like_riz+=10 -> canonical key louise
    # ツンデレパラメータ 80 — mechanics not implemented (see report)
    $ update_sympathy(10, char_key="louise")
    $ tndl(80)
    voice "ch3_s_054"
    s "A frontal assault… That's all we can do.{#ch3_1_137}"
    voice "ch3_h_031"
    h "Familiar…{#ch3_1_138}"
    voice "ch3_s_055"
    s "Instead of cooking up clever little tricks, we must act as quickly as possible now.{#ch3_1_139}"
    voice "ch3_s_056"
    s "Even if I get hurt a little, as long as I can save Louise…{#ch3_1_140}"
    voice "ch3_tf_022"
    tf "Saito-san… I understand how you feel, but getting emotional is no good.{#ch3_1_141}"
    voice "ch3_s_057"
    s "But!{#ch3_1_142}"
    voice "ch3_tf_023"
    tf "Please, calm down and think. If you get hurt trying to save her… do you think Louise would be glad?{#ch3_1_143}"
    voice "ch3_s_058"
    s "……{#ch3_1_144}"
    voice "ch3_il_019"
    il "Recklessness isn't good, is it?{#ch3_1_145}"
    voice "ch3_s_059"
    s "…Damn it!{#ch3_1_146}"

    # events_full 1598: goto *sel_join; target lives in part 3_2 — PROVISIONAL
    jump ch3_2


