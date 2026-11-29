# RENPY_GAME/game/chapters/1/script-ch1_3.rpy
# Part 1_3: canonical JA source chapter_01_scenes0000-0011.txt lines 1134-1689.
# EN base written from JA; JA/RU translations in tl/{japanese,russian}.
# BGM/SE/CG/sprites/layers have no proven id-to-asset mapping and are not ported
# (see WORKFLOW/reports/ch1/3.md and WORKFLOW/reports/log.md).


label ch1_3:

    call overlay_screen("title", "{#ch1_3_1135}Survival Island") from _call_overlay_screen_6
    stop music fadeout 1.0
    play sound "seb06"
    voice "ch1.s_047"
    s "…Mm, it's bright."
    voice "ch1.s_048"
    s "{#ch1_3_1150}……"
    $ show_sprites("サイト 水着 ポーズＡ 笑い")
    voice "ch1.s_049"
    s "Fwaaah… It's already morning…"
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_050"
    s "{#ch1_3_1154}……"
    th "Nobody's awake… Did I get up too early?"
    th "…Hah. Why do I always wake up early at times like this…"
    th "Well, that can't be helped. I'll wash my face in the sea and stretch as wide as I can toward the horizon!"
    $ show_sprites(("サイト ポーズＢ 悲しみ", "サイト 平常 ポーズＡ", "サイト 平常 水着 ポーズＡ"))
    voice "ch1.s_051"
    s "…Mm?"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch1.s_052"
    s "Is that… Louise over there? What's she doing?"
    th "I mean, she was awake, too. I didn't notice…"
    $ fade_fx("ev27", type="cg")
    voice "ch1.l_054"
    l "{#ch1_3_1187}……"
    voice "ch1.s_053"
    s "Yo, good morning!"
    $ show_sprites(("ルイズ 水着 ポーズＡ 怒り", "サイト 水着 ポーズＡ 笑い"))
    voice "ch1.l_055"
    l "Kyaa! Wh-what!? What is it!?"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch1.s_054"
    s "C'mon, there's no need to be that dramatic…"
    $ show_sprites("ルイズ 平常 水着 ポーズＢ")
    voice "ch1.l_056"
    l "A-ah… It was just you, Saito. Don't scare me like that."
    $ show_sprites("サイト ポーズＡ")
    voice "ch1.s_055"
    s "Scared? I only said hello, that's all."
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    voice "ch1.l_057"
    l "I was scared anyway! So it's your fault!"
    th "What kind of logic is that. Honestly…"
    $ show_sprites(("サイト 水着 ポーズＡ 呆れ", "サイト 平常 水着 ポーズＡ"))
    voice "ch1.s_056"
    s "By the way, what were you working on so eagerly?"
    $ show_sprites("ルイズ 水着 照れ ポーズＡ")
    voice "ch1.l_058"
    l "{#ch1_3_1216}T-that's…"
    voice "ch1.s_057"
    s "…Mm? A knife?"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch1.l_059"
    l "Ugh… Just my luck that you had to see this."
    $ show_sprites("ルイズ 水着 ポーズＡ")
    voice "ch1.l_060"
    l "Still, I suppose it's better than Kirche seeing me…"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch1.s_058"
    s "Louise, this is…"
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    voice "ch1.l_061"
    l "Yes! As you can see, I'm practicing cooking! What's wrong with that!"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_062"
    l "Hmph! I'm just doing something I'm not suited for! Laugh if you want!"
    $ show_sprites("サイト 水着 ポーズＡ 怒り")
    voice "ch1.s_059"
    s "I-I didn't say anything like that!"
    $ dissolve_fx("ev27", type="cg")
    voice "ch1.l_063"
    l "{#ch1_3_1244}……"
    voice "ch1.s_060"
    s "Were you bothered by what Kirche said yesterday?"
    voice "ch1.l_064"
    l "{#ch1_3_1247}……"
    voice "ch1.l_065"
    l "It's just annoying to be thought unfit to be leader over something like this…"
    th "{#ch1_3_1250}I see…"
    th "Showing that much drive would probably be enough for Kirche to accept her, but Louise wouldn't like it that way, I suppose."
    voice "ch1.l_066"
    l "…What is it?"
    voice "ch1.s_061"
    s "No, I didn't mean anything by that—! L-Louise! Your hand! Your hand!"
    voice "ch1.l_067"
    l "Hand? What about my hand?"
    $ show_sprites(("ルイズ 水着 ポーズＡ 悲しみ", "サイト 水着 ポーズＡ 怒り"))
    voice "ch1.s_062"
    s "What do you mean, what! The knife! You'll hurt yourself holding it like that!"
    voice "ch1.l_068"
    l "…Is it?"
    voice "ch1.s_063"
    s "You've never held a knife? Then you'll cut your own hand."
    voice "ch1.l_069"
    l "Huh. So that's how it is…"
    $ show_sprites("サイト 呆れ")
    voice "ch1.s_064"
    s "{#ch1_3_1274}……"
    th "Somehow, she's impressed for real… Could Louise be…"
    $ show_sprites("サイト ポーズＢ")
    voice "ch1.s_065"
    s "Say… You said you messed up cooking yesterday. Have you ever cooked before?"
    $ show_sprites("ルイズ 水着 ポーズＢ 悲しみ")
    voice "ch1.l_070"
    l "{#ch1_3_1282}……"
    $ show_sprites("ルイズ 水着 呆れ ポーズＢ")
    voice "ch1.l_071"
    l "…N-no, I haven't."
    $ show_sprites("サイト ポーズＡ")
    voice "ch1.s_066"
    s "Have you ever held a knife?"
    $ show_sprites("ルイズ 水着 ポーズＡ 悲しみ")
    voice "ch1.l_072"
    l "{#ch1_3_1288}……"
    $ show_sprites("サイト 悲しみ")
    voice "ch1.s_067"
    s "Ah… I thought so. So that was it…"
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    voice "ch1.l_073"
    l "I-it can't be helped! I never had any need to before! I could just leave meals to the cooks…"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch1.s_068"
    s "…Huh? Cooks?"
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_074"
    l "That's right — there are professionals for it, so naturally you leave it to them."
    voice "ch1.s_069"
    s "Um… So you ate like that every day?"
    $ show_sprites("ルイズ 水着 呆れ ポーズＢ")
    voice "ch1.l_075"
    l "What's so obvious about that?"
    th "It isn't obvious! That's not how ordinary people live. The Louise in this book, could she be…"
    $ show_sprites(("サイト 怒り", "サイト ポーズＡ 悲しみ"))
    voice "ch1.s_070"
    s "Louise… So you were a young lady, were you?"
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_076"
    l "A young lady? Is that right?"
    voice "ch1.s_071"
    s "Is that right? You're rich, aren't you?"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_077"
    l "I don't think it was that much. Everyone around me lived in a house about the same size…"
    th "…I see. Rich, but unaware of it, huh."
    $ show_sprites(("サイト 呆れ ポーズＢ", "ルイズ 水着 ポーズＡ 怒り"))
    voice "ch1.l_078"
    l "Hey! That doesn't matter now! I have to master cooking no matter what!"
    $ show_sprites("サイト 水着 ポーズＡ 怒り")
    voice "ch1.s_072"
    s "That's why the knife! And that's not how you hold the fruit!"
    $ show_sprites("ルイズ 水着 ポーズＢ")
    voice "ch1.l_079"
    l "Oh, come on! You have to find fault with everything!"
    voice "ch1.s_073"
    s "Well, of course I do!"
    menu:
        "Here, let me try for a second!":
            jump ch1_3_help
        "You're terrible at this.":
            jump ch1_3_terrible
        "You really have never cooked before.":
            jump ch1_3_inexperienced

