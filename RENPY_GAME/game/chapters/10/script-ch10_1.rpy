# RENPY_GAME/game/chapters/10/script-ch10_1.rpy
# Part 10_1: canonical JA source chapter_10_scenes0112-0125.txt lines 1-638
# (scenes 0112-0115 up to `→ next scene 116`; 157 voices). EN base written from JA.
# JA/RU pairs live in tl/. Overlay K=112..115. End of part: jump ch10_2 (STUB).
# PROVISIONAL by AGENTS 6: sprite tags from source SET tokens (tagname +
# true flags except 出/消去/左/右/中/中央); symbolic BGM/SE names, no invented tK.
#
label ch10:

label scene0112_ch10_1:
    call overlay_screen("title", "Even Without Magic…{ch10_1_s01}") from _call_overlay_screen_112
    $ fade_fx("flblack", new_music="bgm17")
    $ show_sprites("ルイズ ポーズＡ 呆れ 貴族服")
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ fade_fx("stage")
    voice "ch10_l_001"
    l "Eek!{ch10_1_n001}"
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites("シエスタ 怒り ポーズＢ 貴族服")
    $ update_sympathy(10, char_key="siesta")
    voice "ch10_si_001"
    si "Louise, what are you doing! You knocked over the bucket again!{ch10_1_n002}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch10_l_002"
    l "I-I'm sorry, Stepmother…{ch10_1_n003}"
    voice "ch10_si_002"
    si "Can't you even clean properly? Honestly… you're so clumsy.{ch10_1_n004}"
    th "Ah, every single day, Stepmother yells at me…{ch10_1_t001}"
    th "Why am I so bad at housework? I'm getting sick of it…{ch10_1_t002}"
    $ show_sprites(None)
    $ show_sprites("ティファニア 平常 ポーズＡ 貴族服")
    $ update_sympathy(10, char_key="tiffania")
    voice "ch10_tf_001"
    tf "Stepmother, I've finished cleaning this room.{ch10_1_n005}"
    $ show_sprites("シエスタ 平常")
    voice "ch10_si_003"
    si "Good work, Tiffania.{ch10_1_n006}"
    th "Stepsister Tiffania is perfect at housework. I want to be like her.{ch10_1_t003}"
    voice "ch10_si_004"
    si "Louise, take a lesson from Tiffania.{ch10_1_n007}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 平常")
    voice "ch10_l_003"
    l "Guh!? I—I know that!{ch10_1_n008}"
    th "I know it, but when she says it I get so irritated…{ch10_1_t004}"
    $ show_sprites("シエスタ 怒り")
    voice "ch10_si_005"
    si "I'm telling you because you know it but can't do it!{ch10_1_n009}"
    voice "ch10_si_006"
    si "You can start talking like an adult once you can do the housework!{ch10_1_n010}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch10_l_004"
    l "…Ugh.{ch10_1_n011}"
    $ show_sprites(None)
    $ show_sprites("ティファニア")
    voice "ch10_tf_002"
    tf "Stepmother, scolding Louise like that is cruel.{ch10_1_n012}"
    voice "ch10_si_007"
    si "No. I'm saying it for this girl's own future!{ch10_1_n013}"
    voice "ch10_si_008"
    si "That's how you end up with a worthless man who cheats on you!{ch10_1_n014}"
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    voice "ch10_l_005"
    l "Wha—!{ch10_1_n015}"
    $ show_sprites("シエスタ 平常")
    voice "ch10_si_009"
    si "Come on, stop dawdling and get to cleaning.{ch10_1_n016}"
    $ show_sprites(None)
    $ show_sprites("シルフィード 平常 ポーズＡ 貴族服")
    $ update_sympathy(10, char_key="sylphid")
    voice "ch10_il_001"
    il "Louise is slow and sluggish. Kyuu kyuu.{ch10_1_n017}"
    th "Stepsister Irukukuu doesn't clean a thing, yet says whatever she likes…!{ch10_1_t005}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch10_l_006"
    l "Stepsister Irukukuu doesn't do any housework at all!{ch10_1_n018}"
    $ show_sprites("シルフィード 怒り ポーズＢ")
    voice "ch10_il_002"
    il "Muu! Irukukuu has graduated from housework!{ch10_1_n019}"
    $ show_sprites("シルフィード ポーズＡ 怒り")
    voice "ch10_il_003"
    il "I didn't want to take the work away from my two little sisters, so I do nothing on purpose!{ch10_1_n020}"
    $ show_sprites(None)
    $ show_sprites("シエスタ")
    voice "ch10_si_010"
    si "Come on, never mind Irukukuu.{ch10_1_n021}"
    voice "ch10_l_007"
    l "It's not fair to let Irukukuu off like that!{ch10_1_n022}"
    $ show_sprites("シエスタ 平常")
    voice "ch10_si_011"
    si "Before criticizing others, look to yourself!{ch10_1_n023}"
    $ show_sprites("シエスタ 平常 ポーズＢ")
    voice "ch10_si_012"
    si "Listen! Use your hands before you use your mouth!{ch10_1_n024}"
    voice "ch10_si_013"
    si "That's the only way a commoner gets respect.{ch10_1_n025}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch10_l_008"
    l "I'm a commoner!?{ch10_1_n026}"
    $ show_sprites("シエスタ ポーズＡ 呆れ")
    voice "ch10_si_014"
    si "Aren't you?{ch10_1_n027}"
    $ show_sprites("ルイズ 悲しみ")
    th "That's… right, isn't it…{ch10_1_t006}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch10_l_009"
    l "Fine! I'll just do it! I'll do it!{ch10_1_n028}"
    $ show_sprites("ルイズ 悲しみ")
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ fade_fx("stage")
    voice "ch10_l_010"
    l "Eek!{ch10_1_n029}"
    $ show_sprites("シエスタ ポーズＢ 悲しみ")
    voice "ch10_si_015"
    si "You knocked over the bucket again… You really are a hopeless girl.{ch10_1_n030}"
    voice "ch10_l_011"
    l "U-ugh…{ch10_1_n031}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
