# RENPY_GAME/game/chapters/8/script-ch8_4.rpy
# Part 8_4: canonical JA source chapter_08_scenes0082-0097.txt lines 1570-2199
# (scenes 0092-0097 up to end of file; 140 voices).
# EN base written from JA. JA/RU pairs live in tl/. Overlay K=93..98.
# PROVISIONAL by AGENTS §6: symbolic sprite tags from SET events (tagname +
# true flags except 出/消去/左/右/中/中央); symbolic BGM/SE/BG/CG names, no invented tK.
# Menus: choice_result branches join at sel1_join_ch8_4_{1,2,3,4}.
# 【移動】 targets from part 8_3 call scenes 94-97 here; ch8_move_state is
# 0..3 while a scene plays as a side trip, then "doneN" so the continuation
# main line skips that scene (each voice is heard exactly once).
# End of chapter: jump ch9 (label ch9 already defined in chapters/9).

label ch8_4:

    call overlay_screen("title", "Classmates{#ch8_4_s01}") from _call_overlay_screen_93
    $ fade_fx("flblack", new_music="bgma18")
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ"))
    th "I was heading over there from here.{#ch8_4_t001}"
    th "Start!{#ch8_4_t002}"
    $ show_sprites(("ルイズ ポーズＢ"))
    voice "ch8.4_l_001"
    l "Late, late! Hurry, hurry!{#ch8_4_n001}"
    $ show_sprites(("ルイズ 呆れ"))
    voice "ch8.4_l_002"
    l "…No, that's not it.{#ch8_4_n002}"
    $ show_sprites(("ルイズ 照れ ポーズＡ"))
    voice "ch8.4_l_003"
    l "Oh no, we're taaardy, taaardy♪{#ch8_4_n003}"
    th "This is it, this! And the special item—perfectly browned toast!{#ch8_4_t003}"
    th "If I hold this in my mouth, it'll be perfect!{#ch8_4_t004}"
    $ show_sprites(("ルイズ ポーズＢ 笑い"))
    voice "ch8.4_l_004"
    l "T-tardy, t-tardy!{#ch8_4_n004}"
    $ fade_fx("flblack")
    $ show_sprites(("サイト 学生服 ポーズＢ 悲しみ"))
    voice "ch8.4_s_001"
    s "Ha, ha, ha, ha.{#ch8_4_n005}"
    $ show_sprites(("サイト ポーズＡ 悲しみ"))
    voice "ch8.4_s_002"
    s "Late, late, tardy, tardy, tardy-tardy-tardy-tardy-uuugh!{#ch8_4_n006}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Classmates{#ch8_4_s02}") from _call_overlay_screen_94
    $ fade_fx("flblack", new_music="bgma20")
    voice "ch8.4_l_005"
    l "Tar—{#ch8_4_n007}"
    voice "ch8.4_s_003"
    s "Guh—!{#ch8_4_n008}"
    stop sound
    play sound seb17
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    voice "ch8.4_l_006"
    l "Gyaah!{#ch8_4_n009}"
    voice "ch8.4_s_004"
    s "Guh!{#ch8_4_n010}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    th "There was a huge crash… sparks flew, I collapsed—and everything went blank…{#ch8_4_t005}"
    voice "ch8.4_s_005"
    s "Mm…{#ch8_4_n011}"
    th "I opened my eyes a little.{#ch8_4_t006}"
    $ fade_fx("flblack")
    $ fade_fx("ev37", type="cg")
    play music bgm23
    voice "ch8.4_l_007"
    l "Ow, that hurts…{#ch8_4_n012}"
    th "In front of me was a small, cute girl.{#ch8_4_t007}"
    $ fade_fx("ev37a", type="cg")
    voice "ch8.4_l_008"
    l "Ah…{#ch8_4_n013}"
    th "The girl was staring at me, wide-eyed.{#ch8_4_t008}"
    voice "ch8.4_l_009"
    l "You're Saito… right?{#ch8_4_n014}"
    voice "ch8.4_s_006"
    s "…Louise?{#ch8_4_n015}"
    th "Still dazed, I looked at my hands.{#ch8_4_t009}"
    th "I patted my body. Stroked it. Pinched my cheek and pulled.{#ch8_4_t010}"
    voice "ch8.4_l_010"
    l "It's me!{#ch8_4_n016}"
    voice "ch8.4_s_007"
    s "It's me!{#ch8_4_n017}"
    $ fade_fx("flblack")
    $ fade_fx("ev38", type="cg")
    voice "ch8.4_l_011"
    l "We're back!{#ch8_4_n018}"
    voice "ch8.4_s_008"
    s "Yesss!{#ch8_4_n019}"
    voice "ch8.4_l_012"
    l "Kyaaaaaa!{#ch8_4_n020}"
    voice "ch8.4_s_009"
    s "Oooooh!{#ch8_4_n021}"
    voice "ch8.4_s_010"
    s "We're back—!{#ch8_4_n022}"
    voice "ch8.4_l_013"
    l "We're back, I tell you—!{#ch8_4_n023}"
    th "We hugged each other and jumped up and down together…!{#ch8_4_t011}"
    voice "ch8.4_l_014"
    l "…!{#ch8_4_n024}"
    $ fade_fx("ev38a", type="cg")
    voice "ch8.4_l_015"
    l "W-what are you doing?! Let go of me!{#ch8_4_n025}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 学生服 照れ ポーズＡ"))
    $ show_sprites(("ルイズ 学生服 照れ ポーズＡ", "サイト 学生服 呆れ ポーズＢ"))
    stop sound
    play sound seb24
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    voice "ch8.4_s_011"
    s "Wah!{#ch8_4_n026}"
    th "I stumbled and fell—and when I looked up, there was Louise standing over me, and a glimpse of what was under her skirt.{#ch8_4_t012}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト 学生服 呆れ ポーズＢ"))
    voice "ch8.4_l_016"
    l "…Where are you looking?{#ch8_4_n027}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト 照れ ポーズＡ"))
    voice "ch8.4_s_012"
    s "No, I mean… the part you can see.{#ch8_4_n028}"
    $ show_sprites(("ルイズ 呆れ", "サイト 照れ ポーズＡ"))
    voice "ch8.4_l_017"
    l "Haa…{#ch8_4_n029}"
    $ show_sprites(("ルイズ 呆れ", "サイト 呆れ"))
    th "Huh? No punishment coming?{#ch8_4_t013}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 呆れ"))
    voice "ch8.4_l_018"
    l "Well, after yesterday I finally understand just how lewd and hopeless boys can be.{#ch8_4_n030}"
    $ show_sprites(("ルイズ 平常", "サイト 呆れ"))
    voice "ch8.4_l_019"
    l "Just for today, I'll let you off, as a special favor.{#ch8_4_n031}"
    $ show_sprites(("ルイズ 平常", "サイト 呆れ ポーズＢ"))
    voice "ch8.4_s_013"
    s "Well, thank you…{#ch8_4_n032}"
    $ show_sprites(("ルイズ 平常", "サイト 照れ"))
    voice "ch8.4_s_014"
    s "I learned just how small and cute Louise is, too.{#ch8_4_n033}"
    $ show_sprites(("ルイズ 照れ ポーズＡ", "サイト 照れ"))
    voice "ch8.4_l_020"
    l "Y-you idiot!{#ch8_4_n034}"
    $ show_sprites(("ルイズ 怒り", "サイト 照れ"))
    voice "ch8.4_l_021"
    l "That means you were looking at yourself and thinking that! Pervert! You're a pervert!{#ch8_4_n035}"
    $ show_sprites(("ルイズ 怒り", "サイト ポーズＡ 呆れ"))
    voice "ch8.4_s_015"
    s "Come on, that's not fair…{#ch8_4_n036}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch8.4_l_022"
    l "Shut up, shut up, shuttup!{#ch8_4_n037}"
    $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト ポーズＡ 呆れ"))
    voice "ch8.4_l_023"
    l "Now that we're back to normal, I don't have to care about how you feel anymore!{#ch8_4_n038}"
    $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト ポーズＢ 悲しみ"))
    voice "ch8.4_s_016"
    s "Hey, that's not true…{#ch8_4_n039}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト ポーズＢ 悲しみ"))
    voice "ch8.4_l_024"
    l "I'm going ahead! Hurry up so we're not late!{#ch8_4_n040}"
    $ show_sprites(None)
    $ show_sprites(("サイト ポーズＡ 呆れ"))
    voice "ch8.4_s_017"
    s "…Yeah, yeah.{#ch8_4_n041}"
    $ show_sprites(("サイト 平常 ポーズＢ"))
    th "I chased after Louise as she ran.{#ch8_4_t014}"
    th "Her swaying hair, her moving legs, her small body.{#ch8_4_t015}"
    th "All of it… in the morning light, so dazzling…{#ch8_4_t016}"
    voice "ch8.4_l_025"
    l "Saito, you're so slow! What are you doing? Hurry up!{#ch8_4_n042}"
    $ show_sprites(("サイト ポーズＡ 笑い"))
    voice "ch8.4_s_018"
    s "Yeah, yeah, I'm coming… Whoa!{#ch8_4_n043}"
    $ fade_fx("flblack")
    th "This is probably the end of the book, but I found myself saying half-jokingly that I wished this moment would last forever.{#ch8_4_t017}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")

