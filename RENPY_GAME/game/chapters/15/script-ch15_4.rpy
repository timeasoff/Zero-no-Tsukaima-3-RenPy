# ============================================================
# Chapter 15, part 4 — script-ch15_4.rpy  (END OF CHAPTER 15)
# JA canon scene 0189 (16 voices); label ch15_4; K=162; scene `scene0189_ch15_4`.
# Source: SOURCE/decoded_resourses/text/chapters/chapter_15_scenes0177-0189.txt scene-0189;
#   events_full/chapter_15_scenes0177-0189.txt `## SCENE 0189` (+chapter_15_bk6a.txt supplementary).
# Entry `jump ch15_4` (part 15_3 scene-0188 `→ next scene 189`; part 15_1 scene-0179 【移動】森→scene189 -> `scene0189_ch15_4`).
# Port order `*_fx` -> voice -> line -> menu -> jump; `【好感度】` per events_full (notes: events_full precise, not prompt).
#   scene-start 【好感度】tav + -> `update_sympathy(10, char_key="tabitha")`; scene-0189 `tundere` scale -> `tndl(±N)`.
#   sel1_1 蚊なんてどうでもいいだろ？ -> `update_sympathy(-10,tabitha)` + `tndl(+80)`;
#   sel1_2 タバサはまったく嫌がってないぞ -> `update_sympathy(+10,tabitha)` + `tndl(-80)`;
#   sel1_3 確かに蚊は嫌だよな -> no sympathy change. `f.like_tav=255/0 if >255/<0` clamp inside update_sympathy, not ported;
#   `like_tundere`/`tundere` clamp 0..255 inside `tndl`, not ported. `tav`→char_key="tabitha". (canon sympathy; not edited.)
# 【選択肢】3 -> `menu:`; `→ next scene 189` inside sel1_1/sel1_2 + sel1_3 fall-through = `*sel_join`; NOT part boundary; NOT scene-0190.
# scene-start: `[TITLE title("『ドラゴンを探すの！』")]` -> ONE `call overlay_screen(None, "Find the Dragon!{#ch15_4_title}") from _call_overlay_screen_<K=162>`;
#   `[LAYER blackbase flblack]` black -> `fade_fx("flblack",hide=True)`; `[EVENT_CG hide]`/`[BG stage hide]`; `[BGM bgm stop=0]`+play=bgm07;
#   `SET ジャングル(昼=true)` symbolic `ジャングル 昼` PROVISIONAL (no readable `[BG stage image]`; not proven); `[LAYER blackbase opacity=0]`;
#   `[SPRITE ...]` symbolic JA tags PROVISIONAL (no proven sprite->file); `[SPRITE allchar image=hide]`->show_sprites(None); `[SPRITE X hide]`->omit.
# scene-end `[SE se stop=true]`->`stop sound`; `[BGM bgm stop=2000]`->`stop music fadeout 2.0`; `[LAYER blackbase ... flblack]`->fade;
#   `[EVENT_CG event hide]`->cleared; `[BG stage ...]`; `[TRANS crossfade]`; `[LAYER hideall]`; `SET 黒`; `MAPDEST move`; `begintrans/endtrans`; NOT ported.
# NOT ported (no MOVIE/COFFEE/item/battle*; wait*/wact/sync/create/setZoom/setRotate/setAffineOrigin/swapLayers/screenShow/msgon/msgoff/beginSkip/endSkip;
#   `moveinit/move`+`MAPDEST`; `SAVEPOINT`; `RESET er`; `nosync`; `dellay`; `SE` seb*; `NULL`/`null` source speakers -> remaster `t`/`th`).
# Unvoiced lines: `タバサ …………。` -> `t "……"` (no voice; JA `…………。`); `タバサ ‥‥‥‥。` -> `t "……"` (no voice; JA `‥‥‥‥。`);
#   `（…）` thoughts -> `th` no voice; `（そんな便利なものがあるのか？）`; `（実際、直立不動でじっとしている） th`; `null……` handled as above PROVISIONAL.
#   `null……` no-voice silent line PROVISIONAL (no `talk` voice id; no `.ogg`); not in 16-voice total.
# タバサ：…………。 and タバサ：‥‥‥‥。 are タバサ `t`, NOT `th`, NOT voiced. `（……）` thoughts `th`.
# BGM symbolic `bgm07`; numeric K absent -> `t{K-1}` NOT applied PROVISIONAL; `[BGM bgm stop=N]`->`stop music fadeout N/1000`; `[SE se stop=true]`->`stop sound`.
# Voices `ch15.4_<spk>_<NNN>` (m/s/t/th/null; per-speaker from 001; no `.ogg` ext); 16 voiced; `voice_name,voice_id` in voice_id_map.csv;
#   `audio_converter convert --apply` + `check`. JA `new` verbatim, physical line breaks merged, thoughts `（…）`. Unique `{#ch15_4_*}`.
# K=162 unique project-wide. EN `scene_name=None`->`scene black`; no readable bg PROVISIONAL.
# `scene0189_ch15_4` created; also renpy.call target from part-1 scene-0179 `sprite_choice`; `return`s.
# ============================================================
# END OF CHAPTER 15. `label ch16` NOT created/NOT ported; NOT `jump ch16` (would be E7); NOT `next(scene-0190)`; NOT scene-0190;
#   NOT scene0190_ch15_4; chapter_16 source `chapter_16_scenes0190-0203`; scene-end `MAPDEST move`+black+SET+crossfade not ported;
#   `【移動】scene0189` done. Following `return` at part end = `return` PROVISIONAL + log (AGENTS.md §3; ch14_4 precedent); NOT `jump ch16`.
# ============================================================

