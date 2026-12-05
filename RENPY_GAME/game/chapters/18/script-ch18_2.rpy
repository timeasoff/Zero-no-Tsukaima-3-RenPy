# ============================================================
# Chapter 18, part 2 — script-ch18_2.rpy
# Source JA (canon): SOURCE/decoded_resourses/text/chapters/chapter_18_scenes0216-0227.txt
# events_full:       SOURCE/decoded_resourses/text/events_full/chapter_18_scenes0216-0227.txt
# Part 2 = scenes 0219 + 0220 + 0221 + 0222 = 9+29+59+42 = 139 voices (+ thoughts + choices).
# 18_1 = 0216-0218 (123), 18_2 = 0219-0222 (139), 18_3 = 0223-0227 (130); 123+139+130 = 392.
# label ch18_2; `jump ch18_3` (PROVISIONAL stub). Title repeats NOT ported (convention).
# Sympathy exact per events_full:
#   0221 menu: *sel1_1 riz-10+tndl-80; *sel1_2 riz-10+tndl-80; *sel1_3 riz+10+tndl+80.
#   0222 menu: *sel1_1 riz+10+tndl+80; *sel1_2 riz-10+tndl-80; *sel1_3 none.
#   Clamps inside update_sympathy are NOT separate (RECONCILE).
# 0219 `【移動】廊下/厨房/部屋/ホール → scene ?` NOT ported (targets unknown; PROVISIONAL) -> 0220.
# `→ next scene` inside a scene = goto *sel_join / source order, not a part boundary.
# Symbolic sprites/BG/BGM/SE PROVISIONAL; service flags 出/消去 dropped, positions kept.
# ============================================================