# S11: scene 0094 (廊下) starts here (first voice ch8.4_l_026). Also the 【移動】
# side-trip target from part 8_3; the main line skips it when already played.
label scene94_ch8_4:
    if ch8_move_state == "done0":
        jump sel1_join_ch8_4_1
    call overlay_screen("title", "Classmates{#ch8_4_s03}") from _call_overlay_screen_95
    $ fade_fx("flblack", new_music="bgm09")
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ"))
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "モンモランシー 学生服 ポーズＡ 悲しみ"))
    voice "ch8.4_l_026"
    l "Oh, Montmorency.{#ch8_4_n044}"
    voice "ch8.4_m_001"
    m "I heard you hit your head, Louise.{#ch8_4_n045}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "モンモランシー 学生服 ポーズＡ 悲しみ"))
    voice "ch8.4_l_027"
    l "Eh? No, it was Saito.{#ch8_4_n046}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "モンモランシー 呆れ"))
    voice "ch8.4_m_002"
    m "Really? There's a rumor going around that it happened to you too.{#ch8_4_n047}"
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "モンモランシー 呆れ"))
    voice "ch8.4_l_028"
    l "Huh…{#ch8_4_n048}"
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "モンモランシー 悲しみ"))
    voice "ch8.4_m_003"
    m "…But now that you mention it, it does make sense.{#ch8_4_n049}"
    $ show_sprites(("ルイズ 平常 ポーズＢ", "モンモランシー 悲しみ"))
    voice "ch8.4_l_029"
    l "What does?{#ch8_4_n050}"
    $ show_sprites(("ルイズ 平常 ポーズＢ", "モンモランシー 平常 ポーズＢ"))
    voice "ch8.4_m_004"
    m "You've been acting strange, after all.{#ch8_4_n051}"
    $ show_sprites(("ルイズ 呆れ", "モンモランシー 平常 ポーズＢ"))
    voice "ch8.4_l_030"
    l "Ugh… that's…{#ch8_4_n052}"
    $ choice_result = None
    menu:
        "I tried a new look{#ch8_4_c01}":
            $ choice_result = "newlook"
        "We had a fight{#ch8_4_c02}":
            $ choice_result = "fight"
        "Actually, we swapped bodies{#ch8_4_c03}":
            $ choice_result = "swapped"
    if choice_result == "newlook":
        $ show_sprites(("ルイズ ポーズＡ 笑い", "モンモランシー 平常 ポーズＢ"))
        voice "ch8.4_l_031"
        l "I tried to change my image a little, but maybe it didn't work?{#ch8_4_n053}"
        $ tndl(-60)
        $ show_sprites(("ルイズ ポーズＡ 笑い", "モンモランシー ポーズＡ 呆れ"))
        voice "ch8.4_m_005"
        m "Hm… I don't think it's a question of whether it worked or not…{#ch8_4_n054}"
        jump sel1_join_ch8_4_1
    elif choice_result == "fight":
        $ show_sprites(("ルイズ 平常 ポーズＡ", "モンモランシー ポーズＡ 呆れ"))
        voice "ch8.4_l_032"
        l "Because we had a fight.{#ch8_4_n055}"
        $ tndl(60)
        $ show_sprites(("ルイズ 平常 ポーズＡ", "モンモランシー 平常 ポーズＡ"))
        voice "ch8.4_m_006"
        m "Ah, I thought so.{#ch8_4_n056}"
        $ show_sprites(("ルイズ 平常 ポーズＡ", "モンモランシー 呆れ"))
        voice "ch8.4_m_007"
        m "Keep it in moderation. If you're always at each other's throats, the whole class gets tense.{#ch8_4_n057}"
        jump sel1_join_ch8_4_1
    else:
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "モンモランシー 呆れ"))
        voice "ch8.4_l_033"
        l "Actually, Saito and I bumped heads and switched places.{#ch8_4_n058}"
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "モンモランシー ポーズＡ 呆れ"))
        voice "ch8.4_m_008"
        m "…Hah?{#ch8_4_n059}"
        $ show_sprites(("ルイズ ポーズＡ 悲しみ", "モンモランシー 悲しみ"))
        voice "ch8.4_m_009"
        m "What's that? Are we in some kind of drama?{#ch8_4_n060}"
        $ show_sprites(("ルイズ ポーズＢ 悲しみ", "モンモランシー 悲しみ"))
        th "Yeah, that's the normal reaction, isn't it…{#ch8_4_t018}"
        $ show_sprites(("ルイズ ポーズＢ 悲しみ", "モンモランシー 平常"))
        voice "ch8.4_m_010"
        m "Well, whatever.{#ch8_4_n061}"
        voice "ch8.4_m_011"
        m "I don't know what's going on, but don't let Saito get too full of himself.{#ch8_4_n062}"
        $ show_sprites(("ルイズ ポーズＢ 悲しみ", "モンモランシー 呆れ ポーズＢ"))
        voice "ch8.4_m_012"
        m "Boys get full of themselves so easily and start eyeing other girls.{#ch8_4_n063}"
        $ show_sprites(None)
        $ show_sprites(("ルイズ ポーズＡ 呆れ"))
        voice "ch8.4_l_034"
        l "Ah, that's… y-yes.{#ch8_4_n064}"
        th "I had no idea Montmon had it hard, too.{#ch8_4_t019}"
        $ show_sprites(("ルイズ 平常"))
        th "Now then, shall I go somewhere else?{#ch8_4_t020}"
        stop sound
        stop music fadeout 2.0
        $ fade_fx("flblack")
