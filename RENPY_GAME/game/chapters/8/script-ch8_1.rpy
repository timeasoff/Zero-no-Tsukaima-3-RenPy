# RENPY_GAME/game/chapters/8/script-ch8_1.rpy
# Part 8_1: canonical JA source chapter_08_scenes0082-0097.txt lines 1-520
# (scenes 0082-0085 up to `→ next scene 86`; 100 voices).
# EN base written from JA. JA/RU pairs live in tl/. Overlay K=83..86.
# PROVISIONAL by AGENTS §6: symbolic sprite tags from SET events (tagname +
# true flags except 出/消去/左/右/中/中央); symbolic BGM/SE/CG names, no invented tK.
# script-ch8_2.rpy is a STUB to be replaced by part 8_2 (source lines 521+).

label ch8:

    call overlay_screen("title", "Classmates{#ch8_1_s01}") from _call_overlay_screen_83
    $ fade_fx("flblack", new_music="bgma03")
    th "Damn it… I'm late, I'm late!!{#ch8_1_t001}"
    th "I came to the world of the book, learned I was a student, and ran toward the school.{#ch8_1_t002}"
    th "And I was late by a hair! Well, of course I had no obligation to be on time…{#ch8_1_t003}"
    th "I don't know what affects the story, so all I can do is live it straight.{#ch8_1_t004}"
    $ fade_fx("flblack")
    $ show_sprites(("サイト 学生服 怒り ポーズＢ"))
    voice "ch8_s_001"
    s "Crap, look at the time! This is bad—gotta hurry! Run, run, I've got to run!{#ch8_1_n001}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Classmates{#ch8_1_s02}") from _call_overlay_screen_84
    $ fade_fx("flblack", new_music="bgma20")
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り"))
    voice "ch8_l_001"
    l "Late, la-a-ate! I'm going to be late!{#ch8_1_n002}"
    voice "ch8_l_002"
    l "Oh, come on—why did the alarm stop?! Now I'll be late again!{#ch8_1_n003}"
    $ show_sprites(("ルイズ ポーズＢ"))
    voice "ch8_l_003"
    l "Being late is bad enough, but if I end up with him again—!{#ch8_1_n004}"
    voice "ch8_l_004"
    l "We take the same route partway—what if we run into each other?!{#ch8_1_n005}"
    $ show_sprites(("ルイズ ポーズＡ 怒り"))
    voice "ch8_l_005"
    l "We'd both be late, get scolded together, made to stand, and everyone would tease us about how well we suit each other!{#ch8_1_n006}"
    voice "ch8_l_006"
    l "No thank you. Absolutely not.{#ch8_1_n007}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ"))
    voice "ch8_l_007"
    l "Besides, we just happen to run into each other a lot. It's not like we're especially close, or that I like him, or anything at all.{#ch8_1_n008}"
    $ show_sprites(("ルイズ 怒り ポーズＢ"))
    voice "ch8_l_008"
    l "It's a nuisance if weird rumors start!{#ch8_1_n009}"
    voice "ch8_l_009"
    l "It's his fault in the first place! Why doesn't he deny it right away, instead of making that troubled face?!{#ch8_1_n010}"
    voice "ch8_l_010"
    l "That's practically admitting it's true!{#ch8_1_n011}"
    $ show_sprites(("ルイズ ポーズＡ"))
    voice "ch8_l_011"
    l "Don't be ridiculous! I'm not like that!{#ch8_1_n012}"
    voice "ch8_l_012"
    l "I'm not the least bit interested in him—not one bit!{#ch8_1_n013}"
    $ show_sprites(("ルイズ 怒り ポーズＢ"))
    voice "ch8_l_013"
    l "Anyway, I'm late—late, late, late!{#ch8_1_n014}"
    voice "ch8_l_014"
    l "On the name of Vallière, I cannot allow any more lateness!{#ch8_1_n015}"
    $ show_sprites(("ルイズ ポーズＡ 怒り"))
    voice "ch8_l_015"
    l "Hurry! Move faster, my legs!{#ch8_1_n016}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Classmates{#ch8_1_s03}") from _call_overlay_screen_85
    $ fade_fx("flblack", new_music="bgma12")
    $ show_sprites(("サイト 学生服 怒り ポーズＢ"))
    voice "ch8_s_002"
    s "Hurry, hurry!{#ch8_1_n017}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 学生服 怒り ポーズＢ"))
    voice "ch8_l_016"
    l "Late, late!{#ch8_1_n018}"
    $ fade_fx("flblack")
    $ show_sprites(("サイト 学生服 ポーズＡ 怒り"))
    th "Huh? From around the corner—{#ch8_1_t005}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り"))
    voice "ch8_l_017"
    l "Someone's running over—?{#ch8_1_n019}"
    $ fade_fx("flblack")
    stop sound
    play sound seb25
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ fade_fx("stage")
    voice "ch8_s_003"
    s "Gwaaaaaah!!{#ch8_1_n020}"
    stop music fadeout 0.5
    $ fade_fx("flblack")
    voice "ch8_l_018"
    l "Ow…!{#ch8_1_n021}"
    th "Ouch… Did I run into someone?{#ch8_1_t006}"
    th "First I've got to get up…{#ch8_1_t007}"
    $ fade_fx("flblack")
    $ fade_fx("ev37", type="cg")
    voice "ch8_s_004"
    s "Ugh, what is your problem?!{#ch8_1_n022}"
    th "Huh? Whose weird voice was that?{#ch8_1_t008}"
    th "Did I run into a man?{#ch8_1_t009}"
    voice "ch8_s_005"
    s "Honestly, watch where you're running!{#ch8_1_n023}"
    $ fade_fx("ev37a", type="cg")
    voice "ch8_l_019"
    l "Sorry… wait… huh?{#ch8_1_n024}"
    th "What's with this voice!?{#ch8_1_t010}"
    voice "ch8_s_006"
    s "Huh!? What was that!?{#ch8_1_n025}"
    voice "ch8_l_020"
    l "What do you mean…? Huh? Eh!?{#ch8_1_n026}"
    th "When I came to my senses—{#ch8_1_t011}"
    th "Before me stood a boy—utterly unremarkable, weak-looking, and utterly unreliable…{#ch8_1_t012}"
    th "He's so tall—over two heads taller than me…{#ch8_1_t013}"
    voice "ch8_s_007"
    s "Wha…!?{#ch8_1_n027}"
    th "The boy saw me, his eyes wide, and began to tremble…{#ch8_1_t014}"
    voice "ch8_s_008"
    s "A mirror…!?{#ch8_1_n028}"
    voice "ch8_s_009"
    s "No… no, it can't be. There's no mirror here, is there?{#ch8_1_n029}"
    $ dissolve_fx("ev37", type="cg")
    voice "ch8_l_021"
    l "What's with the creepy way of talking…? Wait, huh!?{#ch8_1_n030}"
    th "That voice! It's mine!{#ch8_1_t015}"
    th "That's right—a mirror. This is the face I see in the mirror every day!{#ch8_1_t016}"
    $ dissolve_fx("ev37a", type="cg")
    voice "ch8_l_022"
    l "You… me!?{#ch8_1_n031}"
    voice "ch8_s_010"
    s "What do you mean, 'you'!? …Ah!?{#ch8_1_n032}"
    th "I covered my mouth. Then pressed both hands to my cheeks. Honestly, it wasn't a pretty sight.{#ch8_1_t017}"
    voice "ch8_l_023"
    l "…{#ch8_1_n033}"
    $ dissolve_fx("ev37", type="cg")
    th "I touched my own face too.{#ch8_1_t018}"
    th "Small, soft, smooth to the touch…{#ch8_1_t019}"
    th "I looked down. The uniform—the top was one thing, but the bottom… felt strangely flimsy and breezy.{#ch8_1_t020}"
    $ dissolve_fx("ev37a", type="cg")
    th "Wait… this… is a skirt!?{#ch8_1_t021}"
    voice "ch8_s_011"
    s "N-no, it can't be!{#ch8_1_n034}"
    th "'I' clutched my chest and let out a cry.{#ch8_1_t022}"
    th "Then he seemed to notice he was wearing trousers…{#ch8_1_t023}"
    voice "ch8_s_012"
    s "Ugh…!{#ch8_1_n035}"
    th "His hand crept slowly downward…{#ch8_1_t024}"
    voice "ch8_s_013"
    s "A-ah… it's there!{#ch8_1_n036}"
    $ dissolve_fx("ev37", type="cg")
    voice "ch8_l_024"
    l "What's 'there'!? Ah…!{#ch8_1_n037}"
    th "I, too, was missing what should naturally be there—and instead had a swelling on my chest that shouldn't be.{#ch8_1_t025}"
    $ fade_fx("ev37A", type="cg")
    voice "ch8_l_025"
    l "…It's not.{#ch8_1_n038}"
    $ fade_fx("flblack")
    $ fade_fx("BGA30A", type="cg")
    stop sound
    play sound seb25
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ fade_fx("stage")
    voice "ch8_s_014"
    s "Idiooooot!!{#ch8_1_n039}"
    stop sound
    play sound seb25
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    th "Along with a sickening scream, an unbelievably powerful blow hit me…{#ch8_1_t026}"
    voice "ch8_l_026"
    l "Ow…{#ch8_1_n040}"
    voice "ch8_s_015"
    s "Kyaa!? Hey! Pull yourself together!{#ch8_1_n041}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Classmates{#ch8_1_s04}") from _call_overlay_screen_86
    $ fade_fx("flblack", new_music="bgmb06")
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ"))
    $ show_sprites(("ルイズ 学生服 ポーズＡ 悲しみ", "サイト 学生服 ポーズＡ 呆れ"))
    th "When I came to, I was lying in the park. Louise must have carried me here. But—this body is mine…?{#ch8_1_t027}"
    th "This is confusing…{#ch8_1_t028}"
    th "But at this point, school is the last thing on my mind.{#ch8_1_t029}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch8_l_027"
    l "…So I've become Louise. No wonder… ow…{#ch8_1_n042}"
    th "The spot where I was kicked throbs.{#ch8_1_t030}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト ポーズＢ 悲しみ"))
    voice "ch8_s_016"
    s "I'm sorry…{#ch8_1_n043}"
    $ show_sprites(("ルイズ 悲しみ", "サイト ポーズＢ 悲しみ"))
    voice "ch8_l_028"
    l "Who'd have thought our minds would swap from a mere collision…{#ch8_1_n044}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＢ 悲しみ"))
    voice "ch8_l_029"
    l "I see. So as far as he's concerned, I'm a guy who got kicked hard. No wonder it hurts.{#ch8_1_n045}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＡ 怒り"))
    voice "ch8_s_017"
    s "I said I'm sorry!{#ch8_1_n046}"
    $ show_sprites(("ルイズ 平常", "サイト ポーズＡ 怒り"))
    voice "ch8_l_030"
    l "No, that's fine—it's just… girls have such slender, fragile bodies.{#ch8_1_n047}"
    $ show_sprites(("ルイズ 平常", "サイト 怒り ポーズＢ"))
    voice "ch8_s_018"
    s "D-don't talk like that, it's obscene!{#ch8_1_n048}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 怒り ポーズＢ"))
    voice "ch8_l_031"
    l "Hey, I'd rather you didn't talk creepily either.{#ch8_1_n049}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト ポーズＡ"))
    voice "ch8_s_019"
    s "Shut up! What are we going to do about this?!{#ch8_1_n050}"
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト ポーズＡ"))
    voice "ch8_l_032"
    l "Don't ask me… But skirts are a real hassle.{#ch8_1_n051}"
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "サイト 怒り ポーズＢ"))
    voice "ch8_s_020"
    s "Hey, don't lift it!!{#ch8_1_n052}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト 怒り ポーズＢ"))
    voice "ch8_l_033"
    l "If I jump even a little, it'll show right away.{#ch8_1_n053}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＡ 怒り"))
    voice "ch8_s_021"
    s "Ugh, I hate this!{#ch8_1_n054}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト ポーズＡ 怒り"))
    voice "ch8_l_034"
    l "Quit squirming in my body!{#ch8_1_n055}"
    $ fade_fx("flblack")
    th "…\n…\n…{#ch8_1_t031}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ"))
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト 呆れ ポーズＢ"))
    voice "ch8_l_035"
    l "B-b-but, well… Anyway, we have to find a way back to normal.{#ch8_1_n056}"
    voice "ch8_s_022"
    s "Right. How do we get back?{#ch8_1_n057}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "サイト 呆れ ポーズＢ"))
    voice "ch8_l_036"
    l "Hmm… In the manga and novels I've read, in cases like this—{#ch8_1_n058}"
    $ choice_result = None
    menu:
        "Do the same thing once more.{#ch8_1_c01}":
            $ choice_result = "retry"
        "Collide more violently.{#ch8_1_c02}":
            $ choice_result = "violent"
        "Kiss.{#ch8_1_c03}":
            $ choice_result = "kiss"
    if choice_result == "retry":
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト 呆れ ポーズＢ"))
        voice "ch8_l_037"
        l "We do the same thing that caused it, once more.{#ch8_1_n059}"
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＡ 悲しみ"))
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        voice "ch8_s_023"
        s "T-that's one way… I guess.{#ch8_1_n060}"
        jump sel1_join_ch8_1
    elif choice_result == "violent":
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＡ 悲しみ"))
        voice "ch8_l_038"
        l "We're going to do something incredible.{#ch8_1_n061}"
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト ポーズＡ 呆れ"))
        voice "ch8_s_024"
        s "Something incredible?{#ch8_1_n062}"
        $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＡ 呆れ"))
        voice "ch8_l_039"
        l "Like hugging and tumbling down the stairs, or jumping off a cliff together…{#ch8_1_n063}"
        $ show_sprites(("ルイズ ポーズＢ", "サイト 怒り ポーズＢ"))
        voice "ch8_s_025"
        s "N-no, not that!{#ch8_1_n064}"
        $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト 怒り ポーズＢ"))
        voice "ch8_l_040"
        l "I don't want to either!{#ch8_1_n065}"
        jump sel1_join_ch8_1
    else:
        $ show_sprites(("ルイズ 照れ ポーズＡ", "サイト 怒り ポーズＢ"))
        voice "ch8_l_041"
        l "In cases like this, um, that…{#ch8_1_n066}"
        $ show_sprites(("ルイズ 照れ ポーズＡ", "サイト ポーズＡ 怒り"))
        voice "ch8_s_026"
        s "What?!{#ch8_1_n067}"
        $ show_sprites(("ルイズ 照れ ポーズＢ", "サイト ポーズＡ 怒り"))
        voice "ch8_l_042"
        l "A kiss… or something.{#ch8_1_n068}"
        $ show_sprites(("ルイズ 照れ ポーズＢ", "サイト 怒り ポーズＢ"))
        voice "ch8_s_027"
        s "A kiss!?{#ch8_1_n069}"
        $ show_sprites(("ルイズ 照れ ポーズＢ", "サイト ポーズＡ"))
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        voice "ch8_s_028"
        s "N-no way, that's no joke! Why with myself?!{#ch8_1_n070}"
        $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト ポーズＡ"))
        voice "ch8_l_043"
        l "That's my line!{#ch8_1_n071}"
        $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＡ"))
        voice "ch8_l_044"
        l "Why do I have to kiss myself?!{#ch8_1_n072}"
        $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト 呆れ"))
        voice "ch8_s_029"
        s "Me too!{#ch8_1_n073}"
        $ show_sprites(("ルイズ 怒り", "サイト 呆れ"))
        voice "ch8_l_045"
        l "Don't call me 'I'!{#ch8_1_n074}"
        $ show_sprites(("ルイズ 怒り", "サイト 怒り"))
        voice "ch8_s_030"
        s "Don't call me 'me'!{#ch8_1_n075}"
        $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 怒り"))
        voice "ch8_l_046"
        l "Hah… hah…{#ch8_1_n076}"
        $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 呆れ ポーズＢ"))
        voice "ch8_s_031"
        s "Hah… hah…{#ch8_1_n077}"
        $ show_sprites(("ルイズ 平常 ポーズＡ", "サイト 呆れ ポーズＢ"))
        voice "ch8_l_047"
        l "…Glaring at each other won't solve anything.{#ch8_1_n078}"
