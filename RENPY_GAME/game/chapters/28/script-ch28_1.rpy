label ch28:

    call overlay_screen("title", "Siesta and Rivel{#ch28_1_title}") from _call_overlay_screen_172

    # scene 0302: library; source [TITLE title("『シエスタとリーヴル』")].
    # [LIKE eval(exp="f.tundere=245")] at scene start -> zero_tundele (PROVISIONAL, precedent ch27_1).
    $ renpy.store.zero_tundele = 245
    # scene transition / BGM: [BG stage hide],[EVENT_CG hide],[BGM stop=0]+[BGM play=bgmb02];
    #   rendered black/title-card layer scaffolding -> $ fade_fx (AGENTS §6); BG symbolic PROVISIONAL.
    $ fade_fx("控え室２ 昼", hide=True, new_music="bgmb02")
    # [BGM source=bgmb02]; source BG `控え室２(昼=true)` -> `控え室２ 昼` PROVISIONAL (symbolic id, AGENTS §11.6).

    $ show_sprites("サイト_基本服_悲しみ_poseA_center")
    th "Louise can remember her name, but that's all. She still won't remember me.{#ch28_t001}"
    voice "ch28_s_001"
    s "Hey, Rivel, there aren't any books left, are there?{#ch28_001}"
    $ show_sprites(None)
    $ show_sprites("リーヴル_基本服_平常_poseB_left")
    $ show_sprites("サイト_right")
    voice "ch28_riv_001"
    riv "Yes. Those are all the books in which Louise-san's heart could be sensed.{#ch28_002}"
    $ show_sprites("サイト_poseB")
    voice "ch28_s_002"
    s "Then why can Louise remember only her name?{#ch28_003}"
    $ show_sprites("ルーブル_悲しみ")
    voice "ch28_riv_002"
    riv "That… Even if you say it to me…{#ch28_004}"
    $ show_sprites("サイト_呆れ_poseA")
    voice "ch28_s_003"
    s "Rivel! If you don't know, who can I ask…?{#ch28_005}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("テクスト_基本服_悲しみ_poseA_left")
    voice "ch28_tex_001"
    tex "Saito, calm down. You're barking up the wrong tree blaming Master. A gentleman wouldn't take it out on a lady.{#ch28_006}"
    $ show_sprites("サイト_poseB")
    s "‥‥‥‥。{#ch28_007}"
    $ show_sprites("サイト_平常_poseA")
    voice "ch28_s_004"
    s "You're right… Sorry, Rivel.{#ch28_008}"
    th "It's not Rivel's fault… The books are what took Louise's heart.{#ch28_t002}"
    $ show_sprites("テクスト hide")
    $ show_sprites("リーヴル_poseA_left")
    voice "ch28_riv_003"
    riv "No, if anything, I'm sorry I couldn't help…{#ch28_009}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("ルイズ_基本服_悲しみ_poseA_left")
    voice "ch28_l_001"
    l "It's my fault that I can't remember anything. I'm sorry… It's my fault…{#ch28_010}"
    voice "ch28_s_005"
    s "Louise…{#ch28_011}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_基本服_悲しみ_poseA_right")
    voice "ch28_si_001"
    si "Miss Vallière… Do you truly not remember anything at all?{#ch28_012}"
    $ show_sprites("ルイズ_poseB")
    voice "ch28_l_002"
    l "Yes… Nothing at all, except my name…{#ch28_013}"
    voice "ch28_si_002"
    si "Is that so…?{#ch28_014}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("リーヴル_right")
    voice "ch28_riv_004"
    riv "It might be a matter of time… We should watch how things go for a while, then decide what to do.{#ch28_015}"
    voice "ch28_riv_005"
    riv "If time passes, Louise-san's memories might return…{#ch28_016}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("テクスト_right")
    voice "ch28_tex_002"
    tex "Well, she has definitely regained her heart, at least.{#ch28_017}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("シエスタ_poseB_left")
    voice "ch28_si_003"
    si "Time…?{#ch28_018}"
    $ show_sprites("テクスト hide")
    $ show_sprites("サイト_呆れ_poseB_right")
    s "‥‥‥‥。{#ch28_019}"
    $ show_sprites("サイト_poseA")
    voice "ch28_s_006"
    s "\"A little longer,\" huh… How long is that?{#ch28_020}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("リーヴル_left")
    voice "ch28_riv_006"
    riv "I don't know. Whether it's tomorrow, ten days from now, or a hundred days…{#ch28_021}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_怒り_poseA_right")
    voice "ch28_si_004"
    si "No way! A hundred days?!{#ch28_022}"
    $ show_sprites("リーヴル_呆れ")
    voice "ch28_riv_007"
    riv "That's only the extreme possibility. I don't want to think it would take that long, either.{#ch28_023}"
    $ show_sprites("リーヴル_悲しみ")
    voice "ch28_riv_008"
    riv "But for now, I think all we can do is watch. Her heart has definitely returned…{#ch28_024}"
    $ show_sprites("シエスタ_悲しみ")
    voice "ch28_si_005"
    si "Miss Rivel…{#ch28_025}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_right")
    voice "ch28_s_007"
    s "Louise…{#ch28_026}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("ルイズ_呆れ_poseB_left")
    voice "ch28_l_003"
    l "I… I… No, I don't know. I can't remember anything except my name.{#ch28_027}"
    $ show_sprites("サイト_平常_poseA")
    voice "ch28_s_008"
    s "…You don't have to push yourself like that.{#ch28_028}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("シエスタ_怒り_poseB_left")
    voice "ch28_si_006"
    si "Saito-san!?{#ch28_029}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_悲しみ_poseA_left")
    voice "ch28_l_004"
    l "But because of me, you're all being put out…{#ch28_030}"
    voice "ch28_s_009"
    s "Even so, Louise doesn't need to push herself.{#ch28_031}"
    voice "ch28_s_010"
    s "It's not Louise's fault. If anything, she's the victim.{#ch28_032}"
    voice "ch28_l_005"
    l "‥‥‥‥。{#ch28_033}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("シエスタ_悲しみ_poseA_left")
    voice "ch28_si_007"
    si "We have no choice but to believe… Frustrating, but we can't do anything anymore.{#ch28_034}"
    $ show_sprites("サイト_悲しみ_poseB")
    voice "ch28_s_011"
    s "Isn't there nothing to do but believe…? Frustrating, but we can't do anything anymore.{#ch28_035}"
    voice "ch28_s_012"
    s "If Louise's heart has returned… we have no choice but to believe her memories will return soon.{#ch28_036}"
    voice "ch28_si_008"
    si "‥‥‥‥。{#ch28_037}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("リーヴル_平常_poseB_left")
    voice "ch28_riv_009"
    riv "Saito-san has done everything possible. I think so.{#ch28_038}"
    voice "ch28_s_013"
    s "…I see.{#ch28_039}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("テクスト_平常_left")
    voice "ch28_tex_003"
    tex "Getting too impatient isn't good, either. Just because you act doesn't mean things will always turn out for the better.{#ch28_040}"
    $ show_sprites("サイト_平常_poseA")
    voice "ch28_s_014"
    s "Yeah… you're right…{#ch28_041}"
    $ show_sprites("テクスト hide")
    $ show_sprites("シエスタ_left")
    voice "ch28_si_009"
    si "Saito-san…{#ch28_042}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("リーヴル_poseA_left")
    voice "ch28_riv_010"
    riv "For now, we should probably have Louise-san stay in the library for a while.{#ch28_043}"
    voice "ch28_riv_011"
    riv "Even if it comes to recovering her memories, staying near books may have a stronger effect.{#ch28_044}"
    voice "ch28_s_015"
    s "Well, that's probably for the best, isn't it? What do you say, Louise?{#ch28_045}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("ルイズ_悲しみ_poseB_left")
    voice "ch28_l_006"
    l "Even if you ask me what would be best, I don't know anything…{#ch28_046}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_悲しみ_poseA_right")
    voice "ch28_si_010"
    si "‥‥‥‥。{#ch28_047}"
    $ show_sprites("ルイズ_平常")
    voice "ch28_l_007"
    l "If it's better for me to stay here, I'll go along with that.{#ch28_048}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("サイト_平常_poseA_right")
    voice "ch28_s_016"
    s "I see. Then, Rivel, sorry, but please take care of Louise a little longer.{#ch28_049}"
    $ show_sprites("サイト hide")
    $ show_sprites("リーヴル_right")
    voice "ch28_riv_012"
    riv "Yes, understood.{#ch28_050}"
    $ show_sprites("ルイズ_悲しみ_poseA")
    voice "ch28_l_008"
    l "…Hey, what about Saito?{#ch28_051}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("サイト_悲しみ_right")
    voice "ch28_s_017"
    s "Huh? What do you mean…{#ch28_052}"
    $ show_sprites("サイト_呆れ")
    th "…Huh? Now that you mention it, what am I supposed to do?{#ch28_t003}"
    th "But I am Louise's familiar, after all. And it doesn't feel like returning to the academy now would make much difference…{#ch28_t004}"
    th "But I am Louise's familiar, after all. And returning to the academy now doesn't seem to make much difference anyway…{#ch28_t005}"
    voice "ch28_s_018"
    s "That may be true… But I can't just stay in the library forever…{#ch28_053}"
    $ show_sprites(None)
    $ show_sprites("リーヴル_left")
    $ show_sprites("テクスト_right")
    voice "ch28_riv_013"
    riv "I don't mind. And it seems Louise-san prefers that, too.{#ch28_054}"
    voice "ch28_tex_004"
    tex "Well, this is a chance to show a man's mettle, isn't it?{#ch28_055}"
    $ show_sprites(None)
    $ show_sprites("ルイズ_悲しみ_left")
    $ show_sprites("サイト_照れ_right")
    voice "ch28_s_019"
    s "Mettle…?{#ch28_056}"
    voice "ch28_l_009"
    l "Saito…{#ch28_057}"
    th "Ugh… Don't look at me with eyes like an abandoned puppy…{#ch28_t006}"
    $ show_sprites("サイト_平常")
    voice "ch28_s_020"
    s "…A-All right. All right. I'll stay here too until Louise's memories return.{#ch28_058}"
    $ show_sprites("サイト hide")
    $ show_sprites("シエスタ_怒り_poseA_right")
    voice "ch28_si_011"
    si "――――!{#ch28_059}"
    $ show_sprites("ルイズ_照れ")
    voice "ch28_l_010"
    l "…Thank you, Saito.{#ch28_060}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("リーヴル_right")
    voice "ch28_riv_014"
    riv "Yes, that would be best.{#ch28_061}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("サイト_照れ_right")
    voice "ch28_s_021"
    s "Well, I am Louise's familiar, after all.{#ch28_062}"
    $ show_sprites("ルイズ hide")
    $ show_sprites("テクスト_笑い_left")
    voice "ch28_tex_005"
    tex "What? Are you blushing? Goodness, Saito, you're still a child.{#ch28_063}"
    $ show_sprites("サイト_疑念")
    s "‥‥‥‥。{#ch28_064}"
    th "To think… a penguin would treat me like a child…{#ch28_t007}"
    $ show_sprites("サイト_平常_poseB")
    voice "ch28_s_022"
    s "A-Anyway, that's how it is, so, Siesta…{#ch28_065}"
    $ show_sprites("テクスト hide")
    $ show_sprites("シエスタ_平常_left")
    voice "ch28_si_012"
    si "…Huh!? Y-Yes! What is it?{#ch28_066}"
    $ show_sprites("サイト_呆れ_poseA")
    voice "ch28_s_023"
    s "No, I've ended up staying, so I was asking you to go back to the academy…{#ch28_067}"
    $ show_sprites("シエスタ_呆れ_poseB")
    voice "ch28_si_013"
    si "…I don't want to.{#ch28_068}"
    $ show_sprites("サイト_疑念")
    voice "ch28_s_024"
    s "…What?{#ch28_069}"
    $ show_sprites("シエスタ_怒り_poseA")
    voice "ch28_si_014"
    si "I won't return. If Saito-san is staying, I will stay here too.{#ch28_070}"
    $ show_sprites("サイト_呆れ")
    voice "ch28_s_025"
    s "No, well, 'staying' doesn't necessarily mean…{#ch28_071}"
    $ show_sprites("シエスタ_平常")
    voice "ch28_si_015"
    si "No one knows when Miss Vallière's memories will return.{#ch28_072}"
    voice "ch28_si_016"
    si "If so, wouldn't she need someone to look after her until then?{#ch28_073}"
    voice "ch28_si_017"
    si "It might last a long time. And then meals, cleaning, and such would be needed, wouldn't they?{#ch28_074}"
    $ show_sprites("サイト_poseB")
    voice "ch28_s_026"
    s "Is that… really… the case?{#ch28_075}"
    $ show_sprites("シエスタ_怒り")
    voice "ch28_si_018"
    si "It is! It certainly is!{#ch28_076}"
    $ show_sprites("サイト_悲しみ")
    voice "ch28_s_027"
    s "But that would put Siesta out… A little of it, I could manage alone…{#ch28_077}"
    voice "ch28_si_019"
    si "It's no trouble! I want to do it!{#ch28_078}"
    $ show_sprites("サイト_poseA")
    voice "ch28_s_028"
    s "Umm… Rivel, is it okay to add one more person?{#ch28_079}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("リーヴル_呆れ_poseB_left")
    voice "ch28_riv_015"
    riv "…Why ask me? Saito-san can decide, can't he?{#ch28_080}"
    voice "ch28_s_029"
    s "Well, but… you're the one managing it, Rivel.{#ch28_081}"
    $ show_sprites("リーヴル_悲しみ")
    voice "ch28_riv_016"
    riv "Sigh… Well, I don't mind.{#ch28_082}"
    $ show_sprites("リーヴル_平常_poseA")
    voice "ch28_riv_017"
    riv "There's a simple kitchen, and it wouldn't really hinder Siesta-san's cooking…{#ch28_083}"
    voice "ch28_riv_018"
    riv "Besides, Siesta-san has been looking after Louise-san until now, so I think there's no problem…{#ch28_084}"
    th "…Come to think of it, that's true too.{#ch28_t008}"
    $ show_sprites("リーヴル hide")
    $ show_sprites("シエスタ_悲しみ_poseA_left")
    voice "ch28_si_020"
    si "Saito-san… Please. Let me stay here too. I'll take care of everything I can.{#ch28_085}"
    voice "ch28_s_030"
    s "A-All right. I'm counting on you, Siesta.{#ch28_086}"
    $ show_sprites("シエスタ_笑い")
    voice "ch28_si_021"
    si "Yes!{#ch28_087}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("テクスト_笑い_left")
    voice "ch28_tex_006"
    tex "A maid giving it her all in care… Oh my, what a blessing for a man.{#ch28_088}"
    $ show_sprites("サイト_疑念")
    voice "ch28_s_031"
    s "…………。{#ch28_089}"
    $ show_sprites("サイト hide")
    $ show_sprites("リーヴル_right")
    voice "ch28_riv_019"
    riv "Then I'll return to my duties. If anything happens, please tell me.{#ch28_090}"
    voice "ch28_tex_007"
    tex "Well then, see you, Saito. I'll return to my work, ladies.{#ch28_091}"
    $ show_sprites(None)
    $ show_sprites("シエスタ_平常_left")
    $ show_sprites("サイト_呆れ_right")
    voice "ch28_s_032"
    s "A-Ah…{#ch28_092}"
    voice "ch28_si_022"
    si "Well then, Miss Vallière, please lie down.{#ch28_093}"
    voice "ch28_si_023"
    si "For now, I think the best thing is to rest.{#ch28_094}"
    $ show_sprites("シエスタ hide")
    $ show_sprites("ルイズ_悲しみ_poseB_left")
    voice "ch28_l_011"
    l "…Yeah, okay.{#ch28_095}"
    th "Louise's memories, huh… I hope they come back soon…{#ch28_t009}"

    # scene end → next scene 303 (part boundary; chapter split per AGENTS.md §3).
    # [SE stop] + [BGM stop=2000]; scene blackout -> $ fade_fx("flblack", hide=True); BGM fadeout.
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)

    jump ch28_2

# TEMPORARY E7 reservation only; part 2 is NOT ported. Replace with script-ch28_2.rpy `label ch28_2`.
label ch28_2:
    return  # PROVISIONAL placeholder; no scene content invented
