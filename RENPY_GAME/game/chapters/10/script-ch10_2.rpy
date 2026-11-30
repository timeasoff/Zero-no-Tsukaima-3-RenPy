# RENPY_GAME/game/chapters/10/script-ch10_2.rpy
# Part 10_2: canonical JA source chapter_10_scenes0112-0125.txt lines 639-1304
# (scenes 0116-0120 up to `-> next scene 121`; 118 voices). EN base written from JA.
# JA/RU pairs live in tl/. Overlay K=116..120. End of part: jump ch10_3 (STUB).
# PROVISIONAL by AGENTS 6: sprite tags from source SET tokens (tagname +
# true flags except 出/消去/左/右/中/中央); symbolic BGM/SE names, no invented tK.
# 【移動】 targets are real labels defined in part 10_3 (PROVISIONAL names).

label ch10_2:
label scene0116_ch10_2:
    call overlay_screen("title", "Even Without Magic…{ch10_2_s01}") from _call_overlay_screen_116
    $ fade_fx("flblack", new_music="bgm18")
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    th "I did make it to the palace after all, but… do I really look like I'm wearing a dress?{t001}"
    th "What should I do…{t002}"
    th "I wonder if the guard over there will simply let me through…{t003}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch10.2_l_001"
    l "U-um…{n001}"
    voice "ch10.2_ga_001"
    ga "What do you want!{n002}"
    voice "ch10.2_l_002"
    l "I-um… I'd like to attend the ball…{n003}"
    voice "ch10.2_ga_002"
    ga "Hmm? Dressed like that?{n004}"
    $ show_sprites("ルイズ 怒り")
    voice "ch10.2_l_003"
    l "…!?{n005}"
    th "I-I've been tricked after all!{t004}"
    $ show_sprites("ルイズ ポーズＡ")
    th "Oh! That witch! The next time I see her…!{t005}"
    voice "ch10.2_gb_001"
    gb "Hey, wait! This girl is…{n006}"
    voice "ch10.2_ga_003"
    ga "Ah.{n007}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch10.2_l_004"
    l "E-excuse me. I'm going home.{n008}"
    voice "ch10.2_ga_004"
    ga "W-wait!{n009}"
    th "W-what should I do? They'll take me for a suspicious person and arrest me…{t006}"
    voice "ch10.2_l_005"
    l "U-um…{n010}"
    voice "ch10.2_ga_005"
    ga "Sorry. Your dress was so wonderful I didn't take you for an ordinary guest…{n011}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10.2_l_006"
    l "R-really?{n012}"
    voice "ch10.2_ga_006"
    ga "But the ball doesn't start for a while yet. Why not look around here for a bit?{n013}"
    voice "ch10.2_gb_002"
    gb "It's open to the public today. I thought it a good chance…{n014}"
    voice "ch10.2_l_007"
    l "…I suppose so.{n015}"
    $ show_sprites("ルイズ ポーズＡ")
    th "I was so embarrassed I came here without meeting anyone on the way…{t007}"
    th "It seems it really does look as though I'm wearing a dress.{t008}"
    $ show_sprites("ルイズ 笑い")
    th "Then I want to show it to everyone else too.{t009}"
    th "Besides, as this guard said, a chance like this won't come again — I'll look around the palace.{t010}"
    th "Now, where should I go…?{t011}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    # S3: the map is a side trip to one of scenes 0122-0125 (part 10_3).
    # The flag is consumed by the scene boundaries in ch10_3 so the chosen
    # scene plays once as a side trip and is skipped on the continuation.
    $ ch10_move_state = None
    $ sprite_choice([
        {"text": "Corridor{c01}", "target": "corridor_ch10_3"},
        {"text": "Ballroom{c02}", "target": "dance_hall_ch10_3"},
        {"text": "Antechamber{c03}", "target": "waiting_room_ch10_3"},
        {"text": "Ballroom{c04}", "target": "dance_hall_2_ch10_3"},
    ])