label sel1_join_ch8_1:
    $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト 呆れ ポーズＢ"))
    voice "ch8_l_048"
    l "For now, let's try doing the same thing.{#ch8_1_n079}"
    $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト 平常 ポーズＡ"))
    voice "ch8_s_032"
    s "Yes, let's.{#ch8_1_n080}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 平常 ポーズＡ"))
    voice "ch8_l_049"
    l "Um, it happened so fast I didn't catch it—did we hit heads?{#ch8_1_n081}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト ポーズＢ 悲しみ"))
    voice "ch8_s_033"
    s "Probably. It still throbs.{#ch8_1_n082}"
    $ fade_fx("flblack")
    voice "ch8_l_050"
    l "Then, that spot, one more time…{#ch8_1_n083}"
    voice "ch8_s_034"
    s "Okay… here we go.{#ch8_1_n084}"
    voice "ch8_l_051"
    l "Let's do it…{#ch8_1_n085}"
    voice "ch8_s_035"
    s "Mm!{#ch8_1_n086}"
    voice "ch8_l_052"
    l "Take that!{#ch8_1_n087}"
    stop sound
    play sound seb25
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    voice "ch8_l_053"
    l "…!!{#ch8_1_n088}"
    voice "ch8_s_036"
    s "Guhh…!{#ch8_1_n089}"
    voice "ch8_l_054"
    l "Ow…!!{#ch8_1_n090}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ"))
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＡ 怒り"))
    voice "ch8_s_037"
    s "!!{#ch8_1_n091}"
    voice "ch8_l_055"
    l "What happened!?{#ch8_1_n092}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "サイト 平常 ポーズＢ"))
    voice "ch8_s_038"
    s "Ah…{#ch8_1_n093}"
    $ show_sprites(("ルイズ 悲しみ", "サイト 平常 ポーズＢ"))
    voice "ch8_l_056"
    l "It didn't work…{#ch8_1_n094}"
    $ show_sprites(("ルイズ 悲しみ", "サイト 悲しみ"))
    voice "ch8_s_039"
    s "It's no good…{#ch8_1_n095}"
    $ show_sprites(("ルイズ 悲しみ", "サイト ポーズＡ 怒り"))
    voice "ch8_s_040"
    s "Seriously, what was the point? We just got hurt!{#ch8_1_n096}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト ポーズＡ 怒り"))
    voice "ch8_l_057"
    l "So please, stop talking like that…{#ch8_1_n097}"
    voice "ch8_s_041"
    s "Ah, you too—close your legs!{#ch8_1_n098}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＡ 怒り"))
    voice "ch8_l_058"
    l "Huh? Were they open?{#ch8_1_n099}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト 怒り ポーズＢ"))
    voice "ch8_s_042"
    s "They were! You're a girl, so keep your legs properly closed!{#ch8_1_n100}"
    th "Being a girl sure is complicated…{#ch8_1_t032}"
    th "From now on, I'll be a little kinder to girls…{#ch8_1_t033}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump ch8_2

    return
