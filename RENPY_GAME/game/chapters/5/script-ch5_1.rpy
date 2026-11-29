# RENPY_GAME/game/chapters/5/script-ch5_1.rpy
# Part 5_1: canonical JA source chapter_05_scenes0046-0057.txt lines 1-385
# (scenes 0046-0047, 100 voices: 50 Louise, 49 Saito, 1 voiced thought).
# EN base written from JA; JA/RU pairs live in tl/. Exact arguments:
# events_full chapter_05_scenes0046-0057.txt (scenes 0046-0047, events 2-1425).
# Choice targets / sympathy: sel1_1..sel1_3 (events 332-335), f.like_riz-=10
# (346-348), f.like_riz+=10 (440-442), goto *sel_join (365, 427).
# BG/CG/SPRITE/BGM/SE/LAYER/VIBRATE: no proven id->asset mapping ->
# PROVISIONAL, not ported (see WORKFLOW/reports/ch5/1.md); title cards only.
# Overlay K=47,48. script-ch5_2.rpy is a STUB to be replaced by part 5_2.

label ch5:

    # Etalon: reset tundere scale at chapter start.
    $ tndl(None)

    # JA line 7 / events_full 8: title card (scene 0046)
    call overlay_screen("title", "The Magical Girl Is Very Busy{#ch5_1_s46}") from _call_overlay_screen_47
    th "Hmm… Where am I? From the look of it, this place is a lot like the world I came from.{#ch5_1_t01}"
    th "Something that could give me a clue… Oh, there's a calendar.{#ch5_1_t02}"
    th "It's written in Japanese. Does that mean this is Japan?{#ch5_1_t03}"
    th "And yet… I feel like I'm looking at things from an awfully low viewpoint. I wonder why.{#ch5_1_t04}"
    $ fade_fx("flblack", new_music="bgmb06")
    stop sound
    play sound seb12
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ",))
    voice "ch5_l_001"
    l "Phew, I'm tired. I'm home, Saito. Were you a good boy?{#ch5_1_001}"
    voice "ch5_s_001"
    s "Good boy? I only just woke up, if you must know.{#ch5_1_002}"
    $ show_sprites(("ルイズ 学生服 ポーズＢ",))
    voice "ch5_l_002"
    l "So you were asleep. Well, you are a dog, I suppose.{#ch5_1_003}"
    voice "ch5_s_002"
    s "Am I treated like a dog here too…?{#ch5_1_004}"
    $ show_sprites(("ルイズ 笑い",))
    voice "ch5_l_003"
    l "You're hungry, aren't you? I brought your food too.{#ch5_1_005}"
    voice "ch5_s_003"
    s "Oh, thanks. Pretty thoughtful of you.{#ch5_1_006}"
    $ show_sprites(("ルイズ ポーズＡ 笑い",))
    voice "ch5_l_004"
    l "Here's your dog food. You can eat as much as you like, okay?{#ch5_1_007}"
    voice "ch5_s_004"
    s "…Huh?{#ch5_1_008}"
    $ show_sprites(("ルイズ 怒り",))
    voice "ch5_l_005"
    l "What, you don't like it? Then I'll take it away, okay?{#ch5_1_009}"
    voice "ch5_s_005"
    s "Um… Louise? Did I do something to put you in a bad mood?{#ch5_1_010}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5_l_006"
    l "Huh? What are you talking about?{#ch5_1_011}"
    voice "ch5_s_006"
    s "You can't serve dog food for dinner. I'm not actually a dog.{#ch5_1_012}"
    $ show_sprites(("ルイズ ポーズＢ 疑念",))
    voice "ch5_l_007"
    l "…You're not a dog.{#ch5_1_013}"
    voice "ch5_s_007"
    s "No, that's not what I mean.{#ch5_1_014}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ",))
    voice "ch5_l_008"
    l "Good grief, I don't know what you're talking about. Here, take a good look at your own face.{#ch5_1_015}"
    voice "ch5_s_008"
    s "I don't need a mirror to tell me that…{#ch5_1_016}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5_l_009"
    l "Just look, will you?{#ch5_1_017}"
    voice "ch5_s_009"
    s "What's supposed to be there? Hm? …Oh. It's a dog.{#ch5_1_018}"
    th "Whatever's in that mirror is a dog, no two ways about it. But it's supposed to be me.{#ch5_1_t05}"
    th "Which means the 'me' in the mirror is a dog, right?{#ch5_1_t06}"
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    voice "ch5_s_010"
    s "Hah!? A d-d-dog!?{#ch5_1_019}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5_l_010"
    l "Eek! What's that for, shouting all of a sudden?{#ch5_1_020}"

    # JA lines 100-102 / events_full 332-335: sel1_1, sel1_2, sel1_3
    $ choice_result = None
    menu:
        "Why am I a dog?!{#ch5_1_c01}":
            $ choice_result = "ch5_1_why"
        "Is it some kind of trick?{#ch5_1_c02}":
            $ choice_result = "ch5_1_trick"
        "Sorry, I startled you{#ch5_1_c03}":
            $ choice_result = "ch5_1_sorry"
    if choice_result == "ch5_1_why":
        jump ch5_1_why
    if choice_result == "ch5_1_trick":
        jump ch5_1_trick
    if choice_result == "ch5_1_sorry":
        jump ch5_1_sorry
    jump ch5_1_why