label scene0117_ch10_2:
    call overlay_screen("title", "Even Without Magic…{ch10_2_s02}") from _call_overlay_screen_117
    $ fade_fx("flblack", new_music="bgma17")
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    th "Huh…?{t012}"
    th "I thought the ballroom was just around that corner…{t013}"
    $ show_sprites("ルイズ 悲しみ")
    th "Mmm, it's not here…{t014}"
    voice "ch10.2_l_008"
    l "……{n016}"
    $ show_sprites("ルイズ ポーズＢ")
    th "Could I be… lost?{t015}"
    th "This is bad. The ball should be starting about now.{t016}"
    $ show_sprites("ルイズ 悲しみ")
    th "I came all this way, and it'll end with me doing nothing…!{t017}"
    th "Ah, what should I do?{t018}"
    $ choice_result = None
    menu:
        "Walk around.{c05}":
            $ choice_result = "c1"
        "Look for someone.{c06}":
            $ choice_result = "c2"
        "Give up.{c07}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("ルイズ 平常 ポーズＢ")
        th "In any case, let me walk around.{t019}"
        th "Eventually I'm sure to reach the ballroom.{t020}"
        $ fade_fx("flblack")
        th "　・　・　・{t021}"
        $ fade_fx("flblack")
        $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
        voice "ch10.2_l_009"
        l "……{n017}"
        $ show_sprites("ルイズ ポーズＢ")
        th "Is this… the same place again?{t022}"
        $ show_sprites("ルイズ 悲しみ")
        th "W-what now? At this rate only time will pass.{t023}"
        jump sel_join_0117_ch10_2
    elif choice_result == "c2":
        $ show_sprites("ルイズ 平常 ポーズＢ")
        th "I could just find someone and follow them, couldn't I?{t024}"
        th "Everyone's heading for the ballroom.{t025}"
        $ fade_fx("flblack")
        th "　・　・　・{t026}"
        $ fade_fx("flblack")
        $ show_sprites("ルイズ ポーズＡ 貴族服 悲しみ")
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        th "There's no one…{t027}"
        th "Have they all gone to the ballroom already…?{t028}"
        th "W-what should I do…{t029}"
        jump sel_join_0117_ch10_2
    else:
        $ show_sprites("ルイズ ポーズＢ 悲しみ")
        $ update_sympathy(-5, char_key="louise")
        $ tndl(-60)
        th "I suppose I have no choice but to give up…{t030}"
label sel_join_0117_ch10_2:
    $ show_sprites(None)
    $ show_sprites("モンモランシー 平常 ポーズＡ 貴族服")
    $ show_sprites("ルイズ")
    voice "ch10.2_m_001"
    m "Oh, Louise.{n018}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch10.2_l_010"
    l "Hm? You're… the witch.{n019}"
    th "Thank goodness. I'm saved.{t031}"
    $ show_sprites("モンモランシー ポーズＢ")
    voice "ch10.2_m_002"
    m "So you came.{n020}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10.2_l_011"
    l "Y-yes. I had nothing better to do.{n021}"
    $ show_sprites("モンモランシー ポーズＡ")
    voice "ch10.2_m_003"
    m "So what are you doing in a place like this? The ball has already started, you know.{n022}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch10.2_l_012"
    l "I-I see…{n023}"
    $ show_sprites("モンモランシー 悲しみ")
    voice "ch10.2_m_004"
    m "Were you… lost?{n024}"
    $ show_sprites("ルイズ 怒り")
    voice "ch10.2_l_013"
    l "Of course not!{n025}"
    $ show_sprites("モンモランシー 疑念")
    voice "ch10.2_m_005"
    m "……{n026}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10.2_l_014"
    l "W-what!{n027}"
    $ show_sprites("モンモランシー 平常")
    voice "ch10.2_m_006"
    m "Well, that's fine.{n028}"
    voice "ch10.2_m_007"
    m "I'm on my way to the ballroom too. Let's go together.{n029}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch10.2_l_015"
    l "…Y-yes, let's.{n030}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump scene0118_ch10_2
