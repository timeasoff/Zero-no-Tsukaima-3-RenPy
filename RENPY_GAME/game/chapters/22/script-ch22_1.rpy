# ============================================================
# Chapter 22 — script-ch22_1.rpy (single part, 69 voices)
# JA canon: chapter_22_scenes0262-0266.txt, scenes 0262+0263+0264+0265+0266 = 18+48+2+1+0 = 69 voices.
# label ch22; menu in 0263 with exact sympathy per events_full; END -> return PROVISIONAL.
# [MOVIE movie(3)] not ported; [COFFEE] -> $ pause(1.0). Symbolic assets PROVISIONAL.
# ============================================================

label ch22:

    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb27"
    $ fade_fx("ev00", type="cg")
    th "After all that, we somehow managed to finish the book.{#ch22_t001}"
    th "But……{#ch22_t002}"
    voice "ch22_l_001"
    l "‥‥‥‥。{#ch22_001}"
    th "Louise still showed no sign of waking. She just kept sleeping.{#ch22_t003}"
    th "Was Rivel telling the truth? Louise didn't look any better at all……{#ch22_t004}"
    th "Come to think of it, did that commotion really happen right when we arrived? It feels like something is going on……{#ch22_t005}"
    voice "ch22_l_002"
    l "Mm……{#ch22_002}"
    voice "ch22_l_003"
    l "……Sai……to……{#ch22_003}"
    voice "ch22_s_001"
    s "……Hang in there, Louise. I'll bring you back to yourself, I promise.{#ch22_004}"
    stop music fadeout 0.5
    stop sound
    play sound "seb12"
    stop sound
    play sound "seb13"
    voice "ch22_riv_001"
    riv "Excuse me.{#ch22_005}"
    play music "bgmb18"
    $ fade_fx("flblack")
    $ show_sprites("サイト 基本服 平常 ポーズＡ 呆れ 左")
    $ show_sprites("リーヴル 基本服 ポーズＡ 悲しみ 右")
    voice "ch22_s_002"
    s "Rivel……{#ch22_006}"
    voice "ch22_riv_002"
    riv "I came to check on Louise…… but there seems to be little change.{#ch22_007}"
    voice "ch22_s_003"
    s "Are you telling the truth? We finished a whole book, and yet……{#ch22_008}"
    $ show_sprites("サイト 怒り")
    voice "ch22_s_004"
    s "Far from waking up, nothing has changed! What's going on!?{#ch22_009}"
    $ show_sprites("リーヴル 呆れ")
    voice "ch22_riv_003"
    riv "The power we recovered this time was only a trace.{#ch22_010}"
    $ show_sprites(None)
    $ show_sprites("テクスト 基本服 ポーズＡ 悲しみ 右")
    voice "ch22_tex_001"
    tex "Just because one piece of a puzzle falls into place, can you see the whole picture? That's how it is.{#ch22_011}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch22_s_005"
    s "……Really, if I do as you say, I can bring Louise back, can't I?{#ch22_012}"
    $ show_sprites(None)
    $ show_sprites("リーヴル 出 右")
    voice "ch22_riv_004"
    riv "If you want that answer, we must go through more books.{#ch22_013}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch22_s_006"
    s "What?{#ch22_014}"
    $ show_sprites("リーヴル 平常")
    voice "ch22_riv_005"
    riv "A new book is ready. When you're prepared, come to the first floor as yesterday.{#ch22_015}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch22_s_007"
    s "Ah—wait, Rivel!{#ch22_016}"
    $ show_sprites("リーヴル 悲しみ")
    voice "ch22_riv_006"
    riv "‥‥‥‥。{#ch22_017}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 ポーズＡ 中央")
    voice "ch22_s_008"
    s "Damn it!{#ch22_018}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb24"
    $ show_sprites("キュルケ 基本服 平常 ポーズＡ 左")
    $ show_sprites("シルフィード 基本服 平常 ポーズＡ 右")
    voice "ch22_k_001"
    k "My, what's wrong, darling? Shouting so loud.{#ch22_019}"
    voice "ch22_il_001"
    il "If it's loud voices, Irukukuu can match you! Ru~rararara~♪{#ch22_020}"
    stop sound
    play sound "seb20"
    $ shake_fx()
    $ show_sprites("キュルケ hide")
    $ show_sprites("タバサ 基本服 ポーズＡ 怒り 左")
    voice "ch22_t_001"
    t "Silence.{#ch22_021}"
    $ show_sprites("シルフィード ポーズＢ 悲しみ")
    voice "ch22_il_002"
    il "Ugh, I was singing so nicely!{#ch22_022}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 基本服 ポーズＡ 中央 悲しみ")
    voice "ch22_si_001"
    si "Is something wrong with Miss Vallière!?{#ch22_023}"
    $ show_sprites(None)
    $ show_sprites("シエスタ 出 左")
    $ show_sprites("サイト 基本服 ポーズＡ 悲しみ 右")
    voice "ch22_s_009"
    s "It's fine. Louise is unchanged. She hasn't gotten worse…… but she hasn't gotten better either.{#ch22_024}"
    $ show_sprites("シエスタ ポーズＢ")
    voice "ch22_si_002"
    si "I see……{#ch22_025}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("タバサ 出 平常 左")
    voice "ch22_t_002"
    t "I passed Rivel just now.{#ch22_026}"
    $ show_sprites("タバサ hide")
    $ show_sprites("キュルケ 出 左")
    voice "ch22_k_002"
    k "Yes. As we passed, she said the next book was ready.{#ch22_027}"
    voice "ch22_s_010"
    s "Ah, she did say that.{#ch22_028}"
    $ show_sprites("キュルケ hide")
    $ show_sprites("シエスタ 出 ポーズＡ 呆れ 左")
    voice "ch22_si_003"
    si "But, Rivel…… Did she say from the start that we'd need several books?{#ch22_029}"
    $ show_sprites("サイト 呆れ")
    voice "ch22_s_011"
    s "‥‥‥‥。{#ch22_030}"
    th "Siesta is right. If we had to finish several books, she should have said so from the start.{#ch22_t006}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("キュルケ 出 ポーズＢ 悲しみ 左")
    voice "ch22_k_003"
    k "What's wrong? You suddenly went quiet, darling. Are you feeling ill?{#ch22_031}"
    $ show_sprites("キュルケ hide")
    $ show_sprites("シエスタ 出 怒り ポーズＢ 左")
    voice "ch22_si_004"
    si "Huh? Are you ill? That won't do, Saito-san! Lie down in bed at once!{#ch22_032}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch22_s_012"
    s "A-ah, no, I'm not ill. It's just……{#ch22_033}"
    menu:
        "I'm overthinking it{#ch22_c001}":
            $ show_sprites("サイト 呆れ")
            voice "ch22_s_013"
            s "Am I overthinking it? I feel like I'm dancing in someone's palm.{#ch22_034}"
            $ show_sprites("シエスタ ポーズＢ 悲しみ")
            $ update_sympathy(10, char_key="siesta")
            $ tndl(-80)
            voice "ch22_si_005"
            si "Who do you mean?{#ch22_035}"
            voice "ch22_s_014"
            s "‥‥‥‥。{#ch22_036}"
            $ show_sprites("シエスタ hide")
            $ show_sprites("キュルケ 出 呆れ 左")
            voice "ch22_k_004"
            k "Rivel, surely?{#ch22_037}"
            $ show_sprites("サイト 怒り")
            voice "ch22_s_015"
            s "‥‥‥‥。{#ch22_038}"
            $ show_sprites("キュルケ hide")
            $ show_sprites("タバサ 出 平常 左")
            $ update_sympathy(10, char_key="tabitha")
            voice "ch22_t_003"
            t "There's no proof, though.{#ch22_039}"
            jump ch22_0263_join
        "Can we trust her?{#ch22_c002}":
            $ show_sprites("サイト 呆れ")
            voice "ch22_s_016"
            s "About Rivel…… Can we really trust her?{#ch22_040}"
            $ show_sprites("シエスタ ポーズＢ 悲しみ")
            voice "ch22_si_006"
            si "But we have no other leads……{#ch22_041}"
            $ show_sprites("サイト ポーズＢ 悲しみ")
            voice "ch22_s_017"
            s "Right. That's right, but…… something just doesn't sit right with me.{#ch22_042}"
            $ show_sprites("シエスタ hide")
            $ show_sprites("キュルケ 出 ポーズＢ 悲しみ 左")
            voice "ch22_k_005"
            k "Darling, there's something I've been wondering about……{#ch22_043}"
            $ show_sprites("サイト ポーズＡ")
            voice "ch22_s_018"
            s "Anything. Tell me.{#ch22_044}"
            jump ch22_0263_join
        "I'm tired{#ch22_c003}":
            $ show_sprites("サイト 呆れ")
            voice "ch22_s_019"
            s "I guess I'm just tired from doing strange things inside a book. That's why I'm thinking odd thoughts.{#ch22_045}"
            $ show_sprites("シエスタ ポーズＢ 悲しみ")
            $ update_sympathy(-10, char_key="siesta")
            $ tndl(80)
            voice "ch22_si_007"
            si "Odd thoughts?{#ch22_046}"
            $ show_sprites("シエスタ hide")
            $ show_sprites("キュルケ 出 ポーズＢ 悲しみ 左")
            voice "ch22_k_006"
            k "It's about Rivel, isn't it?{#ch22_047}"
            $ show_sprites("サイト 怒り ポーズＢ")
            voice "ch22_s_020"
            s "H-how did you know!?{#ch22_048}"
            $ show_sprites("キュルケ 照れ")
            voice "ch22_k_007"
            k "Heh. I can see right through what you're thinking, darling.{#ch22_049}"
            $ show_sprites("キュルケ 平常 ポーズＡ")
            voice "ch22_k_008"
            k "When you and Louise first came to this library, it was because of the ghost trouble, wasn't it?{#ch22_050}"
            $ show_sprites(None)
            $ show_sprites("タバサ 出 中央 疑念")
            voice "ch22_t_004"
            t "‥‥‥‥。{#ch22_051}"
            $ show_sprites("タバサ hide")
            $ show_sprites("キュルケ 出 ポーズＢ 悲しみ 左")
            $ show_sprites("サイト 出 右")
            voice "ch22_k_009"
            k "Ah, it's fine, Tabitha. I'm not going to tell a scary story, so you don't have to cover your ears.{#ch22_052}"
            $ show_sprites("サイト ポーズＡ 呆れ")
            voice "ch22_s_021"
            s "Right. Rivel went to ask the princess to solve the ghost trouble, and that's why Louise and I came.{#ch22_053}"
            $ show_sprites("キュルケ ポーズＡ 呆れ")
            voice "ch22_k_010"
            k "But we've only been here a short while, and I haven't sensed even a trace of a ghost. Isn't that strange for a big commotion?{#ch22_054}"
            $ show_sprites("サイト ポーズＢ")
            voice "ch22_s_022"
            s "So the ghost trouble was a lie?{#ch22_055}"
            $ show_sprites("キュルケ ポーズＢ 悲しみ")
            voice "ch22_k_011"
            k "I can't say that for sure. Ghosts might really appear. It's just……{#ch22_056}"
            $ show_sprites("キュルケ hide")
            $ show_sprites("タバサ 出 平常 左")
            voice "ch22_t_005"
            t "Rivel has another goal, and the ghost trouble was just a pretext.{#ch22_057}"
            $ show_sprites("サイト ポーズＡ 怒り")
            voice "ch22_s_023"
            s "Another goal? Surely not Louise……?{#ch22_058}"
            voice "ch22_t_006"
            t "I don't know.{#ch22_059}"
            $ show_sprites("サイト hide")
            $ show_sprites("キュルケ 出 平常 ポーズＡ 右")
            voice "ch22_k_012"
            k "Right. We have no idea what's about to happen.{#ch22_060}"
            voice "ch22_t_007"
            t "We have no choice but to leap into the tiger's mouth.{#ch22_061}"
            voice "ch22_k_013"
            k "Exactly. For now, she knows something, and all we can do is watch how it plays out.{#ch22_062}"
            $ show_sprites("キュルケ hide")
            $ show_sprites("サイト 出 悲しみ 右")
            voice "ch22_s_024"
            s "……I guess so. For now, we have no choice but to do as Rivel says.{#ch22_063}"
            voice "ch22_t_008"
            t "It's best to have plenty of plans.{#ch22_064}"
            $ show_sprites("サイト 平常")
            voice "ch22_s_025"
            s "Do you have a good idea, Tabitha?{#ch22_065}"
            voice "ch22_t_009"
            t "Start by watching Texte.{#ch22_066}"
            $ show_sprites("サイト 疑念")
            th "You just want to eat him, don't you?{#ch22_t007}"
    label ch22_0263_join:
    $ fade_fx("flblack")
    th "I couldn't say that out loud, and we headed to the meeting place with Rivel.{#ch22_t008}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb27"
    $ show_sprites("サイト 基本服 ポーズＡ 呆れ 左")
    $ show_sprites("リーヴル 基本服 平常 ポーズＢ 右")
    th "On the first floor were the princess, Tifa, and Louise's sisters.{#ch22_t009}"
    th "In front of Rivel, as yesterday, several books were lined up.{#ch22_t010}"
    voice "ch22_riv_007"
    riv "Then let's begin. Saito, please choose a book.{#ch22_067}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch22_s_026"
    s "……I understand.{#ch22_068}"
    th "I don't know what will happen, but this is all I can do now.{#ch22_t011}"
    th "I slowly reached out toward one of the books.{#ch22_t012}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb02"
    $ show_sprites("リーヴル 基本服 平常 ポーズＡ 中央")
    voice "ch22_riv_008"
    riv "This book, then? Very well. Then, everyone—have a good journey.{#ch22_069}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    # [MOVIE movie(3)] not ported (no video file)
    # scene 0266: title card + [COFFEE] -> $ pause(1.0), PROVISIONAL
    $ pause(1.0)
    th "・　・　・{#ch22_t015}"
    return  # END CHAPTER 22 — PROVISIONAL
