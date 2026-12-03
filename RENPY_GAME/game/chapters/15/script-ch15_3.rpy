# ============================================================
# Chapter 15, part 3 — script-ch15_3.rpy
# JA canon scenes 0183-0188 (135 voices); label ch15_3; jump ch15_4; K=161.
# ============================================================

label ch15_3:
    call overlay_screen("宿", "Find the Dragon!{#ch15_3_title}") from _call_overlay_screen_161
    call scene0183_ch15_3
    return

# scene 0183
label scene0183_ch15_3:
    $ fade_fx("flblack", hide=True)
    $ fade_fx("宿 夜", new_music="bgm18", hide=True)
    stop sound
    $ show_sprites("サイト 出 ＲＰＧ服 中央 ポーズＢ 悲しみ")
    th "We know it's not in the mountain, but unless we do something about the dragon, the story won't end…{#ch15_3_001}"
    th "What should we do…{#ch15_3_002}"
    $ show_sprites(None)
    menu:
        "Bring a dragon{#ch15_3_003}":
            $ tndl(60)
            voice "ch15.3_s_001"
            s "Wouldn't it be enough to bring a dragon?{#ch15_3_004}"
            voice "ch15.3_m_001"
            m "From where?{#ch15_3_005}"
            voice "ch15.3_s_002"
            s "Well, I don't know, but…{#ch15_3_006}"
        "Prepare something that looks like a dragon{#ch15_3_007}":
            voice "ch15.3_s_003"
            s "Wouldn't it be enough to prepare 'something' that looks like a dragon?{#ch15_3_008}"
            voice "ch15.3_m_002"
            m "What, 'something that looks like a dragon'?{#ch15_3_009}"
            voice "ch15.3_s_004"
            s "We can figure that out as we go, can't we?{#ch15_3_010}"
        "Lie to Louise{#ch15_3_011}":
            $ tndl(-60)
            voice "ch15.3_s_005"
            s "Wouldn't it be enough to just lie to Louise? 'Found a dragon flying away from this mountain,' or something.{#ch15_3_012}"
            voice "ch15.3_m_003"
            m "Surely Louise won't be convinced unless she sees it with her own eyes.{#ch15_3_013}"
            voice "ch15.3_s_006"
            s "Right, isn't that so…{#ch15_3_014}"
    voice "ch15.3_il_001"
    il "Ahem!{#ch15_3_015}"
    voice "ch15.3_s_007"
    s "What's all this? That deliberate throat-clearing.{#ch15_3_016}"
    voice "ch15.3_il_002"
    il "If there's no good idea, Irukukuu will pitch in!{#ch15_3_017}"
    voice "ch15.3_s_008"
    s "Pitch in? What do you mean, at this late hour, where are you going?{#ch15_3_018}"
    voice "ch15.3_il_003"
    il "To answer Louise's feelings about the dragon!{#ch15_3_019}"
    voice "ch15.3_s_009"
    s "H-Hey!{#ch15_3_020}"
    voice "ch15.3_t_001"
    t "It's fine, leave it to Irukukuu.{#ch15_3_021}"
    voice "ch15.3_s_010"
    s "Well, if Tabitha says so…{#ch15_3_022}"
    voice "ch15.3_m_004"
    m "Then, expecting Irukukuu to do something, shall we each wait in our own rooms?{#ch15_3_023}"
    voice "ch15.3_s_011"
    s "I-Is that okay?{#ch15_3_024}"
    voice "ch15.3_il_004"
    il "Irukukuu will do her best!! Kyui kyui.{#ch15_3_025}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    jump scene0184_ch15_3