label scene0118_ch10_2:
    call overlay_screen("title", "Even Without Magic…{ch10_2_s03}") from _call_overlay_screen_118
    $ fade_fx("flblack", new_music="bgma10")
    $ show_sprites("ルイズ ポーズＡ 貴族服 悲しみ")
    th "Phew… we're here at last.{t032}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    th "Amazing. So many dressed-up people are dancing.{t033}"
    $ show_sprites("ルイズ 笑い")
    th "The music is lovely too… so this is a ball!{t034}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    th "But… I feel a bit intimidated. The magic makes my dress look splendid, doesn't it? …Will it be all right?{t035}"
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites("モンモランシー 平常 ポーズＡ 貴族服")
    voice "ch10.2_m_008"
    m "Louise, the one dancing over there is Prince Saito.{n031}"
    $ fade_fx("flblack")
    $ fade_fx("EV42", type="cg")
    s "……{n032}"
    th "Ah… he really is wonderful.{t036}"
    th "My heart is starting to race.{t037}"
    $ fade_fx("flblack")
    $ show_sprites("ルイズ 照れ")
    $ show_sprites("モンモランシー ポーズＢ 笑い")
    voice "ch10.2_m_009"
    m "Let me give you a piece of advice. Call him a 'dog' and you'll get his attention.{n033}"
    voice "ch10.2_l_016"
    l "A dog!? I could never say that to the Prince!{n034}"
    $ show_sprites("ルイズ 悲しみ")
    voice "ch10.2_l_017"
    l "Besides, aren't you being awfully familiar with the Prince?{n035}"
    th "Maybe they're close…{t038}"
    $ show_sprites("モンモランシー 平常 ポーズＡ")
    voice "ch10.2_m_010"
    m "Heh, there's no need to be jealous. I have no interest in His Highness at all.{n036}"
    $ show_sprites("ルイズ 照れ")
    voice "ch10.2_l_018"
    l "Jealous!? But…! I'm just a country girl — he'd never look at me…{n037}"
    voice "ch10.2_m_011"
    m "Don't think about it so formally.{n038}"
    voice "ch10.2_m_012"
    m "His Highness's dance partner has opened up. Go on, go to him.{n039}"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch10.2_l_019"
    l "No… b-but… um…{n040}"
    $ show_sprites(None)
    $ show_sprites("ティファニア ポーズＡ 笑い 貴族服")
    $ show_sprites("サイト 平常 ポーズＡ 貴族服")
    voice "ch10.2_tf_001"
    tf "Prince Saito, will you dance with me next?{n041}"
    $ show_sprites(None)
    $ show_sprites("シエスタ ポーズＡ 怒り 貴族服")
    voice "ch10.2_si_001"
    si "Your Highness! U-um, with me…!{n042}"
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites("モンモランシー 悲しみ")
    voice "ch10.2_m_013"
    m "My, you dawdled and got beaten to it.{n043}"
    $ show_sprites("ルイズ 怒り")
    voice "ch10.2_l_020"
    l "That's Stepsister Tiffania and Stepmother Siesta!{n044}"
    voice "ch10.2_l_021"
    l "Forgetting their place, throwing themselves at the Prince…!{n045}"
    voice "ch10.2_l_022"
    l "Hmph! Surely he won't pay them any attention.{n046}"
    $ show_sprites(None)
    $ show_sprites("ティファニア")
    $ show_sprites("サイト")
    voice "ch10.2_tf_002"
    tf "Prince Saito.{n047}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 笑い")
    voice "ch10.2_si_002"
    si "Aah, Your Highness.{n048}"
    voice "ch10.2_s_001"
    s "O-oh my!{n049}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 疑念")
    $ show_sprites("モンモランシー 疑念")
    voice "ch10.2_m_014"
    m "Far from ignoring them, he's got his face buried in their chests.{n050}"
    voice "ch10.2_l_023"
    l "……{n051}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    th "W-what is this! I thought the Prince was far more dignified than this!{t039}"
    $ show_sprites(None)
    $ show_sprites("シルフィード 平常 ポーズＢ 貴族服")
    voice "ch10.2_il_001"
    il "…Huh? Louise.{n052}"
    $ show_sprites("ルイズ 平常")
    th "Ah, Stepsister Irukukuu… still eating, I see.{t040}"
    voice "ch10.2_l_024"
    l "Stepsister, don't you need to go?{n053}"
    $ show_sprites("シルフィード 悲しみ")
    voice "ch10.2_il_002"
    il "…Where to?{n054}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10.2_l_025"
    l "You came here to find a wonderful gentleman, didn't you?{n055}"
    $ show_sprites("シルフィード 平常")
    voice "ch10.2_il_003"
    il "Mmm, right now it's meat.{n056}"
    $ show_sprites("シルフィード ポーズＡ 笑い")
    voice "ch10.2_il_004"
    il "You can't have a wonderful romance without eating first. Kyuu kyuu.{n057}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch10.2_l_026"
    l "I-I see…{n058}"
    $ show_sprites(None)
    $ show_sprites("モンモランシー 平常 ポーズＡ")
    voice "ch10.2_m_015"
    m "See, Louise? Mother has become His Highness's dance partner.{n059}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 照れ ポーズＢ")
    $ show_sprites("サイト 照れ ポーズＢ")
    voice "ch10.2_si_003"
    si "Your Highness… how wonderful.{n060}"
    voice "ch10.2_s_002"
    s "I-is that so. Ha ha ha…{n061}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 怒り")
    voice "ch10.2_l_027"
    l "Wha—! Th-that's not dancing, that's just embracing!!{n062}"
    $ show_sprites(None)
    $ show_sprites("シエスタ ポーズＡ")
    $ show_sprites("サイト")
    voice "ch10.2_si_004"
    si "Your Highness… I… for a long time…{n063}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch10.2_s_003"
    s "You were Siesta, were you? U-um, you've been pressing against me… could you move a little further away?{n064}"
    voice "ch10.2_si_005"
    si "Huh? What's pressing against you?{n065}"
    voice "ch10.2_s_004"
    s "N-no, it's… your chest…{n066}"
    $ show_sprites("シエスタ ポーズＢ")
    voice "ch10.2_si_006"
    si "Oh, stop it. Are you that conscious of my chest?{n067}"
    $ show_sprites("サイト 照れ")
    voice "ch10.2_s_005"
    s "N-no, ha ha ha ha!{n068}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 怒り ポーズＢ")
    $ show_sprites("モンモランシー ポーズＢ 疑念")
    voice "ch10.2_m_016"
    m "Oh dear, his nose is practically growing.{n069}"
    voice "ch10.2_l_028"
    l "L-like that, he's a dog in heat!{n070}"
    $ choice_result = None
    menu:
        "Stupid dog!!{c08}":
            $ choice_result = "c1"
        "Kick his shameless side!{c09}":
            $ choice_result = "c2"
        "Stupid familiar!{c10}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites(None)
        $ show_sprites("ルイズ ポーズＡ 怒り")
        voice "ch10.2_l_029"
        l "S-stupid dog!!{n071}"
        $ show_sprites("ルイズ 平常")
        th "Huh? …Something about the way I said that feels familiar…{t041}"
        jump sel_join_0118_ch10_2
    elif choice_result == "c2":
        $ show_sprites(None)
        $ show_sprites("ルイズ ポーズＡ 怒り")
        $ update_sympathy(-10, char_key="louise")
        $ tndl(-80)
        th "I'll kick him for being so shameless!{t042}"
        $ show_sprites("ルイズ 呆れ")
        th "M-me… why am I thinking such vulgar things…!{t043}"
        jump sel_join_0118_ch10_2
    else:
        $ show_sprites(None)
        $ show_sprites("ルイズ ポーズＡ 怒り")
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        th "Th-this stupid familiar!!{t044}"
        $ show_sprites("ルイズ 悲しみ")
        th "Huh? …Familiar?{t045}"
        th "What's a familiar…?{t046}"
        voice "ch10.2_l_030"
        l "……{n072}"
        $ show_sprites("ルイズ ポーズＢ 悲しみ")
        th "Now that I think about it, it's strange. I feel as if I was close to the Prince.{t047}"
        th "…What is this feeling?{t048}"
        $ show_sprites("ルイズ ポーズＡ")
        th "I don't understand my own feelings, but…{t049}"
        th "When I see the Prince, my heart really does skip a beat…{t050}"
