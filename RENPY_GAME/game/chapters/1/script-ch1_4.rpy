# RENPY_GAME/game/chapters/1/script-ch1_4.rpy
# Part 1_4: canonical JA source chapter_01_scenes0000-0011.txt lines 1690-2078.
# Scenes 0007 (book's end), 0008 (map M00/beach), 0009 (map M01/campsite, first choice branch).
# EN base written from JA; JA/RU translations in tl/{japanese,russian}.
# BGM/SE/CG/sprites/layers have no proven id-to-asset mapping and are not ported
# (see WORKFLOW/reports/ch1/4.md and WORKFLOW/reports/log.md).


label ch1_4:

    call overlay_screen("title", "{#ch1_4_1691}Survival Island") from _call_overlay_screen_8
    th "Well, if we can all live together without splitting up, finishing this book might not be impossible."
    th "From the ship's log Montmorency found, another ship should pass by in about a week."
    th "So I have to keep living like this for the time being…"
    th "…Hm? For the time being, like this?"
    th "Wait a minute. Everyone here except me is a girl. And every single one is either cute or beautiful!!"
    th "Could this be… what they commonly call a harem…?"
    stop music fadeout 1.0
    play music bgmb03  # PROVISIONAL: JA BGM bgmb03, no numeric K
    $ show_sprites("サイト 水着 照れ ポーズＡ")
    voice "ch1.s_098"
    s "Heh, heh heh heh…"
    $ show_sprites(("ルイズ 水着 ポーズＡ 怒り", "サイト"))
    voice "ch1.l_115"
    l "Hey! You idiot, Saito! Don't laugh like that, it's creepy!"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch1.s_099"
    s "L-Louise!!"
    $ show_sprites("ルイズ 平常")
    voice "ch1.l_116"
    l "I know you—you were probably fantasizing about something dirty and thoroughly enjoying it…"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch1.s_100"
    s "W-What makes you think that…?"
    $ show_sprites("ルイズ 平常 水着 ポーズＢ")
    voice "ch1.l_117"
    l "But still!!!"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch1.l_118"
    l "As long as I'm leader, I won't let you do as you please, Saito!"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_119"
    l "Don't you forget it!!!"
    $ show_sprites("サイト 平常")
    voice "ch1.s_101"
    s "Yes, yes, I understand. Leader."
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch1.l_120"
    l "Ugh. Don't you dare make fun of me!"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch1.s_102"
    s "Yes, yes."
    th "Seven days until help arrives. Looks like we won't be bored at all. As long as everyone's here—and Louise too…"
    # JA events_full 6108: SET bookdone — scene 0007 closes the book (service
    # call, not ported). This is the real ending; control goes to chapter 2.
    jump ch2