# scene 0184
label scene0184_ch15_3:
    $ fade_fx("flblack", hide=True)
    $ fade_fx("宿 夜", new_music="bgm18", hide=True)
    $ show_sprites("サイト 出 ポーズＡ ＲＰＧ服 中央 疑念")
    voice "ch15.3_s_012"
    s "…{#ch15_3_026}"
    voice "ch15.3_s_013"
    s "……{#ch15_3_027}"
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 悲しみ")
    th "Nothing happens{#ch15_3_028}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    th "I guess I'll sleep already…{#ch15_3_029}"
    voice "ch15.3_s_014"
    s "Fwah~.{#ch15_3_030}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    th "No, that's no good. I can't sleep, but… my eyelids… are getting heavy…{#ch15_3_031}"
    stop music fadeout 0.5
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    $ show_sprites("サイト ポーズＡ ＲＰＧ服 中央")
    s "…{#ch15_3_032}"
    s "…{#ch15_3_033}"
    $ fade_fx("flblack", hide=True)
    $ fade_fx("宿 夜", hide=True)
    voice "ch15.3_l_001"
    l "E-Everyone, wake up! The dragon's appeared!{#ch15_3_034}"
    voice "ch15.3_s_015"
    s "…Huh?{#ch15_3_035}"
    voice "ch15.3_s_016"
    s "…A dragon?{#ch15_3_036}"
    $ fade_fx("flblack", hide=True)
    $ fade_fx("宿 夜", new_music="bgm25", hide=True)
    $ show_sprites("サイト 出 ポーズＡ ＲＰＧ服 中央 怒り")
    voice "ch15.3_s_017"
    s "What!? The dragon's appeared!?{#ch15_3_037}"
    voice "ch15.3_s_018"
    s "Q-Quickly, we have to go!{#ch15_3_038}"
    stop sound
    # [SE seb36] PROVISIONAL not ported
    $ fade_fx("flblack", hide=True)
    $ fade_fx("街道 夜", hide=True)
    $ show_sprites("ティファニア 出 ＲＰＧ服 怒り ポーズＢ 左")
    $ show_sprites("サイト 出 ポーズＡ ＲＰＧ服 怒り 右")
    voice "ch15.3_tf_001"
    tf "Saito-san!{#ch15_3_039}"
    th "Tefa, Tabitha, Momon, are all already outside{#ch15_3_040}"
    th "For the time I slept, I've missed out{#ch15_3_041}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15.3_s_019"
    s "H-Hey, is it really a dragon?{#ch15_3_042}"
    $ show_sprites("ティファニア ＲＰＧ服 怒り ポーズＢ 左")
    voice "ch15.3_l_002"
    l "Look, the other direction, not the mountain! Over there! It's flying away!{#ch15_3_043}"
    stop sound
    # [SE seb19] PROVISIONAL not ported
    $ fade_fx("flblack", hide=True)
    th "…{#ch15_3_044}"
    $ fade_fx("flblack", hide=True)
    $ fade_fx("ev47a", type="cg")
    voice "ch15.3_il_005"
    il "Kyui! Kyui! Kyui!{#ch15_3_045}"
    th "Whoa! That's definitely a dragon!{#ch15_3_046}"
    s "…{#ch15_3_047}"
    th "But somehow, I feel like I've seen it somewhere before?{#ch15_3_048}"
    $ dissolve_fx("ev47", type="cg")
    voice "ch15.3_l_003"
    l "Fufufu! The dragon really was there! Not a mistake by the villagers after all!{#ch15_3_049}"
    voice "ch15.3_s_020"
    s "W-Well, that's true…{#ch15_3_050}"
    voice "ch15.3_l_004"
    l "The captain's always right!{#ch15_3_051}"
    voice "ch15.3_l_005"
    l "Come on, get out of this mountain. Heave-ho!{#ch15_3_052}"
    voice "ch15.3_m_005"
    m "What in the world!? What do you mean, throwing stones at that dragon!?{#ch15_3_053}"
    th "Really, seriously!{#ch15_3_054}"
    voice "ch15.3_l_006"
    l "That's me persuading it to flee from this land.{#ch15_3_055}"
    voice "ch15.3_m_006"
    m "…That's persuasion?{#ch15_3_056}"
    voice "ch15.3_l_007"
    l "That's right. I threw stones to tell it this place is dangerous, to go somewhere far away.{#ch15_3_057}"
    $ dissolve_fx("ev47a", type="cg")
    voice "ch15.3_il_006"
    il "Kyui kyui!{#ch15_3_058}"
    $ fade_fx("flblack", hide=True)
    $ fade_fx("ジャングル 夜", hide=True)
    stop sound
    # [SE seb19] PROVISIONAL not ported
    $ show_sprites("ルイズ 出 ポーズＡ ＲＰＧ服 笑い 左")
    $ show_sprites("モンモランシー 出 ポーズＡ 呆れ ＲＰＧ服 右")
    voice "ch15.3_l_008"
    l "Look, it's leaving.{#ch15_3_059}"
    voice "ch15.3_m_007"
    m "Not a stray dog. What were you going to do if it attacked?{#ch15_3_060}"
    voice "ch15.3_l_009"
    l "Dragons are clever creatures. It properly understood.{#ch15_3_061}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 ポーズＡ 呆れ ＲＰＧ服 中央")
    th "I don't really get it, but… the dragon safely appeared, and… is it all settled now…{#ch15_3_062}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    jump scene0185_ch15_3