# events_full 336: label *sel1_1 (choice 1)
label ch5_1_why:

    voice "ch5_s_011"
    s "Why did I turn into a dog?!{#ch5_1_021}"
    # JA 105-106 / events_full 346-350: f.like_riz-=10 (clamp >=0);
    # ツンデレパラメータ -80 — tundere scale added ($ tndl)
    $ update_sympathy(-10, char_key="louise")
    $ show_sprites(("ルイズ ポーズＡ 呆れ",))
    $ tndl(-80)
    voice "ch5_l_011"
    l "Huh? What are you saying? Saito's been a dog from the start.{#ch5_1_022}"
    # events_full 365: goto *sel_join
    jump ch5_1_join

# events_full 366: label *sel1_2 (choice 2), no sympathy change
label ch5_1_trick:

    voice "ch5_s_012"
    s "Wait, wait. Let's think about this calmly.{#ch5_1_023}"
    voice "ch5_s_013"
    s "This is… Right! It's a photograph made to look like a mirror. That's it, isn't it?!{#ch5_1_024}"
    voice "ch5_s_014"
    s "Pasting up a picture of a dog to fool me? I'd never fall for a cheap trick like that…{#ch5_1_025}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5_l_012"
    l "What are you talking about? You're a dog by any standard.{#ch5_1_026}"
    voice "ch5_s_015"
    s "…It's true. My hands are a dog's hands.{#ch5_1_027}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5_l_013"
    l "That's what I've been telling you.{#ch5_1_028}"
    # events_full 427: goto *sel_join
    jump ch5_1_join

# events_full 428: label *sel1_3 (choice 3)
label ch5_1_sorry:

    voice "ch5_s_016"
    s "Sorry I startled you. I was just thrown off by the whole thing.{#ch5_1_029}"
    # JA 128-129 / events_full 440-444: f.like_riz+=10 (clamp <=255);
    # ツンデレパラメータ 80 — tundere scale added ($ tndl)
    $ update_sympathy(10, char_key="louise")
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    $ tndl(80)
    voice "ch5_l_014"
    l "I don't really get it, but whatever. You're a strange Saito.{#ch5_1_030}"
    th "From Louise's point of view, me looking like a dog is perfectly normal… isn't it.{#ch5_1_t07}"

# events_full 467: label *sel_join (branches rejoin; no jump in source)
label ch5_1_join:

    th "Even if this is inside a book… isn't this going a bit too far?{#ch5_1_t08}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5_l_015"
    l "Honestly, for a familiar dog, you certainly have a lot to complain about.{#ch5_1_031}"
    voice "ch5_s_017"
    s "I'm your familiar dog? Then what are you, Louise?{#ch5_1_032}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5_l_016"
    l "What are you going on about? I'm Louise, the magical girl.{#ch5_1_033}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5_l_017"
    l "Saito is my familiar, and he's a dog. Can't you even remember that? You really are a dog.{#ch5_1_034}"
    voice "ch5_s_018"
    s "Sigh… All right. I'll go along with that.{#ch5_1_035}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5_l_018"
    l "What's with that pitying look at your mistress? Don't you want dinner?{#ch5_1_036}"
    stop sound
    play sound seb10
    voice "ch5_s_019"
    s "Ugh… Y-yes, I'll eat.{#ch5_1_037}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5_l_019"
    l "Then you should have just said so from the start.{#ch5_1_038}"
    voice "ch5_s_020"
    s "Oh, no. Dinner was dog food, wasn't it…{#ch5_1_039}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5_l_020"
    l "What, you're saying you don't want it after all?{#ch5_1_040}"
    voice "ch5_s_021"
    s "No, certainly not! I'll eat it gratefully!{#ch5_1_041}"
    th "Sigh… Even if it's to help Louise, who would've thought I'd be eating like a dog while dressed as one.{#ch5_1_t09}"
    th "This is a little pathetic, isn't it…{#ch5_1_t10}"

    # events_full 613-630: BGM stop / fade / crossfade -> next(BK2B_01.ks)
