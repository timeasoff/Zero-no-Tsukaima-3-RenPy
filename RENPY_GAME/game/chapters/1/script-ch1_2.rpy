# RENPY_GAME/game/chapters/1/script-ch1_2.rpy
# Part 1_2: canonical JA source chapter_01_scenes0000-0011.txt lines 634-1133.
# EN base written from JA; JA/RU translations in tl/{japanese,russian}.
# BGM/SE/CG/sprites/layers have no proven id-to-asset mapping and are not ported
# (see WORKFLOW/reports/ch1/2.md and WORKFLOW/reports/log.md).


label ch1_2:

    $ show_sprites("サイト ポーズＢ")
    voice "ch1.s_001"
    s "Mmm, but that's a tough one."
    $ show_sprites("ルイズ 水着 ポーズＢ 悲しみ")
    voice "ch1.l_001"
    l "Then do you have a better idea of your own?"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch1.s_002"
    s "No… It's not that, though."
    # 【好感度】 source line 644: riz down (like_riz-=10, tsundere -80)
    $ update_sympathy(-10, char_key="louise")
    # 【好感度】 source line 645: tsundere parameter -80: no separate Ren'Py mechanic; Louise tsun/dere derives from sympathy (DEFERRED)
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    $ tndl(-80)
    voice "ch1.l_002"
    l "What? You've got no opinion of your own, but you object to everything anyone says?"
    $ show_sprites("サイト 水着 ポーズＡ 悲しみ")
    voice "ch1.s_003"
    s "{#ch1_2_13}Ugh…"
    $ show_sprites("ティファニア 水着 ポーズＡ 呆れ")
    voice "ch1.tf_001"
    tf "…I think Saito-san is in the wrong here."
    $ show_sprites("サイト ポーズＢ")
    voice "ch1.s_004"
    s "S-sorry."
    jump ch1_2_join

label ch1_2_louise:

    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch1.s_005"
    s "Why not let Louise be the leader?"
    $ show_sprites("サイト 水着 ポーズＡ")
    voice "ch1.s_006"
    s "I think it's better to let someone who's actually willing do it."
    # 【好感度】 source line 663: riz up (like_riz+=10, tsundere +80)
    $ update_sympathy(10, char_key="louise")
    # 【好感度】 source line 664: tsundere parameter +80: no separate Ren'Py mechanic (DEFERRED)
    $ show_sprites("ルイズ 水着 照れ ポーズＡ")
    $ tndl(80)
    voice "ch1.l_003"
    l "Saito…"
    $ show_sprites("キュルケ 水着 ポーズＡ 呆れ")
    voice "ch1.k_001"
    k "That makes sense, but then we won't be able to reach a consensus, will we?"
    $ show_sprites("キュルケ 水着 ポーズＢ 悲しみ")
    voice "ch1.k_002"
    k "Living outdoors is unpredictable as it is."
    $ show_sprites("モンモランシー 平常 水着 ポーズＡ")
    voice "ch1.m_001"
    m "True. Well, Kirche does have a point."

