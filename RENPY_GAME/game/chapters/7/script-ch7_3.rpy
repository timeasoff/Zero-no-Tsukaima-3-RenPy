# RENPY_GAME/game/chapters/7/script-ch7_3.rpy
# Part 7_3: canonical JA source chapter_07_scenes0070-0081.txt lines 1088-1581
# (scene 0076 dance branch, scenes 0077-0079 up to the first branch of scene 0079;
# 124 voices). EN base written from JA. JA/RU pairs live in tl/. Overlay K=78..80.
# PROVISIONAL by AGENTS §6: symbolic sprite tags from SET (tagname + true flags
# except 出/消去/左/右/中/中央); symbolic BGM/SE names, no invented tK.
# Continues the scene 0076 branch chosen in 7_2 (choice76_result == "dance").
# Scene 0078: 【選択肢】 -> menu + choice78_result; branches 1/2 jump to the merge
# label, branch 3 is the default path. Scene 0079: menu + choice79_result;
# branch 1 is ported here, branches 2/3 continue in 7_4. End: jump ch7_4.
# script-ch7_4.rpy is a planned STUB (created by part 7_4).

label ch7_3:

    $ show_sprites(("サイト 学生服 平常 ポーズＢ"))
    voice "ch7.3_s_001"
    s "Now, now, you two.{ch7_3_n001}"
    voice "ch7.3_s_002"
    s "Quarreling under a lovely starry sky is rather tasteless, don't you think?{ch7_3_n002}"
    $ show_sprites(("サイト 学生服 ポーズＢ 笑い"))
    voice "ch7.3_s_003"
    s "…Big sister. Won't you dance with me, just this once?{ch7_3_n003}"
    th "I'll try pushing this through on atmosphere alone! Go!{ch7_3_t001}"
    $ show_sprites(("サイト 学生服 ポーズＢ 笑い", "エレオノール 学生服 照れ ポーズＡ"))
    voice "ch7.3_e_001"
    e "Eh…? Saito…? What's gotten into you, all of a sudden?{ch7_3_n004}"
    $ show_sprites(("サイト 平常 ポーズＡ", "エレオノール 学生服 照れ ポーズＡ"))
    th "All right, if I keep this up…{ch7_3_t002}"
    $ show_sprites(("サイト 平常 ポーズＡ"))
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 学生服 ポーズＡ 怒り"))
    $ update_sympathy(-10, char_key="louise")
    $ tndl(-80)
    voice "ch7.3_l_001"
    l "SAA-AI-TO-O! What are you thinking?!{ch7_3_n005}"
    $ show_sprites(("サイト 学生服 呆れ ポーズＢ", "ルイズ 学生服 ポーズＡ 怒り"))
    voice "ch7.3_s_004"
    s "Wah! You idiot, read the room!{ch7_3_n006}"
    $ show_sprites(("サイト 学生服 呆れ ポーズＢ", "ルイズ 学生服 ポーズＢ"))
    voice "ch7.3_l_002"
    l "Shut uuup! Making eyes even at the Student Council President—you stupid dog, stupid dog!{ch7_3_n007}"
    $ show_sprites(("サイト ポーズＡ 疑念", "ルイズ 学生服 ポーズＢ"))
    th "This isn't working. She doesn't look like she'll buy it.{ch7_3_t003}"
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ 学生服 ポーズＢ"))
    voice "ch7.3_s_005"
    s "For now, give up on this, Louise. Now that we've been caught in the act, there's nothing left we can do.{ch7_3_n008}"
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ ポーズＡ 笑い"))
    voice "ch7.3_l_003"
    l "Fufufu… That's where you're wrong.{ch7_3_n009}"
    stop music fadeout 0.5
    $ show_sprites(("サイト 平常 ポーズＡ", "ルイズ ポーズＢ"))
    play music bgma20
    voice "ch7.3_l_004"
    l "I was hoping I'd never have to use this—but it's my last resort!{ch7_3_n010}"
    $ show_sprites(("サイト 怒り ポーズＢ", "ルイズ ポーズＢ"))
    voice "ch7.3_s_006"
    s "What!?{ch7_3_n011}"
    $ show_sprites(("サイト 怒り ポーズＢ", "ルイズ 怒り ポーズＢ"))
    voice "ch7.3_l_005"
    l "Look at this!{ch7_3_n012}"
    $ show_sprites(None)
    $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ"))
    voice "ch7.3_e_002"
    e "Eh…? No way!{ch7_3_n013}"
    $ show_sprites(None)
    $ show_sprites(("エレオノール"))
    $ show_sprites(("エレオノール", "ルイズ 学生服 平常 ポーズＢ"))
    voice "ch7.3_l_006"
    l "That's right, this!{ch7_3_n014}"
    th "A flash of metal in Louise's hand!{ch7_3_t004}"
    $ show_sprites(("エレオノール ポーズＡ", "ルイズ 学生服 平常 ポーズＢ"))
    voice "ch7.3_e_003"
    e "The door key!?{ch7_3_n015}"
    voice "ch7.3_l_007"
    l "Here—take thiiis!!{ch7_3_n016}"
    voice "ch7.3_s_007"
    s "She threw it!?{ch7_3_n017}"
    voice "ch7.3_e_004"
    e "Ah… ahh….{ch7_3_n018}"
    th "The key traces an arc, glittering as it sails over the fence…{ch7_3_t005}"
    $ show_sprites(("エレオノール ポーズＡ", "ルイズ 学生服 平常 ポーズＢ", "サイト 学生服 怒り ポーズＢ"))
    $ show_sprites(("エレオノール ポーズＡ", "ルイズ 学生服 平常 ポーズＢ", "サイト 学生服 怒り ポーズＢ", "シエスタ 学生服 ポーズＢ 悲しみ"))
    voice "ch7.3_s_008"
    s "Wait! Without the key we can't—!{ch7_3_n019}"
    voice "ch7.3_si_001"
    si "Until someone finds it in the morning… does that mean we can't get out of here…?{ch7_3_n020}"
    $ show_sprites(("エレオノール ポーズＡ", "ルイズ 学生服 平常 ポーズＢ", "サイト 学生服 ポーズＡ", "シエスタ 学生服 ポーズＢ 悲しみ"))
    voice "ch7.3_s_009"
    s "What were you thinkinggg!!!?{ch7_3_n021}"
    $ show_sprites(("エレオノール ポーズＡ", "ルイズ 学生服 平常 ポーズＢ", "サイト 学生服 ポーズＡ"))
    $ show_sprites(("エレオノール ポーズＡ", "ルイズ 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＡ"))
    voice "ch7.3_l_008"
    l "In that case, we have to hold the observation session no matter what, don't we!{ch7_3_n022}"
    $ show_sprites(("エレオノール ポーズＡ", "ルイズ 学生服 平常 ポーズＡ"))
    $ show_sprites(("エレオノール 学生服 怒り ポーズＢ", "ルイズ 学生服 平常 ポーズＡ"))
    voice "ch7.3_e_005"
    e "Oh, you…! You listen here…!{ch7_3_n023}"
    $ show_sprites(("エレオノール 学生服 怒り ポーズＢ", "ルイズ 笑い"))
    voice "ch7.3_l_009"
    l "I win! Oh-hohohoho!{ch7_3_n024}"
    $ show_sprites(("エレオノール 学生服 ポーズＡ 悲しみ", "ルイズ 笑い"))
    voice "ch7.3_e_006"
    e "Guh…!{ch7_3_n025}"
    $ show_sprites(None)
    $ show_sprites(("サイト 学生服 平常 ポーズＡ 疑念"))
    voice "ch7.3_s_010"
    s "But is this really a matter of winning or losing?{ch7_3_n026}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    # → next scene 77: merge (*sel_join) of the scene 0076 branches