label ch1_4_s8:

    call overlay_screen("title", "{#ch1_4_1776}Survival Island") from _call_overlay_screen_9
    stop music fadeout 1.0
    play music bgm04  # PROVISIONAL: JA BGM bgm04, no numeric K
    $ show_sprites(("ルイズ 平常 水着 ポーズＡ", "サイト 平常 水着 ポーズＡ"))
    voice "ch1.l_121"
    l "First things first for cooking: we need to get ingredients."
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch1.s_103"
    s "Ingredients? Tiffania and Cattleya are already doing that, aren't they?"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_122"
    l "They're over in the jungle. We'll do it here, on our side."
    voice "ch1.s_104"
    s "…So, fish, then."
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch1.l_123"
    l "That's right. So, right away— hmm?"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch1.s_105"
    s "Hmm? Something wrong?"
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1.l_124"
    l "Fish… How do you catch them, I wonder?"
    $ show_sprites("サイト 水着 呆れ ポーズＢ")
    voice "ch1.s_106"
    s "…Hah?"
    $ show_sprites("ルイズ 水着 ポーズＢ 悲しみ")
    voice "ch1.l_125"
    l "You don't catch them with your bare hands… Surely not."
    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1.s_107"
    s "Well, normally you don't catch them that way."
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch1.l_126"
    l "Then how do you catch them? Tell me."
    $ show_sprites("サイト ポーズＢ")
    voice "ch1.s_108"
    s "{#ch1_4_1817}……"
    th "The Louise in this book probably doesn't know anything about fishing."
    $ show_sprites(("サイト 疑念", "サイト 平常 ポーズＡ"))
    voice "ch1.s_109"
    s "…All right. Wait here a moment."
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch1.l_127"
    l "{#ch1_4_1825}Eh?"
    voice "ch1.s_110"
    s "We don't have any gear. I'll look around the campsite for something."
    $ show_sprites("ルイズ 水着 呆れ ポーズＢ")
    voice "ch1.l_128"
    l "You need… equipment?"
    voice "ch1.s_111"
    s "Yeah. I'll be right back, so wait for me."
    $ show_sprites("ルイズ 水着 ポーズＡ 悲しみ")
    voice "ch1.l_129"
    l "…Mm."
    th "{#ch1_4_1841}　・　・"
    $ show_sprites(("ルイズ 水着 ポーズＡ 呆れ", "サイト 平常 水着 ポーズＡ"))
    voice "ch1.s_112"
    s "Sorry I took so long!"
    $ show_sprites("ルイズ 水着 ポーズＡ 悲しみ")
    voice "ch1.l_130"
    l "…You're slow."
    voice "ch1.s_113"
    s "Don't be unreasonable. I hurried as fast as I could."
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch1.l_131"
    l "You said you'd be right back…"
    $ show_sprites("サイト ポーズＢ")
    voice "ch1.s_114"
    s "No, that was just a figure of speech…"
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_132"
    l "Hmph… Fine. More importantly, did you find any gear?"
    voice "ch1.s_115"
    s "More or less. There wasn't a fishing rod, of course, but…"
    $ show_sprites("ルイズ 水着 ポーズＡ 呆れ")
    voice "ch1.l_133"
    l "…A fishing rod?"
    $ show_sprites("サイト ポーズＡ")
    voice "ch1.s_116"
    s "It's what you need to catch fish."
    voice "ch1.l_134"
    l "And you can still catch fish without one?"
    voice "ch1.s_117"
    s "Sure. If you don't have one, you just make one."
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_135"
    l "Make one…?"
    $ show_sprites("サイト ポーズＢ")
    voice "ch1.s_118"
    s "I found a bunch of things that could work. Then I just put them together…"
    $ show_sprites("ルイズ ポーズＡ 悲しみ")
    voice "ch1.l_136"
    l "Wood, string, and… wire?"
    voice "ch1.s_119"
    s "Ideally I'd need a lot more, but this is enough for the bare minimum."
    $ show_sprites("ルイズ 呆れ")
    voice "ch1.l_137"
    l "{#ch1_4_1883}……"
    voice "ch1.s_120"
    s "So, you just sort of slap it together like this…"
    $ show_sprites("サイト ポーズＡ 笑い")
    voice "ch1.s_121"
    s "There. All done."
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_138"
    l "…This can catch fish?"
    $ show_sprites("サイト 平常")
    voice "ch1.s_122"
    s "It won't work for anything too big, but I'll show you once. Seeing is believing, right?"
    voice "ch1.s_123"
    s "Now, bait… maybe under a rock…"
    $ show_sprites("ルイズ 水着 怒り ポーズＢ")
    voice "ch1.l_139"
    l "Eek! Wh-what is that creepy thing?!"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch1.s_124"
    s "What is it? Bait for fishing."
    $ show_sprites("サイト 平常")
    voice "ch1.s_125"
    s "Attach it to the end… and cast it into the sea! After that, just relax until a fish bites."
    $ show_sprites("ルイズ 平常 水着 ポーズＢ")
    voice "ch1.l_140"
    l "So you can't catch them right away, then."
    voice "ch1.s_126"
    s "Depends. Sometimes they bite nonstop, sometimes you get nothing."
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch1.l_141"
    l "Hm."
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch1.s_127"
    s "Which one is it here… Oh, here we go! This might be a good spot. Got 'im!! One fish down!"
    $ show_sprites("ルイズ 水着 ポーズＢ 笑い")
    voice "ch1.l_142"
    l "Wow…"
    $ show_sprites("サイト 水着 ポーズＡ 笑い")
    voice "ch1.s_128"
    s "Feels good. At this rate we can catch enough not to go hungry."
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch1.l_143"
    l "Amazing! You're amazing, Saito!"
    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_129"
    s "Huh? You think so?"
    voice "ch1.l_144"
    l "Yes! I could never do this on my own! You should have more confidence in yourself."
    menu:
        "Oh, thank you.":
            jump ch1_4_s8_thanks
        "It was nothing.":
            jump ch1_4_s8_nothing
        "Anyone would know that.":
            jump ch1_4_s8_anyone

