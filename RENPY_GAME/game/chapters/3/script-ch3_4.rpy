# RENPY_GAME/game/chapters/3/script-ch3_4.rpy
# Part 3_4: canonical JA source chapter_03_scenes0022-0033.txt lines 1329-1748
# (scenes 0029, 0030 and the opening of 0031; 137 voices). EN base from JA; JA/RU in tl/.
# Exact events: TITLE 4873/5294/5999; LIKE riz+10 5413, riz-10 5588, riz+10 5725, anl+10 6081;
# CHOICE seladd 5539-5542 / 6524-6527; GOTO goto(*sel_join) 5645/5691; DECL *sel_join 5778.
# Scenes 0030/0031 are the real targets of 3_2's 【移動】 BK1C_M00/M01 (ch3_2_map_00/01);
# M02/M03 (lines 1821/1954) lie outside this part and pass to 3_5.
# BG/CG/sprites/BGM/SE/LAYER: no proven id-to-asset mapping -> PROVISIONAL, not ported
# (see WORKFLOW/reports/ch3/4.md). Title cards: new unique overlay K=30,31,32.

label ch3_4:

    # JA 1330 TITLE -> new unique overlay K=30 (events_full 4873).
    call overlay_screen("title", "The Solitary Island in the South Seas{#ch3_4_s29}") from _call_overlay_screen_30
    # JA 1331-1343 / 1349-1457: FX, BGM bgm23, SE, sprites — no proven id; not ported.
    $ fade_fx("flblack", new_music="bgm23")
    $ show_sprites(("ルイズ 水着 ポーズＡ 怒り",))
    $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
    voice "ch3.4_l_023"
    l "What's the big idea, calling this a job well done! Honestly!{#ch3_4_001}"
    voice "ch3.4_s_139"
    s "W-Why did you start lecturing me here? I saved you safely, so that's that… right?{#ch3_4_002}"
    $ show_sprites(("ルイズ ポーズＢ",))
    voice "ch3.4_l_024"
    l "It's not enough for everything to end safely. You were too slow coming to save me, that's what I'm saying.{#ch3_4_003}"
    $ show_sprites(("サイト 水着 怒り ポーズＢ",))
    voice "ch3.4_s_140"
    s "You should be grateful I saved you at all!{#ch3_4_004}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 水着 ポーズＡ 笑い",))
    $ show_sprites(("シルフィード 水着 ポーズＢ 笑い",))
    voice "ch3.4_h_085"
    h "My, my…{#ch3_4_005}"
    voice "ch3.4_il_052"
    il "Honestly, seeing you two get along makes me jealous.{#ch3_4_006}"
    $ show_sprites(None)
    $ show_sprites(("サイト 水着 ポーズＡ 呆れ",))
    voice "ch3.4_s_141"
    s "Ah! Irukukuu, when did you…?{#ch3_4_007}"
    $ show_sprites(("シルフィード 平常",))
    voice "ch3.4_il_053"
    il "Just now. I'm glad you got her out safely.{#ch3_4_008}"
    $ show_sprites(("サイト ポーズＢ",))
    voice "ch3.4_s_142"
    s "Safely, she says… Now's not the time…{#ch3_4_009}"
    $ show_sprites(None)
    $ show_sprites(("ルイズ 水着 ポーズＡ 怒り",))
    voice "ch3.4_l_025"
    l "Saito! Don't look away. I'm the one lecturing you right now!{#ch3_4_010}"
    $ show_sprites(("サイト 疑念",))
    voice "ch3.4_s_143"
    s "Look away? I just called out to Irukukuu, that's all!{#ch3_4_011}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch3.4_l_026"
    l "Wha—!? S-Saito, of all people…{#ch3_4_012}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＡ",))
    voice "ch3.4_h_086"
    h "Now, now, Louise, calm down.{#ch3_4_013}"
    $ show_sprites(("ルイズ 呆れ",))
    voice "ch3.4_l_027"
    l "Princess! But…{#ch3_4_014}"
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＢ",))
    voice "ch3.4_h_087"
    h "Louise, do you know who tried the hardest for your sake?{#ch3_4_015}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch3.4_l_028"
    l "Eh?{#ch3_4_016}"
    voice "ch3.4_h_088"
    h "The one who worried about you most and tried hardest… was your familiar.{#ch3_4_017}"
    $ show_sprites(("ルイズ 悲しみ",))
    voice "ch3.4_l_029"
    l "Saito… was?{#ch3_4_018}"
    $ show_sprites(None)
    $ show_sprites(("サイト 水着 ポーズＢ 悲しみ",))
    voice "ch3.4_s_144"
    s "W-Wait! Princess!{#ch3_4_019}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 水着 ポーズＡ 笑い",))
    voice "ch3.4_tf_069"
    tf "To get Louise out as quickly as possible, I tried all sorts of things and even thought up a plan.{#ch3_4_020}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 水着 ポーズＡ 笑い",))
    voice "ch3.4_il_054"
    il "And in the end, even knowing he had no weapon, he said he'd fight for Louise — and said it so firmly.{#ch3_4_021}"
    $ show_sprites(("ルイズ ポーズＢ",))
    voice "ch3.4_l_030"
    l "R-Really?{#ch3_4_022}"
    $ show_sprites(None)
    $ show_sprites(("サイト 水着 ポーズＡ 悲しみ",))
    voice "ch3.4_s_145"
    s "Ugh…{#ch3_4_023}"
    $ show_sprites(("サイト 水着 照れ ポーズＡ",))
    voice "ch3.4_s_146"
    s "W-Well… look, I was worried about you, too…{#ch3_4_024}"
    $ show_sprites(("サイト 平常",))
    voice "ch3.4_s_147"
    s "I did want to hurry, at least…{#ch3_4_025}"
    $ show_sprites(("ルイズ 照れ",))
    voice "ch3.4_l_031"
    l "Saito…{#ch3_4_026}"
    $ show_sprites(None)
    $ show_sprites(("ティファニア 水着 ポーズＢ 笑い",))
    voice "ch3.4_tf_070"
    tf "Heh.{#ch3_4_027}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 水着 ポーズＢ 笑い",))
    voice "ch3.4_h_089"
    h "A flustered Louise is cute, too.{#ch3_4_028}"
    $ show_sprites(("ルイズ ポーズＡ",))
    voice "ch3.4_l_032"
    l "……{#ch3_4_029}"
    $ show_sprites(None)
    $ show_sprites(("サイト 水着 照れ ポーズＡ",))
    voice "ch3.4_s_148"
    s "……{#ch3_4_030}"
    $ show_sprites(None)
    $ show_sprites(("シルフィード 水着 ポーズＡ 笑い",))
    voice "ch3.4_il_055"
    il "In any case, this is really a job well done! Now, let's eat and go play in the sea!{#ch3_4_031}"
    $ show_sprites(("サイト 水着 怒り ポーズＢ",))
    voice "ch3.4_s_149"
    s "That was the whole point!!{#ch3_4_032}"
    th "Well, actually, the story in the book will go on until we escape this island, but that's a tale for later.{#ch3_4_033}"

    # JA 1457: scene 0029 closes (events_full 5286 bookdone), scene 0030 follows.
    jump ch3_4_m00

