# RENPY_GAME/game/chapters/2/script-ch2_4.rpy
# Part 2_4: canonical JA source chapter_02_scenes0012-0021.txt lines 1718-2088
# (scenes 0020-0021, 102 voices; scene 0020 = moveItem BK1B_M02, scene 0021 = BK1B_M03).
# EN base from JA; JA/RU in tl/. Choice targets and sympathy deltas: events_full 6035-7515.
# BGM/SE/CG/sprites/layers: no proven id-to-asset mapping -> PROVISIONAL (see ch2/4.md).

label ch2_4:

    call overlay_screen("title", "The Town Where We Met{#ch2_4_s20}") from _call_overlay_screen_21
    $ fade_fx("flblack")
    stop music fadeout 1.0
    $ fade_fx("flblack", new_music="bgmb11")  # PROVISIONAL: JA 1727 [BGM play=bgmb11], no numeric K
    $ show_sprites("サイト 水着 呆れ ポーズＢ")
    th "Ugh… I thought maybe someone had picked it up and thrown it away as trash…{#ch2_4_001}"
    voice "ch2.s_165"
    s "……{#ch2_4_002}"
    voice "ch2.s_166"
    s "Doesn't look like that's it, either.{#ch2_4_003}"
    $ show_sprites("サイト 水着 ポーズＡ 悲しみ")
    th "Well, if there's something inside, maybe they wouldn't just throw it away.{#ch2_4_004}"
    voice "ch2.s_167"
    s "Well… I guess I'll have to search the beach after all.{#ch2_4_005}"
    # 【好感度】ere + (JA 1744): f.like_ere+=5, clamp <=255 (events_full 6115-6117)
    $ update_sympathy(5, char_key="eleonore")
    $ show_sprites(("サイト 水着 ポーズＡ", "エレオノール 平常 水着 ポーズＢ"))
    voice "ch2.e_032"
    e "…Oh?{#ch2_4_006}"
    $ show_sprites(("サイト 水着 ポーズＢ", "エレオノール 平常 水着 ポーズＢ"))
    voice "ch2.s_168"
    s "Huh? Ah, Sis.{#ch2_4_007}"
    voice "ch2.e_033"
    e "What are you doing in a place like this? Weren't you looking for the bottle?{#ch2_4_008}"
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "エレオノール 平常 水着 ポーズＢ"))
    voice "ch2.s_169"
    s "No, I thought it might have been thrown out as trash around here.{#ch2_4_009}"
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "エレオノール 水着 ポーズＢ"))
    voice "ch2.e_034"
    e "Hmm. So you weren't slacking off, then.{#ch2_4_010}"
    voice "ch2.s_170"
    s "There's no way I'd do that.{#ch2_4_011}"
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "エレオノール 水着 ポーズＡ"))
    voice "ch2.e_035"
    e "Then it's fine. If you had been slacking off, you wouldn't have gotten off so easily.{#ch2_4_012}"
    $ show_sprites(("サイト 水着 平常 ポーズＢ", "エレオノール 水着 ポーズＡ"))
    voice "ch2.s_171"
    s "H-haha…{#ch2_4_013}"
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "エレオノール 水着 ポーズＡ"))
    th "If I really had been slacking off, I might not be alive right now.{#ch2_4_014}"
    voice "ch2.s_172"
    s "What about you, Sis? What were you doing in a place like this?{#ch2_4_015}"
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "エレオノール 水着 平常 ポーズＢ"))
    voice "ch2.e_036"
    e "…Just asking around, you see.{#ch2_4_016}"
    $ show_sprites(("サイト 水着 呆れ", "エレオノール 水着 平常 ポーズＢ"))
    voice "ch2.s_173"
    s "Asking around?{#ch2_4_017}"
    voice "ch2.e_037"
    e "I've been looking into all sorts of things about Louise.{#ch2_4_018}"
    voice "ch2.s_174"
    s "Hah…{#ch2_4_019}"
    $ show_sprites(("サイト 水着 呆れ", "エレオノール 水着 呆れ"))
    voice "ch2.e_038"
    e "You… don't understand anything at all, do you?{#ch2_4_020}"
    $ show_sprites(("サイト 水着 ポーズＢ 悲しみ", "エレオノール 水着 呆れ"))
    voice "ch2.s_175"
    s "…Huh? What do you mean?{#ch2_4_021}"
    $ show_sprites(("サイト 水着 ポーズＢ 悲しみ", "エレオノール 水着 ポーズＡ 悲しみ"))
    voice "ch2.e_039"
    e "It's the reason I was looking into Louise.{#ch2_4_022}"
    $ show_sprites(("サイト 水着 ポーズＡ", "エレオノール 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_176"
    s "……{#ch2_4_023}"
    $ show_sprites(("サイト 水着 疑念", "エレオノール 水着 呆れ ポーズＢ"))
    th "Yes, I have no idea whatsoever.{#ch2_4_024}"
    voice "ch2.e_040"
    e "…Honestly, you… Do you intend to believe everything Louise says?{#ch2_4_025}"
    $ show_sprites(("サイト 水着 ポーズＢ 悲しみ", "エレオノール 水着 呆れ ポーズＢ"))
    voice "ch2.s_177"
    s "…What do you mean by that?{#ch2_4_026}"
    voice "ch2.e_041"
    e "Don't you think it's all an act on Louise's part?{#ch2_4_027}"
    $ show_sprites(("サイト 水着 呆れ", "エレオノール 水着 呆れ ポーズＢ"))
    voice "ch2.s_178"
    s "…Huh?{#ch2_4_028}"
    $ show_sprites(("サイト 水着 呆れ", "エレオノール 水着 ポーズＡ"))
    voice "ch2.e_042"
    e "Could it be that Louise isn't even looking for anything?{#ch2_4_029}"
    voice "ch2.e_043"
    e "It's all lies to trick us. Don't you think she can actually speak normally?{#ch2_4_030}"
    $ show_sprites(("サイト 水着 悲しみ", "エレオノール 水着 ポーズＡ"))
    voice "ch2.s_179"
    s "Th-that's…{#ch2_4_031}"
    voice "ch2.e_044"
    e "Setting the search aside, the whole 'can't speak' thing is suspicious, isn't it?{#ch2_4_032}"
    $ show_sprites(("サイト 水着 悲しみ", "エレオノール 水着 平常 ポーズＡ"))
    voice "ch2.e_045"
    e "Maybe Louise is just an ordinary girl.{#ch2_4_033}"
    voice "ch2.e_046"
    e "She may just be teasing us because she saw a group of travelers.{#ch2_4_034}"
    $ show_sprites(("サイト 水着 ポーズＡ 悲しみ", "エレオノール 水着 平常 ポーズＡ"))
    voice "ch2.s_180"
    s "……{#ch2_4_035}"
    $ show_sprites(("サイト 水着 ポーズＡ 悲しみ", "エレオノール 水着 呆れ ポーズＢ"))
    voice "ch2.e_047"
    e "And even so… you're still going to believe Louise and keep searching?{#ch2_4_036}"
    $ show_sprites(("サイト 水着 ポーズＢ", "エレオノール 水着 呆れ ポーズＢ"))
    voice "ch2.s_181"
    s "……{#ch2_4_037}"
    $ choice_result = None
    menu:
        "Of course I'll keep searching{#ch2_4_c01}":
            $ choice_result = "ch2_4_continue"
        "What about you? Don't you believe her?{#ch2_4_c02}":
            $ choice_result = "ch2_4_question"
        "I don't know{#ch2_4_c03}":
            $ choice_result = "ch2_4_unsure"
    if choice_result == "ch2_4_continue":
        jump ch2_4_continue
    if choice_result == "ch2_4_question":
        jump ch2_4_question
    if choice_result == "ch2_4_unsure":
        jump ch2_4_unsure
    jump ch2_4_continue

label ch2_4_continue:

    $ show_sprites(("サイト 水着 平常 ポーズＡ", "エレオノール 水着 呆れ ポーズＢ"))
    voice "ch2.s_182"
    s "Of course I'll keep looking.{#ch2_4_038}"
    # 【好感度】ere + (JA 1822): f.like_ere+=10, clamp <=255 (events_full 6443-6445)
    $ update_sympathy(10, char_key="eleonore")
    # ツンデレパラメータ -80 (events_full)
    $ tndl(-80)
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "エレオノール 水着 ポーズＡ 呆れ"))
    voice "ch2.e_048"
    e "You're something else…{#ch2_4_039}"
    $ show_sprites(("サイト 水着 悲しみ", "エレオノール 水着 ポーズＡ 呆れ"))
    voice "ch2.s_183"
    s "True, the Louise in this book isn't Louise. She might be lying.{#ch2_4_040}"
    $ show_sprites(("サイト 水着 平常", "エレオノール 水着 ポーズＡ 呆れ"))
    voice "ch2.s_184"
    s "But… I can't believe those eyes of hers were lying.{#ch2_4_041}"
    $ show_sprites(("サイト 水着 平常", "エレオノール 水着 ポーズＢ"))
    voice "ch2.e_049"
    e "……{#ch2_4_042}"
    # events_full 6489: goto *sel_join
    jump ch2_4_join