label sel1_join_ch8_4_1:
    # Scene 0094 (廊下) end: side trip returns before scene 0095.
    if ch8_move_state == 0:
        return
    # Main line: skip scene 0095 if it was already played as a side trip.
    if ch8_move_state == "done1":
        jump sel1_join_ch8_4_2
    call overlay_screen("title", "Classmates{#ch8_4_s04}") from _call_overlay_screen_96
    $ fade_fx("flblack", new_music="bgmb11")
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ"))
    th "This is… let me see.{#ch8_4_t021}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ"))
    $ show_sprites(("ルイズ", "エレオノール 学生服 平常 ポーズＢ"))
    $ update_sympathy(5, char_key="eleonore")
    voice "ch8.4_e_001"
    e "What's wrong?{#ch8_4_n065}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "エレオノール 学生服 平常 ポーズＢ"))
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ fade_fx("stage")
    voice "ch8.4_l_035"
    l "Wah!?{#ch8_4_n066}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "エレオノール 学生服 呆れ ポーズＢ"))
    voice "ch8.4_e_002"
    e "That's not a ''wah''.{#ch8_4_n067}"
    $ show_sprites(("ルイズ 平常", "エレオノール 学生服 呆れ ポーズＢ"))
    voice "ch8.4_l_036"
    l "Éléonore… Mademoiselle.{#ch8_4_n068}"
    $ show_sprites(("ルイズ 平常", "エレオノール 平常 ポーズＡ"))
    voice "ch8.4_e_003"
    e "Yes. What do you need?{#ch8_4_n069}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "エレオノール 平常 ポーズＡ"))
    voice "ch8.4_l_037"
    l "No, it's just…{#ch8_4_n070}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "エレオノール 呆れ ポーズＢ"))
    voice "ch8.4_e_004"
    e "Surely you don't want me to take you to the bathroom again?{#ch8_4_n071}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "エレオノール ポーズＡ"))
    voice "ch8.4_e_005"
    e "Honestly, at your age, not being able to go to the bathroom alone is embarrassing.{#ch8_4_n072}"
    $ show_sprites(("ルイズ ポーズＢ", "エレオノール ポーズＡ"))
    voice "ch8.4_l_038"
    l "I-it's not like that…{#ch8_4_n073}"
    $ show_sprites(("ルイズ ポーズＢ", "エレオノール 平常 ポーズＢ"))
    voice "ch8.4_e_006"
    e "Then what is it?{#ch8_4_n074}"
    $ choice_result = None
    menu:
        "On second thought, it's the bathroom{#ch8_4_c04}":
            $ choice_result = "bathroom"
        "I wanted to see your face{#ch8_4_c05}":
            $ choice_result = "face"
        "Where's Saito, I wonder{#ch8_4_c06}":
            $ choice_result = "saito"
    if choice_result == "bathroom":
        $ show_sprites(("ルイズ 照れ ポーズＡ", "エレオノール 平常 ポーズＢ"))
        voice "ch8.4_l_039"
        l "Um, well… actually, the bathroom…{#ch8_4_n075}"
        $ show_sprites(("ルイズ 照れ ポーズＡ", "エレオノール ポーズＡ 呆れ"))
        voice "ch8.4_e_007"
        e "Well. You really are a hopeless case.{#ch8_4_n076}"
        $ show_sprites(("ルイズ 悲しみ", "エレオノール ポーズＡ 呆れ"))
        voice "ch8.4_l_040"
        l "I'm sorry…{#ch8_4_n077}"
        $ show_sprites(("ルイズ 悲しみ", "エレオノール 平常 ポーズＢ"))
        voice "ch8.4_e_008"
        e "There's nothing to apologize for.{#ch8_4_n078}"
        $ show_sprites(("ルイズ 悲しみ", "エレオノール ポーズＡ 笑い"))
        voice "ch8.4_e_009"
        e "Come on, come with me.{#ch8_4_n079}"
        th "My hand was taken… She might be surprisingly kind, despite how she looks.{#ch8_4_t022}"
        jump sel1_join_ch8_4_2
    elif choice_result == "face":
        $ show_sprites(("ルイズ 照れ ポーズＢ", "エレオノール ポーズＡ 笑い"))
        voice "ch8.4_l_041"
        l "I… wanted to see Mademoiselle Éléonore's face.{#ch8_4_n080}"
        $ show_sprites(("ルイズ 照れ ポーズＢ", "エレオノール ポーズＡ 笑い"))
        $ update_sympathy(10, char_key="eleonore")
        $ tndl(-80)
        voice "ch8.4_e_010"
        e "Oh?{#ch8_4_n081}"
        voice "ch8.4_e_011"
        e "You see me in class every day, every hour, don't you? Well, if you say so, I don't mind.{#ch8_4_n082}"
        $ show_sprites(("ルイズ 照れ ポーズＢ", "エレオノール ポーズＢ"))
        voice "ch8.4_e_012"
        e "I thought you preferred being with Cattleya.{#ch8_4_n083}"
        $ show_sprites(("ルイズ ポーズＡ", "エレオノール ポーズＢ"))
        voice "ch8.4_l_042"
        l "That's fine in its own way… But spending time with Mademoiselle Éléonore once in a while is…{#ch8_4_n084}"
        $ show_sprites(("ルイズ ポーズＡ", "エレオノール 照れ"))
        voice "ch8.4_e_013"
        e "…W-well, if that's the case, it's not bad. Honestly, you're such a troublemaker.{#ch8_4_n085}"
        th "Ah—could she be blushing?{#ch8_4_t023}"
        jump sel1_join_ch8_4_2
    else:
        $ show_sprites(("ルイズ ポーズＢ 悲しみ", "エレオノール 照れ"))
        voice "ch8.4_l_043"
        l "Um, I wondered if you'd seen Saito…{#ch8_4_n086}"
        $ show_sprites(("ルイズ ポーズＢ 悲しみ", "エレオノール 呆れ"))
        $ update_sympathy(-10, char_key="eleonore")
        $ tndl(80)
        voice "ch8.4_e_014"
        e "Why would I know? We're classmates, so you should keep track of him.{#ch8_4_n087}"
        $ show_sprites(("ルイズ 平常", "エレオノール 呆れ"))
        voice "ch8.4_l_044"
        l "Y-yes…{#ch8_4_n088}"
        th "Anyway, if I got away with it, that's fine!{#ch8_4_t024}"
        stop sound
        stop music fadeout 2.0
        $ fade_fx("flblack")