label ch3_4_m00:

    # JA 1459 TITLE -> new unique overlay K=31 (events_full 5294).
    call overlay_screen("title", "The Solitary Island in the South Seas{#ch3_4_s30}") from _call_overlay_screen_31
    # JA 1460-1501: FX, BGM bgm04, CG ev30c — no proven id; not ported.
    th "Come to think of it, I wonder how Louise is doing.{#ch3_4_034}"
    th "Maybe I'll go take a look…{#ch3_4_035}"
    th "　・　・{#ch3_4_036}"
    th "Oh, there she is.{#ch3_4_037}"
    # JA 1503 【好感度】riz + -> events_full 5413 f.like_riz+=10.
    $ update_sympathy(10, char_key="louise")
    th "For now… I'll call out from a distance that won't set her off.{#ch3_4_038}"
    $ fade_fx("flblack")
    $ fade_fx("BGA30A", type="cg")
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ fade_fx("flblack")
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    $ fade_fx("flblack")
    $ fade_fx("flblack")
    $ fade_fx("flblack")
    $ fade_fx("ev30c", type="cg", new_music="bgm04")
    voice "ch3.4_s_150"
    s "Hey, Louise!{#ch3_4_039}"
    voice "ch3.4_l_033"
    l "Ah!? You're finally back, are you? You stupid dog!{#ch3_4_040}"
    voice "ch3.4_s_151"
    s "I know it's sudden, but I've been through a lot too, you know.{#ch3_4_041}"
    voice "ch3.4_l_034"
    l "I don't care! Just rescue me already!!{#ch3_4_042}"
    $ dissolve_fx("ev30a", type="cg")
    voice "ch3.4_mk_013"
    mk "Grrrrrr…{#ch3_4_043}"
    voice "ch3.4_s_152"
    s "N-Now, now, don't be so on guard. I won't come any closer.{#ch3_4_044}"
    voice "ch3.4_mk_014"
    mk "……{#ch3_4_045}"
    $ dissolve_fx("ev30c", type="cg")
    voice "ch3.4_l_035"
    l "Not come any closer… then what happens to me?!{#ch3_4_046}"
    voice "ch3.4_s_153"
    s "Come on, Louise, calm down.{#ch3_4_047}"
    voice "ch3.4_l_036"
    l "Of course I can't calm down! I'm being held captive!{#ch3_4_048}"
    voice "ch3.4_s_154"
    s "I know that, but more importantly—are you having any trouble?{#ch3_4_049}"
    voice "ch3.4_l_037"
    l "Trouble?{#ch3_4_050}"
    voice "ch3.4_s_155"
    s "Ah, right… for example…{#ch3_4_051}"

    # JA 1526-1528 【選択肢】×3 (events_full 5539-5542 seladd, select).
    $ choice_result = None
    menu:
        "Whether he did anything improper to you…{#ch3_4_ca}":
            $ choice_result = "ch3_4_improper"
        "Whether you're hungry{#ch3_4_cb}":
            $ choice_result = "ch3_4_hungry"
        "Whether you're in pain{#ch3_4_cc}":
            $ choice_result = "ch3_4_pain"
    if choice_result == "ch3_4_improper":
        # *sel1_1 (events_full 5543-5645), JA 1529-1550.
        # JA 1539 【好感度】riz -? -> events_full 5588 f.like_riz-=10.
        $ update_sympathy(-10, char_key="louise")
        # JA 1540 【好感度】tundere -80 (events_full 5592) — механика не реализована.
        voice "ch3.4_s_156"
        s "I-It's just… whether he did anything improper to you… or something…{#ch3_4_055}"
        voice "ch3.4_l_038"
        l "…Huh? Speak up—I can't hear you.{#ch3_4_056}"
        voice "ch3.4_s_157"
        s "I- I said! That… improper thing…{#ch3_4_057}"
        voice "ch3.4_l_039"
        l "Furachi… Furachi!? Wh-Wh-Wh-What…!{#ch3_4_058}"
        $ tndl(-80)
        voice "ch3.4_s_158"
        s "If something like that happened to you, I…{#ch3_4_059}"
        voice "ch3.4_l_040"
        l "Th-That could never happen! You pervert!!!{#ch3_4_060}"
        voice "ch3.4_l_041"
        l "Honestly! What are you imagining! You pervert! You stupid dog!!!{#ch3_4_061}"
        voice "ch3.4_s_159"
        s "Guh! W-Well, as long as you're safe, that's what matters…{#ch3_4_062}"
        voice "ch3.4_l_042"
        l "That goes without saying!{#ch3_4_063}"
        # JA 1551 → next scene 30 = events_full 5645 goto(*sel_join).
        jump ch3_4_m00_join

    elif choice_result == "ch3_4_hungry":
        # *sel1_2 (events_full 5646-5691), JA 1552-1558; симпатия не меняется.
        voice "ch3.4_s_160"
        s "Whether you're hungry… or something.{#ch3_4_064}"
        voice "ch3.4_l_043"
        l "I'm not hungry yet, so I'm fine.{#ch3_4_065}"
        voice "ch3.4_s_161"
        s "That's good to hear… but…{#ch3_4_066}"
        voice "ch3.4_l_044"
        l "I mean, you'd better rescue me before I get hungry.{#ch3_4_067}"
        voice "ch3.4_s_162"
        s "I'll try my best.{#ch3_4_068}"
        # JA 1559 → next scene 30 = events_full 5691 goto(*sel_join).
        jump ch3_4_m00_join

    else:
        # *sel1_3 (events_full 5692-5777), JA 1560-1574; fall-through в *sel_join.
        # JA 1564 【好感度】riz + -> events_full 5725 f.like_riz+=10.
        $ update_sympathy(10, char_key="louise")
        # JA 1565 【好感度】tundere 80 (events_full 5729) — не реализовано.
        voice "ch3.4_s_163"
        s "Are you in pain or anything?{#ch3_4_069}"
        voice "ch3.4_l_045"
        l "Eh?{#ch3_4_070}"
        voice "ch3.4_s_164"
        s "I was worried you might be hurt…{#ch3_4_071}"
        voice "ch3.4_l_046"
        l "Saito…{#ch3_4_072}"
        $ tndl(80)
        voice "ch3.4_s_165"
        s "So? Have you been in any danger?{#ch3_4_073}"
        voice "ch3.4_l_047"
        l "Y-Yes… I'm fine for now.{#ch3_4_074}"
        voice "ch3.4_s_166"
        s "I see… Good. If you're all right, hang on a little longer, okay?{#ch3_4_075}"
        voice "ch3.4_l_048"
        l "…What did you say!? Not a little longer—rescue me now!{#ch3_4_076}"
        voice "ch3.4_s_167"
        s "I'll definitely rescue you later.{#ch3_4_077}"