label ch18_2:

    # ============================ SCENE 0219 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgma15"
    $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ 中央")
    voice "ch18.2_s_001"
    s "U-ugh. Everyone saw all sorts of things…{#ch18_2_001}"
    $ show_sprites("サイト 貴族服 ポーズＡ 疑念")
    voice "ch18.2_s_002"
    s "They all looked at me so curiously. Siesta was even breathing hard.{#ch18_2_002}"
    voice "ch18.2_s_003"
    s "Even the Princess was grinning to herself… What's so fun about a man's naked body?{#ch18_2_003}"
    $ show_sprites("サイト 貴族服 呆れ ポーズＢ")
    voice "ch18.2_s_004"
    s "Louise is Louise too. If she was going to turn that red, she shouldn't have looked.{#ch18_2_004}"
    $ show_sprites("サイト 貴族服 怒り ポーズＢ")
    voice "ch18.2_s_005"
    s "Even if she says it's part of the job… Come on.{#ch18_2_005}"
    $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ")
    voice "ch18.2_s_006"
    s "Hah… I feel like I lost something important as a man.{#ch18_2_006}"
    voice "ch18.2_s_007"
    s "I can't even get married anymore… boo hoo.{#ch18_2_007}"
    $ show_sprites("サイト 貴族服 平常 ポーズＢ")
    voice "ch18.2_s_008"
    s "But what kind of story is this, anyway? I get that it's about becoming a maid, but I have no idea what the ending condition is.{#ch18_2_008}"
    voice "ch18.2_s_009"
    s "Hmm, there's no point thinking about it here. For now, I'll walk around a bit.{#ch18_2_009}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0220 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb07"
    $ show_sprites("サイト 貴族服 ポーズＡ 呆れ 中央")
    th "They said it's mealtime, but are we really eating here?{#ch18_2_t001}"
    $ show_sprites(None)
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ 左")
    $ show_sprites("サイト 右")
    voice "ch18.2_l_001"
    l "Master, we've been waiting for you. The meal is ready.{#ch18_2_010}"
    $ show_sprites("シエスタ 基本服 平常 ポーズＡ 左")
    voice "ch18.2_si_001"
    si "Master, this way please.{#ch18_2_011}"
    voice "ch18.2_s_010"
    s "Ah, yes.{#ch18_2_012}"
    $ show_sprites("サイト 貴族服 ポーズＡ 疑念")
    th "I never thought the day would come when I'd eat at such a long table.{#ch18_2_t002}"
    $ show_sprites("サイト 貴族服 ポーズＢ 悲しみ")
    voice "ch18.2_s_011"
    s "Huh? There's only one place setting.{#ch18_2_013}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ 左")
    voice "ch18.2_l_002"
    l "There is only your meal, master.{#ch18_2_014}"
    $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ")
    voice "ch18.2_s_012"
    s "Ah, I see… So I really have to eat alone.{#ch18_2_015}"
    th "I sort of expected it, but it's a little lonely.{#ch18_2_t003}"
    $ show_sprites("キュルケ メイド服 笑顔 ポーズＡ 左")
    voice "ch18.2_k_001"
    k "Sorry to keep you waiting, master. First, the young chicken wings.{#ch18_2_016}"
    $ show_sprites("サイト 貴族服 ポーズＡ 笑い")
    voice "ch18.2_s_013"
    s "Whoa, looks delicious! Then let's dig in!{#ch18_2_017}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＢ 左")
    voice "ch18.2_l_003"
    l "Please wait, master. You haven't put on your napkin yet.{#ch18_2_018}"
    $ show_sprites("サイト 貴族服 平常 ポーズＢ")
    voice "ch18.2_s_014"
    s "Eh? Ah, right. Um, the napkin is…{#ch18_2_019}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＡ 左")
    voice "ch18.2_h_001"
    h "Master, excuse me.{#ch18_2_020}"
    $ show_sprites("サイト 貴族服 照れ ポーズＡ")
    th "Oho, the Princess is putting it on me herself!{#ch18_2_t004}"
    $ show_sprites("サイト 照れ ポーズＢ")
    th "Ah, the Princess's chest is touching me, and it feels kind of nice. Could it stay like this…{#ch18_2_t005}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＢ")
    voice "ch18.2_h_002"
    h "Sorry for the wait. Please enjoy your meal.{#ch18_2_021}"
    $ show_sprites("サイト 貴族服 ポーズＡ 笑い")
    voice "ch18.2_s_015"
    s "Then once more… dig in!{#ch18_2_022}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 怒り 左")
    voice "ch18.2_l_004"
    l "Master!{#ch18_2_023}"
    $ show_sprites("サイト 貴族服 ポーズＡ 呆れ")
    voice "ch18.2_s_016"
    s "Huh? What is it now?{#ch18_2_024}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＢ")
    voice "ch18.2_l_005"
    l "Why are you holding it with your hands? How ill-mannered. Please use a knife and fork properly.{#ch18_2_025}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch18.2_s_017"
    s "Eh? But chicken wings are eaten with your hands, right?{#ch18_2_026}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch18.2_l_006"
    l "No. You are the prince of this country, master. Please don't do such vulgar things.{#ch18_2_027}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch18.2_s_018"
    s "Ugh… okaaay.{#ch18_2_028}"
    $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ")
    voice "ch18.2_s_019"
    s "Ugh, it's hard to eat. I knew I should have used my hands…{#ch18_2_029}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 怒り")
    voice "ch18.2_l_007"
    l "No.{#ch18_2_030}"
    voice "ch18.2_s_020"
    s "Tch, fine. I'll do it properly, okay?{#ch18_2_031}"
    $ show_sprites("サイト 貴族服 ポーズＡ 呆れ")
    voice "ch18.2_s_021"
    s "By the way, why is everyone staring at me?{#ch18_2_032}"
    $ show_sprites("シエスタ 基本服 平常 ポーズＡ 左")
    voice "ch18.2_si_002"
    si "Serving by your side during meals is also a maid's job.{#ch18_2_033}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch18.2_s_022"
    s "Eating alone is lonely too, so let's eat together.{#ch18_2_034}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ 左")
    voice "ch18.2_l_008"
    l "No, it is the rule that maids do not eat together with master.{#ch18_2_035}"
    $ show_sprites("キュルケ メイド服 平常 ポーズＡ 左")
    voice "ch18.2_k_002"
    k "Honestly I'd love to eat with you, master, but the rules say no. Sorry.{#ch18_2_036}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch18.2_s_023"
    s "You don't have to be so formal. Besides, being stared at makes me nervous.{#ch18_2_037}"
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＡ 左")
    voice "ch18.2_h_003"
    h "That's what royalty is like. Please endure it, master.{#ch18_2_038}"
    $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ")
    th "Hah, I'm not cut out for royalty… I get it now.{#ch18_2_t006}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0221 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgma10"
    $ show_sprites("シエスタ 基本服 平常 ポーズＡ 左")
    $ show_sprites("アンリエッタ メイド服 平常 ポーズＡ 右")
    voice "ch18.2_si_003"
    si "Next is this way.{#ch18_2_039}"
    voice "ch18.2_h_004"
    h "Master, this way please.{#ch18_2_040}"
    $ show_sprites("キュルケ メイド服 ポーズＡ 笑い 左")
    voice "ch18.2_k_003"
    k "Master, please try what I brought you too.{#ch18_2_041}"
    $ show_sprites("サイト 貴族服 ポーズＡ 呆れ 右")
    voice "ch18.2_s_024"
    s "Whoa, they keep coming one after another. I can't eat it all at once, you know?{#ch18_2_042}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ 左")
    voice "ch18.2_l_009"
    l "You don't have to force yourself to eat.{#ch18_2_043}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＢ")
    voice "ch18.2_l_010"
    l "Kirche, Siesta. Please clear the dishes.{#ch18_2_044}"
    $ show_sprites("キュルケ メイド服 平常 ポーズＡ 右")
    voice "ch18.2_k_004"
    k "Yes yes, understood.{#ch18_2_045}"
    $ show_sprites("シエスタ 基本服 平常 ポーズＡ 左")
    voice "ch18.2_si_004"
    si "Then Saito-sama, I'll clear these.{#ch18_2_046}"
    $ show_sprites("サイト 貴族服 平常 ポーズＢ 右")
    voice "ch18.2_s_025"
    s "No, it's fine. It'd be a waste to clear it. I'll eat it all.{#ch18_2_047}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ 左")
    voice "ch18.2_l_011"
    l "I see. Then as you wish.{#ch18_2_048}"
    $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ")
    voice "ch18.2_s_026"
    s "…Hey, Louise.{#ch18_2_049}"
    voice "ch18.2_l_012"
    l "Yes, what is it, master?{#ch18_2_050}"
    voice "ch18.2_s_027"
    s "Aren't you being kind of cold?{#ch18_2_051}"
    $ show_sprites("サイト 貴族服 ポーズＡ 呆れ")
    voice "ch18.2_s_028"
    s "How should I put it, it feels like you're forcing yourself to keep your distance.{#ch18_2_052}"
    $ show_sprites("ルイズ メイド服 照れ ポーズＡ")
    voice "ch18.2_l_013"
    l "Th-that's not true!{#ch18_2_053}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 悲しみ")
    voice "ch18.2_l_014"
    l "…Excuse me. I lost my composure.{#ch18_2_054}"
    $ show_sprites("キュルケ メイド服 平常 ポーズＢ 右")
    voice "ch18.2_k_005"
    k "Oh my, losing composure in front of master? That's rare for the head maid, isn't it?{#ch18_2_055}"
    voice "ch18.2_l_015"
    l "I-I'll be careful from now on.{#ch18_2_056}"
    $ show_sprites("サイト 貴族服 呆れ ポーズＢ 右")
    voice "ch18.2_s_029"
    s "It's fine, don't worry about it.{#ch18_2_057}"
    $ show_sprites("ルイズ メイド服 平常 ポーズＢ")
    voice "ch18.2_l_016"
    l "No. I am a maid, and the head maid at that.{#ch18_2_058}"
    th "There's still something off, after all. Maybe it's just me not being used to it.{#ch18_2_t007}"
    th "For now, let me just finish the meal quickly.{#ch18_2_t008}"
    $ fade_fx("flblack")
    $ show_sprites(None)
    th "・　・　・{#ch18_2_t009}"
    $ fade_fx("flblack", hide=True)
    $ show_sprites("ルイズ メイド服 平常 ポーズＡ 左")
    $ show_sprites("サイト 貴族服 ポーズＡ 笑い 右")
    voice "ch18.2_s_030"
    s "Phew, I ate and ate.{#ch18_2_059}"
    voice "ch18.2_l_017"
    l "Master. The last dish of the day: dessert.{#ch18_2_060}"
    $ show_sprites("サイト 貴族服 ポーズＢ 悲しみ")
    voice "ch18.2_s_031"
    s "Ugh, there's still more?{#ch18_2_061}"
    voice "ch18.2_l_018"
    l "If you cannot eat it, I will clear it away.{#ch18_2_062}"
    $ show_sprites("サイト 貴族服 平常 ポーズＡ")
    voice "ch18.2_s_032"
    s "It's fine. Since we're here, I'll eat dessert too.{#ch18_2_063}"
    voice "ch18.2_l_019"
    l "No, please don't force yourself.{#ch18_2_064}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch18.2_s_033"
    s "I'm not forcing myself.{#ch18_2_065}"
    voice "ch18.2_l_020"
    l "It's fine. Please let go.{#ch18_2_066}"
    $ show_sprites("サイト 貴族服 ポーズＡ 呆れ")
    voice "ch18.2_s_034"
    s "No, I said it's fine, just put the dessert down.{#ch18_2_067}"
    $ show_sprites("ルイズ 平常 ポーズＢ")
    voice "ch18.2_l_021"
    l "Please don't be stubborn.{#ch18_2_068}"
    $ show_sprites("サイト 貴族服 ポーズＡ 怒り")
    voice "ch18.2_s_035"
    s "You're the one being stubborn!{#ch18_2_069}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    $ fade_fx("stage")
    $ shake_fx()
    $ fade_fx("stage")
    voice "ch18.2_l_022"
    l "Ah!?{#ch18_2_070}"
    $ show_sprites("アンリエッタ メイド服 怒り ポーズＢ 右")
    voice "ch18.2_h_005"
    h "Oh dear, the dessert spilled on master!{#ch18_2_071}"
    $ show_sprites("シエスタ 基本服 ポーズＢ 悲しみ 左")
    voice "ch18.2_si_005"
    si "Master, I'll wipe it right away!{#ch18_2_072}"
    $ show_sprites("キュルケ メイド服 ポーズＢ 悲しみ 右")
    voice "ch18.2_k_006"
    k "Let me wipe it too.{#ch18_2_073}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 悲しみ 左")
    voice "ch18.2_l_023"
    l "I'm terribly sorry, master!{#ch18_2_074}"
    $ show_sprites("サイト 貴族服 平常 ポーズＡ 右")
    voice "ch18.2_s_036"
    s "Don't worry about it. It's not that dirty.{#ch18_2_075}"
    voice "ch18.2_l_024"
    l "No, dirtying master's clothes is something a maid must never do.{#ch18_2_076}"
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("ev33", type="cg")
    $ fade_fx("stage")
    $ shake_fx()
    $ fade_fx("stage")
    voice "ch18.2_l_025"
    l "I have committed a sin. Master, please give me punishment.{#ch18_2_077}"
    voice "ch18.2_s_037"
    s "What, punishment again!?{#ch18_2_078}"
    voice "ch18.2_l_026"
    l "Yes. This time I am prepared. Please punish me, I beg you.{#ch18_2_079}"
    th "It seems she won't back down unless I punish her somehow.{#ch18_2_t010}"

    menu:
        "Flick her forehead{#ch18_2_c01}":
            voice "ch18.2_s_038"
            s "Then I guess a flick to the forehead.{#ch18_2_080}"
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            voice "ch18.2_l_027"
            l "Is my sin only worth that much?{#ch18_2_081}"
            voice "ch18.2_s_039"
            s "Even if you say that much, I never intended to punish you in the first place.{#ch18_2_082}"
            voice "ch18.2_l_028"
            l "Then I won't be able to set an example for the other maids.{#ch18_2_083}"
            voice "ch18.2_s_040"
            s "Then how about the cheek-pinching punishment? I think it's humiliating.{#ch18_2_084}"
            voice "ch18.2_l_029"
            l "Wh-what an embarrassing punishment! I-I understand. Please do that punishment.{#ch18_2_085}"
            th "Somehow she seems happy about it. Oh well.{#ch18_2_t011}"
            jump ch18_2_0221_join
        "Touch Louise{#ch18_2_c02}":
            voice "ch18.2_s_041"
            s "Then since we're at it… how about the touching punishment?{#ch18_2_086}"
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            voice "ch18.2_l_030"
            l "T-touching!? S-such an embarrassing thing…{#ch18_2_087}"
            voice "ch18.2_s_042"
            s "Then let's not…{#ch18_2_088}"
            voice "ch18.2_l_031"
            l "I-I understand. I will humbly accept it.{#ch18_2_089}"
            voice "ch18.2_s_043"
            s "R-really? Is that okay?{#ch18_2_090}"
            voice "ch18.2_l_032"
            l "Y-yes… This is a punishment, after all.{#ch18_2_091}"
            jump ch18_2_0221_join
        "Have Louise feed me{#ch18_2_c03}":
            voice "ch18.2_s_044"
            s "Let me think… Then how about you feed me the dessert, Louise?{#ch18_2_092}"
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch18.2_l_033"
            l "E-eeeh!? What an embarrassing punishment!?{#ch18_2_093}"
            voice "ch18.2_s_045"
            s "Ah, did I get carried away? Then another punishment…{#ch18_2_094}"
            voice "ch18.2_l_034"
            l "N-no! I will accept that punishment.{#ch18_2_095}"
            $ dissolve_fx("ev33a", type="cg")
            voice "ch18.2_l_035"
            l "Then, Saito-sama. Your punishment.{#ch18_2_096}"
            voice "ch18.2_s_046"
            s "Ah, yes.{#ch18_2_097}"
            th "Even though I suggested it myself, punishing Louise makes me nervous after all.{#ch18_2_t012}"

    label ch18_2_0221_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)

    # ============================ SCENE 0222 ============================
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgm28"
    $ show_sprites("シエスタ 基本服 ポーズＡ 怒り 左")
    $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ 右")
    voice "ch18.2_si_006"
    si "Please wait! Punish me too!{#ch18_2_098}"
    voice "ch18.2_s_047"
    s "Huh!? Why do I have to punish Siesta too?{#ch18_2_099}"
    $ show_sprites("シエスタ 基本服 ポーズＢ 悲しみ")
    voice "ch18.2_si_007"
    si "I'm the one who made the dessert. In other words, soiling Saito-sama's clothes is my responsibility.{#ch18_2_100}"
    $ show_sprites("サイト 貴族服 ポーズＡ 怒り")
    voice "ch18.2_s_048"
    s "That has nothing to do with it!{#ch18_2_101}"
    $ show_sprites("シエスタ 基本服 怒り ポーズＢ")
    th "I won't let Miss Vallière be the only one to get the good part.{#ch18_2_t013}"
    th "No matter how forced the reasoning, I'm getting punished too.{#ch18_2_t014}"
    $ show_sprites("サイト 貴族服 ポーズＡ 疑念")
    voice "ch18.2_s_049"
    s "Um… Siesta? Your thoughts are leaking out?{#ch18_2_102}"
    $ show_sprites("キュルケ メイド服 ポーズＢ 笑い 左")
    voice "ch18.2_k_007"
    k "Ah, so that's how it is. Then master, punish me too~.{#ch18_2_103}"
    $ show_sprites("サイト 貴族服 ポーズＡ 怒り")
    voice "ch18.2_s_050"
    s "Ugh, Kirche too!? Kirche has nothing to do with it!{#ch18_2_104}"
    $ show_sprites("キュルケ メイド服 ポーズＡ 笑い")
    voice "ch18.2_k_008"
    k "Oh my, it's called joint responsibility. Right, Your Majesty?{#ch18_2_105}"
    $ show_sprites("アンリエッタ メイド服 照れ ポーズＢ 左")
    voice "ch18.2_h_006"
    h "That's right, it is joint responsibility. So then, master, will you punish me too?{#ch18_2_106}"
    $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ")
    voice "ch18.2_s_051"
    s "What, even the Princess!?{#ch18_2_107}"
    $ show_sprites("シエスタ 基本服 ポーズＡ 怒り 左")
    voice "ch18.2_si_008"
    si "No, I'm the one being punished!{#ch18_2_108}"
    $ show_sprites("キュルケ メイド服 怒り ポーズＢ 右")
    voice "ch18.2_k_009"
    k "It's me.{#ch18_2_109}"
    $ show_sprites("アンリエッタ メイド服 ポーズＡ 笑い 左")
    voice "ch18.2_h_007"
    h "Please yield to me.{#ch18_2_110}"
    $ show_sprites("シエスタ 基本服 怒り ポーズＢ 右")
    voice "ch18.2_si_009"
    si "No, on this matter I cannot yield, not even to Your Majesty!{#ch18_2_111}"
    $ show_sprites("キュルケ メイド服 ポーズＡ 怒り 左")
    voice "ch18.2_k_010"
    k "I can't yield either.{#ch18_2_112}"
    $ show_sprites("アンリエッタ メイド服 怒り ポーズＢ 右")
    voice "ch18.2_h_008"
    h "I cannot back down either.{#ch18_2_113}"
    $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ 左")
    voice "ch18.2_s_052"
    s "This is turning into something terrible. Louise, do something.{#ch18_2_114}"
    stop music fadeout 0.5
    $ show_sprites(None)
    $ show_sprites("ルイズ メイド服 ポーズＡ 中央 悲しみ")
    stop music fadeout 0.0
    play music "bgma02"
    voice "ch18.2_l_036"
    l "Fu, fueh… waaah!{#ch18_2_115}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 悲しみ 左")
    $ show_sprites("サイト 貴族服 ポーズＡ 悲しみ 右")
    voice "ch18.2_s_053"
    s "What!? Why are you crying? Did I say something wrong?{#ch18_2_116}"
    voice "ch18.2_l_037"
    l "No, that's not it… sniff. I'm sorry… uu.{#ch18_2_117}"
    $ show_sprites("サイト 貴族服 平常 ポーズＡ")
    voice "ch18.2_s_054"
    s "I won't get angry, so try telling me, okay?{#ch18_2_118}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch18.2_l_038"
    l "No, I can't say it…{#ch18_2_119}"
    voice "ch18.2_s_055"
    s "Can't be helped. Then Louise's punishment is to honestly say how she feels right now.{#ch18_2_120}"
    $ show_sprites("ルイズ メイド服 照れ ポーズＡ")
    voice "ch18.2_l_039"
    l "Eh? Th-that's…{#ch18_2_121}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch18.2_s_056"
    s "This is a punishment, you know. Surely you won't say you don't want to?{#ch18_2_122}"
    $ show_sprites("ルイズ メイド服 ポーズＡ 悲しみ")
    voice "ch18.2_l_040"
    l "I-I understand…{#ch18_2_123}"
    voice "ch18.2_l_041"
    l "Actually, I have been in love with you, master.{#ch18_2_124}"
    voice "ch18.2_l_042"
    l "But you are the prince of this country. And I am a maid. There is a great wall of status between us.{#ch18_2_125}"
    voice "ch18.2_l_043"
    l "You are a kind person. You treat all of us equally.{#ch18_2_126}"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch18.2_l_044"
    l "But I am the head maid. As the one who leads the other maids, I had to suppress these restless feelings.{#ch18_2_127}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch18.2_l_045"
    l "But I've reached my limit…!{#ch18_2_128}"
    $ show_sprites("サイト 平常 ポーズＡ")
    th "I see, so that's why she was acting so cold. Let me cheer up the downcast Louise.{#ch18_2_t015}"

    menu:
        "Louise is cute{#ch18_2_c04}":
            $ show_sprites("サイト 貴族服 ポーズＡ 笑い")
            voice "ch18.2_s_057"
            s "Louise is cute.{#ch18_2_129}"
            $ show_sprites("ルイズ メイド服 照れ ポーズＡ")
            $ update_sympathy(10, char_key="louise")
            $ tndl(80)
            voice "ch18.2_l_046"
            l "E-eeh!? Wh-what's this all of a sudden!{#ch18_2_130}"
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            voice "ch18.2_s_058"
            s "No, the way you try so desperately, your crying face, all of it is cute.{#ch18_2_131}"
            voice "ch18.2_l_047"
            l "A-awawa, awawawa…{#ch18_2_132}"
            jump ch18_2_0222_join
        "Don't worry about that kind of thing{#ch18_2_c05}":
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            voice "ch18.2_s_059"
            s "Don't worry about rank or position. If you like someone, just like them.{#ch18_2_133}"
            $ show_sprites("ルイズ メイド服 平常 ポーズＡ")
            $ update_sympathy(-10, char_key="louise")
            $ tndl(-80)
            voice "ch18.2_l_048"
            l "Master… Thank you.{#ch18_2_134}"
            jump ch18_2_0222_join
        "Cheer up{#ch18_2_c06}":
            $ show_sprites("サイト 貴族服 ポーズＡ 笑い")
            voice "ch18.2_s_060"
            s "Cheer up. I don't want to see you forcing yourself either.{#ch18_2_135}"
            voice "ch18.2_l_049"
            l "Master…{#ch18_2_136}"
            $ show_sprites("サイト 貴族服 平常 ポーズＡ")
            voice "ch18.2_s_061"
            s "I think it's fine to be more honest. You think so too, right, Louise?{#ch18_2_137}"
            $ show_sprites("ルイズ メイド服 ポーズＡ 悲しみ")
            voice "ch18.2_l_050"
            l "Master… Is it really okay for me to be honest?{#ch18_2_138}"
            $ show_sprites("サイト 貴族服 ポーズＡ 笑い")
            voice "ch18.2_s_062"
            s "It's fine, I'll allow it.{#ch18_2_139}"
            th "Oh, this is a good mood! Could it be a kiss just like this!? Is that the vibe?{#ch18_2_t016}"

    label ch18_2_0222_join:
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    # scene 0222 end -> next book chapter; part boundary: jump ch18_3.
    jump ch18_3