label scene0113_ch10_1:
    call overlay_screen("title", "Even Without Magic…{ch10_1_s02}") from _call_overlay_screen_113
    $ fade_fx("flblack", new_music="bgm18")
    $ show_sprites("ルイズ ポーズＡ 貴族服 悲しみ")
    voice "ch10_l_012"
    l "Sigh…{ch10_1_n032}"
    th "It's evening already and I still haven't finished cleaning…{ch10_1_t007}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 平常 ポーズＡ 貴族服")
    voice "ch10_si_016"
    si "Are you two ready?{ch10_1_n033}"
    th "…Hm?{ch10_1_t008}"
    voice "ch10_si_017"
    si "For a run-down house like ours to return to the grand stage, we need a noble person to take notice of us.{ch10_1_n034}"
    $ show_sprites(None)
    $ show_sprites("シルフィード 平常 ポーズＢ 貴族服")
    $ show_sprites("ティファニア 平常 ポーズＢ 貴族服")
    voice "ch10_il_004"
    il "Ooh!{ch10_1_n035}"
    voice "ch10_tf_003"
    tf "Right? I can't stay in this backwater forever.{ch10_1_n036}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 平常 ポーズＢ")
    voice "ch10_si_018"
    si "Tonight's ball is our biggest chance. Irukukuu, Tiffania, dress up properly — we're going to the palace.{ch10_1_n037}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    th "Eh? What's going on? The ball… nobody told me about it.{ch10_1_t009}"
    th "I don't really understand, but if we go to the palace we'll meet the prince, right? I want to go too!{ch10_1_t010}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch10_l_013"
    l "Wait! Stepmother, m-me too! I want to go to the ball too…{ch10_1_n038}"
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites("シエスタ 平常 ポーズＡ")
    voice "ch10_si_019"
    si "…Sorry, but Louise is staying home.{ch10_1_n039}"
    $ choice_result = None
    menu:
        "Why!{ch10_1_c01}":
            $ choice_result = "c1"
        "Why?{ch10_1_c02}":
            $ choice_result = "c2"
        "I understand…{ch10_1_c03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("ルイズ ポーズＡ 怒り")
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        voice "ch10_l_014"
        l "Why! Take me with you!{ch10_1_n040}"
        $ show_sprites("シエスタ 平常 ポーズＢ")
        voice "ch10_si_020"
        si "You haven't finished cleaning, have you?{ch10_1_n041}"
        $ show_sprites("ルイズ ポーズＢ 悲しみ")
        voice "ch10_l_015"
        l "B-but…{ch10_1_n042}"
        $ show_sprites("シエスタ 平常 ポーズＡ")
        voice "ch10_si_021"
        si "We'll take you next time, so behave yourself today.{ch10_1_n043}"
        jump sel_join_0113_ch10_1
    elif choice_result == "c2":
        $ show_sprites("ルイズ ポーズＡ 悲しみ")
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        voice "ch10_l_016"
        l "Why are you being so mean?{ch10_1_n044}"
        $ show_sprites("シエスタ 平常 ポーズＢ")
        voice "ch10_si_022"
        si "I'm not being mean. You just don't have a dress, Louise.{ch10_1_n045}"
        $ show_sprites("ルイズ 怒り ポーズＢ")
        voice "ch10_l_017"
        l "W-what!? But you two have yours, don't you?{ch10_1_n046}"
        voice "ch10_si_023"
        si "Tiffania's and Irukukuu's were remade from my old ones.{ch10_1_n047}"
        $ show_sprites("シエスタ ポーズＡ 悲しみ")
        voice "ch10_si_024"
        si "But for you… your figure's too different, so we'd have to make a new one.{ch10_1_n048}"
        $ show_sprites("ルイズ ポーズＡ 怒り")
        voice "ch10_l_018"
        l "…Guh!{ch10_1_n049}"
        th "It's the chest! It's because I don't have any…!{ch10_1_t011}"
        $ show_sprites("シエスタ ポーズＢ 悲しみ")
        voice "ch10_si_025"
        si "We don't have money to buy a dress in this house. You understand, don't you?{ch10_1_n050}"
        $ show_sprites("ルイズ 呆れ ポーズＢ")
        voice "ch10_l_019"
        l "……{ch10_1_n051}"
        $ show_sprites("シエスタ 平常 ポーズＢ")
        voice "ch10_si_026"
        si "We'll manage something next time, so behave yourself today.{ch10_1_n052}"
        jump sel_join_0113_ch10_1
    else:
        $ show_sprites("ルイズ ポーズＡ 悲しみ")
        voice "ch10_l_020"
        l "I understand. I'll clean.{ch10_1_n053}"
        $ show_sprites("シエスタ 平常 ポーズＢ")
        voice "ch10_si_027"
        si "I'm sorry. We'll take you next time.{ch10_1_n054}"