label ch3_4_m00_join:

    # DECL *sel_join (events_full 5778): JA 1575-1607.
    voice "ch3.4_l_049"
    l "Oh, come on! Just rescue me already!{#ch3_4_078}"
    voice "ch3.4_s_168"
    s "Hey, don't be unreasonable.{#ch3_4_079}"
    $ dissolve_fx("ev29", type="cg")
    voice "ch3.4_mk_015"
    mk "Grrrrrr…{#ch3_4_080}"
    voice "ch3.4_s_169"
    s "I can't rescue you unless I do something about this monkey.{#ch3_4_081}"
    voice "ch3.4_l_050"
    l "Then do something right now!!!{#ch3_4_082}"
    voice "ch3.4_s_170"
    s "Look here…{#ch3_4_083}"
    voice "ch3.4_l_051"
    l "Just get me out of here already!!{#ch3_4_084}"
    voice "ch3.4_s_171"
    s "……{#ch3_4_085}"
    voice "ch3.4_s_172"
    s "Just calm down!!! I'll never abandon you.{#ch3_4_086}"
    voice "ch3.4_s_173"
    s "I'll rescue you no matter what! So just wait a little!{#ch3_4_087}"
    voice "ch3.4_l_052"
    l "Saito…{#ch3_4_088}"
    voice "ch3.4_s_174"
    s "I still don't know what to do about it…{#ch3_4_089}"
    voice "ch3.4_s_175"
    s "But no matter what happens, I'll save you! Just believe that!{#ch3_4_090}"
    voice "ch3.4_l_053"
    l "……{#ch3_4_091}"
    voice "ch3.4_l_054"
    l "…Mm. Sorry I lost my composure…{#ch3_4_092}"
    voice "ch3.4_s_176"
    s "As long as you understand. Hang on just a little longer, okay?{#ch3_4_093}"
    voice "ch3.4_l_055"
    l "Yes… I trust you, Saito. I'm sorry for panicking.{#ch3_4_094}"
    voice "ch3.4_l_056"
    l "You know, you said something pretty cool back there. I'm looking at you in a new light.{#ch3_4_095}"
    voice "ch3.4_s_177"
    s "If only you were always this honest.{#ch3_4_096}"
    voice "ch3.4_l_057"
    l "…Hmph.{#ch3_4_097}"

    # JA 1608-1616: SE/FX/BGM stop — no proven id; not ported.
    # JA 1616 → scene 0031 on the main line. A 【移動】 side trip for scene 30
    # ends here and returns to scene 25 (moveinit back/storage = BK1C_03).
    if ch3_move_chosen is not None:
        $ ch3_move_chosen = None
        return
    jump ch3_4_m01