label ch15_4:

    # linear entry from part 3 (scene-0188 `→ next scene 189`; `jump ch15_4`); also reached from part-1 scene-0179 `sprite_choice`->`scene0189_ch15_4`.
    call scene0189_ch15_4

    # END OF CHAPTER 15. `label ch16` not ported; NOT `jump ch16`; NOT `next(scene-0190)`; NOT scene-0190. `return` PROVISIONAL + log.
    return

# ============================ scene 0189 (scene0189_ch15_4; symbolic `ジャングル 昼` PROVISIONAL; no readable [BG stage image]; [BG stage hide]; [EVENT_CG hide]; BGM bgm07) ============================
label scene0189_ch15_4:

    # [TITLE title("『ドラゴンを探すの！』")]; scene starts black + title-card; title emitted once (part). K=162 unique project-wide.
    # `scene_name=None`->`scene black`; no readable `[BG stage image]`; `overlay_screen("…"...)` symbolic NOT used (no proven `bg …`); PROVISIONAL.
    call overlay_screen("ジャングル 昼", "Find the Dragon!{#ch15_4_title}") from _call_overlay_screen_162

    # [LAYER blackbase flblack]; [EVENT_CG hide]; [BG stage hide]; [BGM bgm stop=0]+play=bgm07; `SET ジャングル(昼=true)`; [LAYER blackbase opacity=0]; `stop=0`+play -> `new_music`.
    # symbolic `ジャングル 昼` PROVISIONAL; numeric K absent; `t{K-1}` NOT applied. `[SPRITE allchar image=hide]`->show_sprites(None).
    $ fade_fx("flblack", hide=True)
    $ fade_fx("ジャングル 昼", new_music="bgm07", hide=True)

    # [SPRITE サイト image=出,平常,ポーズＡ,ＲＰＧ服,中央]; symbolic PROVISIONAL
    $ show_sprites("サイト 出 平常 ポーズＡ ＲＰＧ服 中央")

    # （あれは……タバサとモンモンだ） thought; サイト; no voice; JA `（あれは……\n　タバサとモンモンだ）` merged
    th "That is… Tabitha and Momon.{#ch15_4_001}"

    # [SPRITE allchar image=hide]
    $ show_sprites(None)

    # [SPRITE モンモランシー image=出,ＲＰＧ服,怒り,ポーズＢ,左]; [SPRITE タバサ image=出,平常,ポーズＡ,ＲＰＧ服,右]; symbolic PROVISIONAL
    $ show_sprites("モンモランシー 出 ＲＰＧ服 怒り ポーズＢ 左")
    $ show_sprites("タバサ 出 平常 ポーズＡ ＲＰＧ服 右")

    # 【好感度】tav + -> update_sympathy(+10, char_key="tabitha"); scene-start; events_full f.like_tav+=10 + clamp=255 if >255 (clamp inside update_sympathy, not ported); no tndl scene-start
    $ update_sympathy(10, char_key="tabitha")

    voice "ch15.4_m_001"
    m "Ugh, honestly…! You little…! You little…!{#ch15_4_002}"

    # （なんだ？モンモンが奇声を上げて、不思議な踊りを踊っているぞ） thought; サイト; no voice; JA `（なんだ？\n　モンモンが奇声を上げて、\n　不思議な踊りを踊っているぞ）` merged
    th "What is it? Momon is making a weird sound and doing a strange dance.{#ch15_4_003}"

    # タバサ：…………。 no voice; タバサ; NOT `th`; JA `…………。`; PROVISIONAL
    t "……{#ch15_4_004}"

    # （その横でタバサがただ、立っている。なんだか不思議な組み合わせだな） thought; サイト; no voice; JA `（その横でタバサがただ、立っている。\n　なんだか不思議な組み合わせだな）` merged
    th "Next to her, Tabitha is just standing. What a strange combination.{#ch15_4_005}"

    # [SPRITE allchar image=hide]; [SPRITE モンモランシー image=出,左]; [SPRITE サイト image=出,ポーズＡ,ＲＰＧ服,怒り,右]; symbolic PROVISIONAL
    $ show_sprites(None)
    $ show_sprites("モンモランシー 出 左")
    $ show_sprites("サイト 出 ポーズＡ ＲＰＧ服 怒り 右")

    voice "ch15.4_s_001"
    s "H-Hey! What's wrong? Did something happen!?{#ch15_4_006}"

    # [SPRITE モンモランシー image=出,ポーズＡ,ＲＰＧ服,悲しみ,左]; symbolic PROVISIONAL
    $ show_sprites("モンモランシー 出 ポーズＡ ＲＰＧ服 悲しみ 左")

    voice "ch15.4_m_002"
    m "There are so many mosquitoes here, I can't stand it! There must be a puddle, right.{#ch15_4_007}"

    # [SPRITE サイト image=呆れ,ＲＰＧ服,ポーズＢ]; symbolic PROVISIONAL
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")

    voice "ch15.4_s_002"
    s "What. Mosquitoes.{#ch15_4_008}"

    # [SPRITE モンモランシー image=怒り,ポーズＢ]; symbolic PROVISIONAL
    $ show_sprites("モンモランシー 怒り ポーズＢ")

    voice "ch15.4_m_003"
    m "What do you mean! This is a serious situation!{#ch15_4_009}"

    # ================= 【選択肢】 scene-0189 (3; NOT part boundary; `→ next scene 189`/`*sel_join`) =================
    menu:
        "Who cares about mosquitoes?{#ch15_4_010}":
            # *sel1_1 蚊なんてどうでもいいだろ？
            # [SPRITE サイト image=ポーズＡ,呆れ]; symbolic PROVISIONAL
            $ show_sprites("サイト ポーズＡ 呆れ")

            voice "ch15.4_s_003"
            s "No, who cares about mosquitoes?{#ch15_4_013}"

            # 【好感度】tav -? -> `tav -10`; 【好感度】tundere 80 -> tndl(+80); events_full f.like_tav-=10 + clamp=0 if <0; `ツンデレパラメータ param=80`; order after s-line; NOT `tav -10` for sel1_2...
            # → next scene 189 = `*sel_join` (NOT part boundary; NOT scene-0190)
            $ update_sympathy(-10, char_key="tabitha")
            $ tndl(80)

            # [SPRITE モンモランシー image=ポーズＡ,ＲＰＧ服,怒り]; symbolic PROVISIONAL
            $ show_sprites("モンモランシー ポーズＡ ＲＰＧ服 怒り")

            voice "ch15.4_m_004"
            m "You don't understand. Mosquitoes can carry diseases. You can't underestimate them!{#ch15_4_014}"
            # → next scene 189 = `*sel_join` (NOT part boundary); converges
        "Tabitha isn't bothered at all{#ch15_4_011}":
            # *sel1_2 タバサはまったく嫌がってないぞ
            # [SPRITE サイト image=ポーズＡ,呆れ]; symbolic PROVISIONAL
            $ show_sprites("サイト ポーズＡ 呆れ")

            voice "ch15.4_s_004"
            s "Tabitha isn't bothered at all. You too, Momon, be patient.{#ch15_4_015}"

            # 【好感度】tav + -> `tav +10`; 【好感度】tundere -80 -> tndl(-80); events_full f.like_tav+=10 + clamp=255 if >255; `ツンデレパラメータ param=-80`; order after s-line
            # → next scene 189 = `*sel_join` (NOT part boundary; NOT scene-0190)
            $ update_sympathy(10, char_key="tabitha")
            $ tndl(-80)

            # [SPRITE モンモランシー hide]; [SPRITE タバサ image=出,平常,ＲＰＧ服,ポーズＢ,左]; symbolic PROVISIONAL; `[SPRITE X hide]`->omit
            $ show_sprites("タバサ 出 平常 ＲＰＧ服 ポーズＢ 左")

            # タバサ：‥‥‥‥。 no voice; タバサ; NOT `th`; JA `‥‥‥‥。` (U+2025); PROVISIONAL
            t "……{#ch15_4_016}"

            # （実際、直立不動でじっとしている） thought `（実際、直立不動でじっとしている） th`; no voice
            th "She really is standing perfectly still.{#ch15_4_017}"

            # [SPRITE タバサ hide]; [SPRITE モンモランシー image=出,ポーズＡ,ＲＰＧ服,怒り,左]; symbolic PROVISIONAL; `[SPRITE X hide]`->omit
            $ show_sprites("モンモランシー 出 ポーズＡ ＲＰＧ服 怒り 左")

            voice "ch15.4_m_005"
            m "Tabitha's fine, isn't she. I don't know why, but no bugs come near her!{#ch15_4_018}"
            # → next scene 189 = `*sel_join` (NOT part boundary); converges
        "Yeah, mosquitoes really are annoying, aren't they{#ch15_4_012}":
            # *sel1_3 確かに蚊は嫌だよな; no sympathy change
            # [SPRITE サイト image=ポーズＡ,悲しみ]; symbolic PROVISIONAL
            $ show_sprites("サイト ポーズＡ 悲しみ")

            voice "ch15.4_s_005"
            s "Yeah, mosquitoes really are annoying, aren't they.{#ch15_4_019}"

            # [SPRITE モンモランシー image=ポーズＡ,ＲＰＧ服,怒り]; symbolic PROVISIONAL
            $ show_sprites("モンモランシー ポーズＡ ＲＰＧ服 怒り")

            voice "ch15.4_m_006"
            m "Th-That's true! If it's like this, I should have made insect-repellent perfume.{#ch15_4_020}"

            # （そんな便利なものがあるのか？） thought; サイト; no voice
            th "Is there such a convenient thing?{#ch15_4_021}"
            # sel1_3 no `→ next scene 189` in source; falls into `*sel_join`; NOT scene-0190
    # *sel_join convergence; NOT part boundary

    # [SPRITE モンモランシー image=ＲＰＧ服,怒り,ポーズＢ]; symbolic PROVISIONAL
    $ show_sprites("モンモランシー ＲＰＧ服 怒り ポーズＢ")

    voice "ch15.4_m_007"
    m "Oh, I can't take it anymore. I can't stand this many mosquitoes! Investigating this area is impossible!{#ch15_4_022}"

    voice "ch15.4_m_008"
    m "I'm going back to camp first. There's no dragon anyway. It's a waste of time and effort.{#ch15_4_023}"

    # [SPRITE サイト image=ポーズＡ,呆れ,ＲＰＧ服]; symbolic PROVISIONAL
    $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")

    voice "ch15.4_s_006"
    s "H-Hey! Momon!{#ch15_4_024}"

    # [SPRITE モンモランシー hide]; [SPRITE タバサ image=出,平常,ポーズＡ,ＲＰＧ服,左]; symbolic PROVISIONAL; `[SPRITE X hide]`->omit
    $ show_sprites("タバサ 出 平常 ポーズＡ ＲＰＧ服 左")

    voice "ch15.4_t_001"
    t "It's fine. I'll go with you. Saito, keep investigating.{#ch15_4_025}"

    # [SPRITE サイト image=平常,ＲＰＧ服,ポーズＢ]; symbolic PROVISIONAL
    $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＢ")

    voice "ch15.4_s_007"
    s "I-I see. Got it.{#ch15_4_026}"

    # scene-end `[SE se stop=true]`->`stop sound`; `[BGM bgm stop=2000]`->`stop music fadeout 2.0`; [LAYER blackbase flblack]->fade; [EVENT_CG hide]; [BG stage hide]; [SPRITE allchar hide];
    # `[TRANS crossfade]`; `[LAYER blackbase hide]`; `SET 黒`; `MAPDEST move`; black; `begintrans/endtrans`; `hideall`; NOT ported; NOT `next(scene-0190)`; NOT scene-0190.
    stop sound
    stop music fadeout 2.0
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)

    # `*sel_join` convergence returns; scene-0189 ends; no `→ next scene 190`; NOT scene-0190; END OF CHAPTER 15 (`label ch16` not ported).
    return