label sel_join_0113_ch10_1:
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch10_l_021"
    l "…Mm.{ch10_1_n055}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
label scene0114_ch10_1:
    call overlay_screen("title", "Even Without Magic…{ch10_1_s03}") from _call_overlay_screen_114
    $ fade_fx("flblack", new_music="bgm20")
    $ show_sprites("ルイズ ポーズＡ 貴族服 悲しみ")
    voice "ch10_l_022"
    l "Throw this trash away… All right. Finally done cleaning.{ch10_1_n056}"
    th "What am I going to do all alone now…{ch10_1_t012}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10_l_023"
    l "……{ch10_1_n057}"
    th "Maybe I'll knit like always. Though that's all I have to do…{ch10_1_t013}"
    $ show_sprites("ルイズ 平常")
    voice "ch10_l_024"
    l "Heave… Just a little more.{ch10_1_n058}"
    th "Let's finish this sweater today…{ch10_1_t014}"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch10_l_025"
    l "Sigh…{ch10_1_n059}"
    th "I wonder if they've reached the palace by now…{ch10_1_t015}"
    th "The palace has a prince in it…{ch10_1_t016}"
    $ show_sprites("ルイズ 照れ")
    th "The prince… ever since I saw him that one time, I've been dreaming of him…{ch10_1_t017}"
    th "If I went to the ball, maybe I'd have a chance too.{ch10_1_t018}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    th "…No. The prince and I could never be a match.{ch10_1_t019}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch10_l_026"
    l "…Sigh.{ch10_1_n060}"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    th "Not the prince, but… I'd like to meet someone wonderful I could give this sweater to…{ch10_1_t020}"
    voice "ch10_l_027"
    l "For example…{ch10_1_n061}"
    stop music fadeout 0.5
    $ flash_fx("flwhite", duration=1)
    $ fade_fx("ev42", type="cg")
    play music bgm21
    voice "ch10_unk_001"
    unk "Huh? This, for me?{ch10_1_n062}"
    voice "ch10_l_028"
    l "Y-yes, I want to give you this sweater. I-I didn't knit it for you or anything, you know!{ch10_1_n063}"
    voice "ch10_l_029"
    l "It was just a whim! Pure coincidence!{ch10_1_n064}"
    voice "ch10_unk_002"
    unk "I don't know what 'just a whim' means, but this sweater fits me perfectly.{ch10_1_n065}"
    voice "ch10_l_030"
    l "Wh-what are you trying to say!?{ch10_1_n066}"
    voice "ch10_l_031"
    l "I-it's a coincidence! Obviously!{ch10_1_n067}"
    voice "ch10_l_032"
    l "Hmph! Hm hm! Don't get the wrong idea!{ch10_1_n068}"
    voice "ch10_unk_003"
    unk "Ah, I couldn't possibly misunderstand.{ch10_1_n069}"
    voice "ch10_unk_004"
    unk "That your feelings are directed at me, that is.{ch10_1_n070}"
    voice "ch10_l_033"
    l "W-wait… I… I mean, about you…!{ch10_1_n071}"
    voice "ch10_unk_005"
    unk "Is the only way to shut that chattering mouth of yours to press my lips to it?{ch10_1_n072}"
    voice "ch10_l_034"
    l "A-ah…{ch10_1_n073}"
    stop music fadeout 0.5
    $ flash_fx("flwhite", duration=1)
    play music bgm20
    $ show_sprites("ルイズ 照れ ポーズＢ 貴族服")
    voice "ch10_l_035"
    l "Aah…{ch10_1_n074}"
    voice "ch10_l_036"
    l "……{ch10_1_n075}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10_l_037"
    l "……{ch10_1_n076}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch10_l_038"
    l "…Hah! No, stop. Thinking like that is unhealthy!{ch10_1_n077}"
    $ show_sprites("ルイズ 平常")
    voice "ch10_l_039"
    l "Now, let's get back to knitting…{ch10_1_n078}"
    th "The perfect chance to meet someone… the ball, of course.{ch10_1_t021}"
    $ show_sprites("ルイズ 悲しみ")
    th "I wish I could go to the ball too…{ch10_1_t022}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