label ch3_4_m01:

    # JA 1618 TITLE -> new unique overlay K=32 (events_full 5999).
    call overlay_screen("title", "The Solitary Island in the South Seas{#ch3_4_s31}") from _call_overlay_screen_32
    # JA 1619-1629: FX, BGM bgm08 — no proven id; not ported.
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ fade_fx("flblack", new_music="bgm08")
    voice "ch3.4_unk_001"
    unk "There… now…{#ch3_4_098}"
    $ show_sprites(("サイト 水着 呆れ ポーズＢ",))
    voice "ch3.4_s_178"
    s "Hmm?{#ch3_4_099}"
    voice "ch3.4_unk_002"
    unk "Phew… I suppose this will do.{#ch3_4_100}"
    th "Something's rustling over there…{#ch3_4_101}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 水着 ポーズＡ 悲しみ",))
    voice "ch3.4_unk_003"
    unk "Now I just need to make more…{#ch3_4_102}"
    $ show_sprites(None)
    $ show_sprites(("アンリエッタ 水着 ポーズＡ 悲しみ",))
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3.4_s_179"
    s "…Princess?{#ch3_4_103}"
    # JA 1644 【好感度】anl + -> events_full 6081 f.like_anl+=10.
    $ update_sympathy(10, char_key="henrietta")
    $ show_sprites(("アンリエッタ 平常",))
    voice "ch3.4_h_090"
    h "Eh? Ah, familiar.{#ch3_4_104}"
    $ show_sprites(("サイト 水着 呆れ ポーズＢ",))
    voice "ch3.4_s_180"
    s "What are you doing in a place like this?{#ch3_4_105}"
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＢ",))
    voice "ch3.4_h_091"
    h "Ah… Actually, I was thinking of setting a trap.{#ch3_4_106}"
    $ show_sprites(("サイト 平常 水着 ポーズＡ",))
    voice "ch3.4_s_181"
    s "A trap…?{#ch3_4_107}"
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＡ",))
    voice "ch3.4_h_092"
    h "Yes. When I went back to basics, I thought something like this might actually be effective…{#ch3_4_108}"
    voice "ch3.4_s_182"
    s "I see…{#ch3_4_109}"
    th "A trap, huh. Well, I don't think it's a bad idea…{#ch3_4_110}"
    $ show_sprites(("サイト 水着 呆れ ポーズＢ",))
    voice "ch3.4_h_093"
    h "We don't need to kill it. If we can just stop it from moving, we can rescue Louise.{#ch3_4_111}"
    voice "ch3.4_s_183"
    s "Well… I suppose so, but…{#ch3_4_112}"
    $ show_sprites(("サイト 水着 ポーズＢ 疑念",))
    voice "ch3.4_s_184"
    s "……{#ch3_4_113}"
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＢ",))
    voice "ch3.4_h_094"
    h "…Um, is something bothering you?{#ch3_4_114}"
    $ show_sprites(("サイト 水着 呆れ ポーズＢ",))
    voice "ch3.4_s_185"
    s "It's not that… how should I put it… You're going to catch that thing with that trap?{#ch3_4_115}"
    voice "ch3.4_h_095"
    h "Yes, that's the idea.{#ch3_4_116}"
    voice "ch3.4_s_186"
    s "……{#ch3_4_117}"
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＡ",))
    voice "ch3.4_h_096"
    h "…Familiar?{#ch3_4_118}"
    $ show_sprites(("サイト ポーズＡ 悲しみ",))
    voice "ch3.4_s_187"
    s "This is really hard to say, but… at that size, it might only catch a small bird…{#ch3_4_119}"
    $ show_sprites(("アンリエッタ 水着 ポーズＢ 悲しみ",))
    voice "ch3.4_h_097"
    h "……{#ch3_4_120}"
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3.4_s_188"
    s "I think using a trap is a good idea, but maybe a little more… Hmm? Princess?{#ch3_4_121}"
    voice "ch3.4_h_098"
    h "……{#ch3_4_122}"
    $ show_sprites(("サイト 水着 ポーズＡ 悲しみ",))
    voice "ch3.4_s_189"
    s "Um… are you all right?{#ch3_4_123}"
    $ show_sprites(("アンリエッタ ポーズＡ",))
    voice "ch3.4_h_099"
    h "I suppose… I'm no good after all…{#ch3_4_124}"
    $ show_sprites(("サイト 呆れ",))
    voice "ch3.4_s_190"
    s "Hah!? W-What's gotten into you…?{#ch3_4_125}"
    voice "ch3.4_h_100"
    h "Nothing I do goes right, and I keep causing trouble for everyone…{#ch3_4_126}"
    $ show_sprites(("アンリエッタ ポーズＢ 悲しみ",))
    voice "ch3.4_h_101"
    h "Mazarini is always scolding me for being inefficient…{#ch3_4_127}"
    $ show_sprites(("サイト ポーズＢ 悲しみ",))
    voice "ch3.4_s_191"
    s "Princess…{#ch3_4_128}"
    voice "ch3.4_h_102"
    h "But I'm the queen… There's no one who can take my place…{#ch3_4_129}"
    $ show_sprites(("サイト ポーズＡ 呆れ",))
    voice "ch3.4_s_192"
    s "Um, may I say something?{#ch3_4_130}"
    voice "ch3.4_h_103"
    h "…Yes?{#ch3_4_131}"
    $ show_sprites(("サイト 水着 呆れ ポーズＢ",))
    voice "ch3.4_s_193"
    s "I think you take things too seriously, Princess.{#ch3_4_132}"
    voice "ch3.4_s_194"
    s "Nobody's perfect, and everyone has different strengths and weaknesses.{#ch3_4_133}"
    $ show_sprites(("サイト 平常 ポーズＡ",))
    voice "ch3.4_s_195"
    s "Even so, if you have a role to play, all you can do is try your best at it.{#ch3_4_134}"
    $ show_sprites(("サイト ポーズＢ",))
    voice "ch3.4_s_196"
    s "Then wouldn't it be better to enjoy it at least a little?{#ch3_4_135}"
    voice "ch3.4_h_104"
    h "……{#ch3_4_136}"
    voice "ch3.4_s_197"
    s "If you fail, you can just improve next time, right?{#ch3_4_137}"
    $ show_sprites(("サイト ポーズＡ",))
    voice "ch3.4_s_198"
    s "I think experience is something you build up by failing.{#ch3_4_138}"
    $ show_sprites(("アンリエッタ 水着 ポーズＡ 悲しみ",))
    voice "ch3.4_h_105"
    h "Is that… really so?{#ch3_4_139}"
    $ show_sprites(("サイト 水着 ポーズＢ 笑い",))
    voice "ch3.4_s_199"
    s "It is. Though I'm the last person to say that, what with Louise always scolding me.{#ch3_4_140}"
    $ show_sprites(("アンリエッタ 水着 ポーズＡ 笑い",))
    voice "ch3.4_h_106"
    h "Heh, familiar.{#ch3_4_141}"
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＡ",))
    voice "ch3.4_h_107"
    h "But… you're right. If there are things I'm lacking, I can learn them little by little, can't I?{#ch3_4_142}"
    $ show_sprites(("アンリエッタ 平常 水着 ポーズＢ",))
    voice "ch3.4_h_108"
    h "So… familiar!{#ch3_4_143}"
    $ show_sprites(("サイト 平常 水着 ポーズＢ",))
    voice "ch3.4_s_200"
    s "Y-Yes?{#ch3_4_144}"
    $ show_sprites(("アンリエッタ 怒り",))
    voice "ch3.4_h_109"
    h "What kind of trap should I make?!{#ch3_4_145}"
    $ show_sprites(("サイト 水着 ポーズＡ 悲しみ",))
    voice "ch3.4_s_201"
    s "What kind… You mean one to catch that monkey?{#ch3_4_146}"
    voice "ch3.4_h_110"
    h "Yes!{#ch3_4_147}"
    $ show_sprites(("サイト 水着 呆れ ポーズＢ",))
    voice "ch3.4_s_202"
    s "U-Um… let's see…{#ch3_4_148}"

    # JA 1746-1748 【選択肢】×3 (events_full 6524-6527 seladd, select).
    # Branch bodies start at JA line 1749 — outside this part; passed to 3_5.
    $ choice_result = None
    menu:
        "Make it smaller{#ch3_4_cd}":
            $ choice_result = "ch3_4_smaller"
        "Make it bigger{#ch3_4_ce}":
            $ choice_result = "ch3_4_bigger"
        "Size doesn't matter{#ch3_4_cf}":
            $ choice_result = "ch3_4_size_irrelevant"

    # PART 3_5 reads choice_result above and plays JA lines 1749+.
    jump ch3_5