label sel1_join_ch8_4_2:
    # Scene 0095 (生徒会室) end: side trip returns before scene 0096.
    if ch8_move_state == 1:
        return
    # Main line: skip scene 0096 if it was already played as a side trip.
    if ch8_move_state == "done2":
        jump sel1_join_ch8_4_3
    call overlay_screen("title", "Classmates{#ch8_4_s05}") from _call_overlay_screen_97
    $ fade_fx("flblack", new_music="bgmb10")
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ"))
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "カトレア 学生服 ポーズＡ 笑い"))
    $ update_sympathy(5, char_key="cattleya")
    voice "ch8.4_c_001"
    c "Oh, Louise. Just the person I wanted to see.{#ch8_4_n089}"
    $ show_sprites(("ルイズ ポーズＢ", "カトレア 学生服 ポーズＡ 笑い"))
    voice "ch8.4_l_045"
    l "Y-yes? What is it!?{#ch8_4_n090}"
    $ show_sprites(("ルイズ ポーズＢ", "カトレア ポーズＢ"))
    voice "ch8.4_c_002"
    c "Come in.{#ch8_4_n091}"
    voice "ch8.4_c_003"
    c "Your hair looked damaged today, and I couldn't stop thinking about it.{#ch8_4_n092}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "カトレア ポーズＢ"))
    voice "ch8.4_l_046"
    l "No, it's just…{#ch8_4_n093}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "カトレア 笑い"))
    voice "ch8.4_c_004"
    c "Yes, don't move.{#ch8_4_n094}"
    $ show_sprites(("ルイズ 照れ ポーズＢ", "カトレア 笑い"))
    th "Wow… her fingers gently threaded through my hair… and combed it…{#ch8_4_t025}"
    $ show_sprites(("ルイズ ポーズＡ", "カトレア 笑い"))
    th "And a lovely smell… soft, fluffy, the scent of happiness…{#ch8_4_t026}"
    th "I can see why Louise is so fond of her…{#ch8_4_t027}"
    $ show_sprites(("ルイズ ポーズＢ", "カトレア 笑い"))
    th "I can't help it either…{#ch8_4_t028}"
    $ choice_result = None
    menu:
        "Lean against her{#ch8_4_c07}":
            $ choice_result = "lean"
        "Ask her to hold me{#ch8_4_c08}":
            $ choice_result = "held"
        "Hug her{#ch8_4_c09}":
            $ choice_result = "hug"
    if choice_result == "lean":
        $ show_sprites(("ルイズ ポーズＡ", "カトレア 笑い"))
        voice "ch8.4_l_047"
        l "……{#ch8_4_n095}"
        th "I tilted my head and leaned against her.{#ch8_4_t029}"
        $ show_sprites(("ルイズ ポーズＡ", "カトレア ポーズＡ 笑い"))
        voice "ch8.4_c_005"
        c "Heh heh.{#ch8_4_n096}"
        th "Ah, she petted my head even more gently…{#ch8_4_t030}"
        th "Before I knew it…{#ch8_4_t031}"
        $ show_sprites(("ルイズ 笑い", "カトレア ポーズＡ 笑い"))
        voice "ch8.4_l_048"
        l "Purr~♪{#ch8_4_n097}"
        $ show_sprites(("ルイズ 笑い", "カトレア ポーズＢ"))
        voice "ch8.4_c_006"
        c "My, what a cute kitty.{#ch8_4_n098}"
        $ show_sprites(("ルイズ 照れ ポーズＢ", "カトレア ポーズＢ"))
        th "She kept petting me, again and again.{#ch8_4_t032}"
        th "Ah… this is heaven…{#ch8_4_t033}"
        jump sel1_join_ch8_4_3
    elif choice_result == "held":
        $ show_sprites(("ルイズ 照れ ポーズＡ", "カトレア ポーズＢ"))
        voice "ch8.4_l_049"
        l "U-um…{#ch8_4_n099}"
        $ show_sprites(("ルイズ 照れ ポーズＡ", "カトレア ポーズＡ 笑い"))
        voice "ch8.4_c_007"
        c "What is it?{#ch8_4_n100}"
        th "Sorry, Louise!{#ch8_4_t034}"
        $ show_sprites(("ルイズ ポーズＢ", "カトレア ポーズＡ 笑い"))
        voice "ch8.4_l_050"
        l "I want you to squeeze me…{#ch8_4_n101}"
        $ show_sprites(("ルイズ ポーズＢ", "カトレア ポーズＢ 笑い"))
        $ update_sympathy(10, char_key="cattleya")
        $ tndl(-80)
        voice "ch8.4_c_008"
        c "Heh, you're such a clingy child, Louise. There… is this good?{#ch8_4_n102}"
        $ show_sprites(("ルイズ ポーズＡ", "カトレア ポーズＢ 笑い"))
        th "O-oh!{#ch8_4_t035}"
        $ show_sprites(("ルイズ ポーズＢ", "カトレア ポーズＢ 笑い"))
        th "A sweet scent, a warm feeling, something soft—and, wait, her chest!{#ch8_4_t036}"
        jump sel1_join_ch8_4_3
    else:
        $ show_sprites(("ルイズ 照れ ポーズＡ", "カトレア ポーズＢ 笑い"))
        voice "ch8.4_l_051"
        l "…Mademoiselle Cattleya…{#ch8_4_n103}"
        th "Sorry, Louise!{#ch8_4_t037}"
        $ show_sprites(("ルイズ 照れ ポーズＢ", "カトレア ポーズＢ 笑い"))
        voice "ch8.4_l_052"
        l "…Hah!{#ch8_4_n104}"
        $ show_sprites(("ルイズ 照れ ポーズＢ", "カトレア 呆れ"))
        $ update_sympathy(10, char_key="cattleya")
        $ tndl(-80)
        voice "ch8.4_c_009"
        c "Kya!?{#ch8_4_n105}"
        th "Yes—I hugged her, from my side!{#ch8_4_t038}"
        $ show_sprites(("ルイズ 照れ ポーズＢ", "カトレア ポーズＡ 笑い"))
        voice "ch8.4_c_010"
        c "Honestly… you're such a spoiled child, Louise.{#ch8_4_n106}"
        th "O-oh, ohhh…!{#ch8_4_t039}"
        th "What a… wonderful… exquisite… feeling…!{#ch8_4_t040}"
        th "Ah, happiness… I could stay like this forever…{#ch8_4_t041}"
        $ show_sprites(("ルイズ 照れ ポーズＡ", "カトレア ポーズＡ 笑い"))
        voice "ch8.4_l_053"
        l "Fnyaa~{#ch8_4_n107}"
        $ show_sprites(("ルイズ 照れ ポーズＡ", "カトレア 平常 ポーズＢ"))
        voice "ch8.4_c_011"
        c "…There, all done. You look cute, Louise.{#ch8_4_n108}"
        voice "ch8.4_l_054"
        l "Y-yes… thank you very mu~ch…{#ch8_4_n109}"
        th "My floaty feeling lasted a while…{#ch8_4_t042}"
        stop sound
        stop music fadeout 2.0
        $ fade_fx("flblack")
