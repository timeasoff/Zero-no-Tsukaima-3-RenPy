# ============================================================
# Chapter 20, part 5 — script-ch20_5.rpy (FINAL part of chapter 20)
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_20_scenes0229-0252.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_20_scenes0229-0252.txt
# Part 5 = side-scene container: scenes 0251 + 0252 (M06/M07) = 0 + 32 = 32 voices
#   (exact JA canon). Both are sprite_choice targets of hub 0243 (ch20_3; moveinit
#   storage=ST01_M06/ST01_M07); each side scene ends with `return` (source: bare
#   MAPDEST move()). The main flow ends in part 4 (scene 0244: tndlcheck + COFFEE).
# Title repeats NOT ported. `[MOVIE]` NOT ported (no video file).
# Sympathy exact per events_full (clamps NOT separate, RECONCILE):
#   0252 *sel1_1 (dodge right) — no sympathy; *sel1_2 (step back) — sie+10+tndl-80;
#              *sel1_3 (draw sword) — sie-10+tndl+80.
# Symbolic sprites/BG/CG/BGM/SE PROVISIONAL; service flags 出/消去 dropped, positions kept.
# ============================================================

label ch20_5:

    # All content of this part is sprite_choice side scenes (scenes 0251+0252,
    # reached from the hub in ch20_3 scene 0243); the main flow ends in part 4
    # (scene 0244: tndlcheck + COFFEE -> chapter end).
    return


# Hub target from scene 0243 sprite_choice; must end with return.
label scene0251_ch20_5:

    # ============================ SCENE 0251 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb21"
    $ show_sprites("サイト 基本服 ポーズＡ 中央 悲しみ")
    th "If she's hiding in a place like this, she must be concealed.{#ch20_5_t001}"
    th "Where on earth did she hide?{#ch20_5_t002}"

    menu:
        "Behind a tree{#ch20_5_c01}":
            $ show_sprites("サイト 怒り")
            th "The classic—hiding behind a tree!{#ch20_5_t003}"
            jump ch20_5_0251_join
        "Along the wall{#ch20_5_c02}":
            $ show_sprites("サイト 怒り")
            th "Actually, hiding where she won't be found…… along the wall?{#ch20_5_t004}"
            jump ch20_5_0251_join
        "Entrance{#ch20_5_c03}":
            $ show_sprites("サイト 怒り")
            th "Trying to be unpredictable—hiding at the entrance?{#ch20_5_t005}"
            jump ch20_5_0251_join

    label ch20_5_0251_join:
    $ show_sprites("サイト ポーズＡ 呆れ")
    th "……No one's here.{#ch20_5_t006}"
    stop sound
    play sound "seb29"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    th "Brr, it's cold! There's no way Louise is here, I'd catch a cold.{#ch20_5_t007}"
    $ show_sprites("サイト 呆れ")
    th "Can't be helped, let's look somewhere else.{#ch20_5_t008}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    return  # sprite_choice target returns to the hub