label ch2_4_question:

    $ show_sprites(("サイト 水着 平常 ポーズＡ", "エレオノール 水着 ポーズＢ"))
    voice "ch2.s_185"
    s "What about you, Sis? Don't you believe Louise?{#ch2_4_043}"
    # 【好感度】ere -? (JA 1838): f.like_ere-=10, clamp >=0 (events_full 6503-6505)
    $ update_sympathy(-10, char_key="eleonore")
    # ツンデレパラメータ 80 (events_full)
    $ tndl(80)
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "エレオノール 水着 怒り ポーズＢ"))
    voice "ch2.e_050"
    e "I'm the one asking questions right now. Didn't anyone teach you not to answer a question with a question?{#ch2_4_044}"
    voice "ch2.s_186"
    s "……{#ch2_4_045}"
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "エレオノール 水着 平常"))
    voice "ch2.e_051"
    e "…Hmph.{#ch2_4_046}"
    $ show_sprites(("サイト 水着 平常 ポーズＡ", "エレオノール 水着 ポーズＡ 悲しみ"))
    voice "ch2.e_052"
    e "That's right… I don't believe her completely. The Louise in this book isn't the real Louise, after all.{#ch2_4_047}"
    voice "ch2.e_053"
    e "But I'm not so arrogant as to brand her a liar without a second thought.{#ch2_4_048}"
    $ show_sprites(("サイト 水着 悲しみ", "エレオノール 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_187"
    s "I see…{#ch2_4_049}"
    # events_full 6569: goto *sel_join
    jump ch2_4_join

label ch2_4_unsure:

    $ show_sprites(("サイト 水着 ポーズＡ 悲しみ", "エレオノール 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_188"
    s "…I don't know.{#ch2_4_050}"
    $ show_sprites(("サイト 水着 ポーズＡ 悲しみ", "エレオノール 水着 呆れ ポーズＢ"))
    voice "ch2.e_054"
    e "You don't know?{#ch2_4_051}"
    voice "ch2.s_189"
    s "True, the Louise in this book isn't Louise. Maybe she really is lying.{#ch2_4_052}"
    $ show_sprites(("サイト 水着 ポーズＢ 悲しみ", "エレオノール 水着 呆れ ポーズＢ"))
    voice "ch2.s_190"
    s "But if that's true, I don't know what I should do…{#ch2_4_053}"
    $ show_sprites(("サイト 水着 ポーズＢ 悲しみ", "エレオノール 水着 ポーズＡ 呆れ"))
    voice "ch2.e_055"
    e "Honestly… what a spineless man.{#ch2_4_054}"
    s "……{#ch2_4_055}"
    # events_full 6570-6629: no goto, *sel1_3 falls through to *sel_join

label ch2_4_join:

    $ show_sprites(("サイト 水着 平常 ポーズＢ", "エレオノール 水着 ポーズＡ 呆れ"))
    voice "ch2.s_191"
    s "…More importantly, how did it go?{#ch2_4_056}"
    $ show_sprites(("サイト 水着 平常 ポーズＢ", "エレオノール 水着 ポーズＢ 悲しみ"))
    voice "ch2.e_056"
    e "…What do you mean?{#ch2_4_057}"
    voice "ch2.s_192"
    s "The asking around. Surely you've gotten some results by now?{#ch2_4_058}"
    $ show_sprites(("サイト 水着 平常 ポーズＢ", "エレオノール 水着 ポーズＡ"))
    voice "ch2.e_057"
    e "……{#ch2_4_059}"
    voice "ch2.s_193"
    s "Sis…{#ch2_4_060}"
    $ show_sprites(("サイト 水着 悲しみ", "エレオノール 水着 平常 ポーズＡ"))
    th "No way… Could Louise really be…{#ch2_4_061}"
    voice "ch2.e_058"
    e "It doesn't look like a lie.{#ch2_4_062}"
    $ show_sprites(("サイト 水着 ポーズＡ", "エレオノール 水着 平常 ポーズＡ"))
    voice "ch2.s_194"
    s "Huh?{#ch2_4_063}"
    voice "ch2.e_059"
    e "Around here, Louise is apparently well known as the girl who can't speak.{#ch2_4_064}"
    voice "ch2.s_195"
    s "…Then that means…{#ch2_4_065}"
    $ show_sprites(("サイト 水着 ポーズＡ", "エレオノール 水着 平常 ポーズＢ"))
    voice "ch2.e_060"
    e "I don't know about the thing she's looking for, but at least her not being able to speak isn't an act.{#ch2_4_066}"
    voice "ch2.s_196"
    s "I-I see… That's a relief.{#ch2_4_067}"
    $ show_sprites(("サイト 水着 ポーズＡ", "エレオノール 水着 怒り ポーズＢ"))
    voice "ch2.e_061"
    e "A relief? There's nothing good about it, is there?{#ch2_4_068}"
    $ show_sprites(("サイト 水着 悲しみ", "エレオノール 水着 怒り ポーズＢ"))
    voice "ch2.s_197"
    s "Ugh…{#ch2_4_069}"
    $ show_sprites(("サイト 水着 悲しみ", "エレオノール 水着 ポーズＡ"))
    voice "ch2.e_062"
    e "If that's true, then the Louise in this world can't speak and is suffering over something she's lost!{#ch2_4_070}"
    $ show_sprites(("サイト 水着 悲しみ", "エレオノール 水着 ポーズＡ 呆れ"))
    voice "ch2.e_063"
    e "Honestly, how can you be so carefree?{#ch2_4_071}"
    $ show_sprites(("サイト 水着 ポーズＢ 悲しみ", "エレオノール 水着 ポーズＡ 呆れ"))
    voice "ch2.s_198"
    s "T-that's true…{#ch2_4_072}"
    $ show_sprites(("サイト 水着 ポーズＢ 悲しみ", "エレオノール 水着 ポーズＢ 悲しみ"))
    th "Even if she's the Louise from the book… I don't want to see her like that.{#ch2_4_073}"
    voice "ch2.e_064"
    e "I can't deal with you, really…{#ch2_4_074}"
    voice "ch2.s_199"
    s "Ah! Sis, where are you…{#ch2_4_075}"
    $ show_sprites(("サイト 水着 ポーズＢ 悲しみ", "エレオノール 水着 ポーズＡ"))
    voice "ch2.e_065"
    e "I'm continuing my questioning. You get back to looking for the bottle.{#ch2_4_076}"
    $ show_sprites("サイト 水着 ポーズＢ 悲しみ")
    voice "ch2.s_200"
    s "Ah…{#ch2_4_077}"
    $ fade_fx("flblack")
    stop music fadeout 2.0
    $ show_sprites("サイト 平常 水着 ポーズＢ")
    th "…For all her harsh words, she really is kind at heart.{#ch2_4_078}"
    # events_full 6873: MAPDEST move -> scene 0021 (BK1B_M03)
    $ show_sprites(None)
    jump ch2_4_s2

label ch2_4_s2:

    call overlay_screen("title", "The Town Where We Met{#ch2_4_s21}") from _call_overlay_screen_22
    $ fade_fx("flblack", new_music="bgm04")  # PROVISIONAL: JA 1934 [BGM play=bgm04], no numeric K
    # JA chapters:1938 — サイト before voice 14592
    $ show_sprites("サイト 平常 水着 ポーズＢ")
    voice "ch2.s_201"
    s "Bottle, bottle… Ugh.{#ch2_4_079}"
    $ show_sprites("サイト 水着 ポーズＡ")
    th "Empty bottles are lying around, but one with something inside…{#ch2_4_080}"
    th "…Still, thank goodness it wasn't just picking up empty bottles.{#ch2_4_081}"
    th "Even if it's to help someone, picking up trash is a bit much…{#ch2_4_082}"
    th "But… what's inside…{#ch2_4_083}"
    voice "ch2.s_202"
    s "…Hmm?{#ch2_4_084}"
    # 【好感度】riz + (JA 1953): f.like_riz+=10, clamp <=255 (events_full 6963-6965)
    $ update_sympathy(10, char_key="louise")
    l "……{#ch2_4_085}"
    $ show_sprites(("ルイズ 平常 水着 ポーズＡ", "サイト 水着 ポーズＢ 笑い"))
    voice "ch2.s_203"
    s "Hey, Louise. How are you holding up?{#ch2_4_086}"
    l "……{#ch2_4_087}"
    $ show_sprites(("ルイズ 水着 ポーズＢ 悲しみ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_204"
    s "…Sorry. I haven't found anything that looks like it either.{#ch2_4_088}"
    l "……{#ch2_4_089}"
    $ show_sprites(("ルイズ 水着 ポーズＡ 悲しみ", "サイト 水着 平常"))
    voice "ch2.s_205"
    s "D-don't make that sad face! I'll definitely find it, I promise!{#ch2_4_090}"
    l "……{#ch2_4_091}"
    $ show_sprites(("ルイズ 水着 平常 ポーズＢ", "サイト 水着 平常 ポーズＢ"))
    voice "ch2.s_206"
    s "…Right, that's what I wanted to ask you about, Louise.{#ch2_4_092}"
    l "…?{#ch2_4_093}"
    $ show_sprites(("ルイズ 水着 平常 ポーズＡ", "サイト 水着 平常 ポーズＢ"))
    voice "ch2.s_207"
    s "About that bottle — I was wondering what's inside it.{#ch2_4_094}"
    l "……{#ch2_4_095}"
    $ show_sprites(("ルイズ 水着 平常 ポーズＡ", "サイト 水着 ポーズＡ"))
    voice "ch2.s_208"
    s "I figured it'd be easier to search if I knew what was inside.{#ch2_4_096}"
    voice "ch2.s_209"
    s "Even a drawing would do — can't you tell me what it is?{#ch2_4_097}"
    l "……{#ch2_4_098}"
    $ show_sprites(("ルイズ 水着 悲しみ", "サイト 水着 呆れ"))
    voice "ch2.s_210"
    s "Louise?{#ch2_4_099}"
    l "……{#ch2_4_100}"
    $ show_sprites(("ルイズ 水着 ポーズＢ", "サイト 水着 ポーズＢ 悲しみ"))
    voice "ch2.s_211"
    s "Maybe it's something hard to draw?{#ch2_4_101}"
    l "……{#ch2_4_102}"
    $ show_sprites(("ルイズ 水着 平常", "サイト 水着 平常 ポーズＢ"))
    voice "ch2.s_212"
    s "Mm… All right! I've got it!{#ch2_4_103}"
    l "…!!{#ch2_4_104}"
    $ show_sprites(("ルイズ 水着 ポーズＡ 怒り", "サイト 水着 笑い"))
    voice "ch2.s_213"
    s "I'll guess what's inside!{#ch2_4_105}"
    l "……{#ch2_4_106}"
    $ show_sprites(("ルイズ 水着 悲しみ", "サイト 水着 平常 ポーズＡ"))
    voice "ch2.s_214"
    s "It's a bottle a girl like Louise would look for. So what's inside must be…{#ch2_4_107}"
    $ choice_result = None
    menu:
        "A letter, maybe!{#ch2_4_c04}":
            $ choice_result = "ch2_4_letter"
        "Homemade juice, maybe!{#ch2_4_c05}":
            $ choice_result = "ch2_4_juice"
        "Soil from a place she remembers, maybe!{#ch2_4_c06}":
            $ choice_result = "ch2_4_soil"
    if choice_result == "ch2_4_letter":
        jump ch2_4_letter
    if choice_result == "ch2_4_juice":
        jump ch2_4_juice
    if choice_result == "ch2_4_soil":
        jump ch2_4_soil
    jump ch2_4_letter

label ch2_4_letter:

    $ show_sprites(("ルイズ 水着 悲しみ", "サイト 水着 笑い"))
    voice "ch2.s_215"
    s "Got it! It's a letter, right!{#ch2_4_108}"
    l "…?{#ch2_4_109}"
    $ show_sprites(("ルイズ 水着 呆れ ポーズＢ", "サイト 水着 平常 ポーズＢ"))
    voice "ch2.s_216"
    s "It happens all the time — you put a letter in a bottle, set it out to sea, and send it to some stranger… that sort of thing.{#ch2_4_110}"
    voice "ch2.s_217"
    s "And she lost the bottle she was going to use… How about it?{#ch2_4_111}"
    l "……{#ch2_4_112}"
    $ show_sprites(("ルイズ 水着 ポーズＡ", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_218"
    s "Ah, that's not it…{#ch2_4_113}"
    # events_full 7242: goto *sel_join -> jump ch2_4_join2
    jump ch2_4_join2

label ch2_4_juice:

    $ show_sprites(("ルイズ 水着 ポーズＡ", "サイト 水着 笑い"))
    voice "ch2.s_219"
    s "Got it! Maybe it's homemade juice!{#ch2_4_114}"
    l "……{#ch2_4_115}"
    $ show_sprites(("ルイズ 水着 呆れ ポーズＢ", "サイト 水着 平常 ポーズＢ"))
    voice "ch2.s_220"
    s "She made juice herself for the first time, but it tasted so awful she tried to get rid of it in secret.{#ch2_4_116}"
    $ show_sprites(("ルイズ 水着 呆れ ポーズＢ", "サイト 水着 笑い"))
    voice "ch2.s_221"
    s "But then she lost the bottle, and before anyone could get hurt… Ow!!!{#ch2_4_117}"
    # 【好感度】riz -? (JA 2030): f.like_riz-=10, clamp >=0 (events_full 7285-7287)
    $ update_sympathy(-10, char_key="louise")
    # ツンデレパラメータ -80 (events_full)
    $ tndl(-80)
    l "……{#ch2_4_118}"
    $ show_sprites(("ルイズ 水着 ポーズＡ 怒り", "サイト 水着 ポーズＡ 悲しみ"))
    voice "ch2.s_222"
    s "I-I'm kidding, kidding! Don't take it so seriously…{#ch2_4_119}"
    l "……{#ch2_4_120}"
    $ show_sprites(("ルイズ 水着 平常", "サイト 水着 ポーズＡ 笑い"))
    th "Hmm, I thought I was onto something.{#ch2_4_121}"
    # events_full 7329: goto *sel_join -> jump ch2_4_join2
    jump ch2_4_join2

label ch2_4_soil:

    voice "ch2.s_223"
    s "Got it! It's soil from a place of memories, isn't it!{#ch2_4_122}"
    l "…???{#ch2_4_123}"
    $ show_sprites(("ルイズ 水着 ポーズＢ 悲しみ", "サイト 水着 ポーズＢ 悲しみ"))
    voice "ch2.s_224"
    s "Huh? You don't do that? Take home sand or soil from a place that holds precious memories?{#ch2_4_124}"
    l "…?{#ch2_4_125}"
    $ show_sprites(("ルイズ 水着 ポーズＡ", "サイト 水着 ポーズＢ 悲しみ"))
    voice "ch2.s_225"
    s "Wrong, huh… I thought it'd be something like a memento.{#ch2_4_126}"
    $ show_sprites(("ルイズ 水着 ポーズＡ", "サイト 水着 ポーズＡ"))
    voice "ch2.s_226"
    s "You're so desperate to find it, so maybe it's something like a first love…{#ch2_4_127}"
    # 【好感度】riz + (JA 2057): f.like_riz+=10, clamp <=255 (events_full 7393-7395)
    $ update_sympathy(10, char_key="louise")
    # ツンデレパラメータ 80 (events_full)
    $ tndl(80)
    # events_full 7329-7408: no goto, *sel1_3 falls through to *sel_join

label ch2_4_join2:

    l "……{#ch2_4_128}"
    $ show_sprites(("ルイズ 水着 照れ", "サイト 水着 呆れ"))
    voice "ch2.s_227"
    s "Ugh… Then what is it?{#ch2_4_129}"
    l "……{#ch2_4_130}"
    $ show_sprites(("ルイズ 水着 ポーズＢ 悲しみ", "サイト 水着 平常 ポーズＢ"))
    voice "ch2.s_228"
    s "Ah, no! Don't make that sad face!{#ch2_4_131}"
    voice "ch2.s_229"
    s "It's fine! Even if we don't know what's inside, it won't stop us from searching!{#ch2_4_132}"
    $ show_sprites(("ルイズ 水着 ポーズＢ 悲しみ", "サイト 水着 ポーズＡ"))
    voice "ch2.s_230"
    s "Besides, I decided to help, so I'm not giving up over something like this!{#ch2_4_133}"
    $ show_sprites(("ルイズ 水着 ポーズＢ 悲しみ", "サイト 水着 笑い"))
    voice "ch2.s_231"
    s "So come on, Louise, let's do our best together! Okay?{#ch2_4_134}"
    l "……{#ch2_4_135}"
    $ show_sprites(("ルイズ 水着 平常", "サイト 水着 平常"))
    voice "ch2.s_232"
    s "Come on, we can't take it easy forever. Let's find it, okay?{#ch2_4_136}"
    l "……{#ch2_4_137}"
    # Etalon convention: last part of a chapter jumps to the next chapter.
    $ show_sprites(None)
    jump ch3