label ch1_3_help:

    $ show_sprites("サイト ポーズＢ")
    voice "ch1.s_074"
    s "{#ch1_3_1339}Here, let me try for a second!"
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    voice "ch1.l_080"
    l "Ah! What are you doing!"
    voice "ch1.s_075"
    s "I can't just stand by and watch you hurt yourself!"
    # 【好感度】 source line 1345: riz up (f.like_riz+=10 in events_full)
    $ update_sympathy(10, char_key="louise")
    # 【好感度】 source line 1346: tundere parameter 80: no separate Ren'Py mechanic (DEFERRED)
    $ show_sprites("ルイズ 水着 照れ ポーズＡ")
    $ tndl(80)
    voice "ch1.l_081"
    l "…Eh?"
    jump ch1_3_join

label ch1_3_terrible:

    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1.s_076"
    s "Honestly, you're hopeless."
    # 【好感度】 source line 1352: riz down (f.like_riz-=10 in events_full)
    $ update_sympathy(-10, char_key="louise")
    # 【好感度】 source line 1353: tundere parameter -80: no separate Ren'Py mechanic (DEFERRED)
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    $ tndl(-80)
    voice "ch1.l_082"
    l "S-shut up! I want to get good at this quickly, too!"
    jump ch1_3_join

label ch1_3_inexperienced:

    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1.s_077"
    s "You… You really have no experience cooking, do you."
    voice "ch1.l_083"
    l "That's what I just said."
    th "That's what you'd call a young lady, I suppose…"
    jump ch1_3_join