label ch7_3_s77_join:
    call overlay_screen("title", "Looking for a Shooting Star{ch7_3_s01}") from _call_overlay_screen_78
    $ fade_fx("flblack", new_music="bgmb25")
    $ show_sprites(("サイト 学生服 平常 ポーズＡ 疑念", "エレオノール 学生服 呆れ ポーズＢ"))
    voice "ch7.3_e_007"
    e "Phew… honestly… I'm amazed. You'd go this far just to see a star, wouldn't you…{ch7_3_n027}"
    th "No, with Louise, I think it's simply that she wants to hold the session…{ch7_3_t006}"
    th "And because it's forbidden, she's only digging in her heels all the more…{ch7_3_t007}"
    th "…And I can't bring myself to say it. That's what hurts.{ch7_3_t008}"
    $ show_sprites(("サイト 学生服 平常 ポーズＡ 疑念", "エレオノール 学生服 平常 ポーズＡ"))
    voice "ch7.3_e_008"
    e "Oh, very well. Then will you show that telescope to me as well?{ch7_3_n028}"
    $ show_sprites(None)
    $ show_sprites(("エレオノール"))
    $ show_sprites(("エレオノール", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch7.3_s_011"
    s "Eh…?{ch7_3_n029}"
    $ show_sprites(("エレオノール 学生服 呆れ ポーズＢ", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch7.3_e_009"
    e "What's with that surprised look?{ch7_3_n030}"
    $ show_sprites(("エレオノール 学生服 ポーズＡ 笑い", "サイト 学生服 ポーズＡ 悲しみ"))
    voice "ch7.3_e_010"
    e "Seeing a comet through a telescope isn't something you get to do every day. What's the harm?{ch7_3_n031}"
    $ show_sprites(("エレオノール 学生服 ポーズＡ 笑い"))
    $ show_sprites(("エレオノール 学生服 ポーズＡ 笑い", "ルイズ 学生服 ポーズＡ 悲しみ"))
    voice "ch7.3_l_010"
    l "But… President…{ch7_3_n032}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ 笑い", "ルイズ 学生服 ポーズＡ 悲しみ"))
    voice "ch7.3_e_011"
    e "Have I ever once said I had no interest in the stars?{ch7_3_n033}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ 笑い"))
    $ show_sprites(("エレオノール 学生服 ポーズＢ 笑い", "タバサ 学生服 平常 ポーズＢ"))
    t "………{ch7_3_n034}"
    $ fade_fx("ev36", type="cg")
    voice "ch7.3_e_012"
    e "So I just look here?{ch7_3_n035}"
    voice "ch7.3_t_002"
    t "Yes. If it's hard to see, adjust the height and the angle.{ch7_3_n036}"
    voice "ch7.3_e_013"
    e "Ah! I see it, I see it! There it is!{ch7_3_n037}"
    voice "ch7.3_e_014"
    e "Wow, amazing… with a tail like that…{ch7_3_n038}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ 笑い", "タバサ 学生服 平常 ポーズＢ", "ルイズ 学生服 ポーズＡ 怒り"))
    $ show_sprites(("エレオノール 学生服 ポーズＢ 笑い", "タバサ", "ルイズ 学生服 ポーズＡ 怒り"))
    voice "ch7.3_l_011"
    l "That's not fair! Let me see too!{ch7_3_n039}"
    $ show_sprites(("エレオノール 学生服 ポーズＢ 笑い", "タバサ ポーズＢ", "ルイズ 学生服 ポーズＡ 怒り"))
    voice "ch7.3_t_003"
    t "…Me too.{ch7_3_n040}"
    th "It looks like I won't get a turn at the telescope for a while. Oh well, the naked eye, then…{ch7_3_t009}"
    $ show_sprites(None)
    $ show_sprites(("シエスタ 学生服 平常 ポーズＢ"))
    $ show_sprites(("シエスタ 学生服 平常 ポーズＢ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch7.3_s_012"
    s "Umm… over there, somewhere…{ch7_3_n041}"
    $ show_sprites(("シエスタ 笑い", "サイト 学生服 平常 ポーズＡ"))
    voice "ch7.3_si_002"
    si "Ah, I can see it! That's it, isn't it!{ch7_3_n042}"
    th "Squinting, I could just make out a long, thin star, faintly, up and to the side.{ch7_3_t010}"
    $ show_sprites(("シエスタ 笑い", "サイト ポーズＢ"))
    voice "ch7.3_s_013"
    s "In about three hours it should be right overhead, I'd say.{ch7_3_n043}"
    $ show_sprites(("シエスタ 照れ", "サイト ポーズＢ"))
    voice "ch7.3_si_003"
    si "Yes. We can watch it together—the mysterious comet that came from so far away…{ch7_3_n044}"
    $ show_sprites(("サイト ポーズＢ"))
    $ show_sprites(("サイト ポーズＢ", "ルイズ 学生服 ポーズＡ 怒り"))
    voice "ch7.3_l_012"
    l "Hey, you two! What's with the mood-setting? Get apart!{ch7_3_n045}"
    $ show_sprites(("サイト 怒り", "ルイズ 学生服 ポーズＡ 怒り"))
    voice "ch7.3_s_014"
    s "W-Wait, Louise!{ch7_3_n046}"
    $ show_sprites(("サイト 怒り"))
    $ show_sprites(("サイト 怒り", "シエスタ 学生服 ポーズＡ 怒り"))
    voice "ch7.3_si_004"
    si "President, that's outrageous!{ch7_3_n047}"
    $ show_sprites(("サイト 照れ", "シエスタ 学生服 ポーズＡ 怒り"))
    voice "ch7.3_s_015"
    s "D-Don't pull me from both sides!{ch7_3_n048}"
    $ show_sprites(("シエスタ 学生服 ポーズＡ 怒り"))
    $ show_sprites(("シエスタ 学生服 ポーズＡ 怒り", "ルイズ 怒り ポーズＢ"))
    voice "ch7.3_l_013"
    l "You were making goo-goo eyes at her! Well, that calls for a punishment—nothing else for it!!{ch7_3_n049}"
    $ show_sprites(("シエスタ 学生服 ポーズＡ 怒り", "ルイズ ポーズＡ"))
    voice "ch7.3_l_014"
    l "We're staying here until morning, so I'll make you regret this thoroughly!{ch7_3_n050}"
    $ show_sprites(("シエスタ 学生服 照れ ポーズＢ", "ルイズ ポーズＡ"))
    voice "ch7.3_si_005"
    si "Then I'll stay with Saito-san until morning too!… Hm… until morning…?{ch7_3_n051}"
    $ show_sprites(("シエスタ 学生服 照れ ポーズＢ"))
    $ show_sprites(("シエスタ 学生服 照れ ポーズＢ", "サイト ポーズＡ 悲しみ"))
    voice "ch7.3_s_016"
    s "What's wrong, Siesta?{ch7_3_n052}"
    $ show_sprites(("シエスタ ポーズＡ 呆れ", "サイト ポーズＡ 悲しみ"))
    voice "ch7.3_si_006"
    si "Um… well… President, I have a small question…{ch7_3_n053}"
    $ show_sprites(("シエスタ ポーズＡ 呆れ"))
    $ show_sprites(("シエスタ ポーズＡ 呆れ", "ルイズ 学生服 ポーズＡ 呆れ"))
    voice "ch7.3_l_015"
    l "What is it?{ch7_3_n054}"
    $ show_sprites(("シエスタ ポーズＢ", "ルイズ 学生服 ポーズＡ 呆れ"))
    voice "ch7.3_si_007"
    si "Since the key is gone and we can't open the door until morning…{ch7_3_n055}"
    $ show_sprites(("シエスタ ポーズＡ 悲しみ", "ルイズ 学生服 ポーズＡ 呆れ"))
    voice "ch7.3_si_008"
    si "The restroom… What am I supposed to do…?{ch7_3_n056}"
    stop music fadeout 0.5
    $ show_sprites(("シエスタ ポーズＡ 悲しみ", "ルイズ 呆れ ポーズＢ"))
    voice "ch7.3_l_016"
    l "Ah.{ch7_3_n057}"
    play music bgma20
    $ show_sprites(("ルイズ 呆れ ポーズＢ"))
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch7.3_s_017"
    s "Ah… I see…{ch7_3_n058}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch7.3_l_017"
    l "True. I hadn't thought of that.{ch7_3_n059}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト 怒り ポーズＢ"))
    voice "ch7.3_s_018"
    s "'Hadn't thought of it,' my foot!{ch7_3_n060}"
    $ show_sprites(("ルイズ 怒り", "サイト 怒り ポーズＢ"))
    voice "ch7.3_l_018"
    l "Oh, quiet! As club president, I can't worry about every little thing!{ch7_3_n061}"
    $ show_sprites(("ルイズ 怒り", "サイト ポーズＡ 怒り"))
    voice "ch7.3_s_019"
    s "That's not good enough!{ch7_3_n062}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト ポーズＡ 怒り"))
    voice "ch7.3_l_019"
    l "It is good enough!{ch7_3_n063}"
    $ show_sprites(("ルイズ 怒り ポーズＢ"))
    $ show_sprites(("ルイズ 怒り ポーズＢ", "シエスタ 学生服 ポーズＡ 怒り"))
    voice "ch7.3_si_009"
    si "Please don't bully Saito-san!{ch7_3_n064}"
    $ show_sprites(("ルイズ ポーズＡ", "シエスタ 学生服 ポーズＡ 怒り"))
    voice "ch7.3_l_020"
    l "I'm not bullying him, I'm only scolding a club member!{ch7_3_n065}"
    $ show_sprites(("ルイズ ポーズＡ"))
    $ show_sprites(("ルイズ ポーズＡ", "サイト 学生服 ポーズＡ 怒り"))
    voice "ch7.3_s_020"
    s "It's the same thing! It's the same!{ch7_3_n066}"
    $ show_sprites(None)
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ"))
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "タバサ 学生服 平常 ポーズＢ"))
    voice "ch7.3_e_015"
    e "Oh dear. You really are hopeless.{ch7_3_n067}"
    voice "ch7.3_t_004"
    t "Actually, I thought something like this might happen, so I brought a rope… But it's entertaining, so let's leave it a little longer.{ch7_3_n068}"
    $ fade_fx("BGB21C", type="cg")
    th "After that, with all sorts of things happening, the observation session did end safely—but that's a story for another time…{ch7_3_t011}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Looking for a Shooting Star{ch7_3_s02}") from _call_overlay_screen_79
    $ fade_fx("flblack", new_music="bgm04")
    $ show_sprites(("エレオノール 学生服 ポーズＡ 呆れ", "タバサ 学生服 平常 ポーズＢ", "サイト 学生服 平常 ポーズＡ"))
    voice "ch7.3_s_021"
    s "Um, this is where we're meant to gather at night, right? I wonder if everyone really will come…{ch7_3_n069}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ 学生服 ポーズＡ 呆れ"))
    $ show_sprites(("ルイズ 学生服 ポーズＡ 呆れ", "サイト 学生服 平常 ポーズＡ"))
    $ update_sympathy(10, char_key="louise")
    voice "ch7.3_l_021"
    l "What do you mean by 'really'?{ch7_3_n070}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 呆れ", "サイト 怒り ポーズＢ"))
    voice "ch7.3_s_022"
    s "Waaah!? Louise!? What are you doing here!?{ch7_3_n071}"
    $ show_sprites(("ルイズ 平常", "サイト 怒り ポーズＢ"))
    voice "ch7.3_l_022"
    l "What do you mean, 'here'? This is the meeting place, so of course I'm here.{ch7_3_n072}"
    $ show_sprites(("ルイズ 平常", "サイト ポーズＡ"))
    voice "ch7.3_s_023"
    s "I mean, the one who told us to hide is standing here as bold as brass…!{ch7_3_n073}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＡ"))
    voice "ch7.3_l_023"
    l "If you're going to be found, you'll be found. Sneaking around looks more suspicious, anyway.{ch7_3_n074}"
    voice "ch7.3_l_024"
    l "It's not like they'll take our heads off. I'm just behaving openly, that's all.{ch7_3_n075}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch7.3_s_024"
    s "Hah… that's some confidence.{ch7_3_n076}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト 疑念"))
    th "Where does that confidence come from?{ch7_3_t012}"
    $ choice78_result = None
    menu:
        "She's got a plan{ch7_3_c01}":
            $ choice78_result = "trick"
        "It's her chest{ch7_3_c02}":
            $ choice78_result = "chest"
        "It's love{ch7_3_c03}":
            $ choice78_result = "love"
    if choice78_result == "trick":
        $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＢ 笑い"))
        voice "ch7.3_s_025"
        s "You've got some plan, don't you?{ch7_3_n077}"
        $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＡ 呆れ"))
        voice "ch7.3_s_026"
        s "Like, maybe you've got something on the Student Council President…{ch7_3_n078}"
        voice "ch7.3_s_027"
        s "Or you're spreading word that the session will be held somewhere else?{ch7_3_n079}"
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＡ 呆れ"))
        voice "ch7.3_l_025"
        l "A plan? I haven't done a thing.{ch7_3_n080}"
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト 疑念"))
        voice "ch7.3_s_028"
        s "You haven't? Oh, come on.{ch7_3_n081}"
        th "So it's just baseless confidence, then… I'm amazed.{ch7_3_t013}"
        jump ch7_3_s78_join
    elif choice78_result == "chest":
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト 平常 ポーズＢ"))
        voice "ch7.3_s_029"
        s "Got it!{ch7_3_n082}"
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＢ 笑い"))
        voice "ch7.3_s_030"
        s "Whatever volume she's missing in one place, she's channeled it all into confidence!{ch7_3_n083}"
        voice "ch7.3_s_031"
        s "A mystery of long standing, finally solved!{ch7_3_n084}"
        $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト ポーズＢ 笑い"))
        voice "ch7.3_l_026"
        l "…Ho ho…?{ch7_3_n085}"
        $ show_sprites(("ルイズ ポーズＡ", "サイト ポーズＢ 笑い"))
        voice "ch7.3_l_027"
        l "And just which part is lacking volume, may I ask?{ch7_3_n086}"
        $ show_sprites(("ルイズ ポーズＡ", "サイト ポーズＡ"))
        voice "ch7.3_s_032"
        s "Why, that's obvious!{ch7_3_n087}"
        stop sound
        play sound seb24
        $ fade_fx("stage")
        $ shake_fx(strength=1)
        stop sound
        play sound seb17
        $ fade_fx("stage")
        $ shake_fx(strength=2)
        $ show_sprites(("ルイズ ポーズＡ", "サイト ポーズＢ 悲しみ"))
        voice "ch7.3_s_033"
        s "W-Wait, I haven't said anything yet—guh.{ch7_3_n088}"
        $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＢ 悲しみ"))
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        voice "ch7.3_l_028"
        l "I don't need you to say it—I know!{ch7_3_n089}"
        jump ch7_3_s78_join
    # choice78_result == "love": third branch of scene 0078
    $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＢ 悲しみ"))
    voice "ch7.3_s_034"
    s "I see. So that's how it is…{ch7_3_n090}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト 笑い"))
    voice "ch7.3_s_035"
    s "Then that must be love.{ch7_3_n091}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 笑い"))
    voice "ch7.3_l_029"
    l "Saito…?{ch7_3_n092}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 平常 ポーズＡ"))
    voice "ch7.3_s_036"
    s "You look like you're at each other's throats, but Louise and the Student Council President actually get along rather well.{ch7_3_n093}"
    voice "ch7.3_s_037"
    s "Good rivals, or perhaps just bickering companions.{ch7_3_n094}"
    $ show_sprites(("ルイズ 怒り", "サイト 平常 ポーズＡ"))
    voice "ch7.3_l_030"
    l "It's nothing like that!{ch7_3_n095}"
    $ show_sprites(("ルイズ 照れ ポーズＡ", "サイト 平常 ポーズＡ"))
    voice "ch7.3_l_031"
    l "Well… I don't dislike her, mind you. Student Council President Éléonore, I mean…{ch7_3_n096}"
    $ show_sprites(("ルイズ 照れ ポーズＡ", "サイト ポーズＢ"))
    voice "ch7.3_s_038"
    s "Hmm…{ch7_3_n097}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト ポーズＢ"))
    $ update_sympathy(10, char_key="louise")
    $ tndl(80)
    voice "ch7.3_l_032"
    l "Aagh! What are you grinning about?! It's infuriating!{ch7_3_n098}"
    stop sound
    play sound seb20
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト 呆れ"))
    voice "ch7.3_s_039"
    s "Gyaa! A whip, out of nowhere?!{ch7_3_n099}"
    $ show_sprites(("ルイズ ポーズＡ", "サイト 呆れ"))
    voice "ch7.3_l_033"
    l "Shut up! Shut up! Shut up!{ch7_3_n100}"
    $ show_sprites(("ルイズ ポーズＡ", "サイト ポーズＡ 悲しみ"))
    voice "ch7.3_s_040"
    s "Hiieeee!{ch7_3_n101}"