label ch1_2_join:

    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_004"
    l "…All right, I get it."
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_005"
    l "If you insist that much, I'll do as Kirche says."
    $ show_sprites(("ルイズ", "サイト 水着 ポーズＡ 呆れ"))
    voice "ch1.s_007"
    s "{#ch1_2_45}Louise…"
    $ show_sprites("キュルケ 平常 水着 ポーズＡ")
    voice "ch1.k_003"
    k "It's settled, then. Let's put the vote off and decide who does what for now."
    $ show_sprites("キュルケ ポーズＢ")
    voice "ch1.k_004"
    k "It's best if everyone does what they're good at, don't you think?"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch1.s_008"
    s "Yeah, I suppose so. It'll affect our efficiency, too."
    $ show_sprites("ティファニア 平常 水着 ポーズＢ")
    voice "ch1.tf_002"
    tf "Oh, then I'll go gather things that look edible."
    $ show_sprites("ティファニア ポーズＡ")
    voice "ch1.tf_003"
    tf "There should be all sorts of things in the jungle."
    $ show_sprites("サイト ポーズＡ")
    voice "ch1.s_009"
    s "Then Tiffania's in charge of food. But there are a lot of us — we could use one more…"
    $ show_sprites("カトレア 平常 水着 ポーズＡ")
    voice "ch1.c_001"
    c "Then I'll help, too."
    voice "ch1.s_010"
    s "Is that so? Then, sorry, but I'll leave it to you."
    $ show_sprites("モンモランシー 平常 水着 ポーズＡ")
    voice "ch1.m_002"
    m "I'm not much good at anything, so I'll fetch water. We'll be in trouble without drinking water."
    $ show_sprites("キュルケ 平常 水着 ポーズＢ")
    voice "ch1.k_005"
    k "Then that's your job. I'll go back to the beach and see if there's anything else."
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_011"
    s "Then I…"
    $ show_sprites("キュルケ ポーズＡ")
    voice "ch1.k_006"
    k "Saito will help everyone. We'll need an extra pair of hands for all sorts of things."
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch1.s_012"
    s "I see… Yeah, that makes sense."
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_006"
    l "I…"
    voice "ch1.k_007"
    k "Louise, could you handle the cooking?"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch1.l_007"
    l "Eh!? M-me, cooking?"
    $ show_sprites("キュルケ ポーズＢ 悲しみ")
    voice "ch1.k_008"
    k "There's no one to cook. We could take turns, but everyone's got their own job…"
    $ show_sprites("キュルケ 平常")
    voice "ch1.k_009"
    k "Oh, of course. If you're not confident, you can do something else…"
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    voice "ch1.l_008"
    l "What! I can cook, at least!"
    $ show_sprites("キュルケ ポーズＡ 笑い")
    voice "ch1.k_010"
    k "Right, then I'll leave it to you."
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_009"
    l "Hmph! Just leave it to me!"
    th "…Is she really going to be all right?"
    $ show_sprites("キュルケ 平常 ポーズＢ")
    voice "ch1.k_011"
    k "All right, let's split up and do our best."
    $ show_sprites("ルイズ")
    voice "ch1.l_010"
    l "Hmph! Just you watch, I can cook, too…"
    $ show_sprites("サイト 水着 怒り ポーズＢ")
    voice "ch1.s_013"
    s "Hey, Louise! Where are you going?"
    $ show_sprites(("サイト", "ルイズ 水着 ポーズＡ 怒り"))
    voice "ch1.l_011"
    l "Cooking needs fire! I'm going to find wood for the fire!!"
    $ show_sprites("サイト 呆れ")
    voice "ch1.s_014"
    s "{#ch1_2_108}……"
    $ show_sprites("カトレア 平常 水着 ポーズＡ")
    voice "ch1.c_002"
    c "Saito-san, please go after Louise."
    $ show_sprites("サイト ポーズＡ")
    voice "ch1.s_015"
    s "Eh?"
    $ show_sprites("カトレア ポーズＢ 悲しみ")
    voice "ch1.c_003"
    c "She looks like she's about to do something reckless…"
    $ show_sprites("キュルケ 平常 水着 ポーズＡ")
    voice "ch1.k_012"
    k "Yes, do that."
    $ show_sprites("サイト 平常")
    voice "ch1.s_016"
    s "…I see. All right."
    $ show_sprites("ティファニア 平常 水着 ポーズＡ")
    voice "ch1.tf_004"
    tf "Um, good luck."
    $ show_sprites("モンモランシー 平常 水着 ポーズＢ")
    voice "ch1.m_003"
    m "We've got our hands full, too. Once you're done, I'll need your help."
    $ show_sprites("キュルケ 平常 水着 ポーズＡ")
    voice "ch1.k_013"
    k "Well then, let's get moving, too."
    $ show_sprites("カトレア 平常 水着 ポーズＡ")
    voice "ch1.c_004"
    c "Yes, let's."
    jump ch1_2_s3