label sel_join_0118_ch10_2:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump scene0119_ch10_2
label scene0119_ch10_2:
    call overlay_screen("title", "Even Without Magic…{ch10_2_s04}") from _call_overlay_screen_119
    $ fade_fx("flblack", new_music="bgmb07")
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    th "Now he's dancing with Stepsister Tiffania…!{t051}"
    $ show_sprites(None)
    $ show_sprites("ティファニア 平常 ポーズＡ 貴族服")
    $ show_sprites("サイト ポーズＡ 貴族服 悲しみ")
    voice "ch10.2_s_006"
    s "Oh!{n073}"
    $ show_sprites("ティファニア ポーズＢ 悲しみ")
    voice "ch10.2_tf_003"
    tf "Ah, I'm sorry, Your Highness. I stepped on your foot…{n074}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch10.2_s_007"
    s "No, don't worry about it. More than that… amazing.{n075}"
    voice "ch10.2_tf_004"
    tf "Huh? What's amazing?{n076}"
    $ show_sprites("サイト 照れ")
    voice "ch10.2_s_008"
    s "Eh? No… ha ha ha ha!{n077}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 怒り ポーズＢ")
    $ show_sprites("モンモランシー 平常 ポーズＡ 貴族服")
    th "He's ogling Stepsister Tiffania's big chest!{t052}"
    voice "ch10.2_l_031"
    l "Grrrr!{n078}"
    $ show_sprites("モンモランシー ポーズＢ")
    voice "ch10.2_m_017"
    m "All men like big chests. It's not just His Highness, so don't be so angry.{n079}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch10.2_l_032"
    l "S-so you like big ones…? Small ones are fine too!{n080}"
    $ show_sprites("モンモランシー 笑い")
    voice "ch10.2_m_018"
    m "True, small ones are fine too. There may even be someone who specifically likes small ones…{n081}"
    $ show_sprites("モンモランシー ポーズＡ 呆れ")
    voice "ch10.2_m_019"
    m "But someone who likes big ones won't be satisfied with small ones.{n082}"
    voice "ch10.2_m_020"
    m "Because the big covers the small, but the small doesn't cover the big.{n083}"
    $ show_sprites("ルイズ 呆れ ポーズＢ")
    voice "ch10.2_l_033"
    l "…Wha—!?{n084}"
    $ show_sprites("モンモランシー 平常")
    voice "ch10.2_m_021"
    m "A big box can hold all sorts of things, but a small one holds nothing, doesn't it?{n085}"
    $ show_sprites("ルイズ 怒り")
    voice "ch10.2_l_034"
    l "A box and a chest are different things!{n086}"
    $ show_sprites("モンモランシー 笑い")
    voice "ch10.2_m_022"
    m "True. But to His Highness they may be the same. Heh heh.{n087}"
    $ show_sprites(None)
    $ show_sprites("ティファニア 平常 ポーズＢ")
    $ show_sprites("シエスタ 平常 ポーズＡ 貴族服")
    voice "ch10.2_si_007"
    si "Your Highness, dance with me again.{n088}"
    $ show_sprites("ティファニア 悲しみ")
    voice "ch10.2_tf_005"
    tf "Stepmother, the song isn't over yet…{n089}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch10.2_s_009"
    s "Hey, you two, don't press against me so hard. Ah, ha ha ha.{n090}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 怒り")
    $ show_sprites("モンモランシー")
    th "He's grinning again… I thought he was far more wonderful than this!{t053}"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch10.2_l_035"
    l "S-sure enough, just like the box, he seems to like the bigger ones…!{n091}"
    th "Why am I getting so irritable?!{t054}"
    $ show_sprites("モンモランシー 平常")
    voice "ch10.2_m_023"
    m "Don't make that face, calm down, all right? His Highness likes small ones too…{n092}"
    $ show_sprites("ルイズ ポーズＡ")
    th "Forget the Prince! That man is the enemy of small-chested girls!!{t055}"
    $ fade_fx("flblack")
    th "　・　・　・{t056}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump scene0120_ch10_2
