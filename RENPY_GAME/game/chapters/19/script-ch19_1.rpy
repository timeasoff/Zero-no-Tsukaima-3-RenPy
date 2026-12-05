# ============================================================
# Chapter 19, part 1 — script-ch19_1.rpy (PROLOGUE, scene 0228)
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_19_pr00.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_19_pr00.txt
# Chapter 19 = prologue, 1 scene (0228), 5 voices.
# 4 prologue voice-overs (4985-4988) have NO text: they accompany the image-based
#   PRTEXT00-05 opening sequence, which is not ported (no text source) -> not ported,
#   PROVISIONAL (like MOVIE: image-only content without text).
# 1 dialogue voice (4989) by the hidden speaker リーヴル (displayed ？？？) -> unk.
# label ch19; END -> return PROVISIONAL (scene 0229 belongs to chapter 20; no jump ch20, E7-safe).
# [eval exp="f.tundere=245"] is a direct SET (not a tndl delta) -> renpy.store.zero_tundele=245
#   (PROVISIONAL/RECONCILE: the port's tndl() has no direct-set form).
# K=170 title overlay 『プロローグ』 -> "Prologue" PROVISIONAL; repeats not ported.
# Symbolic BG/BGM/sprites PROVISIONAL; service flags 出/消去 dropped, positions kept.
# ============================================================

label ch19:
    call overlay_screen("title", "Prologue{#ch19_1_title}") from _call_overlay_screen_170
    $ renpy.store.zero_tundele = 245  # [eval exp="f.tundere=245"]: direct SET, not a tndl delta (PROVISIONAL)
    $ fade_fx("図書館内部 夜", new_music="bgmb24", hide=True)
    $ show_sprites("リーヴル 基本服 平常 ポーズＢ 中央")
    th "The books are clamoring. Yes, the time has come…{#ch19_1_t001}"
    $ show_sprites("リーヴル 平常 ポーズＡ")
    voice "ch19_unk_001"
    unk "I must inform the royal palace quickly…{#ch19_1_001}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    # END CHAPTER 19 -> return PROVISIONAL (scene 0229 is chapter 20; no jump ch20; E7-safe).
    return