label ch1_2_s3:

    call overlay_screen("title", "{#ch1_2_143}Survival Island") from _call_overlay_screen_4
    stop music fadeout 1.0
    play music bgma02  # PROVISIONAL: JA BGM bgma02, no numeric K
    voice "ch1.s_017"
    s "Hey, Louiiise!"
    $ show_sprites("ルイズ 平常 水着 ポーズＢ")
    voice "ch1.l_012"
    l "{#ch1_2_157}……"
    $ show_sprites(("ルイズ", "サイト 平常 水着 ポーズＡ"))
    voice "ch1.s_018"
    s "Y-you… You're faster than I expected."
    voice "ch1.l_013"
    l "…That's why."
    voice "ch1.s_019"
    s "{#ch1_2_163}Eh?"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch1.l_014"
    l "I'm going to be the leader, no matter what."
    $ show_sprites("サイト 呆れ")
    voice "ch1.s_020"
    s "{#ch1_2_167}Louise…"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch1.s_021"
    s "Say… why are you so hung up on being leader?"
    voice "ch1.s_022"
    s "You might get angry at me for saying this, but… it shouldn't matter who's leader, should it? It's not like that would cause any problems…"
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1.l_015"
    l "Do you… really think that?"
    $ show_sprites("サイト ポーズＡ")
    voice "ch1.s_023"
    s "{#ch1_2_174}Eh?"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_016"
    l "You really think it makes no difference who leads?"
    voice "ch1.s_024"
    s "…Is there a problem?"
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1.l_017"
    l "…Honestly. Fine, just think about it carefully."
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_018"
    l "First, Kirche. If someone so self-centered became leader, we'd never be able to work together."
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch1.l_019"
    l "Next, Tiffania. Someone who's always deferring to others can't be the one to bring us together."
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch1.l_020"
    l "Cattleya is… She's sickly, and I don't want to burden her any more."
    $ show_sprites("サイト ポーズＡ")
    voice "ch1.s_025"
    s "{#ch1_2_187}Louise…"
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch1.l_021"
    l "Montmorency can judge things objectively, sure, but she doesn't care about being leader at all."
    $ show_sprites("サイト 平常")
    voice "ch1.s_026"
    s "Well, she certainly didn't seem interested."
    $ show_sprites("ルイズ 水着 呆れ ポーズＢ")
    voice "ch1.l_022"
    l "And Saito is unreliable."
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch1.s_027"
    s "Hey!"
    th "She certainly cut me down without a second thought."
    $ show_sprites(("サイト 疑念", "ルイズ 平常 水着 ポーズＢ"))
    voice "ch1.l_023"
    l "With a group like this, what else can we do?"
    voice "ch1.l_024"
    l "I have to do my best and pull everyone together."
    th "But then again, Louise hadn't just blurted it out without thinking."
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 悲しみ"))
    voice "ch1.l_025"
    l "But… I do understand what Kirche means."
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch1.l_026"
    l "We've only just met, and we don't know much about each other."
    th "It's because of this book's setup…"
    voice "ch1.l_027"
    l "Being asked to be leader out of the blue like that would be confusing, sure."
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch1.s_028"
    s "Yeah, I suppose it wouldn't feel good."
    $ show_sprites("ルイズ 平常 水着 ポーズＢ")
    voice "ch1.l_028"
    l "That's why I'll become leader by doing things properly."
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch1.l_029"
    l "And for that, I need to do my own job properly now."
    voice "ch1.s_029"
    s "I see…"
    menu:
        "I'll help.":
            jump ch1_2_help
        "You can do it.":
            jump ch1_2_cheer
        "I'll cheer you on.":
            jump ch1_2_support

label ch1_2_help:

    $ show_sprites("サイト 水着 ポーズＡ 笑い")
    voice "ch1.s_030"
    s "You're gathering firewood, right? I'll help."
    # 【好感度】 source line 911: riz up (like_riz+=10, tsundere +80)
    $ update_sympathy(10, char_key="louise")
    # 【好感度】 source line 912: tsundere parameter +80: no separate Ren'Py mechanic (DEFERRED)
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    $ tndl(80)
    voice "ch1.l_030"
    l "Eh? W-what's gotten into you all of a sudden?"
    $ show_sprites("ルイズ 水着 照れ ポーズＡ")
    voice "ch1.l_031"
    l "It's not like I…"
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_031"
    s "Come on, it's hard for a girl on her own, you know?"
    $ show_sprites("ルイズ 平常 水着 ポーズＢ")
    voice "ch1.l_032"
    l "Saito… But this is my job. So I'll do it alone."
    voice "ch1.s_032"
    s "{#ch1_2_231}But…"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch1.l_033"
    l "You should help someone with a harder job instead. I can handle this on my own."
    $ show_sprites("サイト 呆れ")
    voice "ch1.s_033"
    s "{#ch1_2_235}……"
    voice "ch1.s_034"
    s "All right. If Louise says so…"
    th "If I forced myself to help here, Louise wouldn't be happy about it."
    jump ch1_2_join3