label sel1_join_ch8_4_3:
    # Scene 0096 (教室) end: side trip returns before scene 0097.
    if ch8_move_state == 2:
        return
    # Main line: skip scene 0097 if it was already played as a side trip.
    if ch8_move_state == "done3":
        jump sel1_join_ch8_4_4
    call overlay_screen("title", "Classmates{#ch8_4_s06}") from _call_overlay_screen_98
    $ fade_fx("flblack", new_music="bgm06")
    $ show_sprites(("ルイズ 学生服 ポーズＡ 呆れ"))
    voice "ch8.4_l_055"
    l "Phew, I can relax here…{#ch8_4_n110}"
    voice "ch8.4_k_001"
    k "What's wrong?{#ch8_4_n111}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ ポーズＢ 悲しみ"))
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "キュルケ 学生服 平常 ポーズＡ"))
    voice "ch8.4_l_056"
    l "Wah!?{#ch8_4_n112}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "キュルケ 呆れ"))
    voice "ch8.4_k_002"
    k "What's this, a greeting?{#ch8_4_n113}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "キュルケ 呆れ"))
    voice "ch8.4_l_057"
    l "No, I just didn't think you were here…{#ch8_4_n114}"
    $ show_sprites(("ルイズ 平常 ポーズＡ", "キュルケ ポーズＢ 笑い"))
    voice "ch8.4_k_003"
    k "Did you think I was sneaking off somewhere with a boy? Well, that's about the level of Louise's thinking, isn't it.{#ch8_4_n115}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "キュルケ ポーズＢ 笑い"))
    voice "ch8.4_l_058"
    l "Mm… well… yeah…{#ch8_4_n116}"
    th "If she heard that, she'd go ballistic…{#ch8_4_t043}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "キュルケ 呆れ ポーズＢ"))
    voice "ch8.4_k_004"
    k "Mm~, Louise is strange today, isn't she. And Darling is even stranger.{#ch8_4_n117}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "キュルケ 平常"))
    voice "ch8.4_k_005"
    k "What kind of fight did you two have?{#ch8_4_n118}"
    $ choice_result = None
    menu:
        "We didn't fight{#ch8_4_c10}":
            $ choice_result = "no_fight"
        "It's not that we fought{#ch8_4_c11}":
            $ choice_result = "not_fight"
        "We're lovey-dovey{#ch8_4_c12}":
            $ choice_result = "lovey"
    if choice_result == "no_fight":
        $ show_sprites(("ルイズ 平常 ポーズＢ", "キュルケ 平常"))
        voice "ch8.4_l_059"
        l "We didn't fight.{#ch8_4_n119}"
        $ show_sprites(("ルイズ 平常 ポーズＢ", "キュルケ ポーズＡ 呆れ"))
        voice "ch8.4_k_006"
        k "That can't be true. Your attitude was so different…{#ch8_4_n120}"
        jump sel1_join_ch8_4_4
    elif choice_result == "not_fight":
        $ show_sprites(("ルイズ 平常 ポーズＢ", "キュルケ ポーズＡ 呆れ"))
        voice "ch8.4_l_060"
        l "It's not that we fought…{#ch8_4_n121}"
        $ tndl(-60)
        $ show_sprites(("ルイズ 平常 ポーズＢ", "キュルケ ポーズＡ"))
        voice "ch8.4_k_007"
        k "Then what?{#ch8_4_n122}"
        $ show_sprites(("ルイズ 呆れ", "キュルケ ポーズＡ"))
        voice "ch8.4_l_061"
        l "Ugh…{#ch8_4_n123}"
        jump sel1_join_ch8_4_4
    else:
        $ show_sprites(("ルイズ 笑い", "キュルケ ポーズＡ"))
        voice "ch8.4_l_062"
        l "A fight? We're very close and lovey-dovey. Ohohoho.{#ch8_4_n124}"
        $ tndl(60)
        $ show_sprites(("ルイズ 笑い", "キュルケ 疑念"))
        voice "ch8.4_k_008"
        k "Hmmmm~{#ch8_4_n125}"
        $ show_sprites(("ルイズ 悲しみ", "キュルケ 疑念"))
        th "Oh! She doesn't believe me at all!{#ch8_4_t044}"
        $ show_sprites(("ルイズ 悲しみ", "キュルケ 照れ ポーズＢ"))
        voice "ch8.4_k_009"
        k "From what I saw…{#ch8_4_n126}"
        $ show_sprites(("ルイズ 悲しみ", "キュルケ ポーズＡ"))
        voice "ch8.4_k_010"
        k "This is it—you finally crossed the line, but then it didn't go well, so now it's awkward!{#ch8_4_n127}"
        $ show_sprites(("ルイズ 照れ ポーズＡ", "キュルケ ポーズＡ"))
        voice "ch8.4_l_063"
        l "C-crossed the line!?{#ch8_4_n128}"
        $ show_sprites(("ルイズ 照れ ポーズＡ", "キュルケ 平常 ポーズＢ"))
        voice "ch8.4_k_011"
        k "…That's what I thought. Am I right?{#ch8_4_n129}"
        $ show_sprites(("ルイズ 怒り ポーズＢ", "キュルケ 平常 ポーズＢ"))
        voice "ch8.4_l_064"
        l "That's not it at all! No! Not at all!{#ch8_4_n130}"
        $ show_sprites(("ルイズ 怒り ポーズＢ", "キュルケ 呆れ"))
        voice "ch8.4_k_012"
        k "…Mm~{#ch8_4_n131}"
        $ show_sprites(("ルイズ ポーズＡ 呆れ", "キュルケ 呆れ"))
        voice "ch8.4_l_065"
        l "What is it now!?{#ch8_4_n132}"
        $ show_sprites(("ルイズ ポーズＡ 呆れ", "キュルケ ポーズＡ 呆れ"))
        voice "ch8.4_k_013"
        k "Are you really Louise?{#ch8_4_n133}"
        $ show_sprites(("ルイズ 怒り ポーズＢ", "キュルケ ポーズＡ 呆れ"))
        th "I froze!{#ch8_4_t045}"
        $ show_sprites(("ルイズ 平常", "キュルケ ポーズＡ 呆れ"))
        voice "ch8.4_l_066"
        l "I, um, just remembered I have something to do. See you!{#ch8_4_n134}"
        $ show_sprites(None)
        th "If I keep talking to Kirche, who's so sharp, I'll definitely slip up!{#ch8_4_t046}"
        $ show_sprites(("キュルケ ポーズＡ 疑念"))
        voice "ch8.4_k_014"
        k "……{#ch8_4_n135}"
        voice "ch8.4_k_015"
        k "Hey, Darling.{#ch8_4_n136}"
        $ show_sprites(None)
        $ show_sprites(("ルイズ 平常 ポーズＢ"))
        $ show_sprites(("ルイズ 平常 ポーズＢ", "キュルケ 平常 ポーズＢ"))
        voice "ch8.4_l_067"
        l "What?{#ch8_4_n137}"
        $ show_sprites(("ルイズ ポーズＡ 呆れ", "キュルケ 平常 ポーズＢ"))
        voice "ch8.4_l_068"
        l "Ah!{#ch8_4_n138}"
        $ show_sprites(("ルイズ ポーズＡ 呆れ", "キュルケ ポーズＡ 呆れ"))
        voice "ch8.4_k_016"
        k "Just now… you…{#ch8_4_n139}"
        $ show_sprites(("ルイズ ポーズＡ 怒り", "キュルケ ポーズＡ 呆れ"))
        voice "ch8.4_l_069"
        l "I-I've got to go!{#ch8_4_n140}"
        stop sound
        play sound seb05
        $ fade_fx("flblack")
        th "Run for it!!{#ch8_4_t047}"
        stop sound
        stop music fadeout 2.0
        $ fade_fx("flblack")
label sel1_join_ch8_4_4:
    # Scene 0097 (屋上) end: side trip returns to part 8_3.
    if ch8_move_state == 3:
        return
    jump ch9

    return
