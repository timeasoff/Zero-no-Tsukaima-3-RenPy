# ============================================================
# Chapter 25, part 1 — script-ch25_1.rpy
# JA canon: chapter_25_scenes0278-0285.txt, scenes 0278+0279+0280 = 33+48+41 = 122 voices.
# label ch25_1; jump ch25_2 (PROVISIONAL stub). JA verbatim from events_full.
# Sympathy: 0279 sel1_1 tav+10+tndl-80, sel1_2 tav-10+tndl+80, sel1_3 none;
#   0280 sel1_1 tav+10+syl-10+tndl-80, sel1_2 syl-10+tndl-60, sel1_3 syl+20+syl-10+tndl-80.
# ============================================================

label ch25_1:

    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb02"
    $ show_sprites("サイト 基本服 平常 ポーズＡ 中央")
    th "Phew, laundry done. Now, should I be glad I can do laundry anywhere—or sad?{#ch25_1_t001}"
    $ fade_fx("flblack")
    stop sound
    play sound "seb13"
    $ fade_fx("ev03A", type="cg")
    voice "ch25.1_s_001"
    s "Louise—laundry's done!{#ch25_1_001}"
    voice "ch25.1_l_001"
    l "Oh, welcome back, Saito.{#ch25_1_002}"
    voice "ch25.1_tf_001"
    tf "Ah, Saito—welcome back.{#ch25_1_003}"
    voice "ch25.1_s_002"
    s "Huh? Tifa? What's up?{#ch25_1_004}"
    voice "ch25.1_tf_002"
    tf "Mm, I just wanted to chat with Louise a bit.{#ch25_1_005}"
    voice "ch25.1_l_002"
    l "Thank you. For being so considerate…… I'm very happy.{#ch25_1_006}"
    voice "ch25.1_tf_003"
    tf "Ufufu.{#ch25_1_007}"
    voice "ch25.1_s_003"
    s "I see. Thanks.{#ch25_1_008}"
    voice "ch25.1_tf_004"
    tf "No. We're friends, aren't we?{#ch25_1_009}"
    voice "ch25.1_tf_005"
    tf "And so…… Saito, may I borrow you for a moment?{#ch25_1_010}"
    voice "ch25.1_s_004"
    s "Huh? Ah, sure……{#ch25_1_011}"
    voice "ch25.1_tf_006"
    tf "Louise. I'll borrow Saito for a little while.{#ch25_1_012}"
    voice "ch25.1_l_003"
    l "Yes.{#ch25_1_013}"
    stop music fadeout 0.5
    stop sound
    play sound "seb13"
    $ fade_fx("flblack")
    play music "bgmb26"
    $ show_sprites("サイト 基本服 平常 ポーズＢ 左")
    $ show_sprites("ティファニア 基本服 ポーズＢ 悲しみ 右")
    voice "ch25.1_s_005"
    s "What's wrong?{#ch25_1_014}"
    voice "ch25.1_tf_007"
    tf "Um, it's about Louise…… The shock of having so much magic taken made her lose her memories—that's what I hear?{#ch25_1_015}"
    voice "ch25.1_s_006"
    s "Ah, that's what Texte said.{#ch25_1_016}"
    $ show_sprites("ティファニア ポーズＡ 呆れ")
    voice "ch25.1_tf_008"
    tf "I see…… While we were talking just now, I thought—that's not right.{#ch25_1_017}"
    $ show_sprites("サイト 呆れ")
    voice "ch25.1_s_007"
    s "What do you mean?{#ch25_1_018}"
    voice "ch25.1_tf_009"
    tf "Mm, how should I put it…… It's less that she can't remember, and more that one part has been cleanly cut out……{#ch25_1_019}"
    $ show_sprites("ティファニア 悲しみ")
    voice "ch25.1_tf_010"
    tf "It's as if her memories were taken away somewhere……{#ch25_1_020}"
    voice "ch25.1_tf_011"
    tf "If it were an illness, I should be able to do something with my power—but I couldn't.{#ch25_1_021}"
    voice "ch25.1_tf_012"
    tf "Perhaps what the Old Books wanted wasn't magic but Louise's memories.{#ch25_1_022}"
    voice "ch25.1_s_008"
    s "……Louise's memories? Why?{#ch25_1_023}"
    voice "ch25.1_tf_013"
    tf "I don't know. The Old Books were made two thousand years ago, weren't they?{#ch25_1_024}"
    voice "ch25.1_tf_014"
    tf "Maybe there's another, different cause. Thinking about it frightens me a little……{#ch25_1_025}"
    voice "ch25.1_s_009"
    s "I see……{#ch25_1_026}"
    voice "ch25.1_tf_015"
    tf "I'm sorry. I couldn't be of much help……{#ch25_1_027}"
    voice "ch25.1_s_010"
    s "No, it's fine. Just your concern makes me happy.{#ch25_1_028}"
    stop sound
    play sound "seb12"
    $ show_sprites(None)
    $ show_sprites("ルイズ 出 中央 ポーズＢ 悲しみ")
    voice "ch25.1_l_004"
    l "Um……{#ch25_1_029}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 出 左")
    $ show_sprites("サイト 出 悲しみ 右")
    voice "ch25.1_s_011"
    s "Louise, what's wrong? You should be resting, shouldn't you?{#ch25_1_030}"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch25.1_l_005"
    l "Saito, answer me honestly. Can I…… ever return to normal?{#ch25_1_031}"
    $ show_sprites("サイト hide")
    $ show_sprites("ティファニア 出 悲しみ 右")
    voice "ch25.1_tf_016"
    tf "Louise……{#ch25_1_032}"
    $ show_sprites("ティファニア hide")
    $ show_sprites("サイト 出 平常 右")
    voice "ch25.1_s_012"
    s "……It's fine. I'll definitely bring you back!{#ch25_1_033}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm18"
    $ show_sprites("サイト 基本服 ポーズＡ 悲しみ 右")
    $ show_sprites("タバサ 基本服 平常 ポーズＡ 左")
    th "It's night. It's about time to sleep, too.{#ch25_1_t002}"
    $ fade_fx("flblack")
    voice "ch25.1_t_001"
    t "Can I talk to you a moment?{#ch25_1_034}"
    voice "ch25.1_s_013"
    s "Hm? What's wrong? It's rare for Tabitha to approach me.{#ch25_1_035}"
    $ show_sprites("タバサ 照れ")
    voice "ch25.1_t_002"
    t "‥‥‥‥。{#ch25_1_036}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    th "What? She suddenly turned red and looked down.{#ch25_1_t003}"
    $ show_sprites("タバサ hide")
    $ show_sprites("シルフィード 基本服 ポーズＡ 笑い 左")
    voice "ch25.1_il_001"
    il "Kyuikui! Big sister is so shy! Kui!{#ch25_1_037}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch25.1_s_014"
    s "A, ah—so Irukukuu is here too.{#ch25_1_038}"
    $ show_sprites("シルフィード 怒り ポーズＢ")
    voice "ch25.1_il_002"
    il "Here too!? How rude you are, Saito! Kui!{#ch25_1_039}"
    $ show_sprites("シルフィード hide")
    $ show_sprites("タバサ 出 呆れ 左")
    voice "ch25.1_t_003"
    t "Ugh……{#ch25_1_040}"
    $ show_sprites("サイト 悲しみ")
    voice "ch25.1_s_015"
    s "???{#ch25_1_041}"
    $ show_sprites("タバサ 悲しみ")
    voice "ch25.1_t_004"
    t "Um……{#ch25_1_042}"
    $ show_sprites("サイト 呆れ")
    voice "ch25.1_s_016"
    s "Hm?{#ch25_1_043}"
    $ show_sprites("タバサ ポーズＢ")
    voice "ch25.1_t_005"
    t "Well……{#ch25_1_044}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch25.1_s_017"
    s "Mmhm?{#ch25_1_045}"
    $ show_sprites("タバサ 呆れ")
    voice "ch25.1_t_006"
    t "Actually……{#ch25_1_046}"
    $ show_sprites("サイト 呆れ")
    voice "ch25.1_s_018"
    s "Yeah……{#ch25_1_047}"
    $ show_sprites("タバサ 平常 ポーズＡ")
    voice "ch25.1_t_007"
    t "It's nothing.{#ch25_1_048}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch25.1_s_019"
    s "That was long!{#ch25_1_049}"
    $ show_sprites("タバサ hide")
    $ show_sprites("シルフィード 出 ポーズＡ 怒り 左")
    voice "ch25.1_il_003"
    il "Oh, this is so frustrating! I'll speak for my big sister—she's bad with words!{#ch25_1_050}"
    $ show_sprites("シルフィード 平常 ポーズＢ")
    voice "ch25.1_il_004"
    il "Actually, big sister saw a ghost!{#ch25_1_051}"
    voice "ch25.1_s_020"
    s "……Hah? Really, Tabitha?{#ch25_1_052}"
    $ show_sprites("シルフィード 悲しみ")
    voice "ch25.1_il_005"
    il "Ghost, ghost, ghost! Sooo scary!{#ch25_1_053}"
    $ show_sprites("シルフィード 平常 ポーズＡ")
    voice "ch25.1_il_006"
    il "So big sister came to ask you to sleep with her tonight!{#ch25_1_054}"
    stop music fadeout 0.5
    $ show_sprites("サイト 照れ ポーズＢ")
    play music "bgm28"
    voice "ch25.1_s_021"
    s "Sleep with Tabitha!?{#ch25_1_055}"
    $ show_sprites("サイト hide")
    $ show_sprites("タバサ 出 怒り 右")
    stop sound
    play sound "seb20"
    $ shake_fx()
    voice "ch25.1_t_008"
    t "You talk too much.{#ch25_1_056}"
    $ show_sprites("シルフィード ポーズＢ 悲しみ")
    voice "ch25.1_il_007"
    il "Ouch! That was mean! I only told the truth……{#ch25_1_057}"
    $ show_sprites("シルフィード ポーズＡ 怒り")
    voice "ch25.1_il_008"
    il "Mean! Big sister is too mean! I don't know you anymore!{#ch25_1_058}"
    $ show_sprites(None)
    $ show_sprites("サイト 出 ポーズＡ 中央 悲しみ")
    th "Hm? Wait a second……?{#ch25_1_t004}"
    menu:
        "First of all……{#ch25_1_c01}":
            th "First of all, the reason we came to this library was the ghost trouble, wasn't it?{#ch25_1_t005}"
            th "Could this have something to do with Louise's memories?{#ch25_1_t006}"
            jump ch25_1_0279_join
    menu:
        "However……{#ch25_1_c02}":
            $ show_sprites("サイト 照れ")
            voice "ch25.1_s_022"
            s "H-however! Is it really all right for me to be confused for a mole or a dog like yourself?{#ch25_1_059}"
            $ update_sympathy(10, char_key="tabitha")
            $ tndl(-80)
            $ show_sprites(None)
            $ show_sprites("タバサ 出 平常 左")
            $ show_sprites("サイト 出 右")
            voice "ch25.1_t_009"
            t "Don't ask.{#ch25_1_060}"
            $ show_sprites("サイト 怒り")
            th "S-she's serious! These tiny glasses are serious!{#ch25_1_t007}"
            $ show_sprites("サイト ポーズＢ 悲しみ")
            voice "ch25.1_s_023"
            s "B-but, Louise is here too, and even if she has no memories now……{#ch25_1_061}"
            $ show_sprites(None)
            $ show_sprites("サイト 出 ポーズＡ 中央")
            th "Hm? Louise's…… memories?{#ch25_1_t008}"
            th "First of all, the reason we came to this library was the ghost trouble, wasn't it?{#ch25_1_t009}"
            th "Could this have something to do with Louise's memories?{#ch25_1_t010}"
            jump ch25_1_0279_join
    menu:
        "Well, indeed……{#ch25_1_c03}":
            $ show_sprites("サイト ポーズＢ 悲しみ")
            voice "ch25.1_s_024"
            s "Well, indeed—when I was little, after watching a scary movie, I hated going to the toilet alone……{#ch25_1_062}"
            $ show_sprites(None)
            $ show_sprites("タバサ 出 呆れ 左")
            $ show_sprites("サイト 出 右")
            voice "ch25.1_t_010"
            t "Movie?{#ch25_1_063}"
            $ show_sprites("サイト ポーズＡ 呆れ")
            voice "ch25.1_s_025"
            s "Ah, well, it's like a play.{#ch25_1_064}"
            $ update_sympathy(-10, char_key="tabitha")
            $ tndl(80)
            $ show_sprites("タバサ hide")
            $ show_sprites("シルフィード 出 怒り 左")
            voice "ch25.1_il_009"
            il "Uwah! That's mean!{#ch25_1_065}"
            voice "ch25.1_il_010"
            il "You said big sister was just acting because she wants to sleep with Saito!? Kyuikui!{#ch25_1_066}"
            $ show_sprites("サイト 悲しみ")
            voice "ch25.1_s_026"
            s "N-no, I didn't mean……{#ch25_1_067}"
            voice "ch25.1_il_011"
            il "Don't flatter yourself! Big sister really saw a ghost! No doubt!{#ch25_1_068}"
            $ show_sprites("サイト 呆れ")
            voice "ch25.1_s_027"
            s "Ah, I got it, I got it. Calm down, okay?{#ch25_1_069}"
            $ show_sprites(None)
            $ show_sprites("サイト 出 中央 悲しみ")
            th "Hm? A ghost?{#ch25_1_t011}"
            th "First of all, the reason we came to this library was the ghost trouble, wasn't it?{#ch25_1_t012}"
            th "Could this have something to do with Louise's memories?{#ch25_1_t013}"
            voice "ch25.1_s_028"
            s "Say, Tabitha—could you show me where you saw that ghost?{#ch25_1_070}"
            $ show_sprites(None)
            $ show_sprites("タバサ 出 ポーズＢ 悲しみ 左")
            $ show_sprites("サイト 出 右")
            th "(Twitch.){#ch25_1_t014}"
            $ show_sprites("タバサ hide")
            $ show_sprites("シルフィード 出 怒り ポーズＢ 左")
            voice "ch25.1_il_012"
            il "Ah, how mean! You're trying to scare big sister for fun! What a strange hobby! Kyuikui!{#ch25_1_071}"
            $ show_sprites("サイト ポーズＡ 怒り")
            voice "ch25.1_s_029"
            s "No! I don't have a hobby of scaring people for fun!{#ch25_1_072}"
            $ show_sprites("シルフィード hide")
            $ show_sprites("タバサ 出 ポーズＡ 呆れ 左")
            voice "ch25.1_t_011"
            t "Right. Irukukuu, wrong.{#ch25_1_073}"
            $ show_sprites("サイト 平常")
            voice "ch25.1_s_030"
            s "Tabitha…… You finally understand me?{#ch25_1_074}"
            $ show_sprites("タバサ 平常 ポーズＢ")
            voice "ch25.1_t_012"
            t "Mm. You're the kind of person who loves being scared. A masochist.{#ch25_1_075}"
            $ show_sprites("サイト 怒り")
            voice "ch25.1_s_031"
            s "Don't call me a masochist!{#ch25_1_076}"
            $ show_sprites("タバサ ポーズＡ")
            voice "ch25.1_t_013"
            t "Aren't you going?{#ch25_1_077}"
            $ show_sprites("サイト 呆れ ポーズＢ")
            voice "ch25.1_s_032"
            s "Eh?{#ch25_1_078}"
            voice "ch25.1_t_014"
            t "I saw the ghost. I'll show you.{#ch25_1_079}"
            $ show_sprites("サイト 笑い")
            voice "ch25.1_s_033"
            s "Really! Thanks, Tabitha!{#ch25_1_080}"
            $ show_sprites(None)
            $ show_sprites("シルフィード 出 ポーズＡ 中央 悲しみ")
            voice "ch25.1_il_013"
            il "Ah, wait up! Irukukuu is coming too!{#ch25_1_081}"
            jump ch25_1_0279_join
    label ch25_1_0279_join:
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb19"
    $ show_sprites("タバサ 基本服 平常 ポーズＡ 左")
    $ show_sprites("サイト 基本服 ポーズＡ 悲しみ 右")
    voice "ch25.1_t_015"
    t "Mm, here.{#ch25_1_082}"
    voice "ch25.1_s_034"
    s "Here, huh…… Nothing looks suspicious, but let me look around a bit.{#ch25_1_083}"
    voice "ch25.1_t_016"
    t "Mm.{#ch25_1_084}"
    $ show_sprites("サイト hide")
    $ show_sprites("シルフィード 基本服 平常 ポーズＡ 右")
    voice "ch25.1_il_014"
    il "Irukukuu will search too!{#ch25_1_085}"
    $ fade_fx("flblack")
    th "・　・　・{#ch25_1_t900}"
    $ fade_fx("flblack", hide=True)
    $ show_sprites("シルフィード 基本服 平常 ポーズＢ 左")
    $ show_sprites("サイト 基本服 呆れ ポーズＢ 右")
    voice "ch25.1_s_035"
    s "……Hmm, nothing suspicious. No sign of a ghost either.{#ch25_1_086}"
    voice "ch25.1_il_015"
    il "Irukukuu found nothing either!{#ch25_1_087}"
    th "You were just playing around here, weren't you?{#ch25_1_t015}"
    $ show_sprites("シルフィード hide")
    $ show_sprites("タバサ 出 ポーズＢ 悲しみ 左")
    voice "ch25.1_t_017"
    t "No trace of magic either.{#ch25_1_088}"
    voice "ch25.1_s_036"
    s "Hmm, I must have missee——{#ch25_1_089}"
    $ show_sprites("タバサ 呆れ")
    voice "ch25.1_t_018"
    t "‥‥‥‥。{#ch25_1_090}"
    th "Tabitha, your feet are trembling. You really are scared of ghosts.{#ch25_1_t016}"
    th "It's a little surprising that even Tabitha fears ghosts. But somehow……{#ch25_1_t017}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch25.1_s_037"
    s "Tabitha.{#ch25_1_091}"
    $ show_sprites("タバサ ポーズＡ")
    voice "ch25.1_t_019"
    t "Mm.{#ch25_1_092}"
    $ fade_fx("flblack")
    $ fade_fx("ev06", type="cg")
    voice "ch25.1_s_038"
    s "You have a cute side too. Urya-urya…… Urya-urya……{#ch25_1_093}"
    voice "ch25.1_t_020"
    t "‥‥‥‥。{#ch25_1_094}"
    voice "ch25.1_il_016"
    il "Ah! Patting big sister on the head—that's 523 years too early!{#ch25_1_095}"
    $ fade_fx("flblack")
    $ show_sprites("シルフィード 出 怒り 左")
    $ show_sprites("サイト 出 悲しみ 右")
    voice "ch25.1_s_039"
    s "What's with that oddly precise number? And besides……{#ch25_1_096}"
    menu:
        "She isn't minding{#ch25_1_c04}":
            $ show_sprites("サイト 平常")
            voice "ch25.1_s_040"
            s "Tabitha doesn't look like she minds……{#ch25_1_097}"
            $ show_sprites("シルフィード ポーズＡ 怒り")
            voice "ch25.1_il_017"
            il "Th-that's not true! Big sister hates being treated like a child more than anything!{#ch25_1_098}"
            $ show_sprites("シルフィード 平常")
            voice "ch25.1_il_018"
            il "Right, big sister?{#ch25_1_099}"
            $ fade_fx("ev06", type="cg")
            $ update_sympathy(10, char_key="tabitha")
            $ update_sympathy(-10, char_key="sylphid")
            $ tndl(-80)
            voice "ch25.1_t_021"
            t "‥‥‥‥。{#ch25_1_100}"
            voice "ch25.1_il_019"
            il "Sh-she isn't minding at all!? Big sister has changed……{#ch25_1_101}"
            jump ch25_1_0280_join
    menu:
        "I felt like it, so……{#ch25_1_c05}":
            $ show_sprites("サイト 平常")
            voice "ch25.1_s_041"
            s "I felt like doing it, so what else could I do?{#ch25_1_102}"
            $ show_sprites("シルフィード ポーズＡ 怒り")
            $ update_sympathy(-10, char_key="sylphid")
            $ tndl(-60)
            voice "ch25.1_il_020"
            il "Uwah! That's one of the three most selfish attitudes in Halkeginia! That's not nice!{#ch25_1_103}"
            $ show_sprites("サイト ポーズＢ 笑い")
            voice "ch25.1_s_042"
            s "So that means I'm top class, right?{#ch25_1_104}"
            $ show_sprites("シルフィード 怒り ポーズＢ")
            voice "ch25.1_il_021"
            il "This is no time for self-importance!{#ch25_1_105}"
            $ fade_fx("ev06", type="cg")
            jump ch25_1_0280_join
    menu:
        "You want me to do it?{#ch25_1_c06}":
            $ show_sprites("サイト 平常")
            voice "ch25.1_s_043"
            s "What, Irukukuu wants me to do it too?{#ch25_1_106}"
            $ show_sprites("シルフィード ポーズＡ 怒り")
            $ update_sympathy(20, char_key="sylphid")
            voice "ch25.1_il_022"
            il "Th-that's absurd! Irukukuu only cares about big sister!{#ch25_1_107}"
            $ show_sprites("サイト ポーズＢ 疑念")
            voice "ch25.1_s_044"
            s "……Then why are you coming closer?{#ch25_1_108}"
            $ show_sprites("シルフィード ポーズＢ 悲しみ")
            $ update_sympathy(-10, char_key="sylphid")
            $ tndl(-80)
            voice "ch25.1_il_023"
            il "Hyaaah!{#ch25_1_109}"
            $ fade_fx("ev06", type="cg")
            voice "ch25.1_il_024"
            il "Ah! While we were talking, big sister went rigid! I'll let go now! Kyuikui!{#ch25_1_110}"
            $ fade_fx("flblack")
            $ show_sprites("シルフィード 怒り ポーズＢ 左")
            $ show_sprites("サイト 出 呆れ ポーズＢ 右")
            voice "ch25.1_s_045"
            s "Eh? Ah, right. Sorry, Tabitha.{#ch25_1_111}"
            $ show_sprites("シルフィード hide")
            $ show_sprites("タバサ 出 平常 ポーズＢ 左")
            voice "ch25.1_t_022"
            t "It's fine.{#ch25_1_112}"
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch25.1_s_046"
            s "All right. It's about bedtime—let's investigate in more detail later.{#ch25_1_113}"
            $ show_sprites("タバサ ポーズＡ")
            voice "ch25.1_t_023"
            t "Mm.{#ch25_1_114}"
            $ show_sprites("シルフィード 出 左")
            stop music fadeout 0.5
            $ fade_fx("flblack")
            th "・　・　・{#ch25_1_t901}"
            $ fade_fx("flblack", hide=True)
            play music "bgm18"
            $ show_sprites("タバサ 出 ポーズＡ 悲しみ 左")
            $ show_sprites("サイト 出 ポーズＢ 悲しみ 右")
            voice "ch25.1_s_047"
            s "……So. Why did Tabitha come to my room too?{#ch25_1_115}"
            $ show_sprites("タバサ ポーズＢ")
            voice "ch25.1_t_024"
            t "The promise to stay together.{#ch25_1_116}"
            $ show_sprites("サイト 怒り")
            voice "ch25.1_s_048"
            s "Huh, that actually counted!?{#ch25_1_117}"
            $ show_sprites("タバサ ポーズＡ")
            voice "ch25.1_t_025"
            t "You didn't deny it.{#ch25_1_118}"
            $ show_sprites("サイト 平常 ポーズＡ")
            voice "ch25.1_s_049"
            s "F-fine. But I'm sleeping on the sofa, so you sleep in the bed alone.{#ch25_1_119}"
            $ show_sprites("タバサ 悲しみ")
            voice "ch25.1_t_026"
            t "Mm……{#ch25_1_120}"
            $ show_sprites("サイト 怒り")
            th "That's the part you hesitate over!?{#ch25_1_t018}"
            $ show_sprites("タバサ 平常")
            voice "ch25.1_t_027"
            t "I'll compromise.{#ch25_1_121}"
            $ show_sprites("サイト 呆れ")
            voice "ch25.1_s_050"
            s "……How gracious of you.{#ch25_1_122}"
            jump ch25_1_0280_join
    label ch25_1_0280_join:
