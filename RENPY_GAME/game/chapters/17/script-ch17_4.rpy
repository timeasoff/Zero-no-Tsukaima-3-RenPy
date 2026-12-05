# ============================================================
# Chapter 17, part 4 — script-ch17_4.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_17_scenes0204-0215.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_17_scenes0204-0215.txt
# Chapter 17 = source chapter_17 (scenes 0204..0215, 12 scenes, 352 voices total).
# Part 4 = scene 0215 = 19 voices (+ thoughts + choices). label ch17_4. K=169 not used.
# 17_1 = 0204-0206 (90), 17_2 = 0207-0209 (127), 17_3 = 0210-0214 (116), 17_4 = 0215 (19).
# 90+127+116+19 = 352 voices = chapter_stats.json key "17". END CHAPTER 17 -> `return` PROVISIONAL.
# [TITLE] repeat not ported (convention).
# scene 0215 `【選択肢】`×3 (豚肉/牛肉/何かの肉) → menu → *sel1_1/1_2/1_3 → *sel_join reconverge (`→ next scene 215`).
# `【好感度】` (events_full): scene start `f.like_sie+=10`->update_sympathy(10,siesta);
#   *sel1_1 `f.like_sie+=5`->update_sympathy(5,siesta)+`tundere -60`->tndl(-60);
#   *sel1_2 `f.like_sie+=5`->update_sympathy(5,siesta)+`tundere -60`->tndl(-60);
#   *sel1_3 `f.like_sie-=10`->update_sympathy(-10,siesta)+`tundere 80`->tndl(80);
#   clamps `f.like_sie=255/0` inside update_sympathy NOT separate. `sie->siesta`,`tundere->tndl`.
# BG `洞窟内神殿` symbolic PROVISIONAL; BGM `bgm05` symbolic; `[BGM stop=2000]`->stop music fadeout 2.0;
#   `[SE stop]`->stop sound; `[LAYER]`/`[TRANS]`/black fades not ported. Symbolic sprites PROVISIONAL;
#   service flags 出/消去/左/右/中 dropped; [SPRITE hide] omitted. Saito-san PROVISIONAL.
# `‥‥‥‥。` no voice -> `s "…………"` (no voice, no tag). サイト：ふん→s; シエスタ→si.
# Speakers s/si + th; defined in characters.rpy (not edited). Voice ch17.4_<spk>_<NNN>. 19 voices.
# ============================================================

label ch17_4:

    # ============================ SCENE 0215 ============================
    # [TITLE] repeat — not ported
    $ show_sprites(None)  # [EVENT_CG hide] / [BG hide] / [SPRITE allchar hide]
    stop music fadeout 0.0  # [BGM bgm stop=0]
    $ fade_fx("洞窟内神殿")  # [BG 洞窟内神殿]; symbolic PROVISIONAL
    play music "bgm05"  # symbolic BGM PROVISIONAL
    $ show_sprites("シエスタ ＲＰＧ服 ポーズＡ 笑い 左")  # PROVISIONAL symbolic
    $ show_sprites("サイト 平常 ポーズＡ ＲＰＧ服 右")  # PROVISIONAL symbolic
    $ update_sympathy(10, char_key="siesta")  # 【好感度】sie + scene start (f.like_sie+=10)
    voice "ch17.4_si_001"
    si "Hmm, hmm, hmm~♪{#ch17.4_001}"
    voice "ch17.4_s_001"
    s "……Hm?{#ch17.4_002}"
    voice "ch17.4_s_002"
    s "Siesta, what are you doing?{#ch17.4_003}"
    $ show_sprites("シエスタ ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch17.4_si_002"
    si "I'm making everyone's meal.{#ch17.4_004}"
    voice "ch17.4_si_003"
    si "Please look forward to it.{#ch17.4_005}"
    $ show_sprites("サイト ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
    voice "ch17.4_s_003"
    s "It looks really delicious.{#ch17.4_006}"
    voice "ch17.4_s_004"
    s "Especially this stew.{#ch17.4_007}"
    voice "ch17.4_s_005"
    s "It smells tasty.{#ch17.4_008}"
    $ show_sprites("シエスタ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
    voice "ch17.4_si_004"
    si "Thank you.{#ch17.4_009}"
    voice "ch17.4_si_005"
    si "Saito-san.{#ch17.4_010}"
    $ show_sprites("シエスタ 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.4_si_006"
    si "By the way, can you guess what's in this stew?{#ch17.4_011}"
    $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＡ")  # PROVISIONAL symbolic
    voice "ch17.4_s_006"
    s "You mean ingredients?{#ch17.4_012}"
    $ show_sprites("シエスタ 照れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    voice "ch17.4_si_007"
    si "Yes.{#ch17.4_013}"
    voice "ch17.4_si_008"
    si "If you can guess, I'll give you a reward.{#ch17.4_014}"
    $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
    th "Hmm. There's a meat smell, but what is it?{#ch17.4_t001}"

    # 【選択肢】scene 0215 ×3 → menu; all `→ next scene 215` reconverge; `【好感度】` per branch.
    menu:
        "Pork{#ch17.4_c01}":
            $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＡ")  # PROVISIONAL symbolic
            voice "ch17.4_s_007"
            s "Maybe pork?{#ch17.4_015}"
            $ show_sprites("シエスタ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
            $ update_sympathy(5, char_key="siesta")  # 【好感度】sie + ONLY *sel1_1 (f.like_sie+=5)
            $ tndl(-60)  # 【好感度】tundere -60 ONLY *sel1_1
            voice "ch17.4_si_009"
            si "Nope.{#ch17.4_016}"
            voice "ch17.4_si_010"
            si "Too bad.{#ch17.4_017}"
            jump ch17.4_0215_join
        "Beef{#ch17.4_c02}":
            $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＡ")  # PROVISIONAL symbolic
            voice "ch17.4_s_008"
            s "Maybe beef?{#ch17.4_018}"
            $ show_sprites("シエスタ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
            $ update_sympathy(5, char_key="siesta")  # 【好感度】sie + ONLY *sel1_2 (f.like_sie+=5)
            $ tndl(-60)  # 【好感度】tundere -60 ONLY *sel1_2
            voice "ch17.4_si_011"
            si "Nope.{#ch17.4_019}"
            voice "ch17.4_si_012"
            si "Too bad.{#ch17.4_020}"
            jump ch17.4_0215_join
        "Some kind of meat{#ch17.4_c03}":
            $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＡ")  # PROVISIONAL symbolic
            voice "ch17.4_s_009"
            s "Maybe some kind of meat?{#ch17.4_021}"
            $ show_sprites("シエスタ ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
            $ update_sympathy(-10, char_key="siesta")  # 【好感度】sie -? ONLY *sel1_3 (f.like_sie-=10)
            $ tndl(80)  # 【好感度】tundere 80 ONLY *sel1_3
            voice "ch17.4_si_013"
            si "That's cheating.{#ch17.4_022}"
            voice "ch17.4_si_014"
            si "You're wrong.{#ch17.4_023}"
            $ show_sprites("サイト 呆れ ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.4_s_010"
            s "Then what kind of meat is it?{#ch17.4_024}"
            $ show_sprites("シエスタ ＲＰＧ服 ポーズＢ 笑い")  # PROVISIONAL symbolic
            voice "ch17.4_si_015"
            si "The fun starts after eating.{#ch17.4_025}"
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 疑念")  # PROVISIONAL symbolic
            th "Come to think of it, did we even bring meat into the cave?{#ch17.4_t002}"
            th "Could it be a monster…? There was a game like that once…{#ch17.4_t003}"
            $ show_sprites("サイト ポーズＡ 呆れ ＲＰＧ服")  # PROVISIONAL symbolic
            th "Best not to think about it too much.{#ch17.4_t004}"
            $ show_sprites("サイト 平常 ＲＰＧ服 ポーズＢ")  # PROVISIONAL symbolic
            voice "ch17.4_s_011"
            s "I-I'll go look for treasure then.{#ch17.4_026}"
            $ show_sprites("シエスタ ポーズＡ ＲＰＧ服 笑い")  # PROVISIONAL symbolic
            voice "ch17.4_si_016"
            si "Yes.{#ch17.4_027}"
            voice "ch17.4_si_017"
            si "Please look forward to the meal.{#ch17.4_028}"
            $ show_sprites("サイト ポーズＡ ＲＰＧ服 疑念")  # PROVISIONAL symbolic
            s "…………"

    label ch17.4_0215_join:
    # scene 0215 `→ next scene 215` scene-end; `*sel_join`.
    # scene 0215 `‥‥‥‥。` no voice (handled above in *sel1_3); scene-end here.

    stop sound  # [SE se stop=true]
    stop music fadeout 2.0  # [BGM bgm stop=2000]
    $ fade_fx("flblack")  # [LAYER blackbase opacity=255]; scene-end fade
    $ show_sprites(None)  # [EVENT_CG event hide]; cleared
    # [LAYER blackbase hide] not ported

    # END CHAPTER 17 -> `return` PROVISIONAL (no `jump ch18`; no scene 0216; canonical no explicit next; E7-safe).
    return