label ch1_3_join:

    $ show_sprites(("サイト ポーズＢ 疑念", "サイト 平常 水着 ポーズＡ"))
    voice "ch1.s_078"
    s "Come on, I'll show you how. Just hand me the knife."
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1.l_084"
    l "{#ch1_3_1367}……"
    voice "ch1.s_079"
    s "Louise."
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch1.l_085"
    l "…Hmph. Fine."
    $ show_sprites("サイト ポーズＢ")
    voice "ch1.s_080"
    s "All right, first, how to hold the knife. You don't press the blade — just grip the handle like this…"
    $ show_sprites("ルイズ 平常 水着 ポーズＢ")
    voice "ch1.l_086"
    l "Mm-hm… Let me try. Um… Is this right?"
    $ dissolve_fx("ev27", type="cg")
    voice "ch1.s_081"
    s "That's it, that's the grip."
    voice "ch1.l_087"
    l "…It feels awkward to hold, though."
    voice "ch1.s_082"
    s "You'll get used to it. Actually, you have to."
    voice "ch1.l_088"
    l "…I get it."
    voice "ch1.s_083"
    s "Next, how to hold the ingredients."
    voice "ch1.l_089"
    l "…There's a way to hold ingredients, too?"
    voice "ch1.s_084"
    s "There is. In fact, it's far more important than how you hold the knife."
    voice "ch1.s_085"
    s "You curl your fingers up like this…"
    voice "ch1.l_090"
    l "…It still looks awkward."
    voice "ch1.s_086"
    s "Do it anyway. It's so you don't get hurt."
    voice "ch1.l_091"
    l "I-I got it… Actually, Saito, now that we're at it, you're helping me."
    voice "ch1.l_092"
    l "No, wait. I suppose I'll let you help me."
    voice "ch1.s_087"
    s "Hah? What's that supposed to mean?"
    voice "ch1.l_093"
    l "Don't argue! You're helping me! Got it?!"
    voice "ch1.s_088"
    s "Well, fine…"
    th "I was going to offer anyway, and leaving her alone looks dangerous, too."
    $ show_sprites(("ルイズ 平常 水着 ポーズＡ", "サイト 水着 呆れ ポーズＢ"))
    voice "ch1.l_094"
    l "All right! Now that that's settled, let's go, Saito!"
    $ show_sprites("サイト 悲しみ")
    voice "ch1.s_089"
    s "Eh? Where are we going?"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_095"
    l "All sorts of things. First, we're short on ingredients. And ideally some extra help, too."
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch1.s_090"
    s "Eh? Are you serious?"
    $ show_sprites("ルイズ ポーズＢ 笑い")
    voice "ch1.l_096"
    l "Dead serious. Now, let's go!"
    # S6: sprite_choice() uses renpy.call(target); the target records the choice
    # and returns, then this line dispatches to the chosen scene exactly once.
    $ ch1_move_chosen = None
    $ sprite_choice([
        {"char": "saito", "text": "Beach", "target": "ch1_3_map_beach"},
        {"char": "louise", "text": "Campsite", "target": "ch1_3_map_camp"},
        {"char": "saito", "text": "Jungle", "target": "ch1_3_map_jungle"},
        {"char": "louise", "text": "{#ch1_3_1447}Campsite", "target": "ch1_3_map_camp2"},
    ])
    if ch1_move_chosen == 0:
        jump ch1_4_s8
    if ch1_move_chosen == 1:
        jump ch1_4_s9
    if ch1_move_chosen == 2:
        jump ch1_5_s10
    if ch1_move_chosen == 3:
        jump ch1_5_s11
    jump ch1_3_s6
    return