label ch1_4_s8_thanks:

    $ show_sprites("サイト 水着 照れ ポーズＡ")
    voice "ch1.s_130"
    s "Um… That is, thank you."
    # 【好感度】 source line 1935: riz up (f.like_riz+=10 in events_full)
    $ update_sympathy(10, char_key="louise")
    # 【好感度】 source line 1936: tundere parameter 80: no separate Ren'Py mechanic (DEFERRED)
    $ show_sprites("ルイズ 水着 ポーズＡ 笑い")
    $ tndl(80)
    voice "ch1.l_145"
    l "What? Are you blushing? Heh, you have a cute side too, I suppose."
    $ show_sprites("サイト ポーズＢ")
    voice "ch1.s_131"
    s "N-no way!"
    jump ch1_4_s8_join

label ch1_4_s8_nothing:

    $ show_sprites("サイト 平常 水着 ポーズＡ")
    voice "ch1.s_132"
    s "N-no, it was nothing. I just happened to have done it before. It was pure luck, really."
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch1.l_146"
    l "Honestly, when someone compliments you, you should just accept it gracefully."
    jump ch1_4_s8_join

label ch1_4_s8_anyone:

    $ show_sprites("サイト 呆れ")
    voice "ch1.s_133"
    s "A-anyone would know that!"
    # 【好感度】 source line 1955: riz down (f.like_riz-=10 in events_full)
    $ update_sympathy(-10, char_key="louise")
    # 【好感度】 source line 1956: tundere parameter -80: no separate Ren'Py mechanic (DEFERRED)
    $ tndl(-80)
    jump ch1_4_s8_join

label ch1_4_s8_join:

    $ show_sprites("ルイズ 水着 ポーズＡ 疑念")
    voice "ch1.l_147"
    l "…Excuse me for not knowing."
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch1.s_134"
    s "Eh!? N-no, I didn't mean it that way."
    $ show_sprites("ルイズ 平常 水着 ポーズＡ")
    voice "ch1.l_148"
    l "Well, whatever. I'm in a good mood, so I'll forgive you."
    th "Damn. I said something I shouldn't have."
    $ show_sprites("ルイズ 水着 ポーズＡ 笑い")
    voice "ch1.l_149"
    l "Hey, hey! More importantly, let me try too."
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch1.s_135"
    s "Fine, fine. Here."
    $ show_sprites("ルイズ 水着 ポーズＢ 笑い")
    voice "ch1.l_150"
    l "Heh, thanks. All right, I'll catch a whole bunch!"
    # End of scene 0008 (MAPDEST move): return to the map via the wrapper.
    return