label ch7_3_s78_join:
    $ show_sprites(None)
    $ show_sprites(("サイト ポーズＡ 呆れ"))
    th "Ugh, I give up…{ch7_3_t014}"
    th "Oh well. If Louise says it's all right, that's good enough for me.{ch7_3_t015}"
    th "Well then, let's head somewhere else.{ch7_3_t016}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Looking for a Shooting Star{ch7_3_s03}") from _call_overlay_screen_80
    $ fade_fx("flblack", new_music="bgm05")
    $ show_sprites(("サイト 学生服 平常 ポーズＢ"))
    voice "ch7.3_s_041"
    s "If we're hiding, a regular classroom is the way to go, right?{ch7_3_n102}"
    voice "ch7.3_s_042"
    s "There are lots of them, and plenty of places to hide.{ch7_3_n103}"
    voice "ch7.3_s_043"
    s "If I hide, I'll go in here—huh!?{ch7_3_n104}"
    voice "ch7.3_si_010"
    si "………{ch7_3_n105}"
    $ show_sprites(("サイト ポーズＡ 疑念"))
    th "Eh… um…{ch7_3_t017}"
    th "Who is this young lady curled up under the desk with her knees drawn up…?{ch7_3_t018}"
    $ show_sprites(("サイト 呆れ ポーズＢ"))
    voice "ch7.3_s_044"
    s "U-Um…{ch7_3_n106}"
    voice "ch7.3_si_011"
    si "………{ch7_3_n107}"
    $ show_sprites(("サイト ポーズＡ"))
    voice "ch7.3_s_045"
    s "Helloo?{ch7_3_n108}"
    voice "ch7.3_si_012"
    si "I'm a chaaair.{ch7_3_n109}"
    voice "ch7.3_si_013"
    si "I'm a chair, so please don't mind me—{ch7_3_n110}"
    $ show_sprites(("サイト 学生服 ポーズＡ 疑念"))
    s "………{ch7_3_n111}"
    $ show_sprites(("サイト 学生服 呆れ ポーズＢ"))
    voice "ch7.3_s_047"
    s "Um… Siesta…?{ch7_3_n112}"
    $ show_sprites(None)
    $ show_sprites(("シエスタ 学生服 ポーズＢ 悲しみ"))
    $ show_sprites(("シエスタ 学生服 ポーズＢ 悲しみ", "サイト"))
    voice "ch7.3_si_014"
    si "Kyaa!?{ch7_3_n113}"
    $ show_sprites(("シエスタ 平常 ポーズＡ", "サイト"))
    $ update_sympathy(10, char_key="siesta")
    voice "ch7.3_si_015"
    si "Ah… Saito-san…{ch7_3_n114}"
    $ show_sprites(("シエスタ ポーズＡ 笑い", "サイト"))
    voice "ch7.3_si_016"
    si "Oh my, you startled me.{ch7_3_n115}"
    $ show_sprites(("シエスタ ポーズＡ 笑い", "サイト ポーズＡ 呆れ"))
    voice "ch7.3_s_048"
    s "I'm the one who got the shock.{ch7_3_n116}"
    $ show_sprites(("シエスタ ポーズＡ 笑い", "サイト 平常"))
    voice "ch7.3_s_049"
    s "What were you doing under the desk?{ch7_3_n117}"
    $ show_sprites(("シエスタ 平常 ポーズＢ", "サイト 平常"))
    voice "ch7.3_si_017"
    si "I was hiding by turning into a chair.{ch7_3_n118}"
    $ show_sprites(("シエスタ 平常 ポーズＢ", "サイト 呆れ ポーズＢ"))
    voice "ch7.3_s_050"
    s "A chair…?{ch7_3_n119}"
    voice "ch7.3_s_051"
    s "This isn't a disaster drill, you know.{ch7_3_n120}"
    $ show_sprites(("シエスタ ポーズＡ 呆れ", "サイト 呆れ ポーズＢ"))
    voice "ch7.3_si_018"
    si "Bousai…?{ch7_3_n121}"
    $ show_sprites(("シエスタ 平常 ポーズＡ", "サイト 呆れ ポーズＢ"))
    voice "ch7.3_si_019"
    si "What's that?{ch7_3_n122}"
    $ show_sprites(("シエスタ 平常 ポーズＡ", "サイト ポーズＡ 悲しみ"))
    th "Huh, she doesn't know…{ch7_3_t019}"
    $ choice79_result = None
    menu:
        "It's a drill to protect yourself from disasters{ch7_3_c04}":
            $ choice79_result = "training"
        "It's a costume party{ch7_3_c05}":
            $ choice79_result = "costume"
        "It's something naughty{ch7_3_c06}":
            $ choice79_result = "naughty"
    if choice79_result == "training":
        $ show_sprites(("シエスタ 平常 ポーズＡ", "サイト 平常 ポーズＡ"))
        voice "ch7.3_s_052"
        s "It's a drill for protecting yourself from disasters.{ch7_3_n123}"
        voice "ch7.3_s_053"
        s "Fires, earthquakes, floods, that sort of thing.{ch7_3_n124}"
        $ show_sprites(("シエスタ 平常 ポーズＡ", "サイト ポーズＢ"))
        voice "ch7.3_s_054"
        s "You hide under a desk when there's an earthquake.{ch7_3_n125}"
        $ show_sprites(("シエスタ 平常 ポーズＢ", "サイト ポーズＢ"))
        $ update_sympathy(-10, char_key="siesta")
        $ tndl(80)
        voice "ch7.3_si_020"
        si "Huh. Is that so?{ch7_3_n126}"
    # → next scene 79: merge (*sel_join); other branches continue in 7_4

    # Branches 2/3 of scene 0079 (source lines 1582+) live in part 7_4;
    # choice79_result is passed on (costume / naughty).
    jump ch7_4
    return

# script-ch7_4.rpy is a planned STUB (created by part 7_4).