# scene 0185
label scene0185_ch15_3:
    $ fade_fx("flblack", hide=True)
    $ fade_fx("ジャングル 夜", new_music="bgm23", hide=True)
    $ show_sprites("シルフィード 出 ポーズＡ ＲＰＧ服 笑い 左")
    $ show_sprites("サイト 出 平常 ポーズＡ ＲＰＧ服 右")
    voice "ch15.3_il_007"
    il "Oh~i, everyone.{#ch15_3_063}"
    th "Irukukuu ran over from the direction the dragon left{#ch15_3_064}"
    th "Judging by that, I guess Irukukuu did something with that dragon{#ch15_3_065}"
    th "I don't know what means she used, but…{#ch15_3_066}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch15.3_l_010"
    l "Where were you at such an important time!?{#ch15_3_067}"
    $ show_sprites("シルフィード 出 ＲＰＧ服 ポーズＢ 笑い 右")
    voice "ch15.3_il_008"
    il "Uh, ahahahahaha…{#ch15_3_068}"
    $ show_sprites("ルイズ 出 ＲＰＧ服 怒り ポーズＢ 左")
    voice "ch15.3_l_011"
    l "Irukukuu, don't just laugh, answer properly. This is an order from your captain!{#ch15_3_069}"
    th "Well, even Louise… seeing the dragon, she seems to realize Irukukuu did something{#ch15_3_070}"
    $ show_sprites("シルフィード ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch15.3_il_009"
    il "Let's see… my beloved Onee-sama, say something, whatever it is.{#ch15_3_071}"
    $ show_sprites("タバサ 出 平常 ポーズＡ ＲＰＧ服 左")
    t "…{#ch15_3_072}"
    $ show_sprites("ティファニア 出 ポーズＡ ＲＰＧ服 悲しみ 左")
    voice "ch15.3_tf_002"
    tf "Wait. Irukukuu, what's wrong? Your forehead is turning red.{#ch15_3_073}"
    $ show_sprites("シルフィード 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15.3_il_010"
    il "Huh? Forehead?{#ch15_3_074}"
    $ show_sprites("シルフィード ポーズＡ ＲＰＧ服 悲しみ")
    voice "ch15.3_il_011"
    il "Ah, this is from being hit by a thrown stone. It hurt really badly. …Sniff.{#ch15_3_075}"
    $ show_sprites("タバサ 出 ポーズＡ ＲＰＧ服 怒り 左")
    voice "ch15.3_t_002"
    t "…{#ch15_3_076}"
    $ fade_fx("stage", hide=True)
    $ shake_fx()
    $ fade_fx("stage", hide=True)
    stop sound
    # [SE seb20] PROVISIONAL not ported
    $ show_sprites("シルフィード 怒り ポーズＢ")
    voice "ch15.3_il_012"
    il "Ouch! Onee-sama, why are you hitting me!?{#ch15_3_077}"
    $ show_sprites("サイト 出 ポーズＡ 呆れ ＲＰＧ服 右")
    th "Wait. Wasn't that about the thrown stones… the dragon story…?{#ch15_3_078}"
    $ show_sprites("タバサ 平常 ポーズＡ ＲＰＧ服")
    voice "ch15.3_t_003"
    t "…Don't think too deeply about it.{#ch15_3_079}"
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    th "Right. Irukukuu called the dragon for us. That's fine, isn't it?{#ch15_3_080}"
    $ show_sprites("ルイズ 出 平常 ポーズＡ ＲＰＧ服 左")
    voice "ch15.3_l_012"
    l "Enough already.{#ch15_3_081}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 笑い")
    voice "ch15.3_l_013"
    l "Now I can report that the dragon has left the mountain…{#ch15_3_082}"
    $ show_sprites("モンモランシー 出 ＲＰＧ服 ポーズＢ 笑い 右")
    voice "ch15.3_m_008"
    m "Mission accomplished, then.{#ch15_3_083}"
    $ show_sprites("ルイズ 平常 ＲＰＧ服 ポーズＢ")
    voice "ch15.3_l_014"
    l "No, not yet.{#ch15_3_084}"
    $ show_sprites("モンモランシー ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15.3_m_009"
    m "Huh?{#ch15_3_085}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch15.3_l_015"
    l "Come to think of it, driving it away wouldn't count as helping the dragon. We should properly capture it and protect it.{#ch15_3_086}"
    $ show_sprites("サイト 出 ＲＰＧ服 怒り ポーズＢ 右")
    voice "ch15.3_s_021"
    s "S-Seriously!? That's not what you said before!{#ch15_3_087}"
    $ show_sprites("ルイズ ＲＰＧ服 ポーズＢ 笑い")
    voice "ch15.3_l_016"
    l "That's right!! Our adventure has only just begun!{#ch15_3_088}"
    $ fade_fx("flblack", hide=True)
    voice "ch15.3_s_022"
    s "Spare me, please.{#ch15_3_089}"
    th "Since then, we've overcome many hardships and managed to capture the dragon, but… that's a story for later.{#ch15_3_090}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    jump scene0186_ch15_3
# scene 0186
label scene0186_ch15_3:
    $ fade_fx("flblack", hide=True)
    $ fade_fx("ジャングル 昼", new_music="bgm04", hide=True)
    $ show_sprites("サイト 出 平常 ポーズＡ ＲＰＧ服 中央")
    voice "ch15.3_s_023"
    s "Hmm…?{#ch15_3_091}"
    th "The one over there is… Louise. She's staggering this way, that way, literally wandering around.{#ch15_3_092}"
    voice "ch15.3_s_024"
    s "O~i!{#ch15_3_093}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 出 ＲＰＧ服 怒り ポーズＢ 左")
    $ show_sprites("サイト 出 右")
    $ update_sympathy(10, char_key="louise")
    voice "ch15.3_l_017"
    l "What the! Not Saito! Don't startle me!{#ch15_3_094}"
    voice "ch15.3_s_025"
    s "Startled? I just called out. What are you startled about?{#ch15_3_095}"
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")
    voice "ch15.3_l_018"
    l "Sh-Shut up! It's not like nothing's wrong!{#ch15_3_096}"
    voice "ch15.3_s_026"
    s "…{#ch15_3_097}"
    th "Louise is quite agitated, huh.{#ch15_3_098}"
    th "Well, can't be helped, I guess.{#ch15_3_099}"
    th "Maybe there's a chance the dragon isn't anywhere at all…{#ch15_3_100}"
    voice "ch15.3_s_027"
    s "I was insensitive. Sorry.{#ch15_3_101}"
    $ show_sprites("ルイズ 照れ ポーズＡ ＲＰＧ服")
    voice "ch15.3_l_019"
    l "I-I know if you understand. Hmph!{#ch15_3_102}"
    voice "ch15.3_s_028"
    s "That aside… when receiving a mission, wasn't anything about how to find the dragon told to us by Her Majesty?{#ch15_3_103}"
    voice "ch15.3_l_020"
    l "It must be because we don't know, that we were dispatched, right?{#ch15_3_104}"
    th "Damn… So really no plan, huh…{#ch15_3_105}"
    th "At this rate, we'll end up wandering the mountain for weeks on a wild guess.{#ch15_3_106}"
    th "Anyway, we should head to convince it to give up on investigating the dragon right away…{#ch15_3_107}"
    menu:
        "Is there really a dragon?{#ch15_3_108}":
            voice "ch15.3_s_029"
            s "Is there really a dragon?{#ch15_3_109}"
            voice "ch15.3_l_021"
            l "I said so, didn't I. I'm not doubting Her Majesty's word!{#ch15_3_110}"
            voice "ch15.3_l_022"
            l "Besides, I didn't say it before, but whether there's a dragon or not doesn't matter. I'm just following orders.{#ch15_3_111}"
        "Isn't anyone expecting you?{#ch15_3_112}":
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            voice "ch15.3_s_030"
            s "Isn't anyone expecting you?{#ch15_3_113}"
            voice "ch15.3_l_023"
            l "Mmph! What do you mean by that!{#ch15_3_114}"
            voice "ch15.3_s_031"
            s "Her Majesty gave orders to investigate on the premise that a dragon exists, right?{#ch15_3_115}"
            voice "ch15.3_s_032"
            s "There should be decisive information to make that call, yet I'm only told the story of the villagers who made the request.{#ch15_3_116}"
            voice "ch15.3_s_033"
            s "Isn't something being kept secret from me?{#ch15_3_117}"
            voice "ch15.3_l_024"
            l "I-It can't be! Besides, whether anyone expects me or not doesn't matter!{#ch15_3_118}"
            voice "ch15.3_l_025"
            l "I'm just following Her Majesty's orders!{#ch15_3_120}"
        "I wanted to be appointed to the subjugation squad.{#ch15_3_119}":
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch15.3_s_034"
            s "I wanted to be appointed to the subjugation squad.{#ch15_3_121}"
    th "You sure don't wander days on end like this for no reason…{#ch15_3_122}"
    voice "ch15.3_l_026"
    l "I don't pick and choose missions. I'm just following orders.{#ch15_3_123}"
    voice "ch15.3_s_035"
    s "I understand that, but… is really just wandering with no lead the only way?{#ch15_3_124}"
    voice "ch15.3_l_027"
    l "If there were a lead, I wouldn't have it so hard. There's no mission without hardship! So don't whine!{#ch15_3_125}"
    voice "ch15.3_s_036"
    s "I-I get it.{#ch15_3_126}"
    voice "ch15.3_l_028"
    l "If you understand, go investigate somewhere else!{#ch15_3_127}"
    th "For why is Louise getting so worked up…{#ch15_3_128}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    jump scene0187_ch15_3
# scene 0187
label scene0187_ch15_3:
    $ fade_fx("flblack", hide=True)
    $ fade_fx("ジャングル 昼", new_music="bgmb12", hide=True)
    $ show_sprites("サイト 出 平常 ＲＰＧ服 中央 ポーズＢ")
    th "That reminds me… isn't that Tefa? She seems to be standing around blankly…{#ch15_3_129}"
    th "Tefa. I wonder if something's wrong…{#ch15_3_130}"
    voice "ch15.3_tf_003"
    tf "…{#ch15_3_131}"
    $ show_sprites("ティファニア 出 平常 ポーズＡ ＲＰＧ服 左")
    $ show_sprites("サイト 出 右")
    voice "ch15.3_s_037"
    s "Hello, Tefa.{#ch15_3_132}"
    $ show_sprites("ティファニア 平常 ポーズＢ")
    $ update_sympathy(10, char_key="tiffania")
    voice "ch15.3_tf_004"
    tf "A-Ara, Saito-san. What's wrong?{#ch15_3_133}"
    voice "ch15.3_s_038"
    s "What's wrong, you say… I've been here the whole time. You were staring blankly, what happened?{#ch15_3_134}"
    voice "ch15.3_tf_005"
    tf "I'm sorry. This forest, it reminds me of the forest near my village, you see…{#ch15_3_135}"
    voice "ch15.3_s_039"
    s "The Saxe-Gotha forest?{#ch15_3_136}"
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服")
    voice "ch15.3_tf_006"
    tf "Yes.{#ch15_3_137}"
    menu:
        "I hope I can return to the village someday.{#ch15_3_138}":
            voice "ch15.3_s_040"
            s "I hope I can return to the village someday.{#ch15_3_139}"
            voice "ch15.3_tf_007"
            tf "…I see.{#ch15_3_140}"
        "Shall we go back to the village once in a while?{#ch15_3_141}":
            $ update_sympathy(10, char_key="tiffania")
            $ tndl(-80)
            voice "ch15.3_s_041"
            s "Shall we go back to the village once in a while?{#ch15_3_142}"
            voice "ch15.3_tf_008"
            tf "I can't go back right now. I can't leave Louise-san.{#ch15_3_143}"
            voice "ch15.3_s_042"
            s "I suppose so…{#ch15_3_144}"
        "Wasn't there a similar forest near the Academy?{#ch15_3_145}":
            $ update_sympathy(-10, char_key="tiffania")
            $ tndl(80)
            voice "ch15.3_s_043"
            s "Wasn't there a similar forest near the Academy, too?{#ch15_3_146}"
            voice "ch15.3_tf_009"
            tf "That may be so… but it's not the appearance, the atmosphere here is closer, you know.{#ch15_3_147}"
    th "Atmosphere, huh… Surely that's only something Tefa would know.{#ch15_3_148}"
    voice "ch15.3_tf_010"
    tf "Well, we can't stay lost in memories forever, can we.{#ch15_3_149}"
    voice "ch15.3_tf_011"
    tf "Saito-san, I'll go check this way.{#ch15_3_150}"
    voice "ch15.3_s_044"
    s "Ah.{#ch15_3_151}"
    th "I wonder where I should go…{#ch15_3_152}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    jump scene0188_ch15_3
# scene 0188
label scene0188_ch15_3:
    $ fade_fx("flblack", hide=True)
    $ fade_fx("ジャングル 夜", new_music="bgmb13", hide=True)
    $ show_sprites("サイト 出 ポーズＡ 呆れ ＲＰＧ服 中央")
    th "Phew. I feel like I've walked quite a bit, but… I haven't seen a dragon…{#ch15_3_153}"
    th "Mostly, not finding even footprints, what am I supposed to do?{#ch15_3_154}"
    voice "ch15.3_s_045"
    s "…Hm?{#ch15_3_155}"
    $ show_sprites("シルフィード 出 ＲＰＧ服 中央 ポーズＢ 悲しみ")
    voice "ch15.3_il_013"
    il "I'm hungry. So hungry…{#ch15_3_156}"
    th "Irukukuu. Hungry, it seems, staggering around…{#ch15_3_157}"
    $ show_sprites(None)
    $ show_sprites("シルフィード 出 左")
    $ show_sprites("サイト 出 平常 ポーズＡ ＲＰＧ服 右")
    voice "ch15.3_s_046"
    s "Yo, Irukukuu. Isn't Tabitha with you?{#ch15_3_158}"
    $ show_sprites("シルフィード ポーズＡ ＲＰＧ服 悲しみ")
    $ update_sympathy(10, char_key="sylphid")
    voice "ch15.3_il_014"
    il "Big sis is with Montmorency, you see. Irukukuu was told to act alone. Kyui…{#ch15_3_159}"
    voice "ch15.3_s_047"
    s "You're quite out of it, but are you okay? If a dragon shows up, you wouldn't even be able to run, would you?{#ch15_3_160}"
    voice "ch15.3_il_015"
    il "It's fine. Irukukuu is confident she'll be safe even if she meets a dragon.{#ch15_3_161}"
    th "What confidence is that?{#ch15_3_162}"
    voice "ch15.3_il_016"
    il "Rather than me, Saito, what are you going to do if you meet a dragon?{#ch15_3_163}"
    voice "ch15.3_s_048"
    s "What do you mean?{#ch15_3_164}"
    th "In fact, since I wasn't expecting to meet one, I hadn't thought about how to handle it…{#ch15_3_165}"
    voice "ch15.3_s_049"
    s "Uh~n…{#ch15_3_166}"
    voice "ch15.3_s_050"
    s "I think I'd run away.{#ch15_3_167}"
    menu:
        "Run away{#ch15_3_168}":
            $ show_sprites("サイト ポーズＡ 悲しみ")
            voice "ch15.3_il_017"
            il "Running away is no good. Dragons have a habit of chasing what runs away, you see.{#ch15_3_169}"
            $ show_sprites("シルフィード ＲＰＧ服 怒り ポーズＢ")
            $ update_sympathy(-10, char_key="sylphid")
            $ tndl(80)
            voice "ch15.3_s_051"
            s "Seriously!?{#ch15_3_170}"
            voice "ch15.3_s_052"
            s "I think I'd try talking to it.{#ch15_3_171}"
        "Talk to it{#ch15_3_172}":
            voice "ch15.3_il_018"
            il "Talking is useless. Only a few dragons have high intelligence. Heh.{#ch15_3_173}"
            voice "ch15.3_s_053"
            s "Why are you the one being proud?{#ch15_3_174}"
            voice "ch15.3_s_054"
            s "I think I'd try to make friends.{#ch15_3_175}"
        "Become friends{#ch15_3_176}":
            voice "ch15.3_il_019"
            il "Hmm. First, whether words can even reach, I think that's what matters.{#ch15_3_177}"
            $ show_sprites("シルフィード 呆れ ＲＰＧ服 ポーズＢ")
            $ update_sympathy(10, char_key="sylphid")
            $ tndl(-80)
            voice "ch15.3_s_055"
            s "Ugh. You're a resident of a fantasy world, yet you've got no romance.{#ch15_3_178}"
            voice "ch15.3_s_056"
            s "Oh, right. Aren't Sylphid, Tabitha's familiar, a dragon, or rather a drake?{#ch15_3_179}"
    voice "ch15.3_il_020"
    il "Huh?{#ch15_3_180}"
    voice "ch15.3_s_057"
    s "Isn't she your sister? Have you never seen her?{#ch15_3_181}"
    voice "ch15.3_il_021"
    il "Hmmm… haven't seen her, I guess?{#ch15_3_182}"
    voice "ch15.3_s_058"
    s "Sylphid isn't scary. She's saved me countless times, really.{#ch15_3_183}"
    voice "ch15.3_il_022"
    il "Heh!{#ch15_3_184}"
    voice "ch15.3_s_059"
    s "Why are you looking proud, Irukukuu?{#ch15_3_185}"
    voice "ch15.3_il_023"
    il "Huh!? It's nothing! Ahaha…{#ch15_3_186}"
    voice "ch15.3_il_024"
    il "Well, then, I'm off. Saito, good luck too! Kyui kyui!{#ch15_3_187}"
    voice "ch15.3_s_060"
    s "W-Wait! …Hey, she's gone.{#ch15_3_188}"
    th "Is she really okay?{#ch15_3_189}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    jump ch15_4