label scene0115_ch10_1:
    call overlay_screen("title", "Even Without Magic…{ch10_1_s04}") from _call_overlay_screen_115
    $ fade_fx("flblack", new_music="bgmb22")
    $ show_sprites("モンモランシー 平常 ポーズＡ 貴族服")
    voice "ch10_m_001"
    m "Nice to meet you, Louise.{ch10_1_n079}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー")
    $ show_sprites("ルイズ ポーズＡ 呆れ 貴族服")
    th "…Hm?{ch10_1_t023}"
    $ show_sprites("ルイズ 怒り")
    voice "ch10_l_040"
    l "Wh-what the—!{ch10_1_n080}"
    $ show_sprites("モンモランシー ポーズＢ")
    voice "ch10_m_002"
    m "I'm Montmorency, the witch.{ch10_1_n081}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ fade_fx("stage")
    voice "ch10_l_041"
    l "Eeeeeek!{ch10_1_n082}"
    $ show_sprites("モンモランシー ポーズＢ 悲しみ")
    voice "ch10_m_003"
    m "Eh?{ch10_1_n083}"
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    voice "ch10_l_042"
    l "Eeeeeek!{ch10_1_n084}"
    voice "ch10_m_004"
    m "Wh-what happened!?{ch10_1_n085}"
    $ show_sprites("ルイズ 怒り")
    voice "ch10_l_043"
    l "What do you mean, the fact that you're standing here, of course!{ch10_1_n086}"
    $ show_sprites("モンモランシー ポーズＡ 呆れ")
    voice "ch10_m_005"
    m "M-me!?{ch10_1_n087}"
    voice "ch10_l_044"
    l "Who are you!? No matter how run-down this house is, coming in without permission is a crime!!{ch10_1_n088}"
    $ show_sprites("モンモランシー ポーズＢ")
    voice "ch10_m_006"
    m "Ah…{ch10_1_n089}"
    $ show_sprites("モンモランシー 笑い")
    voice "ch10_m_007"
    m "In a case like this, you shouldn't dwell on that. Keep it fantastical and lyrical, okay?{ch10_1_n090}"
    $ show_sprites("モンモランシー ポーズＡ")
    voice "ch10_m_008"
    m "'My, welcome, lovely witch. Is there anything you need at my house?' — something like that.{ch10_1_n091}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10_l_045"
    l "There's no way I could say something so carefree!{ch10_1_n092}"
    voice "ch10_l_046"
    l "What? Are you after money? There's none of it in this house!{ch10_1_n093}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10_l_047"
    l "Ah! So you're after my body, is that it!{ch10_1_n094}"
    $ show_sprites("モンモランシー 怒り")
    voice "ch10_m_009"
    m "N-no! I'm a proper court magician!{ch10_1_n095}"
    $ show_sprites("モンモランシー ポーズＢ 笑い")
    voice "ch10_m_010"
    m "Besides, do I look like I'd do anything strange?{ch10_1_n096}"
    $ show_sprites("ルイズ 疑念")
    voice "ch10_l_048"
    l "……{ch10_1_n097}"
    th "I don't get it, but she doesn't look like someone capable of anything terrible…{ch10_1_t024}"
    th "I don't know if she's really a court magician, but for now there may be no danger…{ch10_1_t025}"
    $ show_sprites("モンモランシー ポーズＡ")
    voice "ch10_m_011"
    m "So?{ch10_1_n098}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch10_l_049"
    l "Well, you don't seem like such a bad person…{ch10_1_n099}"
    $ show_sprites("モンモランシー 平常")
    voice "ch10_m_012"
    m "Right?{ch10_1_n100}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10_l_050"
    l "…Fine. If you didn't come to do harm, then what are you doing in someone's house?{ch10_1_n101}"
    $ show_sprites("モンモランシー 呆れ")
    voice "ch10_m_013"
    m "…Listen. You shouldn't treat a witch who came to save you so rudely.{ch10_1_n102}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch10_l_051"
    l "…Came to save me?{ch10_1_n103}"
    $ show_sprites("ルイズ ポーズＡ")
    th "She suddenly started saying strange things…{ch10_1_t026}"
    $ show_sprites("モンモランシー 平常")
    voice "ch10_m_014"
    m "That's right. Aren't you going to the ball? I came to invite you, stuck in your room.{ch10_1_n104}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10_l_052"
    l "……{ch10_1_n105}"
    th "Maybe she's an envoy from the palace, going around collecting girls…{ch10_1_t027}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10_l_053"
    l "I… I uh… can't go.{ch10_1_n106}"
    $ show_sprites("モンモランシー ポーズＢ")
    voice "ch10_m_015"
    m "Every girl of age in the country went.{ch10_1_n107}"
    $ show_sprites("ルイズ 怒り")
    voice "ch10_l_054"
    l "Shut up, will you!{ch10_1_n108}"
    voice "ch10_m_016"
    m "You don't want to go? You don't want to meet the prince?{ch10_1_n109}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10_l_055"
    l "I admire the prince, but… I-I don't especially want to go!{ch10_1_n110}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch10_l_056"
    l "B-besides… even if I wanted to, I couldn't.{ch10_1_n111}"
    $ show_sprites("モンモランシー ポーズＡ")
    voice "ch10_m_017"
    m "…Why?{ch10_1_n112}"
    voice "ch10_l_057"
    l "That's…{ch10_1_n113}"
    voice "ch10_m_018"
    m "Why not?{ch10_1_n114}"
    $ show_sprites("ルイズ 怒り")
    voice "ch10_l_058"
    l "Because I don't have a dress!{ch10_1_n115}"
    th "Making me say it out loud… What an insensitive magician!{ch10_1_t028}"
    $ show_sprites("モンモランシー ポーズＢ 笑い")
    voice "ch10_m_019"
    m "Ah. The dress. So that was it.{ch10_1_n116}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10_l_059"
    l "That's it!?{ch10_1_n117}"
    th "It's a huge problem for me, yet she says it so lightly!{ch10_1_t029}"
    voice "ch10_l_060"
    l "I'm sure a wonderful witch would turn a pumpkin into a carriage, or prepare a dress for you…{ch10_1_n118}"
    $ show_sprites("モンモランシー ポーズＡ 怒り")
    voice "ch10_m_020"
    m "Don't say stupid things. I'm a witch who can do anything!{ch10_1_n119}"
    $ show_sprites("ルイズ ポーズＢ 疑念")
    voice "ch10_l_061"
    l "So you could prepare a dress?{ch10_1_n120}"
    $ show_sprites("モンモランシー 悲しみ")
    voice "ch10_m_021"
    m "……{ch10_1_n121}"
    $ show_sprites("ルイズ ポーズＡ")
    th "She went silent. What's wrong with her? Who is this person?{ch10_1_t030}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch10_l_062"
    l "Enough. If you can't do anything, get out of my house.{ch10_1_n122}"
    voice "ch10_m_022"
    m "W-wait a moment.{ch10_1_n123}"
    $ show_sprites("モンモランシー 平常 ポーズＢ")
    voice "ch10_m_023"
    m "Here. Drink this and your clothes will become a dress.{ch10_1_n124}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10_l_063"
    l "I thought it was something, but it's medicine? Drinking medicine won't turn clothes into a dress…{ch10_1_n125}"
    voice "ch10_m_024"
    m "Just drink it, would you?{ch10_1_n126}"
    voice "ch10_l_064"
    l "Hmph, no. I'm not drinking some dubious medicine from a dubious person.{ch10_1_n127}"
    $ show_sprites("モンモランシー 疑念")
    voice "ch10_m_025"
    m "Hoh…{ch10_1_n128}"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch10_l_065"
    l "What? Why are you looking at me like that?{ch10_1_n129}"
    $ show_sprites("モンモランシー ポーズＡ 笑い")
    voice "ch10_m_026"
    m "You're scared, aren't you?{ch10_1_n130}"
    $ show_sprites("ルイズ 怒り")
    voice "ch10_l_066"
    l "Wha—! I'm not scared!{ch10_1_n131}"
    th "I can't let this self-proclaimed witch look down on me for no reason!{ch10_1_t031}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10_l_067"
    l "F-fine, I'll drink it! It's easy!{ch10_1_n132}"
    voice "ch10_l_068"
    l "Gulp, gulp… pah!{ch10_1_n133}"
    voice "ch10_l_069"
    l "Guh!{ch10_1_n134}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch10_l_070"
    l "What is this! It's awful!{ch10_1_n135}"
    $ show_sprites("モンモランシー 平常")
    voice "ch10_m_027"
    m "It always tastes like that, so don't worry.{ch10_1_n136}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10_l_071"
    l "Ugh…{ch10_1_n137}"
    th "My mouth feels awful, but my stomach doesn't hurt and my body doesn't seem changed… And yet my clothes haven't changed either…{ch10_1_t032}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch10_l_072"
    l "My clothes don't look any different at all…{ch10_1_n138}"
    voice "ch10_m_028"
    m "Of course not. It's the eyes of the beholder that change.{ch10_1_n139}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch10_l_073"
    l "…The beholder?{ch10_1_n140}"
    $ show_sprites("モンモランシー ポーズＢ 笑い")
    voice "ch10_m_029"
    m "By drinking that potion, you'll give off a special pheromone.{ch10_1_n141}"
    voice "ch10_m_030"
    m "Anyone who smells those pheromones will see your clothes as absolutely splendid.{ch10_1_n142}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10_l_074"
    l "That's a roundabout way of doing things.{ch10_1_n143}"
    voice "ch10_m_031"
    m "Actually, it's easier than turning those shabby commoner clothes into a real dress.{ch10_1_n144}"
    voice "ch10_l_075"
    l "Somehow that sounds like even harder magic to me…{ch10_1_n145}"
    $ show_sprites("モンモランシー 悲しみ")
    voice "ch10_m_032"
    m "…Guh.{ch10_1_n146}"
    $ show_sprites("モンモランシー 平常 ポーズＡ")
    voice "ch10_m_033"
    m "A-anyway, from my eyes you look like a dress a first-class noble would wear, so relax.{ch10_1_n147}"
    $ show_sprites("ルイズ ポーズＡ 疑念")
    voice "ch10_l_076"
    l "Hm~. So what's it like? The color? The shape?{ch10_1_n148}"
    $ show_sprites("モンモランシー 悲しみ")
    voice "ch10_m_034"
    m "Eh? Um, it's red, and looks luxurious…{ch10_1_n149}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10_l_077"
    l "That sounds fishy.{ch10_1_n150}"
    $ show_sprites("モンモランシー 怒り")
    voice "ch10_m_035"
    m "It's not suspicious at all! If you doubt everything like that, you'll never be happy!{ch10_1_n151}"
    $ show_sprites("ルイズ 怒り")
    voice "ch10_l_078"
    l "W-what are you prophesying!? Don't jinx it!{ch10_1_n152}"
    $ show_sprites("モンモランシー 平常")
    voice "ch10_m_036"
    m "Anyway, it will look like the dress you find most wonderful, so rest assured.{ch10_1_n153}"
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch10_l_079"
    l "……{ch10_1_n154}"
    voice "ch10_m_037"
    m "Right? Just come to the palace as you are.{ch10_1_n155}"
    voice "ch10_m_038"
    m "By the way, the potion lasts until midnight, so come today, without fail.{ch10_1_n156}"
    voice "ch10_m_039"
    m "All right. If you don't come, you'll definitely regret it.{ch10_1_n157}"
    $ show_sprites("ルイズ 悲しみ")
    th "…Regret it? What should I do…{ch10_1_t033}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump ch10_2
