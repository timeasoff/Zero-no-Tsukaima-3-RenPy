# RENPY_GAME/game/chapters/9/script-ch9_3.rpy
# Part 9_3: canonical JA source chapter_09_scenes0098-0111.txt lines 968-1313
# (branches 2/3 of the scene-0106 choice, *sel_join continuation, scene 0107).
# EN base written from JA. JA/RU pairs live in tl/. Overlay K=107.
# PROVISIONAL by AGENTS 6: sprite tags from source SET tokens (tagname +
# true flags except 出/消去/左/右/中/中央/tagname/nosync), symbolic BGM/CG/SE
# names, no invented tK. Branches 2/3 continue the menu of part 9_2 via
# the persisted choice_result variable; *sel_join follows source line 979.

label ch9_3:
    if choice_result == "c2":
        $ show_sprites("サイト 悲しみ")
        voice "ch9.3_s_001"
        s "Do you hate me?{#ch9_3_n001}"
        $ show_sprites("ルイズ 悲しみ")
        voice "ch9.3_l_001"
        l "If I hated you… I wouldn't be agonizing like this.{#ch9_3_n002}"
    elif choice_result == "c3":
        $ show_sprites("サイト 平常")
        voice "ch9.3_s_002"
        s "Is there someone else you like?{#ch9_3_n003}"
        $ show_sprites("ルイズ 平常 ポーズＢ")
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        voice "ch9.3_l_002"
        l "N-no, there's no one! As for me… Saito…{#ch9_3_n004}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch9.3_l_003"
    l "…{#ch9_3_n005}"
    $ show_sprites("サイト 平常")
    voice "ch9.3_s_003"
    s "Louise.{#ch9_3_n006}"
    $ show_sprites("ルイズ 平常")
    voice "ch9.3_l_004"
    l "…All right. I'll tell you.{#ch9_3_n007}"
    $ show_sprites("ルイズ 照れ")
    voice "ch9.3_l_005"
    l "As for me… I like Saito…{#ch9_3_n008}"
    $ show_sprites("サイト 照れ")
    th "Even though Guiche told me about this, hearing her say 'like' right to my face… I'm still happy.{#ch9_3_t001}"
    voice "ch9.3_l_006"
    l "My sister told me about you… and I thought you were wonderful…{#ch9_3_n009}"
    voice "ch9.3_l_007"
    l "Then I met you for real… and liked you even more…{#ch9_3_n010}"
    voice "ch9.3_l_008"
    l "And that Saito just told me he likes me… I was so happy…{#ch9_3_n011}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch9.3_l_009"
    l "But because I like you… I'm scared.{#ch9_3_n012}"
    $ show_sprites("サイト 悲しみ")
    s "…{#ch9_3_n013}"
    voice "ch9.3_l_010"
    l "…{#ch9_3_n014}"
    $ show_sprites("サイト 平常")
    voice "ch9.3_s_004"
    s "Scared…?{#ch9_3_n015}"
    voice "ch9.3_s_005"
    s "To see your feelings through, you have to sacrifice a lot of things.{#ch9_3_n016}"
    $ show_sprites("サイト 笑い")
    voice "ch9.3_s_006"
    s "But for everything you give up, I'll make you happy, Louise. I swear it.{#ch9_3_n017}"
    $ show_sprites("ルイズ 照れ")
    voice "ch9.3_l_011"
    l "Ah… thank you. I'm glad you said that.{#ch9_3_n018}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch9.3_l_012"
    l "But what scares me isn't what happens to me… it's hurting you, Saito.{#ch9_3_n019}"
    $ show_sprites("ルイズ 平常")
    voice "ch9.3_l_013"
    l "Once, I became friends with a commoner girl…{#ch9_3_n020}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch9.3_l_014"
    l "But Father wouldn't allow it. He hurt her instead of me, and told her never to see me again.{#ch9_3_n021}"
    voice "ch9.3_l_015"
    l "If you and I love each other… and it's discovered, the same thing will happen again…{#ch9_3_n022}"
    voice "ch9.3_l_016"
    l "No… they might do something even worse to me…{#ch9_3_n023}"
    $ show_sprites("サイト 悲しみ")
    voice "ch9.3_s_007"
    s "I see… So you were worried about me, Louise.{#ch9_3_n024}"
    $ show_sprites("サイト 平常")
    voice "ch9.3_s_008"
    s "But Louise, I feel the same way.{#ch9_3_n025}"
    $ show_sprites("サイト 悲しみ")
    voice "ch9.3_s_009"
    s "By loving me, you might become the target of slander and abuse.{#ch9_3_n026}"
    voice "ch9.3_s_010"
    s "Someone made me realize that. I even thought it'd be better to step back. But…{#ch9_3_n027}"
    $ show_sprites("サイト 平常")
    voice "ch9.3_s_011"
    s "Even knowing you might suffer, I decided to make you happy.{#ch9_3_n028}"
    voice "ch9.3_s_012"
    s "That's my resolve… So you need to be ready too, Louise.{#ch9_3_n029}"
    voice "ch9.3_s_013"
    s "By loving each other, we might both get hurt.{#ch9_3_n030}"
    $ show_sprites("サイト 笑い")
    voice "ch9.3_s_014"
    s "But let's not run away! Let's be happy with everything we've got! Let's walk the thorny path with a smile!{#ch9_3_n031}"
    $ show_sprites("サイト 平常")
    voice "ch9.3_s_015"
    s "As long as we have those feelings… that resolve, there's nothing to fear!{#ch9_3_n032}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch9.3_l_017"
    l "You can't know that…{#ch9_3_n033}"
    $ show_sprites("サイト 笑い")
    voice "ch9.3_s_016"
    s "I can.{#ch9_3_n034}"
    voice "ch9.3_l_018"
    l "S-stop… I won't be able to hold my feelings back…{#ch9_3_n035}"
    voice "ch9.3_s_017"
    s "You don't have to. Let's be honest about what we feel.{#ch9_3_n036}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch9.3_l_019"
    l "Don't say anything. I've already made up my mind!{#ch9_3_n037}"
    th "…Don't say anything?{#ch9_3_t002}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch9.3_l_020"
    l "Please… don't say anything more…{#ch9_3_n038}"
    $ show_sprites("サイト 怒り")
    th "Then I'll tell her how I feel without saying a word!{#ch9_3_t003}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch9.3_l_021"
    l "W-what are you going to do?{#ch9_3_n039}"
    $ show_sprites("サイト 平常")
    s "…{#ch9_3_n040}"
    $ show_sprites("ルイズ 照れ")
    voice "ch9.3_l_022"
    l "No way… a k-kiss? Ah… no… stop… ah.{#ch9_3_n041}"
    th "She says no, but she isn't resisting. If she really meant it, I'd stop… but…{#ch9_3_t004}"
    voice "ch9.3_l_023"
    l "N-no… a-ah…{#ch9_3_n042}"
    $ fade_fx("flblack")
    $ fade_fx("ev39a", type="cg")
    th "A-at this rate… her lips…{#ch9_3_t005}"
    $ dissolve_fx("ev39c", type="cg")
    voice "ch9.3_l_024"
    l "Mm… mmm…{#ch9_3_n043}"
    $ dissolve_fx("ev39b", type="cg")
    voice "ch9.3_s_018"
    s "Mm…{#ch9_3_n044}"
    th "I like you! Louise!{#ch9_3_t006}"
    $ dissolve_fx("ev39", type="cg")
    voice "ch9.3_l_025"
    l "…mm… mm.{#ch9_3_n045}"
    $ fade_fx("flblack")
    $ show_sprites("ルイズ 照れ ポーズＡ")
    $ show_sprites("サイト 照れ")
    voice "ch9.3_l_026"
    l "…haah.{#ch9_3_n046}"
    voice "ch9.3_l_027"
    l "We… we kissed… me… and Saito…{#ch9_3_n047}"
    th "I feel so happy…{#ch9_3_t007}"
    $ show_sprites("サイト 平常")
    voice "ch9.3_s_019"
    s "I won't say anything muddled anymore.{#ch9_3_n048}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch9.3_s_020"
    s "From now on, I'll tell you how I feel like this. …Okay?{#ch9_3_n049}"
    $ show_sprites("ルイズ 照れ ポーズＢ")
    voice "ch9.3_l_028"
    l "…{#ch9_3_n050}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch9.3_s_021"
    s "No good, then?{#ch9_3_n051}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch9.3_l_029"
    l "You i-idiot!{#ch9_3_n052}"
    $ fade_fx("flblack")
    $ fade_fx("ev39", type="cg")
    voice "ch9.3_l_030"
    l "Mm…{#ch9_3_n053}"
    th "Whoa!? Louise just kissed me!{#ch9_3_t008}"
    $ dissolve_fx("ev39b", type="cg")
    voice "ch9.3_l_031"
    l "Mm… mm…{#ch9_3_n054}"
    $ fade_fx("flblack")
    $ show_sprites("ルイズ 照れ ポーズＢ")
    $ show_sprites("サイト 照れ")
    voice "ch9.3_l_032"
    l "Th-this is… how I feel. So… did it get through?{#ch9_3_n055}"
    $ show_sprites("ルイズ 平常")
    voice "ch9.3_l_033"
    l "Our love… Saito and mine, it's a thorny path…{#ch9_3_n056}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch9.3_l_034"
    l "But… we've resolved to walk that path together…{#ch9_3_n057}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch9.3_s_022"
    s "Yeah, I got it.{#ch9_3_n058}"
    $ show_sprites("サイト 平常")
    voice "ch9.3_s_023"
    s "Louise, let's get through it together.{#ch9_3_n059}"
    $ show_sprites("ルイズ 照れ ポーズＢ")
    voice "ch9.3_l_035"
    l "S-Saito… That too, not with words… tell me with a kiss.{#ch9_3_n060}"
    voice "ch9.3_s_024"
    s "Ah, that's right.{#ch9_3_n061}"
    $ fade_fx("flblack")
    $ fade_fx("ev39b", type="cg")
    voice "ch9.3_l_036"
    l "Mm… chuu…{#ch9_3_n062}"
    voice "ch9.3_s_025"
    s "…mm.{#ch9_3_n063}"
    voice "ch9.3_l_037"
    l "…mm, mmm.{#ch9_3_n064}"
    $ dissolve_fx("ev39", type="cg")
    th "And after that, my life on the run with Louise begins… but that's another story…{#ch9_3_t009}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