label ch5_1_s47:

    # JA line 178 / events_full 638: second title card (scene 0047)
    call overlay_screen("title", "The Magical Girl Is Very Busy{#ch5_1_s47}") from _call_overlay_screen_48
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", new_music="bgma13")
    voice "ch5_s_022"
    s "Thank you for the meal.{#ch5_1_042}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 学生服 平常 ポーズＡ",))
    voice "ch5_l_021"
    l "You cleaned your bowl, I see.{#ch5_1_043}"
    voice "ch5_s_023"
    th "So this is what they call an animal's instinct… Pathetic, even to myself.{#ch5_1_t11}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5_l_022"
    l "What are you muttering about over there?{#ch5_1_044}"
    voice "ch5_s_024"
    s "It's nothing, really…{#ch5_1_045}"
    voice "ch5_s_025"
    s "Ah, Louise, by the way. There's something I want to ask you.{#ch5_1_046}"
    voice "ch5_s_026"
    s "What does a magical girl do, anyway? There's some goal, isn't there?{#ch5_1_047}"
    voice "ch5_l_023"
    l "Honestly, you can't even remember that? What a hopeless familiar.{#ch5_1_048}"
    voice "ch5_s_027"
    s "Sorry. Do me a favor and tell me.{#ch5_1_049}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5_l_024"
    l "Oh, fine. I'm the magical girl of love and justice, going around helping people in trouble!{#ch5_1_050}"
    $ show_sprites(("ルイズ ポーズＢ 笑い",))
    voice "ch5_l_025"
    l "When I find someone in trouble, I use magic to help them out!{#ch5_1_051}"
    voice "ch5_s_028"
    s "…Say, Louise. Can I ask one more thing?{#ch5_1_052}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5_l_026"
    l "Sure, ask away.{#ch5_1_053}"
    voice "ch5_s_029"
    s "…Can you actually use magic?{#ch5_1_054}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ",))
    voice "ch5_l_027"
    l "Of course I can! I'm a magical girl!{#ch5_1_055}"
    voice "ch5_s_030"
    s "Well, just because someone's a magical girl doesn't mean they can use magic.{#ch5_1_056}"
    $ show_sprites(("ルイズ 怒り ポーズＢ",))
    voice "ch5_l_028"
    l "Y-you're mocking me! I'll make you regret it — you'll see my magic's power!{#ch5_1_057}"
    voice "ch5_s_031"
    s "Huh? Wait, this development is…{#ch5_1_058}"
    $ fade_fx("flblack")
    stop sound
    play sound seb17
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    voice "ch5_s_032"
    s "Guhhhhh!{#ch5_1_059}"
    voice "ch5_l_029"
    l "Hmph. Do you know better now?{#ch5_1_060}"
    $ fade_fx("flblack")
    $ show_sprites(("ルイズ 学生服 ポーズＡ 怒り",))
    voice "ch5_s_033"
    s "Cough, cough… Isn't this just her usual magic going wrong?{#ch5_1_061}"
    voice "ch5_l_030"
    l "D-o y-o-u k-n-o-w n-o-w?{#ch5_1_062}"
    voice "ch5_s_034"
    s "Yes, I'm overwhelmed by Lady Louise's overflowing magical talent… guh!{#ch5_1_063}"
    $ show_sprites(("ルイズ ポーズＢ 笑い",))
    voice "ch5_l_031"
    l "If you understand, that's all that matters.{#ch5_1_064}"
    th "But this really does make her look like an ordinary magical girl.{#ch5_1_t12}"
    th "If all I have to do is help people in trouble, clearing this story should be easy.{#ch5_1_t13}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ",))
    voice "ch5_l_032"
    l "Hah. Truth is, it's a pain, so I don't really want to do it.{#ch5_1_065}"
    voice "ch5_s_035"
    s "…Huh?{#ch5_1_066}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5_l_033"
    l "Because helping people is just exhausting. And magic takes energy too.{#ch5_1_067}"
    voice "ch5_s_036"
    s "Um… Louise? You are a magical girl, aren't you?{#ch5_1_068}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5_l_034"
    l "Yes, I am. What? If you have something to say, say it plainly.{#ch5_1_069}"
    voice "ch5_s_037"
    s "Isn't a magical girl's job to help everyone?{#ch5_1_070}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5_l_035"
    l "That's why I do it — because it's my duty, so I have no choice. And besides…{#ch5_1_071}"
    voice "ch5_s_038"
    s "And besides?{#ch5_1_072}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ",))
    voice "ch5_l_036"
    l "If I leave people in trouble without helping them, I get cursed.{#ch5_1_073}"
    voice "ch5_s_039"
    s "Cursed? That's another troublesome bit of worldbuilding…{#ch5_1_074}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5_l_037"
    l "Setting? What do you mean?{#ch5_1_075}"
    voice "ch5_s_040"
    s "N-no, it's nothing. So tomorrow I have to go out and help people again, do I?{#ch5_1_076}"
    $ show_sprites(("ルイズ ポーズＡ 悲しみ",))
    voice "ch5_l_038"
    l "Yes. Ugh, I wish there were no people in trouble at all.{#ch5_1_077}"
    $ show_sprites(("ルイズ ポーズＢ 悲しみ",))
    voice "ch5_l_039"
    l "Ah, but if nobody were in trouble, I couldn't help anyone, and then I'd be cursed again… Right?{#ch5_1_078}"
    voice "ch5_s_041"
    s "That sounds cursed in a different sense, if you ask me.{#ch5_1_079}"
    $ show_sprites(("ルイズ ポーズＡ 悲しみ",))
    voice "ch5_l_040"
    l "Phew… I helped so many people today, I'm tired. Let's go to bed.{#ch5_1_080}"
    voice "ch5_s_042"
    s "Yeah, let's.{#ch5_1_081}"
    th "Hm? I'm a dog right now, aren't I? Which means I have to go out to the doghouse…{#ch5_1_t14}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5_l_041"
    l "Come on, what are you doing? We're going to bed.{#ch5_1_082}"
    voice "ch5_s_043"
    s "Right. Louise, could you open the door for me? I can't reach it.{#ch5_1_083}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ",))
    voice "ch5_l_042"
    l "All right, but where are you going?{#ch5_1_084}"
    voice "ch5_s_044"
    s "The doghouse, obviously. Where else would you tell me to sleep?{#ch5_1_085}"
    $ show_sprites(("ルイズ 平常 ポーズＡ",))
    voice "ch5_l_043"
    l "What are you talking about? There's no doghouse in this house.{#ch5_1_086}"
    voice "ch5_s_045"
    s "Huh? Are you telling me to sleep outside in the cold?{#ch5_1_087}"
    $ show_sprites(("ルイズ 呆れ ポーズＢ",))
    voice "ch5_l_044"
    l "Honestly, can't you remember even that? We always sleep together.{#ch5_1_088}"
    voice "ch5_s_046"
    s "Ah, right. Yeah, that's right, wasn't it!{#ch5_1_089}"
    th "So we sleep in the same bed. That's… kind of nice, actually.{#ch5_1_t15}"
    $ show_sprites(("ルイズ 平常 ポーズＢ",))
    voice "ch5_l_045"
    l "I'll change clothes, so get into bed first.{#ch5_1_090}"
    voice "ch5_s_047"
    s "Got it.{#ch5_1_091}"
    th "Whoa, Louise is changing right behind me!{#ch5_1_t16}"
    th "I should be used to the sight by now, but when I deliberately don't look, I end up wanting to see!{#ch5_1_t17}"
    $ fade_fx("flblack")
    $ fade_fx("ERROR", type="cg")
    stop sound
    play sound seb14
    voice "ch5_l_046"
    l "If you look over here, I won't forgive you, okay?{#ch5_1_092}"
    voice "ch5_s_048"
    s "I-I know that!{#ch5_1_093}"
    voice "ch5_l_047"
    l "…Sorry to keep you waiting.{#ch5_1_094}"
    th "Oh, Louise's arms are around me! Though, as always, there's nothing there.{#ch5_1_t18}"
    stop sound
    play sound seb14
    voice "ch5_l_048"
    l "Saito, were you just thinking something rude?{#ch5_1_095}"
    voice "ch5_s_049"
    s "No, no, certainly not.{#ch5_1_096}"
    voice "ch5_l_049"
    l "Good. Then it's fine.{#ch5_1_097}"
    $ fade_fx("flblack")
    voice "ch5_l_050"
    l "Well then, I'll turn off the light. Good night, Saito.{#ch5_1_098}"
    voice "ch5_s_050"
    s "Yeah. Good night, Louise.{#ch5_1_099}"
    th "Now, now… I wonder how this will turn out.{#ch5_1_t19}"

    # JA line 385 / events_full 1425: next(BK2B_02.ks) -> part 5_2
    jump ch5_2