# Hub target from scene 0243 sprite_choice; must end with return.
label scene0252_ch20_5:

    # ============================ SCENE 0252 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm05"
    $ show_sprites("サイト 基本服 ポーズＡ 呆れ 中央")
    th "Is Louise back?……{#ch20_5_t010}"
    voice "ch20.5_unk_001"
    unk "H-Here I come——!{#ch20_5_001}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch20.5_s_001"
    s "Wh-what's going on!?{#ch20_5_002}"

    menu:
        "Dodge right{#ch20_5_c04}":
            voice "ch20.5_s_002"
            s "Look out!{#ch20_5_003}"
            stop sound
            play sound "seb27"
            $ show_sprites("サイト ポーズＡ")
            voice "ch20.5_s_003"
            s "An enemy?\nOr a ghost!?{#ch20_5_004}"
            $ show_sprites(None)
            $ show_sprites("シエスタ 基本服 ポーズＡ 怒り 左")
            $ show_sprites("サイト 出 右")
            voice "ch20.5_si_001"
            si "I'm not scared of thieves!\nUntil Saito-san gets back,\nI won't let anyone in this room!{#ch20_5_005}"
            $ show_sprites("サイト ポーズＢ 悲しみ")
            voice "ch20.5_s_004"
            s "Eh…… Siesta?\nIt's okay, it's me, Saito.{#ch20_5_006}"
            $ show_sprites("シエスタ ポーズＡ 悲しみ")
            voice "ch20.5_si_002"
            si "Saito-san!?\nWhat…… don't scare me like that.{#ch20_5_007}"
            jump ch20_5_0252_join
        "Step back{#ch20_5_c05}":
            voice "ch20.5_s_005"
            s "Look out!{#ch20_5_008}"
            stop sound
            play sound "seb27"
            play sound "seb26"
            $ shake_fx()
            $ show_sprites("サイト ポーズＡ")
            voice "ch20.5_s_006"
            s "Owwwwwwww!!{#ch20_5_009}"
            $ show_sprites(None)
            $ show_sprites("シエスタ 基本服 ポーズＡ 悲しみ 左")
            $ show_sprites("サイト 出 右")
            voice "ch20.5_si_003"
            si "That voice…… Saito-san?{#ch20_5_010}"
            $ update_sympathy(10, char_key="siesta")
            $ tndl(-80)
            $ show_sprites("サイト ポーズＢ 悲しみ")
            voice "ch20.5_s_007"
            s "Oww…… is that voice Siesta?\nIt's me, Saito.{#ch20_5_011}"
            $ show_sprites(None)
            $ show_sprites("デルフリンガー 基本服 ポーズＡ 怒り 左")
            voice "ch20.5_df_001"
            df "What are you doing, partner.\nIf that hadn't been a broom,\nyou'd be dead by now.{#ch20_5_012}"
            voice "ch20.5_s_008"
            s "Owwww……\nSo that was a broom.{#ch20_5_013}"
            $ show_sprites(None)
            $ show_sprites("シエスタ 出 ポーズＢ 左")
            voice "ch20.5_si_004"
            si "Are you alright, Saito-san!{#ch20_5_014}"
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch20.5_s_009"
            s "Yeah, I'm fine.{#ch20_5_015}"
            $ show_sprites("シエスタ 平常 ポーズＡ")
            voice "ch20.5_si_005"
            si "Whew…… I'm glad.{#ch20_5_016}"
            jump ch20_5_0252_join
        "Draw your sword{#ch20_5_c06}":
            stop sound
            play sound "seb18"
            $ show_sprites("サイト 怒り 戦闘用")
            voice "ch20.5_s_010"
            s "A ghost!?{#ch20_5_017}"
            stop sound
            play sound "seb27"
            play sound "seb23"
            voice "ch20.5_s_011"
            s "I won't be taken down\nby a surprise attack, you know!{#ch20_5_018}"
            $ show_sprites(None)
            $ show_sprites("シエスタ 基本服 ポーズＡ 悲しみ 左")
            $ show_sprites("サイト 出 右")
            voice "ch20.5_si_006"
            si "Ah, a-awawa…… p-please help!{#ch20_5_019}"
            stop sound
            play sound "seb18"
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch20.5_s_012"
            s "Eh…… Siesta?\nIt's me, Saito.{#ch20_5_020}"
            $ show_sprites("シエスタ ポーズＢ")
            voice "ch20.5_si_007"
            si "Sa-Saito-san!?\nDon't scare me like that anymore.{#ch20_5_021}"
            $ update_sympathy(-10, char_key="siesta")
            $ tndl(80)
            th "I'm the one who got startled, though……{#ch20_5_t009}"
            jump ch20_5_0252_join

    label ch20_5_0252_join:
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch20.5_s_013"
    s "Anyway, Siesta,\nwhy did you attack me out of nowhere?{#ch20_5_022}"
    $ show_sprites("シエスタ ポーズＡ 呆れ")
    voice "ch20.5_si_008"
    si "I actually…… thought you were a robber or something……{#ch20_5_023}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch20.5_s_014"
    s "So it was a misunderstanding.{#ch20_5_024}"
    $ show_sprites("シエスタ 悲しみ")
    voice "ch20.5_si_009"
    si "Sorry……\nI was just scared being here alone.{#ch20_5_025}"
    $ show_sprites(None)
    $ show_sprites("デルフリンガー 出 平常 右")
    voice "ch20.5_df_002"
    df "Well, being made to wait alone in a place like this,\nit's enough to scare you.{#ch20_5_026}"
    $ show_sprites("シエスタ 平常")
    voice "ch20.5_si_010"
    si "Oh, speaking of that……\nDid you find Miss Vallière?{#ch20_5_027}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 ポーズＢ 悲しみ 右")
    voice "ch20.5_s_015"
    s "No.\nSo she hasn't come here either?{#ch20_5_028}"
    $ show_sprites("シエスタ 悲しみ")
    voice "ch20.5_si_011"
    si "No……{#ch20_5_029}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch20.5_s_016"
    s "I see……\nAlright, let's go look a little more.{#ch20_5_030}"
    $ show_sprites("サイト 平常")
    voice "ch20.5_s_017"
    s "Sorry to leave you alone,\nbut could you wait a little longer?{#ch20_5_031}"
    $ show_sprites("シエスタ 平常")
    voice "ch20.5_si_012"
    si "Yes, I understand.\nPlease be careful, Saito-san.{#ch20_5_032}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    return  # sprite_choice target returns to the hub