label ch1_2_cheer:

    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch1.s_035"
    s "Hang in there."
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch1.l_034"
    l "Hmph, I don't need you to tell me that. With me on the job, whether it's firewood or—or cooking, I'll do it perfectly."
    $ show_sprites("サイト ポーズＢ 疑念")
    voice "ch1.s_036"
    s "…Did you just stumble on 'cooking'?"
    $ show_sprites("ルイズ 水着 照れ ポーズＡ")
    voice "ch1.l_035"
    l "Eek!? W-what are you talking about! T-that's — that's not true at all!"
    $ show_sprites("サイト ポーズＡ")
    voice "ch1.s_037"
    s "{#ch1_2_248}……"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch1.l_036"
    l "S-see? You're just in the way, so go somewhere else already!"
    th "…She really is going to be fine, isn't she?"
    jump ch1_2_join3

label ch1_2_support:

    $ show_sprites(("サイト 呆れ", "サイト ポーズＢ 笑い"))
    voice "ch1.s_038"
    s "I'm cheering you on."
    # 【好感度】 source line 958: riz down (like_riz-=10, tsundere -80)
    $ update_sympathy(-10, char_key="louise")
    # 【好感度】 source line 959: tsundere parameter -80: no separate Ren'Py mechanic (DEFERRED)
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    $ tndl(-80)
    voice "ch1.l_037"
    l "Just cheering? Isn't there something more you could say? You really are useless!!"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch1.s_039"
    s "W-why are you angry?"
    $ show_sprites("ルイズ 水着 怒り ポーズＢ")
    voice "ch1.l_038"
    l "I don't know! Anyway, I'll manage on my own. You go help someone else!"
    th "{#ch1_2_265}…She really is going to be fine, isn't she?"

label ch1_2_join3:

    $ show_sprites(("サイト 呆れ", "サイト 平常 ポーズＢ"))
    voice "ch1.s_040"
    s "I'll be going, then. If anything happens, call me."
    voice "ch1.s_041"
    s "When I'm free, I'll be at the camp."
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch1.l_039"
    l "Yes, I understand."
    voice "ch1.s_042"
    s "See you later, then."
    jump ch1_2_s4

