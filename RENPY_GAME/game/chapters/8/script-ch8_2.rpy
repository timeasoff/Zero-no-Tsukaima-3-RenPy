# RENPY_GAME/game/chapters/8/script-ch8_2.rpy
# Part 8_2: canonical JA source chapter_08_scenes0082-0097.txt lines 521-988
# (scenes 0086-0087 up to `→ next scene 88`; 132 voices).
# EN base written from JA. JA/RU pairs live in tl/. Overlay K=87..88.
# PROVISIONAL by AGENTS §6: symbolic sprite tags from SET events (tagname +
# true flags except 出/消去/左/右/中/中央); symbolic BGM/SE/CG/BG names, no invented tK.
# End of part: jump ch8_3 (script-ch8_3.rpy is an explicit STUB to be replaced).

label ch8_2:

    call overlay_screen("title", "Classmates{#ch8_2_s01}") from _call_overlay_screen_87
    $ fade_fx("flblack", new_music="bgma11")
    $ show_sprites(("ルイズ 学生服 ポーズＡ 呆れ"))
    $ show_sprites(("ルイズ 学生服 ポーズＡ 呆れ", "サイト 学生服 ポーズＡ 呆れ"))
    voice "ch8.2_l_001"
    l "Well, this is a problem… If doing the same thing doesn't work, I haven't the faintest idea what else to try.{#ch8_2_n001}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 呆れ", "サイト 平常 ポーズＢ"))
    voice "ch8.2_s_001"
    s "Wait. It's too early to give up.{#ch8_2_n002}"
    voice "ch8.2_s_002"
    s "I don't think that's a bad idea.{#ch8_2_n003}"
    $ show_sprites(("ルイズ 学生服 ポーズＡ 呆れ", "サイト ポーズＡ"))
    voice "ch8.2_s_003"
    s "We ended up like this by bumping heads, so bumping again could easily put us back.{#ch8_2_n004}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "サイト ポーズＡ"))
    voice "ch8.2_l_002"
    l "But it didn't work just now, did it?{#ch8_2_n005}"
    voice "ch8.2_s_004"
    s "Maybe just bumping heads isn't enough.{#ch8_2_n006}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ", "サイト 呆れ ポーズＢ"))
    voice "ch8.2_s_005"
    s "There might be some other condition—the angle, the speed, the pose…{#ch8_2_n007}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト 呆れ ポーズＢ"))
    voice "ch8.2_l_003"
    l "I see…{#ch8_2_n008}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＡ"))
    voice "ch8.2_s_006"
    s "There's also the matter of timing, isn't there?{#ch8_2_n009}"
    $ show_sprites(("ルイズ ポーズＢ 笑い", "サイト ポーズＡ"))
    voice "ch8.2_l_004"
    l "Right—if we try at the same time, maybe!{#ch8_2_n010}"
    $ show_sprites(("ルイズ ポーズＢ 笑い", "サイト 笑い"))
    voice "ch8.2_s_007"
    s "I see! That's a condition too. Then let's try again tomorrow.{#ch8_2_n011}"
    $ show_sprites(("ルイズ 平常", "サイト 笑い"))
    voice "ch8.2_l_005"
    l "Yeah, sounds right…{#ch8_2_n012}"
    $ show_sprites(("ルイズ 平常", "サイト 平常"))
    voice "ch8.2_s_008"
    s "That aside, we have to go to school.{#ch8_2_n013}"
    $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト 平常"))
    voice "ch8.2_l_006"
    l "Eh?! You expect me to go like this?!{#ch8_2_n014}"
    $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト 呆れ ポーズＢ"))
    voice "ch8.2_s_009"
    s "I make it a rule never to be late or absent. Being late is already ruined, but I won't give up my perfect attendance.{#ch8_2_n015}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 呆れ ポーズＢ"))
    voice "ch8.2_l_007"
    l "No, but this is an emergency, isn't it?!{#ch8_2_n016}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.2_s_010"
    s "Irrelevant. Which matters more—my perfect attendance or your principles?{#ch8_2_n017}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.2_l_008"
    l "E-er…{#ch8_2_n018}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ", "サイト ポーズＡ 疑念"))
    voice "ch8.2_s_011"
    s "Whi-ch-is-more-important?{#ch8_2_n019}"
    $ show_sprites(("ルイズ 悲しみ", "サイト ポーズＡ 疑念"))
    voice "ch8.2_l_009"
    l "Your perfect attendance record.{#ch8_2_n020}"
    $ show_sprites(("ルイズ 悲しみ", "サイト 平常 ポーズＢ"))
    voice "ch8.2_s_012"
    s "Very well. That settles it—we're going to school.{#ch8_2_n021}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト 平常 ポーズＢ"))
    voice "ch8.2_l_010"
    l "You're serious?!{#ch8_2_n022}"
    $ show_sprites(("ルイズ 怒り ポーズＢ", "サイト ポーズＢ 笑い"))
    voice "ch8.2_s_013"
    s "It's fine, just for one day! We'll be back to normal tomorrow!{#ch8_2_n023}"
    $ show_sprites(("ルイズ 呆れ", "サイト ポーズＢ 笑い"))
    voice "ch8.2_l_011"
    l "I sure hope so…{#ch8_2_n024}"
    $ show_sprites(("ルイズ 呆れ", "サイト 怒り"))
    voice "ch8.2_s_014"
    s "Then I'll warn you first, Saito—and I mean strictly.{#ch8_2_n025}"
    $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト 怒り"))
    voice "ch8.2_l_012"
    l "Y-yes?!{#ch8_2_n026}"
    $ show_sprites(("ルイズ ポーズＡ 怒り", "サイト ポーズＡ 怒り"))
    voice "ch8.2_s_015"
    s "Don't let anyone find out! You're in my body right now!{#ch8_2_n027}"
    voice "ch8.2_s_016"
    s "Just try messing up or embarrassing me. Once we're back to normal, you can look forward to one hell of a punishment!{#ch8_2_n028}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト ポーズＡ 怒り"))
    voice "ch8.2_l_013"
    l "That's my line! Please, don't do anything weird with my body.{#ch8_2_n029}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ", "サイト 平常 ポーズＢ"))
    voice "ch8.2_s_017"
    s "Yes, of course.{#ch8_2_n030}"
    $ show_sprites(("ルイズ 怒り", "サイト 平常 ポーズＢ"))
    voice "ch8.2_l_014"
    l "That's exactly the way you talk—! Wait… I guess I do the same.{#ch8_2_n031}"
    $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト 平常 ポーズＢ"))
    voice "ch8.2_l_015"
    l "Um… I'll watch my 'I' too, so you watch your 'you'—no, 'you'.{#ch8_2_n032}"
    $ show_sprites(("ルイズ 平常 ポーズＢ", "サイト ポーズＡ 呆れ"))
    voice "ch8.2_s_018"
    s "I know… I mean, I got it.{#ch8_2_n033}"
    th "Trouble lies ahead…{#ch8_2_t001}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    call overlay_screen("title", "Classmates{#ch8_2_s02}") from _call_overlay_screen_88
    $ fade_fx("flblack", new_music="bgma12")
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ"))
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "サイト 学生服 ポーズＡ 悲しみ"))
    th "Well, here's the classroom… I hope we're okay.{#ch8_2_t002}"
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ"))
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ", "モンモランシー 学生服 平常 ポーズＡ"))
    voice "ch8.2_m_001"
    m "Good morning.{#ch8_2_n034}"
    $ show_sprites(("ルイズ ポーズＢ", "モンモランシー 学生服 平常 ポーズＡ"))
    voice "ch8.2_l_016"
    l "Ah, morning.{#ch8_2_n035}"
    $ show_sprites(("ルイズ ポーズＢ", "モンモランシー 呆れ"))
    voice "ch8.2_m_002"
    m "…?{#ch8_2_n036}"
    $ show_sprites(("ルイズ ポーズＢ"))
    $ show_sprites(("ルイズ ポーズＢ", "サイト 呆れ"))
    voice "ch8.2_s_019"
    s "Hold on—'ah'? That's a weird way to say it, 'ah'!{#ch8_2_n037}"
    $ show_sprites(("ルイズ 悲しみ", "サイト 呆れ"))
    voice "ch8.2_l_017"
    l "Oh, right…{#ch8_2_n038}"
    $ show_sprites(None)
    $ show_sprites(("エレオノール 学生服 ポーズＡ 笑い"))
    $ update_sympathy(5, char_key="eleonore")
    voice "ch8.2_e_001"
    e "Good morning, Louise.{#ch8_2_n039}"
    $ show_sprites(None)
    $ show_sprites(("エレオノール"))
    $ show_sprites(("エレオノール", "サイト 平常 ポーズＡ"))
    voice "ch8.2_s_020"
    s "G-good morning, Mademoiselle Cattleya!{#ch8_2_n040}"
    $ show_sprites(("エレオノール 呆れ", "サイト 平常 ポーズＡ"))
    voice "ch8.2_e_002"
    e "Cattleya?{#ch8_2_n041}"
    $ show_sprites(("エレオノール 呆れ"))
    $ show_sprites(("エレオノール 呆れ", "ルイズ 呆れ ポーズＢ"))
    voice "ch8.2_l_018"
    l "Ah—n-no, I mean, it's me—I'm Louise! Ha ha ha ha!{#ch8_2_n042}"
    $ show_sprites(("エレオノール 呆れ ポーズＢ", "ルイズ 呆れ ポーズＢ"))
    voice "ch8.2_e_003"
    e "Of course. What are you talking about?{#ch8_2_n043}"
    th "Eep, this is bad, Louise… It's like jumping straight into a high-difficulty stage on my first try.{#ch8_2_t003}"
    $ show_sprites(None)
    $ show_sprites(("カトレア 学生服 ポーズＡ 笑い"))
    $ update_sympathy(5, char_key="cattleya")
    voice "ch8.2_c_001"
    c "Good morning, Louise. Good morning, Saito.{#ch8_2_n044}"
    $ show_sprites(None)
    $ show_sprites(("カトレア"))
    $ show_sprites(("カトレア", "サイト ポーズＢ 笑い"))
    voice "ch8.2_s_021"
    s "Ah, good mor—{#ch8_2_n045}"
    $ show_sprites(("カトレア", "サイト 呆れ"))
    voice "ch8.2_s_022"
    s "Hold on!{#ch8_2_n046}"
    $ show_sprites(("サイト 呆れ"))
    $ show_sprites(("サイト 呆れ", "ルイズ 呆れ ポーズＢ"))
    voice "ch8.2_l_019"
    l "Hmm?{#ch8_2_n047}"
    $ show_sprites(("サイト ポーズＡ 怒り", "ルイズ 呆れ ポーズＢ"))
    voice "ch8.2_s_023"
    s "It's weird if you don't answer first, isn't it?!{#ch8_2_n048}"
    $ show_sprites(("サイト ポーズＡ 怒り", "ルイズ 平常 ポーズＡ"))
    voice "ch8.2_l_020"
    l "Oh, right…{#ch8_2_n049}"
    $ show_sprites(("サイト ポーズＡ 怒り", "ルイズ 笑い"))
    voice "ch8.2_l_021"
    l "Good morning, Sister—Cattleya.{#ch8_2_n050}"
    $ show_sprites(("サイト 怒り ポーズＢ", "ルイズ 笑い"))
    voice "ch8.2_s_024"
    s "Hey!{#ch8_2_n051}"
    $ show_sprites(("サイト 怒り ポーズＢ"))
    $ show_sprites(("サイト 怒り ポーズＢ", "カトレア ポーズＡ 呆れ"))
    voice "ch8.2_c_002"
    c "What's wrong?{#ch8_2_n052}"
    $ show_sprites(("カトレア ポーズＡ 呆れ"))
    $ show_sprites(("カトレア ポーズＡ 呆れ", "ルイズ ポーズＢ 笑い"))
    voice "ch8.2_l_022"
    l "N-no, it's nothing… Louise is perfectly fine, nothing wrong… I'm fine!{#ch8_2_n053}"
    $ show_sprites(("カトレア ポーズＢ 悲しみ", "ルイズ ポーズＢ 笑い"))
    voice "ch8.2_c_003"
    c "Then that's fine… Louise…{#ch8_2_n054}"
    $ show_sprites(("カトレア ポーズＢ 悲しみ"))
    $ show_sprites(("カトレア ポーズＢ 悲しみ", "サイト ポーズＡ 呆れ"))
    voice "ch8.2_s_025"
    s "Huh? Y-yes?{#ch8_2_n055}"
    $ show_sprites(("カトレア 呆れ", "サイト ポーズＡ 呆れ"))
    voice "ch8.2_c_004"
    c "…{#ch8_2_n056}"
    $ show_sprites(("カトレア 呆れ"))
    $ show_sprites(("カトレア 呆れ", "ルイズ 平常 ポーズＡ"))
    voice "ch8.2_l_023"
    l "Wh-what is it?{#ch8_2_n057}"
    $ show_sprites(("カトレア ポーズＡ 悲しみ", "ルイズ 平常 ポーズＡ"))
    voice "ch8.2_c_005"
    c "Louise, are you feeling ill?{#ch8_2_n058}"
    $ show_sprites(("カトレア ポーズＡ 悲しみ", "ルイズ 悲しみ"))
    voice "ch8.2_l_024"
    l "Eh?! N-no, nothing like that, I'm not ill at all, are we?{#ch8_2_n059}"
    $ show_sprites(("カトレア 呆れ", "ルイズ 悲しみ"))
    voice "ch8.2_c_006"
    c "But…{#ch8_2_n060}"
    $ show_sprites(("ルイズ 悲しみ"))
    $ show_sprites(("ルイズ 悲しみ", "サイト 呆れ ポーズＢ"))
    voice "ch8.2_s_026"
    s "That's right, no way that's true! Ah—no, I said that like Louise would—{#ch8_2_n061}"
    $ show_sprites(("ルイズ ポーズＢ 笑い", "サイト 呆れ ポーズＢ"))
    voice "ch8.2_l_025"
    l "Exactly, I'm not ill at all!{#ch8_2_n062}"
    $ show_sprites(("ルイズ ポーズＢ 笑い"))
    $ show_sprites(("ルイズ ポーズＢ 笑い", "エレオノール 呆れ ポーズＢ"))
    voice "ch8.2_e_004"
    e "Really? Then that's fine, but you seemed a bit odd… If you're feeling ill, you should say so early.{#ch8_2_n063}"
    $ show_sprites(("ルイズ ポーズＡ 悲しみ", "エレオノール 呆れ ポーズＢ"))
    voice "ch8.2_l_026"
    l "Y-yes…{#ch8_2_n064}"
    stop music fadeout 0.5
    stop sound
    play sound seb35
    $ show_sprites(None)
    $ show_sprites(("キュルケ 学生服 照れ ポーズＢ"))
    play music bgma20
    voice "ch8.2_k_001"
    k "Darling!!{#ch8_2_n065}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ 呆れ"))
    voice "ch8.2_l_027"
    l "Kirche!{#ch8_2_n066}"
    $ show_sprites(None)
    $ show_sprites(("キュルケ 照れ"))
    $ show_sprites(("キュルケ 照れ", "サイト ポーズＡ 呆れ"))
    stop sound
    play sound seb15
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ fade_fx("stage")
    voice "ch8.2_s_027"
    s "Kyaa—!?{#ch8_2_n067}"
    $ show_sprites(("キュルケ ポーズＡ 笑い", "サイト ポーズＡ 呆れ"))
    voice "ch8.2_k_002"
    k "Aah, Darling. Good mooorning♪{#ch8_2_n068}"
    $ show_sprites(("キュルケ ポーズＡ 笑い", "サイト 怒り ポーズＢ"))
    voice "ch8.2_s_028"
    s "Uwaa, uwaa, uwaahh!?{#ch8_2_n069}"
    voice "ch8.2_k_003"
    k "I decided I'd give a big hug to the first person I saw when I entered the classroom.{#ch8_2_n070}"
    $ show_sprites(("キュルケ 照れ", "サイト 怒り ポーズＢ"))
    voice "ch8.2_k_004"
    k "And there you were, Darling. It's fate!{#ch8_2_n071}"
    $ show_sprites(("キュルケ 照れ", "サイト ポーズＡ"))
    voice "ch8.2_s_029"
    s "Hyaa—!{#ch8_2_n072}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ 照れ ポーズＢ"))
    voice "ch8.2_l_028"
    l "Wow… amazing…{#ch8_2_n073}"
    th "I couldn't tell what it felt like when it was happening to me…{#ch8_2_t004}"
    th "When you're being hugged, Kirche's chest—it squishes and yields and, well, it's something else!{#ch8_2_t005}"
    $ show_sprites(None)
    $ show_sprites(("キュルケ ポーズＢ"))
    $ show_sprites(("キュルケ ポーズＢ", "サイト ポーズＢ 悲しみ"))
    voice "ch8.2_k_005"
    k "Aah, Darliiing!{#ch8_2_n074}"
    th "When I shake my head, my body moves with it, and my chest slides side to side… aah…!{#ch8_2_t006}"
    th "And—and right now I have such a low viewpoint—{#ch8_2_t007}"
    th "Kirche's legs—under her skirt, one little peek and I'd see everything—!{#ch8_2_t008}"
    th "Yes—just lower my head a little…{#ch8_2_t009}"
    $ show_sprites(None)
    $ show_sprites(("エレオノール 呆れ ポーズＢ"))
    voice "ch8.2_e_005"
    e "What are you doing, Louise?{#ch8_2_n075}"
    $ show_sprites(None)
    $ show_sprites(("エレオノール"))
    $ show_sprites(("エレオノール", "ルイズ 怒り ポーズＢ"))
    voice "ch8.2_l_029"
    l "Eh?! N-nothing!{#ch8_2_n076}"
    $ show_sprites(None)
    $ show_sprites(("キュルケ"))
    $ show_sprites(("キュルケ", "サイト ポーズＡ 怒り"))
    voice "ch8.2_s_030"
    s "I—I don't want you hugging me! I'm not into that sort of thing!{#ch8_2_n077}"
    $ show_sprites(("キュルケ ポーズＡ 呆れ", "サイト ポーズＡ 怒り"))
    voice "ch8.2_k_006"
    k "Me?{#ch8_2_n078}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ ポーズＡ 呆れ"))
    voice "ch8.2_l_030"
    l "Oh, crap…{#ch8_2_n079}"
    $ show_sprites(None)
    $ show_sprites(("キュルケ 照れ ポーズＡ"))
    $ show_sprites(("キュルケ 照れ ポーズＡ", "サイト"))
    voice "ch8.2_k_007"
    k "Oh my, you're so shy today~{#ch8_2_n080}"
    th "She took it that way… thank goodness.{#ch8_2_t010}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ"))
    $ show_sprites(("ルイズ", "モンモランシー 呆れ ポーズＢ"))
    voice "ch8.2_m_003"
    m "…What's gotten into you today?{#ch8_2_n081}"
    $ show_sprites(("ルイズ 平常 ポーズＢ", "モンモランシー 呆れ ポーズＢ"))
    voice "ch8.2_l_031"
    l "Yes?{#ch8_2_n082}"
    $ show_sprites(("ルイズ 平常 ポーズＢ", "モンモランシー ポーズＡ 怒り"))
    voice "ch8.2_m_004"
    m "Usually one little thing like that and you'd blow up, calling him a stupid dog.{#ch8_2_n083}"
    $ show_sprites(("ルイズ 呆れ", "モンモランシー ポーズＡ 怒り"))
    voice "ch8.2_l_032"
    l "Ah, that's, um…{#ch8_2_n084}"
    $ show_sprites(("ルイズ ポーズＢ 笑い", "モンモランシー ポーズＡ 怒り"))
    voice "ch8.2_l_033"
    l "I've grown up, so today I'm different from usual—I mean, I'm different. Oh ho ho ho!{#ch8_2_n085}"
    $ show_sprites(("ルイズ ポーズＢ 笑い", "モンモランシー 呆れ ポーズＢ"))
    voice "ch8.2_m_005"
    m "Haa… Is it going to snow or something?{#ch8_2_n086}"
    $ show_sprites(None)
    $ show_sprites(("キュルケ"))
    $ show_sprites(("キュルケ", "サイト ポーズＢ 悲しみ"))
    voice "ch8.2_s_031"
    s "No! Let go, let go of me!{#ch8_2_n087}"
    $ show_sprites(("キュルケ ポーズＢ 悲しみ", "サイト ポーズＢ 悲しみ"))
    voice "ch8.2_k_008"
    k "Kyaa!?{#ch8_2_n088}"
    th "Whoa… she forced herself free!{#ch8_2_t011}"
    $ show_sprites(("キュルケ ポーズＢ 悲しみ", "サイト ポーズＡ"))
    voice "ch8.2_s_032"
    s "Haa, haa, haa…{#ch8_2_n089}"
    $ show_sprites(("キュルケ 呆れ ポーズＢ", "サイト ポーズＡ"))
    voice "ch8.2_k_009"
    k "What on earth is wrong? You don't have to hate it that much.{#ch8_2_n090}"
    $ show_sprites(("キュルケ 呆れ ポーズＢ", "サイト 怒り"))
    voice "ch8.2_s_033"
    s "Of course I hate it!{#ch8_2_n091}"
    $ show_sprites(("キュルケ 呆れ ポーズＢ", "サイト ポーズＢ"))
    voice "ch8.2_s_034"
    s "Being hugged by Zerbst—that's a disgrace for generations!{#ch8_2_n092}"
    $ show_sprites(("サイト ポーズＢ"))
    $ show_sprites(("サイト ポーズＢ", "ルイズ ポーズＡ 怒り"))
    voice "ch8.2_l_034"
    l "Wah—wait, that's not—!{#ch8_2_n093}"
    $ show_sprites(("サイト ポーズＡ", "ルイズ ポーズＡ 怒り"))
    voice "ch8.2_s_035"
    s "You stay quiet!{#ch8_2_n094}"
    $ show_sprites(("サイト ポーズＡ", "ルイズ 怒り ポーズＢ"))
    voice "ch8.2_l_035"
    l "No, calm down, calm down, Saito!{#ch8_2_n095}"
    $ show_sprites(("サイト 悲しみ", "ルイズ 怒り ポーズＢ"))
    voice "ch8.2_s_036"
    s "…Ah… I see…{#ch8_2_n096}"
    $ show_sprites(None)
    $ show_sprites(("キュルケ ポーズＡ 呆れ"))
    voice "ch8.2_k_010"
    k "Really now, what's wrong with you?{#ch8_2_n097}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ 悲しみ"))
    $ show_sprites(("ルイズ 悲しみ", "サイト ポーズＡ 呆れ"))
    voice "ch8.2_l_036"
    l "Sorry. I'll apologize on my own.{#ch8_2_n098}"
    $ show_sprites(("ルイズ 悲しみ", "サイト 怒り ポーズＢ"))
    voice "ch8.2_s_037"
    s "You don't have to apologize!{#ch8_2_n099}"
    $ show_sprites(None)
    $ show_sprites(("キュルケ 呆れ ポーズＢ"))
    voice "ch8.2_k_011"
    k "Hmmm? You're really strange today, Darling. And you too, Louise.{#ch8_2_n100}"
    th "Well, this is bad!{#ch8_2_t012}"
    th "Kirche's very sharp about this sort of thing—we'll be found out in no time!{#ch8_2_t013}"
    $ show_sprites(None)
    $ show_sprites(("キュルケ"))
    $ show_sprites(("キュルケ", "ルイズ ポーズＡ 怒り"))
    voice "ch8.2_l_037"
    l "That's, um, you know, probably!{#ch8_2_n101}"
    $ show_sprites(("キュルケ ポーズＡ", "ルイズ ポーズＡ 怒り"))
    voice "ch8.2_k_012"
    k "Huh?{#ch8_2_n102}"
    $ show_sprites(("キュルケ ポーズＡ", "ルイズ 平常 ポーズＢ"))
    voice "ch8.2_l_038"
    l "I hit my head—that's it. Yes, Saito bumped my head just now!{#ch8_2_n103}"
    $ show_sprites(("キュルケ ポーズＡ", "ルイズ 笑い"))
    voice "ch8.2_l_039"
    l "And then I started acting strange—my tastes, my personality, something just got weird!{#ch8_2_n104}"
    $ show_sprites(("キュルケ 平常", "ルイズ 笑い"))
    voice "ch8.2_k_013"
    k "I see.{#ch8_2_n105}"
    th "Oh, she bought it! Worth a try, I guess.{#ch8_2_t014}"
    $ show_sprites(("キュルケ ポーズＢ 悲しみ", "ルイズ 笑い"))
    voice "ch8.2_k_014"
    k "But that must be hard.{#ch8_2_n106}"
    $ show_sprites(("キュルケ ポーズＢ 悲しみ", "ルイズ 呆れ"))
    voice "ch8.2_l_040"
    l "…Huh?{#ch8_2_n107}"
    $ show_sprites(("キュルケ ポーズＢ 笑い", "ルイズ 呆れ"))
    voice "ch8.2_k_015"
    k "If that's the case, I want to examine you properly and cure you even more.{#ch8_2_n108}"
    $ show_sprites(("キュルケ 照れ ポーズＢ", "ルイズ 呆れ"))
    voice "ch8.2_k_016"
    k "The love examination room. Just the two of us, of course. Hee hee…{#ch8_2_n109}"
    $ show_sprites(("キュルケ 照れ ポーズＢ"))
    $ show_sprites(("キュルケ 照れ ポーズＢ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.2_s_038"
    s "Ugh… goosebumps…!{#ch8_2_n110}"
    $ show_sprites(("キュルケ ポーズＡ 呆れ", "サイト ポーズＡ 悲しみ"))
    voice "ch8.2_k_017"
    k "…Mm~{#ch8_2_n111}"
    $ show_sprites(("キュルケ ポーズＡ 呆れ"))
    $ show_sprites(("キュルケ ポーズＡ 呆れ", "ルイズ ポーズＡ 呆れ"))
    voice "ch8.2_l_041"
    l "W-well, what now?{#ch8_2_n112}"
    $ show_sprites(("キュルケ 悲しみ", "ルイズ ポーズＡ 呆れ"))
    voice "ch8.2_k_018"
    k "Muu…{#ch8_2_n113}"
    th "She's staring at me—or rather, at Louise's body… what on earth is she thinking?{#ch8_2_t015}"
    $ show_sprites(("キュルケ 呆れ ポーズＢ", "ルイズ ポーズＡ 呆れ"))
    voice "ch8.2_k_019"
    k "You're strange too.{#ch8_2_n114}"
    $ show_sprites(("キュルケ 呆れ ポーズＢ", "ルイズ 呆れ ポーズＢ"))
    voice "ch8.2_l_042"
    l "I don't think that's true…?{#ch8_2_n115}"
    $ show_sprites(("キュルケ ポーズＡ 呆れ", "ルイズ 呆れ ポーズＢ"))
    voice "ch8.2_k_020"
    k "Mm—{#ch8_2_n116}"
    th "She's looking down at me, and I'm breaking into a cold sweat…{#ch8_2_t016}"
    $ show_sprites(("キュルケ ポーズＡ 呆れ", "ルイズ ポーズＡ 呆れ"))
    voice "ch8.2_l_043"
    l "I—I wish you wouldn't stare at people like that…{#ch8_2_n117}"
    $ show_sprites(("キュルケ 平常", "ルイズ ポーズＡ 呆れ"))
    voice "ch8.2_k_021"
    k "I knew it.{#ch8_2_n118}"
    $ show_sprites(("キュルケ 平常", "ルイズ 怒り"))
    voice "ch8.2_l_044"
    l "Wh-what!?{#ch8_2_n119}"
    $ show_sprites(("キュルケ 笑い", "ルイズ 怒り"))
    voice "ch8.2_k_022"
    k "Normally, when you make that troubled face, it's irresistibly cute.{#ch8_2_n120}"
    $ show_sprites(("キュルケ 笑い", "ルイズ 悲しみ"))
    voice "ch8.2_l_045"
    l "…{#ch8_2_n121}"
    $ show_sprites(("キュルケ ポーズＢ 悲しみ", "ルイズ 悲しみ"))
    voice "ch8.2_k_023"
    k "Today's Darling isn't cute, somehow. If anything—I don't know why—I feel like squeezing Louise instead…{#ch8_2_n122}"
    $ show_sprites(("キュルケ ポーズＡ 呆れ", "ルイズ 悲しみ"))
    voice "ch8.2_k_024"
    k "How can I put it… It's like Darling and Louise swapped places, or something.{#ch8_2_n123}"
    $ show_sprites(("キュルケ ポーズＡ 呆れ", "ルイズ ポーズＢ 疑念"))
    voice "ch8.2_l_046"
    l "Gh-ghk!{#ch8_2_n124}"
    $ show_sprites(("キュルケ ポーズＡ 呆れ"))
    $ show_sprites(("キュルケ ポーズＡ 呆れ", "サイト ポーズＢ 疑念"))
    voice "ch8.2_s_039"
    s "Ugh…{#ch8_2_n125}"
    $ show_sprites(("キュルケ ポーズＢ 笑い", "サイト ポーズＢ 疑念"))
    voice "ch8.2_k_025"
    k "Ah ha ha. Well, something like that couldn't possibly happen, could it?{#ch8_2_n126}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ ポーズＡ 笑い"))
    $ show_sprites(("ルイズ ポーズＡ 笑い", "サイト ポーズＡ 笑い"))
    voice "ch8.2_l_047"
    l "R-right, of course not, absolutely not. Oh ho.{#ch8_2_n127}"
    $ show_sprites(("ルイズ ポーズＡ 笑い", "サイト ポーズＢ"))
    voice "ch8.2_s_040"
    s "Exactly, there's no way! Right, Louise?!{#ch8_2_n128}"
    $ show_sprites(("ルイズ ポーズＢ", "サイト ポーズＢ"))
    voice "ch8.2_l_048"
    l "That's right—I mean, it is—no, it isn't—I mean, yes, Saito!{#ch8_2_n129}"
    $ show_sprites(None)
    $ show_sprites(("キュルケ 疑念"))
    $ show_sprites(("キュルケ 疑念", "カトレア 疑念"))
    voice "ch8.2_k_026"
    k "…{#ch8_2_n130}"
    voice "ch8.2_c_007"
    c "…{#ch8_2_n131}"
    $ show_sprites(None)
    $ show_sprites(("エレオノール ポーズＡ 呆れ"))
    voice "ch8.2_e_006"
    e "Louise. Did you hit your head too?{#ch8_2_n132}"
    stop sound
    play sound seb07
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump ch8_3

    return