label ch1_3_map_beach:

    # Closed in part 1_4: source scene 0008 (BK1A_M00.ks, 海岸) is ported there.
    # S6: renpy.call(target) requires a reachable `return`. The chosen scene is
    # entered by the dispatch right after sprite_choice(), so no jump here and
    # no double playback.
    $ ch1_move_chosen = 0
    return

label ch1_3_map_camp:

    # Closed in part 1_4: source scene 0009 (BK1A_M01.ks, キャンプ場) is ported there.
    $ ch1_move_chosen = 1
    return

label ch1_3_map_jungle:

    # PROVISIONAL: source scene 0010 (BK1A_M02.ks) is outside part 1_4's lines
    # 1690-2078; explicit target for part 1_5 (see WORKFLOW/reports/ch1/4.md).
    $ ch1_move_chosen = 2
    return

label ch1_3_map_camp2:

    # PROVISIONAL: source scene 0011 (BK1A_M03.ks) is outside part 1_4's lines
    # 1690-2078; explicit target for part 1_5 (see WORKFLOW/reports/ch1/4.md).
    $ ch1_move_chosen = 3
    return

label ch1_3_s6:

    call overlay_screen("title", "{#ch1_3_1449}Survival Island") from _call_overlay_screen_7
    th "After everyone's fruit-only lunch was over, Kirche suddenly spoke up…"
    stop music fadeout 1.0
    $ show_sprites(("キュルケ 平常 水着 ポーズＡ", "ルイズ 水着 ポーズＡ 怒り"))
    voice "ch1.k_026"
    k "Now, Louise… You know what I mean."
    voice "ch1.l_097"
    l "Hmph, you don't have to tell me."
    $ show_sprites("キュルケ ポーズＢ")
    voice "ch1.k_027"
    k "Good. Then I'm expecting dinner. Just don't make it like last night."
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_098"
    l "…Kk! Saito! I'm cooking, so help me!"
    $ show_sprites(("ルイズ", "サイト 水着 ポーズＡ 疑念"))
    voice "ch1.s_091"
    s "{#ch1_3_1487}Yeah, yeah."
    th "After that, hardships I can't even write down here went on and on."
    th "If we ran out of ingredients halfway through, I was sent running to find more…"
    th "If we ran out of seasoning, I was forced to search the sunken ship all over again…"
    th "God! Did I do something bad in a past life?!"
    th "And after all that effort of mine, Louise's cooking was finally done!!"
    th "{#ch1_3_1514}　・　・"
    stop music fadeout 1.0
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_099"
    l "{#ch1_3_1527}……"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_100"
    l "…There, it's done."
    $ show_sprites(("カトレア 平常 水着 ポーズＡ", "ティファニア 平常 水着 ポーズＢ"))
    voice "ch1.c_008"
    c "{#ch1_3_1533}……"
    voice "ch1.tf_010"
    tf "{#ch1_3_1534}……"
    $ show_sprites(("モンモランシー 平常 水着 ポーズＢ", "キュルケ 平常 水着 ポーズＡ"))
    voice "ch1.m_008"
    m "{#ch1_3_1538}……"
    th "…Why is everyone silent? There shouldn't be anything strange about it."
    voice "ch1.k_028"
    k "Grilled fish, herb salad, and… soup."
    $ show_sprites("キュルケ ポーズＢ")
    voice "ch1.k_029"
    k "Mm-hmm…"
    $ show_sprites("ルイズ 水着 ポーズＡ 悲しみ")
    voice "ch1.l_101"
    l "{#ch1_3_1547}W-what is it…?"
    $ show_sprites("キュルケ ポーズＡ")
    voice "ch1.k_030"
    k "Never mind… Let's just eat."
    $ show_sprites("カトレア 水着 ポーズＡ 悲しみ")
    voice "ch1.c_009"
    c "Y-yes… All right."
    $ show_sprites("ティファニア 水着 ポーズＡ 悲しみ")
    voice "ch1.tf_011"
    tf "Then…"
    $ show_sprites("モンモランシー 水着 ポーズＡ 悲しみ")
    voice "ch1.m_009"
    m "Let's eat…"
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_092"
    s "Louise, let's eat, too."
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch1.l_102"
    l "Y-yes…"
    s "{#ch1_3_1571}……"
    th "Mm, the soup tastes good. It more than passes for me."
    th "The fish is grilled just right, too. Apart from the one I caught myself, there's no problem."
    th "The salad dressing… It wouldn't have come together without the oil I found on the seabed…"
    th "Aah… Thinking about all that trouble, my eyes are blurring over…"
    stop music fadeout 1.0
    $ show_sprites("ルイズ 水着 ポーズＡ 悲しみ")
    voice "ch1.l_103"
    l "Um… S-so, how is it?"
    $ show_sprites(("ルイズ", "カトレア 水着 ポーズＡ 笑い"))
    voice "ch1.c_010"
    c "…Mm, it's good!"
    $ show_sprites("ティファニア 水着 ポーズＢ 笑い")
    voice "ch1.tf_012"
    tf "The flavor has soaked right in… It's delicious."
    $ show_sprites("モンモランシー 水着 ポーズＢ 笑い")
    voice "ch1.m_010"
    m "Yes… For something made with what we had on hand, that's a fine result."
    $ show_sprites("ルイズ 笑い")
    voice "ch1.l_104"
    l "{#ch1_3_1605}Ah…"
    $ show_sprites("キュルケ 平常 水着 ポーズＡ")
    voice "ch1.k_031"
    k "{#ch1_3_1608}……"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch1.l_105"
    l "Ah, Kirche is…"
    voice "ch1.k_032"
    k "…Yes."
    k "{#ch1_3_1613}……"
    $ show_sprites(("キュルケ ポーズＢ", "ルイズ ポーズＢ"))
    voice "ch1.l_106"
    l "{#ch1_3_1615}……"
    stop music fadeout 1.0
    voice "ch1.k_033"
    k "…Well, it's fine, isn't it."
    voice "ch1.l_107"
    l "{#ch1_3_1619}…Eh?"
    $ show_sprites("キュルケ 水着 ポーズＢ 笑い")
    voice "ch1.k_034"
    k "It's good. This I can approve of."
    $ show_sprites("サイト 水着 ポーズＡ 笑い")
    voice "ch1.s_093"
    s "Seriously!? You did it, Louise!"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch1.l_108"
    l "Saito… I… I…"
    $ show_sprites("サイト ポーズＢ")
    voice "ch1.s_094"
    s "Your hard work paid off, didn't it!"
    $ show_sprites("ルイズ 照れ ポーズＡ")
    voice "ch1.l_109"
    l "…No, that's not it. It's because you were there, Saito, that I…"
    voice "ch1.s_095"
    s "Louise…"
    $ show_sprites("キュルケ 平常 水着 ポーズＢ")
    voice "ch1.k_035"
    k "You two can get carried away, but do think about the time and place."
    $ show_sprites("ルイズ 照れ ポーズＢ")
    voice "ch1.l_110"
    l "Wha!? G-get carried away? I wasn't, I…"
    $ show_sprites("キュルケ 平常 水着 ポーズＡ")
    voice "ch1.k_036"
    k "Still, I'm glad Louise learned to rely on others."
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch1.l_111"
    l "That's right, I don't need Saito— Huh?"
    $ show_sprites("キュルケ ポーズＢ")
    voice "ch1.k_037"
    k "After all, the most important thing in group life is cooperation."
    voice "ch1.k_038"
    k "And it's good to see Louise finally understanding that."
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_096"
    s "…Wait, did Kirche plan this from the very start?"
    $ show_sprites("キュルケ 呆れ")
    voice "ch1.k_039"
    k "Eh? Of course. Otherwise I wouldn't have needled you so much."
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_112"
    l "{#ch1_3_1664}……"
    th "Which means… Louise was dancing in the palm of Kirche's hand, huh."
    $ show_sprites(("サイト ポーズＢ 疑念", "ルイズ ポーズＢ 悲しみ"))
    voice "ch1.l_113"
    l "{#ch1_3_1670}……"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch1.s_097"
    s "L-Louise?"
    $ show_sprites("キュルケ 平常 水着 ポーズＢ")
    voice "ch1.k_040"
    k "From now on, rely on everyone properly, all right, leader?"
    $ show_sprites("ルイズ 水着 ポーズＡ 怒り")
    voice "ch1.l_114"
    l "U-ugh… Shut uuup!!!"
    stop music fadeout 1.0
    jump ch1_4