label ch1_4_s9:

    call overlay_screen("title", "{#ch1_4_1983}Survival Island") from _call_overlay_screen_10
    stop music fadeout 1.0
    play music bgm06  # PROVISIONAL: JA BGM bgm06, no numeric K
    $ show_sprites(("ルイズ 平常 水着 ポーズＡ", "サイト 平常 水着 ポーズＡ"))
    voice "ch1.l_151"
    l "All right! Now let's clean up!"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch1.s_136"
    s "Clean? Weren't we supposed to cook?"
    $ show_sprites("ルイズ ポーズＢ")
    voice "ch1.l_152"
    l "It's still too early for a meal. But we can't just sit around doing nothing, either."
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch1.s_137"
    s "No, what I meant was…"
    th "I was asking whether you could actually cook, though…"
    $ show_sprites(("サイト 疑念", "ルイズ 平常 水着 ポーズＢ"))
    voice "ch1.l_153"
    l "Nobody was assigned to cleaning, and if we don't keep things in order, we might be in trouble when it matters."
    $ show_sprites("サイト 平常")
    voice "ch1.s_138"
    s "Well, I suppose that's true, but…"
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch1.l_154"
    l "Somebody has to do it, so it might as well be me."
    $ show_sprites("キュルケ 平常 水着 ポーズＡ")
    voice "ch1.k_041"
    k "Oh, Louise. What are you doing?"
    $ show_sprites("ルイズ ポーズＢ 悲しみ")
    voice "ch1.l_155"
    l "{#ch1_4_2023}……"
    $ show_sprites("キュルケ 呆れ ポーズＢ")
    voice "ch1.k_042"
    k "Come on, you don't have to ignore me. Right, darling?"
    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1.s_139"
    s "Aah… Well, maybe so."
    $ show_sprites("キュルケ ポーズＡ 笑い")
    voice "ch1.k_043"
    k "Hmm, cleaning? Scoring points is hard work, isn't it."
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch1.s_140"
    s "Scoring points?"
    $ show_sprites("キュルケ 水着 ポーズＡ 呆れ")
    voice "ch1.k_044"
    k "This is to rack up points for the vote, isn't it? You're not confident, so you're showing off like this, aren't you?"
    $ show_sprites("サイト ポーズＡ")
    voice "ch1.s_141"
    s "…Hey, Kirche. There's a limit to what you should and shouldn't say—"
    $ show_sprites("ルイズ 平常 水着 ポーズＢ")
    voice "ch1.l_156"
    l "…Saito. Don't worry about it."
    voice "ch1.s_142"
    s "{#ch1_4_2048}Louise."
    $ show_sprites("ルイズ ポーズＡ")
    voice "ch1.l_157"
    l "She can say whatever she likes. People who are watching will understand."
    $ show_sprites("サイト ポーズＢ")
    voice "ch1.s_143"
    s "{#ch1_4_2053}……"
    $ show_sprites("キュルケ 平常 水着 ポーズＡ")
    voice "ch1.k_045"
    k "Well, you'd best try your hardest. Especially after yesterday's blunder."
    $ show_sprites("ルイズ 水着 ポーズＡ 悲しみ")
    voice "ch1.s_144"
    s "{#ch1_4_2060}Louise…"
    menu:
        "Don't worry about it.":
            jump ch1_4_s9_dontmind
        "I'm watching, you know.":
            jump ch1_5_s9_watch
        "Everyone understands, I'm sure.":
            jump ch1_5_s9_everyone

label ch1_4_s9_dontmind:

    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch1.s_145"
    s "Louise, I said don't worry. Even Kirche didn't mean any…"
    # 【好感度】 source line 2068: riz down (f.like_riz-=10 in events_full)
    $ update_sympathy(-10, char_key="louise")
    # 【好感度】 source line 2069: tundere parameter -80: no separate Ren'Py mechanic (DEFERRED)
    $ show_sprites("ルイズ 怒り ポーズＢ")
    $ tndl(-80)
    voice "ch1.l_158"
    l "Were you going to say she didn't mean it?"
    $ show_sprites("サイト 水着 ポーズＡ 呆れ")
    voice "ch1.s_146"
    s "{#ch1_4_2072}Ugh…"
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch1.l_159"
    l "Sorry, but I'm not that soft-hearted."
    $ show_sprites("サイト 水着 ポーズＡ 悲しみ")
    voice "ch1.s_147"
    s "{#ch1_4_2077}Louise…"

    # → next scene 9 (source line 2078): branch join is in part 1_5
    jump ch1_5_s9_join

# End of part 1_4 (canonical source line 2078).
jump ch1_5