label ch1_2_s4:

    call overlay_screen("title", "{#ch1_2_283}Survival Island") from _call_overlay_screen_5
    stop music fadeout 1.0
    play music bgm18  # PROVISIONAL: JA BGM bgm18, no numeric K
    $ show_sprites("サイト 水着 ポーズＡ 疑念")
    voice "ch1.s_043"
    s "{#ch1_2_296}……"
    $ show_sprites(("サイト", "ティファニア 水着 ポーズＢ 疑念"))
    voice "ch1.tf_005"
    tf "{#ch1_2_300}……"
    $ show_sprites("カトレア 水着 ポーズＡ 疑念")
    voice "ch1.c_005"
    c "{#ch1_2_303}……"
    $ show_sprites("モンモランシー 水着 ポーズＡ 疑念")
    voice "ch1.m_004"
    m "{#ch1_2_306}……"
    $ show_sprites("キュルケ 水着 ポーズＡ 疑念")
    voice "ch1.k_014"
    k "…Say, Louise."
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1.l_040"
    l "W-what is it…?"
    voice "ch1.k_015"
    k "I'll ask, anyway… What is this?"
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    voice "ch1.l_041"
    l "D-dinner, obviously…"
    $ show_sprites("キュルケ ポーズＢ")
    voice "ch1.k_016"
    k "This fruit that's only been washed and hasn't even been peeled?"
    $ show_sprites("ルイズ 水着 ポーズＡ 悲しみ")
    voice "ch1.l_042"
    l "{#ch1_2_319}Ugh…"
    $ show_sprites("キュルケ 平常 水着 ポーズＡ")
    voice "ch1.k_017"
    k "Tiffania, Mademoiselle Cattleya — there was other food, wasn't there?"
    $ show_sprites(("カトレア 水着 呆れ ポーズＢ", "ティファニア 水着 ポーズＡ 呆れ"))
    voice "ch1.c_006"
    c "Yes, well…"
    voice "ch1.tf_006"
    tf "Y-yes… There should have been grasses and nuts you could eat if you cooked them…"
    $ show_sprites("モンモランシー 水着 呆れ ポーズＢ")
    voice "ch1.m_005"
    m "'Should have been'? You picked them yourself, didn't you?"
    $ show_sprites("ティファニア ポーズＢ")
    voice "ch1.tf_007"
    tf "That's true… but…"
    th "Well, I sort of understand how Tiffania feels."
    th "It's not like she had anything but fruit to show…"
    $ show_sprites("サイト 水着 ポーズＡ 疑念")
    $ show_sprites(("キュルケ 平常 水着 ポーズＡ", "ルイズ 水着 ポーズＡ 悲しみ"))
    voice "ch1.k_018"
    k "So that's how it is, apparently…"
    voice "ch1.l_043"
    l "{#ch1_2_340}……"
    $ show_sprites("キュルケ 呆れ ポーズＢ")
    voice "ch1.k_019"
    k "Louise, where did those ingredients go?"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_044"
    l "{#ch1_2_344}……"
    $ show_sprites("モンモランシー 水着 ポーズＡ 呆れ")
    voice "ch1.m_006"
    m "Come to think of it… you were using fire, weren't you?"
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    voice "ch1.l_045"
    l "!!!"
    $ show_sprites("キュルケ 水着 呆れ ポーズＢ")
    voice "ch1.k_020"
    k "Hm… I see. So… where did that cooking go?"
    $ show_sprites("ルイズ 水着 ポーズＡ 悲しみ")
    voice "ch1.l_046"
    l "{#ch1_2_354}T-that's…"
    voice "ch1.k_021"
    k "It's what?"
    $ show_sprites("ルイズ 水着 ポーズＢ 悲しみ")
    voice "ch1.l_047"
    l "…I, I failed…"
    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1.s_044"
    s "Ah…"
    th "I had a feeling something was off, and sure enough, she can't cook at all…"
    $ show_sprites("サイト 呆れ ポーズＢ")
    $ show_sprites(("ティファニア 水着 呆れ ポーズＢ", "ルイズ 水着 ポーズＢ 悲しみ"))
    voice "ch1.tf_008"
    tf "You failed… You mean all of it!?"
    $ show_sprites("ルイズ 水着 ポーズＡ")
    voice "ch1.l_048"
    l "N-not all of it, though…"
    $ show_sprites("ティファニア 平常 水着 ポーズＡ")
    voice "ch1.tf_009"
    tf "Is that so… That surprised me. There was enough there to last until tomorrow."
    $ show_sprites("ルイズ 水着 呆れ ポーズＢ")
    voice "ch1.l_049"
    l "{#ch1_2_372}……"
    $ show_sprites("カトレア 平常 水着 ポーズＡ")
    voice "ch1.c_007"
    c "Louise, don't be discouraged. Everyone has things they're good at and bad at."
    $ show_sprites("モンモランシー 水着 呆れ ポーズＢ")
    voice "ch1.m_007"
    m "That may be true, but wasting food in a situation like this is a problem."
    $ show_sprites("キュルケ 水着 呆れ ポーズＢ")
    voice "ch1.k_022"
    k "Besides, I said it was fine if you weren't good at it."
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch1.l_050"
    l "Ugh."
    $ show_sprites("キュルケ ポーズＡ")
    voice "ch1.k_023"
    k "Honestly, that makes you unfit to be leader."
    $ show_sprites("ルイズ 悲しみ")
    voice "ch1.l_051"
    l "{#ch1_2_387}……"
    $ show_sprites("サイト 水着 ポーズＡ 怒り")
    voice "ch1.s_045"
    s "Hey, Kirche! That's going too far, don't you think?"
    $ show_sprites("キュルケ 呆れ")
    voice "ch1.k_024"
    k "…Well, fine. It's not like we're going to starve right now."
    $ show_sprites("キュルケ ポーズＢ")
    voice "ch1.k_025"
    k "But if this keeps happening from now on…"
    $ show_sprites("ルイズ 水着 ポーズＡ 悲しみ")
    voice "ch1.l_052"
    l "I-I know, all right…"
    $ show_sprites("サイト 水着 ポーズＢ 悲しみ")
    voice "ch1.s_046"
    s "{#ch1_2_400}Louise…"
    $ show_sprites("ルイズ 水着 ポーズＢ 悲しみ")
    voice "ch1.l_053"
    l "It's fine… It's going to be fine, no matter what…"
    stop music fadeout 1.0
    jump ch1_3
