# ============================================================
# Chapter 32, part 2 - script-ch32_2.rpy
# JA canon: chapter_32_scenes0342-0352.txt, scenes 0346+0347+0348.
# 105 talk() (all voiced) + 27 thoughts + 1 menu (3 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM/CG, title tags K=223..225.
# ============================================================

label ch32_2:

    call overlay_screen("title", "Cattleya's Trial{#ch32_2_title1}") from _call_overlay_screen_223
    $ fade_fx("空 昼", hide=True, new_music="bgmb14")  # symbolic BG/BGM PROVISIONAL
    th "After that we went all over, looking, experiencing, buying interesting things…{#ch32_2_t001}"
    th "I happily carried Cattleya's bags, holding more and more in both hands…{#ch32_2_t002}"
    $ fade_fx("空 夕方", hide=True, new_music="bgmb14")  # symbolic BG/BGM PROVISIONAL
    th "Toward evening, I moved left and right through the increasingly crowded market.{#ch32_2_t003}"
    $ fade_fx("市場 夕方", hide=True, new_music="bgmb14")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("c_基本服_poseA_悲しみ_left")
    $ show_sprites("s_基本服_poseA_悲しみ_right")
    voice "ch32.2_c_001"
    c "Are you all right, Saito-san?{#ch32_2_n001}"
    voice "ch32.2_s_001"
    s "E-Eh, this is nothing. When it's Louise's shopping, I often carry three times this much.{#ch32_2_n002}"
    $ show_sprites("c_呆れ_poseB")
    voice "ch32.2_c_002"
    c "Oh, that girl. But three times — how do you carry it?{#ch32_2_n003}"
    $ show_sprites("s_poseB_笑い")
    voice "ch32.2_s_002"
    s "Well, there's a trick to it.{#ch32_2_n004}"
    $ show_sprites("c_平常")
    voice "ch32.2_c_003"
    c "You're amazing, Saito-san.{#ch32_2_n005}"
    voice "ch32.2_s_003"
    s "No, I just learned out of necessity…{#ch32_2_n006}"
    $ show_sprites("c_poseA_笑い")
    voice "ch32.2_c_004"
    c "Even so, it's impressive.{#ch32_2_n007}"
    $ show_sprites("s_平常_poseA")
    voice "ch32.2_s_004"
    s "Thank you.{#ch32_2_n008}"
    $ show_sprites("s_poseB_悲しみ")
    th "Being praised for my bag-carrying skill — I don't know whether to be happy or not.{#ch32_2_t004}"
    th "Still…{#ch32_2_t005}"
    $ show_sprites("s_poseA_呆れ")
    th "For now, I haven't been given any test-like trial…{#ch32_2_t006}"
    th "Are we really just shopping?{#ch32_2_t007}"
    th "For me, it's familiar from accompanying Louise, and walking with Cattleya like this is quite enjoyable… but…{#ch32_2_t008}"
    th "I shouldn't let my guard down… probably.{#ch32_2_t009}"
    $ show_sprites("s_悲しみ")
    th "Even if Cattleya doesn't mean it, Eleonore is right behind her.{#ch32_2_t010}"
    th "I really can't let my guard down…{#ch32_2_t011}"
    $ show_sprites("c_平常_poseB")
    voice "ch32.2_c_005"
    c "Well then, next is—{#ch32_2_n009}"
    $ show_sprites("s_平常_poseA")
    voice "ch32.2_s_005"
    s "As you wish, Princess.{#ch32_2_n010}"
    $ show_sprites("c_笑い")
    voice "ch32.2_c_006"
    c "Oh, Saito-san…{#ch32_2_n011}"
    $ show_sprites("c_悲しみ")
    voice "ch32.2_c_007"
    c "Mm…{#ch32_2_n012}"
    $ show_sprites("s_悲しみ")
    th "Eh…?{#ch32_2_t012}"
    voice "ch32.2_c_008"
    c "Ah…{#ch32_2_n013}"
    $ show_sprites("c hide")
    th "Did she… collapse…?{#ch32_2_t013}"
    $ dissolve_fx("ev81", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32.2_s_006"
    s "Cattleya-san!? Cattleya-san!{#ch32_2_n014}"
    voice "ch32.2_s_007"
    s "Stay with me! Cattleya-san!{#ch32_2_n015}"
    voice "ch32.2_c_009"
    c "I'm… fine… Just a bit… dizzy…{#ch32_2_n016}"
    th "Um, um…!{#ch32_2_t014}"
    th "Somewhere to rest… somewhere she can lie down!{#ch32_2_t015}"

    call overlay_screen("title", "Cattleya's Trial{#ch32_2_title2}") from _call_overlay_screen_224
    $ dissolve_fx("ev82a", type="cg")  # PROVISIONAL symbolic CG
    th "I couldn't just lay Cattleya down on the street, so…{#ch32_2_t016}"
    th "I carried her into this inn, the nearest one.{#ch32_2_t017}"
    th "I asked the innkeeper for water and a towel, and put the wet towel on Cattleya's forehead.{#ch32_2_t018}"
    voice "ch32.2_c_010"
    c "Hah, hah…{#ch32_2_n017}"
    th "She still looks like she's suffering.{#ch32_2_t019}"
    th "R-Right, in cases like this, you should loosen her clothes to make her comfortable…{#ch32_2_t020}"
    th "Wait… her… clothes…{#ch32_2_t021}"
    th "Loosen the neckline of this dress…{#ch32_2_t022}"
    voice "ch32.2_s_008"
    s "Gulp.{#ch32_2_n018}"
    voice "ch32.2_c_011"
    c "I'm sorry…{#ch32_2_n019}"
    $ dissolve_fx("ev82", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32.2_s_009"
    s "N-No! I wasn't thinking anything strange!{#ch32_2_n020}"
    voice "ch32.2_c_012"
    c "Fufu… I'm fine now, Saito-san.{#ch32_2_n021}"
    voice "ch32.2_s_010"
    s "…Are you really… all right?{#ch32_2_n022}"
    voice "ch32.2_c_013"
    c "Yes… If I rest a little, I'll be fine soon…{#ch32_2_n023}"
    voice "ch32.2_c_014"
    c "It happens often, so don't worry.{#ch32_2_n024}"
    th "……{#ch32_2_t023}"
    voice "ch32.2_c_015"
    c "I'm no good. I tried something unfamiliar and got tired.{#ch32_2_n025}"
    voice "ch32.2_s_011"
    s "I'm sorry.{#ch32_2_n026}"
    voice "ch32.2_c_016"
    c "Why are you apologizing?{#ch32_2_n027}"
    voice "ch32.2_s_012"
    s "I got carried away, treating you like Louise… I knew about your condition, so I should have been more careful.{#ch32_2_n028}"
    voice "ch32.2_c_017"
    c "It's fine. If you see me the same way as Louise, I'm happy.{#ch32_2_n029}"
    voice "ch32.2_c_018"
    c "…I was jealous of Louise.{#ch32_2_n030}"
    voice "ch32.2_s_013"
    s "Jealous…?{#ch32_2_n031}"
    voice "ch32.2_c_019"
    c "Yes.{#ch32_2_n032}"
    voice "ch32.2_c_020"
    c "Whenever she comes home, she tells me so much… Lately, it's all about you.{#ch32_2_n033}"
    th "……{#ch32_2_t024}"
    voice "ch32.2_c_021"
    c "How stupid you are, how clueless, how dense, how lewd, how unfaithful, how infuriating.{#ch32_2_n034}"
    voice "ch32.2_s_014"
    s "Umm~~~{#ch32_2_n035}"
    voice "ch32.2_c_022"
    c "Fufu. I'd love to show you Louise's face when she talks like that.{#ch32_2_n036}"
    voice "ch32.2_c_023"
    c "Getting all huffy and rattling on in a frenzy.{#ch32_2_n037}"
    voice "ch32.2_s_015"
    s "That's… not good, is it?{#ch32_2_n038}"
    voice "ch32.2_c_024"
    c "Ufufu. Is it?{#ch32_2_n039}"
    voice "ch32.2_c_025"
    c "People can't go on excitedly talking about things they truly dislike.{#ch32_2_n040}"
    voice "ch32.2_c_026"
    c "The eyes, you see. They show the heart more clearly than any words.{#ch32_2_n041}"
    voice "ch32.2_c_027"
    c "Louise's eyes when she talks about you are very beautiful.{#ch32_2_n042}"
    voice "ch32.2_s_016"
    s "Ah…{#ch32_2_n043}"
    voice "ch32.2_c_028"
    c "So I got a little jealous. I thought Louise was lucky to have someone like you by her side…{#ch32_2_n044}"
    voice "ch32.2_c_029"
    c "This is a secret. Don't tell Louise.{#ch32_2_n045}"
    voice "ch32.2_s_017"
    s "Y-Yes…{#ch32_2_n046}"
    voice "ch32.2_c_030"
    c "That's why I took you out this time. I wanted to walk around town with you, like Louise does…{#ch32_2_n047}"
    th "……{#ch32_2_t025}"
    voice "ch32.2_c_031"
    c "But I forgot about my own body for a moment…{#ch32_2_n048}"
    voice "ch32.2_c_032"
    c "How embarrassing.{#ch32_2_n049}"
    voice "ch32.2_s_018"
    s "That's not…!{#ch32_2_n050}"
    voice "ch32.2_s_019"
    s "I was excited and really enjoyed being with you, Cattleya-san.{#ch32_2_n051}"
    voice "ch32.2_c_033"
    c "Thank you.{#ch32_2_n052}"
    voice "ch32.2_s_020"
    s "Halfway through, I even forgot about the test. That's why this happened…{#ch32_2_n053}"
    $ choice_result = None
    menu:
        "How can I pass?{#ch32_2_e01}":
            $ choice_result = "c1"
        "I failed, didn't I?{#ch32_2_e02}":
            $ choice_result = "c2"
        "I don't care about the test{#ch32_2_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch32.2_s_021"
        s "How can I make it up…?{#ch32_2_n054}"
        voice "ch32.2_s_022"
        s "After this, I don't think Eleonore-san will forgive me — or Louise, for that matter.{#ch32_2_n055}"
        jump sel_join_347_ch32_2
    elif choice_result == "c2":
        voice "ch32.2_s_023"
        s "Naturally, this means I failed, doesn't it?{#ch32_2_n056}"
        voice "ch32.2_s_024"
        s "I forgot to be considerate and… I'm clearly unfit as a familiar…{#ch32_2_n057}"
        jump sel_join_347_ch32_2
    else:
        voice "ch32.2_s_025"
        s "I don't care about the test, but I'm worried about Cattleya-san…{#ch32_2_n058}"
        jump sel_join_347_ch32_2

label sel_join_347_ch32_2:
    voice "ch32.2_c_034"
    c "The test… Ah, that's right.{#ch32_2_n059}"
    voice "ch32.2_s_026"
    s "…Huh?{#ch32_2_n060}"
    voice "ch32.2_c_035"
    c "Sorry, I forgot completely too. Now that you mention it, there was such a thing.{#ch32_2_n061}"
    voice "ch32.2_s_027"
    s "Ah…{#ch32_2_n062}"
    voice "ch32.2_c_036"
    c "I told you, I only took you out because I was jealous of Louise.{#ch32_2_n063}"
    voice "ch32.2_c_037"
    c "So don't worry. I'm always on Louise's side. And being on Louise's side means… you understand?{#ch32_2_n064}"
    voice "ch32.2_s_028"
    s "…Yes!{#ch32_2_n065}"
    th "Thank goodness…!{#ch32_2_t026}"
    $ fade_fx("宿 夕方", hide=True, new_music="bgmb14")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("c_基本服_平常_poseB_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch32.2_c_038"
    c "Then, shall we head back?{#ch32_2_n066}"
    voice "ch32.2_s_029"
    s "Ah, you're up. Are you all right? I'll call a carriage.{#ch32_2_n067}"
    voice "ch32.2_c_039"
    c "No, I'm fine now.{#ch32_2_n068}"
    voice "ch32.2_s_030"
    s "Whoa!?{#ch32_2_n069}"
    $ show_sprites("c_poseB_笑い")
    voice "ch32.2_c_040"
    c "And if we return by carriage, my sister will find out. That wouldn't do, would it?{#ch32_2_n070}"
    $ show_sprites("s_poseB")
    voice "ch32.2_s_031"
    s "Ah, yes!{#ch32_2_n071}"
    th "I really can't compete with her…{#ch32_2_t027}"

    call overlay_screen("title", "Cattleya's Trial{#ch32_2_title3}") from _call_overlay_screen_225
    $ fade_fx("アンリエッタの部屋 夜", hide=True, new_music="bgmb10")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("c_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_poseA_悲しみ_right")
    voice "ch32.2_c_041"
    c "We're back.{#ch32_2_n072}"
    voice "ch32.2_s_032"
    s "We're back…{#ch32_2_n073}"
    $ show_sprites("si_基本服_poseA_怒り_left")
    $ show_sprites("e_基本服_平常_poseA_right")
    voice "ch32.2_si_001"
    si "Welcome back!{#ch32_2_n074}"
    voice "ch32.2_e_001"
    e "Welcome back. You're quite late. What were you doing until this hour?{#ch32_2_n075}"
    $ show_sprites("e_poseB")
    voice "ch32.2_e_002"
    e "You spent plenty of time assessing this familiar's suitability — that's a fair way to put it, isn't it?{#ch32_2_n076}"
    $ show_sprites("si hide")
    $ show_sprites("c_出_left")
    voice "ch32.2_c_042"
    c "Yes. I learned a great deal about Saito-san.{#ch32_2_n077}"
    voice "ch32.2_e_003"
    e "So, your conclusion?{#ch32_2_n078}"
    $ show_sprites("c_poseB_笑い")
    voice "ch32.2_c_043"
    c "Ufufu. There's no problem at all, big sister.{#ch32_2_n079}"
    $ show_sprites("si_出_笑い_left")
    $ show_sprites("s_出_笑い_right")
    voice "ch32.2_s_033"
    s "Big sister…!{#ch32_2_n080}"
    voice "ch32.2_si_002"
    si "You did it, Saito-san!{#ch32_2_n081}"
    $ show_sprites("si hide")
    $ show_sprites("e_出_poseA_呆れ_left")
    voice "ch32.2_e_004"
    e "Sigh… Really…{#ch32_2_n082}"
    $ show_sprites("e_悲しみ")
    voice "ch32.2_e_005"
    e "I knew this would happen if I left it to you… You're so utterly yourself it makes me want to cry.{#ch32_2_n083}"
    $ show_sprites("s hide")
    $ show_sprites("c_出_平常_right")
    voice "ch32.2_c_044"
    c "Oh, big sister, that's not it.{#ch32_2_n084}"
    $ show_sprites("e_poseB")
    voice "ch32.2_e_006"
    e "Eh?{#ch32_2_n085}"
    voice "ch32.2_c_045"
    c "I see Saito-san in an even better light now. The strong arms that lifted me…{#ch32_2_n086}"
    $ show_sprites("e_呆れ")
    voice "ch32.2_e_007"
    e "L-Lifted you!?{#ch32_2_n087}"
    $ show_sprites("c_照れ_poseA")
    voice "ch32.2_c_046"
    c "The gentle way he laid me on the bed…{#ch32_2_n088}"
    $ show_sprites("c hide")
    $ show_sprites("s_出_呆れ_right")
    voice "ch32.2_s_034"
    s "W-Wait, Cattleya-san!?{#ch32_2_n089}"
    $ show_sprites("e_poseA")
    voice "ch32.2_e_008"
    e "Bed!? Laid you down!?{#ch32_2_n090}"
    $ show_sprites("s hide")
    $ show_sprites("c_出_poseB_right")
    voice "ch32.2_c_047"
    c "Showing myself in such a disheveled state is a little embarrassing. Po.{#ch32_2_n091}"
    $ show_sprites("e_怒り")
    voice "ch32.2_e_009"
    e "Disheveled!?{#ch32_2_n092}"
    $ show_sprites("e hide")
    $ show_sprites("s_出_怒り_poseB_left")
    voice "ch32.2_s_035"
    s "Waaaa!?{#ch32_2_n093}"
    voice "ch32.2_c_048"
    c "Even though he's my familiar, showing bare skin to a man… I feel a little regret.{#ch32_2_n094}"
    $ show_sprites("s hide")
    $ show_sprites("e_出_poseB_left")
    voice "ch32.2_e_010"
    e "I-It's… fine…!{#ch32_2_n095}"
    $ show_sprites("c hide")
    $ show_sprites("s_出_poseA_right")
    voice "ch32.2_s_036"
    s "It's a misunderstanding! A misunderstanding! You're being mean, it's a trick of words!{#ch32_2_n096}"
    $ show_sprites("e hide")
    $ show_sprites("si_出_怒り_poseB_left")
    voice "ch32.2_si_003"
    si "…Sai~to~-san~?{#ch32_2_n097}"
    voice "ch32.2_s_037"
    s "Wah, haha. Why are you making such a scary face too, Siesta?{#ch32_2_n098}"
    voice "ch32.2_si_004"
    si "Instead of Miss Valliere, I'll…{#ch32_2_n099}"
    $ show_sprites("s hide")
    $ show_sprites("e_出_right")
    voice "ch32.2_e_011"
    e "I'll join in as well.{#ch32_2_n100}"
    $ dissolve_fx("BGA30C", type="cg")  # PROVISIONAL symbolic CG
    voice "ch32.2_si_005"
    si "You… stupid dog!!!{#ch32_2_n101}"
    $ shake_fx(strength=2)
    voice "ch32.2_s_038"
    s "Gyaooo!!{#ch32_2_n102}"
    voice "ch32.2_c_049"
    c "Ufufu. Take care of Louise, Saito-san.{#ch32_2_n103}"
    voice "ch32.2_si_006"
    si "Punishment time!{#ch32_2_n104}"
    $ shake_fx(strength=2)
    voice "ch32.2_s_039"
    s "Gyafoo!!{#ch32_2_n105}"

    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)

    # scene 0348 ends with COFFEE (coffee-break card -> st09f_00.ks, outside the
    # main flow): coffee not implemented -> pause(1.0), PROVISIONAL.
    # Main flow ends here; side scenes 0349-0352 are sprite_choice targets in
    # script-ch32_3.rpy (hub in ch32_1, scene 0345).
    $ pause(1.0)
    return  # E7: end of chapter 32