# ---- SCENE 0107 ----
    call overlay_screen("title", "The Girl I Met at the Ball{#ch9_3_s01}") from _call_overlay_screen_107
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgmb07")
    $ show_sprites("ルイズ 平常 ポーズＢ 貴族服")
    $ show_sprites("サイト ポーズＡ 呆れ 貴族服")
    th "…Don't say anything?{#ch9_3_t010}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch9.3_l_038"
    l "Please… don't say anything more…{#ch9_3_n065}"
    $ show_sprites("サイト 怒り")
    th "Then I'll tell her how I feel without saying a word!{#ch9_3_t011}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch9.3_l_039"
    l "W-what are you going to do?{#ch9_3_n066}"
    $ show_sprites("サイト 平常")
    s "…{#ch9_3_n067}"
    $ show_sprites("ルイズ 照れ")
    voice "ch9.3_l_040"
    l "No way… a k-kiss? Ah… no… stop… ah.{#ch9_3_n068}"
    th "She says no, but she isn't resisting. If she really meant it, I'd stop… but…{#ch9_3_t012}"
    voice "ch9.3_l_041"
    l "N-no… a-ah…{#ch9_3_n069}"
    $ fade_fx("flblack")
    $ fade_fx("ev39a", type="cg")
    th "A-at this rate… her lips…{#ch9_3_t013}"
    $ dissolve_fx("ev39c", type="cg")
    voice "ch9.3_l_042"
    l "Mm… mmm…{#ch9_3_n070}"
    $ dissolve_fx("ev39b", type="cg")
    voice "ch9.3_s_026"
    s "Mm…{#ch9_3_n071}"
    th "I like you! Louise!{#ch9_3_t014}"
    $ dissolve_fx("ev39", type="cg")
    voice "ch9.3_l_043"
    l "…mm… mm.{#ch9_3_n072}"
    $ fade_fx("flblack")
    $ show_sprites("ルイズ 照れ ポーズＡ")
    $ show_sprites("サイト 照れ")
    voice "ch9.3_l_044"
    l "…haah.{#ch9_3_n073}"
    voice "ch9.3_l_045"
    l "We… we kissed… me… and Saito…{#ch9_3_n074}"
    th "I feel so happy…{#ch9_3_t015}"
    $ show_sprites("サイト 平常")
    voice "ch9.3_s_027"
    s "I won't say anything muddled anymore.{#ch9_3_n075}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch9.3_s_028"
    s "From now on, I'll tell you how I feel like this. …Okay?{#ch9_3_n076}"
    $ show_sprites("ルイズ 照れ ポーズＢ")
    voice "ch9.3_l_046"
    l "…{#ch9_3_n077}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch9.3_s_029"
    s "No good, then?{#ch9_3_n078}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch9.3_l_047"
    l "You i-idiot!{#ch9_3_n079}"
    $ fade_fx("flblack")
    $ fade_fx("ev39", type="cg")
    voice "ch9.3_l_048"
    l "Mm…{#ch9_3_n080}"
    th "Whoa!? Louise just kissed me!{#ch9_3_t016}"
    $ dissolve_fx("ev39b", type="cg")
    voice "ch9.3_l_049"
    l "Mm… mm…{#ch9_3_n081}"
    $ fade_fx("flblack")
    $ show_sprites("ルイズ 照れ ポーズＢ")
    $ show_sprites("サイト 照れ")
    voice "ch9.3_l_050"
    l "Th-this is… how I feel. So… did it get through?{#ch9_3_n082}"
    $ show_sprites("ルイズ 平常")
    voice "ch9.3_l_051"
    l "Our love… Saito and mine, it's a thorny path…{#ch9_3_n083}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch9.3_l_052"
    l "But… we've resolved to walk that path together…{#ch9_3_n084}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch9.3_s_030"
    s "Yeah, I got it.{#ch9_3_n085}"
    $ show_sprites("サイト 平常")
    voice "ch9.3_s_031"
    s "Louise, let's get through it together.{#ch9_3_n086}"
    $ show_sprites("ルイズ 照れ ポーズＢ")
    voice "ch9.3_l_053"
    l "S-Saito… That too, not with words… tell me with a kiss.{#ch9_3_n087}"
    voice "ch9.3_s_032"
    s "Ah, that's right.{#ch9_3_n088}"
    $ fade_fx("flblack")
    $ fade_fx("ev39b", type="cg")
    voice "ch9.3_l_054"
    l "Mm… chuu…{#ch9_3_n089}"
    voice "ch9.3_s_033"
    s "…mm.{#ch9_3_n090}"
    voice "ch9.3_l_055"
    l "…mm, mmm.{#ch9_3_n091}"
    $ dissolve_fx("ev39", type="cg")
    th "And after that, my life on the run with Louise begins… but that's another story…{#ch9_3_t017}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
# ---- SCENE 0108 ----

    jump ch9_4

    return