label scene0120_ch10_2:
    call overlay_screen("title", "Even Without Magic…{ch10_2_s05}") from _call_overlay_screen_120
    $ fade_fx("flblack", new_music="bgm28")
    $ show_sprites("ルイズ ポーズＡ 怒り 貴族服")
    $ show_sprites("モンモランシー ポーズＢ 貴族服 悲しみ")
    voice "ch10.2_l_036"
    l "I'm going to give him a piece of my mind!{n093}"
    $ show_sprites("モンモランシー 怒り")
    voice "ch10.2_m_024"
    m "Wait, there's a plan. Calm down!{n094}"
    $ show_sprites("ルイズ 呆れ")
    th "A plan? What is she talking about?{t057}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch10.2_l_037"
    l "I won't wait! I'm going to the Prince!{n095}"
    $ show_sprites(None)
    voice "ch10.2_nb_001"
    nb "What's with that girl's dress…!?{n096}"
    $ show_sprites("ルイズ ポーズＡ 笑い")
    th "The magic seems to be working. Everyone is looking at my dress.{t058}"
    $ show_sprites("ルイズ 怒り")
    th "They must see me as a proper noble. I'll speak with noble dignity!{t059}"
    $ show_sprites(None)
    $ show_sprites("シエスタ ポーズＡ 呆れ 貴族服")
    voice "ch10.2_si_008"
    si "Louise, so you did come after all.{n097}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch10.2_l_038"
    l "Stepmother, keep quiet for a moment!{n098}"
    $ show_sprites(None)
    $ show_sprites("ルイズ")
    $ show_sprites("サイト ポーズＡ 貴族服 悲しみ")
    voice "ch10.2_s_010"
    s "Ah, L-Louise!? W-what are you doing here?{n099}"
    th "What is it? This oddly familiar feeling! It's creepy! It really irritates me!{t060}"
    $ fade_fx("flblack")
    $ fade_fx("ev40", type="cg")
    stop sound
    play sound seb24  # PROVISIONAL: JA SE seb24
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    voice "ch10.2_l_039"
    l "Y-you stupid dog! I don't want to dance with you!{n100}"
    voice "ch10.2_s_011"
    s "Wha—? St-stupid dog!?{n101}"
    $ dissolve_fx("ev40a", type="cg")
    voice "ch10.2_l_040"
    l "What Prince?! You're just a lecherous dog who likes big chests!{n102}"
    $ dissolve_fx("ev40b", type="cg")
    voice "ch10.2_s_012"
    s "…Ugh.{n103}"
    $ dissolve_fx("ev40a", type="cg")
    voice "ch10.2_l_041"
    l "I've admired you for so long…!{n104}"
    voice "ch10.2_l_042"
    l "Don't make that pathetic grin!{n105}"
    voice "ch10.2_l_043"
    l "G-give me back the Prince I liked!!{n106}"
    $ dissolve_fx("ev40", type="cg")
    voice "ch10.2_s_013"
    s "……{n107}"
    voice "ch10.2_s_014"
    s "Louise, is that all you have to say?{n108}"
    voice "ch10.2_l_044"
    l "W-what? Do you have a complaint?{n109}"
    voice "ch10.2_s_015"
    s "No, I thought maybe this was some kind of punishment…{n110}"
    voice "ch10.2_l_045"
    l "Punishment?{n111}"
    $ fade_fx("flblack")
    $ show_sprites("モンモランシー 怒り ポーズＢ")
    $ show_sprites("サイト 呆れ")
    voice "ch10.2_m_025"
    m "Honestly, Prince! You must remember the plan properly.{n112}"
    voice "ch10.2_m_026"
    m "………{n113}"
    voice "ch10.2_s_016"
    s "………{n114}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch10.2_s_017"
    s "Eh? Seriously?{n115}"
    th "What's this? They're discussing something. Are they talking about my punishment?{t061}"
    $ fade_fx("flblack")
    $ dissolve_fx("ev42", type="cg")
    voice "ch10.2_s_018"
    s "Ahem. I'll become the prince you want me to be.{n116}"
    voice "ch10.2_l_046"
    l "…Eh!? W-what are you saying!?{n117}"
    voice "ch10.2_s_019"
    s "I mean it. I'll become a prince only for you. Let me show you — will you dance with me?{n118}"
    voice "ch10.2_l_047"
    l "E-eh!? S-such a thing…!{n119}"
    th "W-what's going on? I said all those rude things to him…!{t062}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump ch10_3
