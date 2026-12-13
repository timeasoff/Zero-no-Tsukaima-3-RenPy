# ============================================================
# Chapter 28, part 2 - script-ch28_2.rpy
# JA canon: chapter_28_scenes0302-0311.txt, scene 0303 = 114 voiced + 4 unvoiced lines + 22 thoughts.
# label ch28_2; sprite_choice with 4 targets; jump ch28_3 (convergence scene 304).
# Naming per AGENTS.md §3: part 2+ -> `ch28.2_<spk>_<NNN>`, tags
# `{#ch28_2_NNN}` / `{#ch28_2_tNNN}`; manifest part = ch28_2.
# PROVISIONAL: sprite tags (no sprite_tag_map.csv entries), BGM symbol names,
#   hub texts, title card; SE stop not ported as separate effect (USER DECISION open).
# ============================================================

label ch28_2:

    # scene 0303: title card repeats from 0302; [BGM stop=0]+[BGM play=bgmb03].
    call overlay_screen("title", "Siesta and Rivel{#ch28_2_title}") from _call_overlay_screen_173

    stop music fadeout 0.0
    play music "bgmb03"  # symbolic BGM PROVISIONAL; block 1
    voice "ch28.2_l_001"
    l "Snore… snore……{#ch28_2_001}"
    voice "ch28.2_s_001"
    s "Louise… Are you already asleep?{#ch28_2_002}"
    voice "ch28.2_si_001"
    si "I'm sure she's simply exhausted.{#ch28_2_003}"
    voice "ch28.2_si_002"
    si "Everyone around her knows who she is, but she can't\nremember any of them\nat all.{#ch28_2_004}"
    $ show_sprites("シエスタ_基本服_悲しみ_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch28.2_si_003"
    si "That's why she's so terribly anxious, I think.\nAnd the worst part is, we have no idea\nwhen her memories will come back.{#ch28_2_005}"
    $ show_sprites("サイト_悲しみ")
    voice "ch28.2_s_002"
    s "I see……\nTo Louise right now, we're complete strangers, aren't we.{#ch28_2_006}"
    voice "ch28.2_si_004"
    si "Yes…… Miss Vallière must be\nunder a great deal of mental strain.{#ch28_2_007}"
    voice "ch28.2_s_003"
    s "You wake up and everyone's a stranger…… Huh.{#ch28_2_008}"
    $ show_sprites("サイト_poseB")
    s "…………{#ch28_2_009}"
    $ show_sprites("シエスタ_呆れ_poseB")
    voice "ch28.2_si_005"
    si "……Saito-san?\nIs something wrong?{#ch28_2_010}"
    $ show_sprites("サイト_poseA")
    voice "ch28.2_s_004"
    s "No…… I was just remembering\nthe first time I came here.{#ch28_2_011}"
    voice "ch28.2_s_005"
    s "Back then I didn't understand a thing……\nAnd suddenly they're calling me a familiar, a commoner.{#ch28_2_012}"
    voice "ch28.2_s_006"
    s "They threw all sorts of nonsense at me,\nand I thought, what kind of dream is this?{#ch28_2_013}"
    $ show_sprites("シエスタ_悲しみ")
    voice "ch28.2_si_006"
    si "Saito-san……{#ch28_2_014}"
    voice "ch28.2_s_007"
    s "So maybe Louise feels the same way now.\nExcept I haven't lost my memories, of course.{#ch28_2_015}"
    voice "ch28.2_si_007"
    si "…………{#ch28_2_016}"
    voice "ch28.2_si_008"
    si "You're right…… Saito-san, you came from\nfar away too, didn't you?\nLike my grandfather.{#ch28_2_017}"
    $ show_sprites("サイト_平常")
    voice "ch28.2_s_008"
    s "Ah…… W-well, yeah.{#ch28_2_018}"
    voice "ch28.2_si_009"
    si "And then, someday, you'll go back home……{#ch28_2_019}"
    $ show_sprites("サイト_悲しみ")
    voice "ch28.2_s_009"
    s "Huh?\nAh, um…… Siesta?{#ch28_2_020}"
    $ show_sprites("シエスタ_poseA")
    voice "ch28.2_si_010"
    si "If you were gone, Saito-san,\nI…{#ch28_2_021}"
    $ show_sprites("シエスタ_怒り")
    voice "ch28.2_si_011"
    si "No! Don't even think about you\ndisappearing!{#ch28_2_022}"
    voice "ch28.2_si_012"
    si "If you have to go back, then I'll\njust follow you, won't that do?{#ch28_2_023}"
    $ show_sprites("サイト_疑念")
    voice "ch28.2_s_010"
    s "Um, hello? Are you with me?{#ch28_2_024}"
    voice "ch28.2_si_013"
    si "That's right! I've been ready\nfor that kind of resolve for ages!{#ch28_2_025}"
    $ show_sprites("シエスタ_照れ_poseB")
    voice "ch28.2_si_014"
    si "For your sake, Saito-san, I… I would do\nanything…… anything at all……{#ch28_2_026}"
    s "…………{#ch28_2_027}"
    $ show_sprites("サイト_呆れ")
    th "Anything? What… what could that mean?{#ch28_2_t001}"
    th "I mean, the conversation seems to have\ngone off the track somewhere……{#ch28_2_t002}"
    $ show_sprites("シエスタ_怒り_poseA")
    voice "ch28.2_si_015"
    si "Saito-san!\nI… I'll be fine!{#ch28_2_028}"
    $ show_sprites("サイト_平常")
    voice "ch28.2_s_011"
    s "Y-yes!? Fine… fine what?{#ch28_2_029}"
    voice "ch28.2_si_016"
    si "For your sake, Saito-san,\nI… anything at all……{#ch28_2_030}"
    $ show_sprites("シエスタ_照れ")
    voice "ch28.2_si_017"
    si "If that's what you want, then that very thing……\nI… I could even do that……{#ch28_2_031}"
    $ show_sprites("サイト_怒り")
    voice "ch28.2_s_012"
    s "Eh!? N-no, I mean, that… Y-yes!?{#ch28_2_032}"
    th "Wait, wait, wait!\nHow did it come to this!?{#ch28_2_t003}"
    $ show_sprites("サイト_笑い")
    voice "ch28.2_s_013"
    s "E-Er… Look, I think you should\nvalue yourself a little more\nthan that……{#ch28_2_033}"
    voice "ch28.2_si_018"
    si "Of course I do. I… I don't say this\nto anyone but you, Saito-san……{#ch28_2_034}"
    $ show_sprites("サイト_呆れ_poseB")
    voice "ch28.2_s_014"
    s "…………{#ch28_2_035}"
    $ show_sprites("シエスタ_悲しみ")
    voice "ch28.2_si_019"
    si "I'd do anything for you, Saito-san……{#ch28_2_036}"
    $ show_sprites("サイト_poseA")
    voice "ch28.2_s_015"
    s "Eh… Ah, u…{#ch28_2_037}"
    $ show_sprites("サイト_悲しみ")
    th "Hey, calm down!\nDon't get swept away, me!{#ch28_2_t004}"
    th "Sure, Siesta's cute!\nShe can cook and everything,\nand her personality is just my type……{#ch28_2_t005}"
    $ show_sprites("サイト_平常")
    th "……Huh?\nWhich means I don't really have to\nturn her down here…… do I?{#ch28_2_t006}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.2_si_020"
    si "Saito-san……{#ch28_2_038}"
    $ show_sprites("サイト_poseA")
    voice "ch28.2_s_016"
    s "Siesta……{#ch28_2_039}"
    voice "ch28.2_si_021"
    si "It's quiet…… isn't it.{#ch28_2_040}"
    voice "ch28.2_s_017"
    s "A-ah, yes……{#ch28_2_041}"
    voice "ch28.2_si_022"
    si "Just the two of us…… isn't it.{#ch28_2_042}"
    voice "ch28.2_s_018"
    s "T-that's… right, isn't it?{#ch28_2_043}"
    $ show_sprites("サイト_呆れ")
    th "Huh?\nSomething feels off……{#ch28_2_t007}"
    voice "ch28.2_si_023"
    si "Saito-san…… I'm only a lowly maid,\nbut if even someone like me will do,\nthen have mercy on me……{#ch28_2_044}"
    voice "ch28.2_s_019"
    s "M-Mercy!?\nE-Er… what… what is that?{#ch28_2_045}"
    $ show_sprites("シエスタ_照れ")
    voice "ch28.2_si_024"
    si "No… I can't go any further.\nI'd be too embarrassed to say it.{#ch28_2_046}"
    $ show_sprites("サイト_怒り")
    th "What! What was that!?\nWhat does mercy even mean!\nSomeone tell me, quick!{#ch28_2_t008}"
    voice "ch28.2_si_025"
    si "It's fine. Miss Rivel has gone home,\nand no one will interrupt us……{#ch28_2_047}"
    $ show_sprites("サイト_疑念")
    s "…………{#ch28_2_048}"
    $ show_sprites("サイト_呆れ")
    th "Ah… That feeling again……{#ch28_2_t009}"
    voice "ch28.2_si_026"
    si "Saito-san……{#ch28_2_049}"
    $ show_sprites("サイト_悲しみ")
    voice "ch28.2_s_020"
    s "E-Er……{#ch28_2_050}"
    $ show_sprites("サイト_poseB")
    th "What's this?\nI feel like I'm forgetting something\nreally important{#ch28_2_t010}"
    th "Something that could have a huge effect on my future……\nNo, this situation already does, but\nsomething even more so……{#ch28_2_t011}"
    $ show_sprites("シエスタ_悲しみ_poseA")
    voice "ch28.2_si_027"
    si "Saito-san……\nPlease don't keep me waiting too long.{#ch28_2_051}"
    $ show_sprites("サイト_照れ_poseA")
    th "Aaaah……\nI'm starting to feel like nothing matters anymore{#ch28_2_t012}"
    th "Maybe it's okay to go as far as I want here……\nIt'll be fine, right!\nYes, I've decided!{#ch28_2_t013}"
    $ show_sprites("サイト_平常")
    voice "ch28.2_s_021"
    s "So, Siesta……{#ch28_2_052}"
    $ show_sprites("シエスタ_照れ")
    voice "ch28.2_si_028"
    si "Ah… Sai… to-san……{#ch28_2_053}"
    voice "ch28.2_l_002"
    l "……Mm.{#ch28_2_054}"
    $ show_sprites("サイト_怒り")
    voice "ch28.2_s_022"
    s "————!!{#ch28_2_055}"
    $ show_sprites("シエスタ_怒り")
    voice "ch28.2_si_029"
    si "Eek!!!{#ch28_2_056}"
    voice "ch28.2_s_023"
    s "L-l-l-louise!?{#ch28_2_057}"
    voice "ch28.2_l_003"
    l "Ugh…… mm……{#ch28_2_058}"
    th "W-What, was that sleep-talking!?\nWhat was I just about to do!?{#ch28_2_t014}"
    th "Phew, that was close……\nIf I'd gone with the flow……\nand Louise had seen me like that……{#ch28_2_t015}"
    voice "ch28.2_s_024"
    s "…………{#ch28_2_059}"
    th "That was a close call — my life was on the line.\nNo matter what her memories say,\nabsolutely……{#ch28_2_t016}"
    $ show_sprites("シエスタ_平常_left")
    $ show_sprites("サイト_right")
    voice "ch28.2_s_025"
    s "……Phew. That was close.{#ch28_2_060}"
    $ show_sprites("シエスタ_呆れ")
    voice "ch28.2_si_030"
    si "……Indeed it was.{#ch28_2_061}"
    $ show_sprites("サイト_呆れ_poseA")
    voice "ch28.2_s_026"
    s "……Huh?{#ch28_2_062}"
    $ show_sprites("シエスタ_怒り")
    voice "ch28.2_si_031"
    si "Just a little more, and it would have been\njust the right moment……{#ch28_2_063}"
    $ show_sprites("サイト_悲しみ")
    voice "ch28.2_s_027"
    s "A-um… Siesta?{#ch28_2_064}"
    voice "ch28.2_si_032"
    si "Interrupting us right here… Of course,\nMiss Vallière would.{#ch28_2_065}"
    voice "ch28.2_si_033"
    si "Even without her memories, she's still\na formidable opponent, isn't she.{#ch28_2_066}"
    $ show_sprites("サイト_疑念")
    voice "ch28.2_s_028"
    s "You weren't listening at all, were you……{#ch28_2_067}"
    voice "ch28.2_si_034"
    si "Can't be helped. Out of respect for that tenacity,\nI'll step back for now.{#ch28_2_068}"
    voice "ch28.2_si_035"
    si "But… I won't lose to you,\nMiss Vallière.{#ch28_2_069}"
    voice "ch28.2_l_004"
    l "Snore… snore……\nI… mm……{#ch28_2_070}"
    th "Louise… surely she isn't actually awake,\nis she……{#ch28_2_t017}"
    stop music fadeout 2.0
    $ show_sprites("シエスタ_平常_left")
    $ show_sprites("サイト_right")
    stop music fadeout 0.0
    play music "bgm17"  # symbolic BGM PROVISIONAL; block 2
    voice "ch28.2_si_036"
    si "Well then, Saito-san.\nWhat shall we do now?{#ch28_2_071}"
    $ show_sprites("サイト_呆れ")
    voice "ch28.2_s_029"
    s "Eh!? Do what… what do you mean?{#ch28_2_072}"
    voice "ch28.2_si_037"
    si "The cleaning… Rivel's been handling it,\nand there's no laundry to do, either.{#ch28_2_073}"
    voice "ch28.2_si_038"
    si "But at the same time, we can't exactly\nbe alone together… so there's nothing\nleft for us to do……{#ch28_2_074}"
    $ show_sprites("サイト_平常")
    th "……Yeah. I need to pull myself\ntogether a little!{#ch28_2_t018}"
    th "Girls… maybe they're even more amazing\nthan I thought……\nI mean, all sorts of things……{#ch28_2_t019}"
    $ show_sprites("シエスタ_呆れ")
    voice "ch28.2_si_039"
    si "……Saito-san?\nAre you listening?{#ch28_2_075}"
    $ show_sprites("サイト_笑い")
    voice "ch28.2_s_030"
    s "Ah! A-ah, yes……\nWell, if there's nothing to do, why don't we\nread a book or something?{#ch28_2_076}"
    voice "ch28.2_s_031"
    s "Since we're in the library, reading a book\nis arguably the most normal thing\nto do here, I'd think……{#ch28_2_077}"
    $ show_sprites("シエスタ_悲しみ_poseB")
    voice "ch28.2_si_040"
    si "That may be true, but……\nStill……{#ch28_2_078}"
    $ show_sprites("サイト_悲しみ_poseA")
    voice "ch28.2_s_032"
    s "Huh? Did you hate reading, Siesta?{#ch28_2_079}"
    $ show_sprites("シエスタ_poseA")
    voice "ch28.2_si_041"
    si "N-no, not at all!{#ch28_2_080}"
    voice "ch28.2_s_033"
    s "Right? I seem to remember hearing\nyou say you read novels.{#ch28_2_081}"
    voice "ch28.2_si_042"
    si "Y-Yes… well…\nI don't exactly buy them myself, though.{#ch28_2_082}"
    voice "ch28.2_s_034"
    s "Do you get an allowance from home?{#ch28_2_083}"
    voice "ch28.2_si_043"
    si "That, too… But I'm just not the sort\nto spend much money, and a commoner's\nwages don't go very far anyway.{#ch28_2_084}"
    voice "ch28.2_s_035"
    s "Is that how it is…… But then all the more\nreason to use the library, isn't there?{#ch28_2_085}"
    voice "ch28.2_si_044"
    si "That's… well, yes, but……{#ch28_2_086}"
    th "She doesn't seem very enthusiastic.\nWhy is that?{#ch28_2_t020}"
    $ show_sprites("サイト_呆れ")
    voice "ch28.2_s_036"
    s "……Siesta? Is there something\nwrong with reading?{#ch28_2_087}"
    $ show_sprites("シエスタ_呆れ")
    voice "ch28.2_si_045"
    si "E-Er… That's… Well, there's nothing\nwrong with it for me personally.{#ch28_2_088}"
    voice "ch28.2_s_037"
    s "???\nThen what's bothering you?{#ch28_2_089}"
    voice "ch28.2_si_046"
    si "Um… The thing is…\nI was worried you might be bored,\nSaito-san……{#ch28_2_090}"
    $ show_sprites("サイト_怒り")
    voice "ch28.2_s_038"
    s "……Me?{#ch28_2_091}"
    voice "ch28.2_si_047"
    si "Yes… Ah, Saito-san, you can't… read\nthe letters here, can you?{#ch28_2_092}"
    $ show_sprites("サイト_疑念")
    voice "ch28.2_s_039"
    s "……Ah.{#ch28_2_093}"
    voice "ch28.2_si_048"
    si "It's fine for me, but I thought\nyou might be bored, Saito-san……{#ch28_2_094}"
    $ show_sprites("サイト_怒り_poseB")
    th "Oh, right, that's true……\nI can't read this world's writing, can I!{#ch28_2_t021}"
    $ show_sprites("サイト_平常")
    voice "ch28.2_s_040"
    s "N-No… You don't need to worry about me.\nLook! I can just take a nap or something!!{#ch28_2_095}"
    $ show_sprites("シエスタ_怒り")
    voice "ch28.2_si_049"
    si "I can't do that!!{#ch28_2_096}"
    $ show_sprites("サイト_悲しみ_poseA")
    voice "ch28.2_s_041"
    s "S-Siesta!?{#ch28_2_097}"
    voice "ch28.2_si_050"
    si "Leaving you alone like that…\nThere's no way I could do\nsuch a thing, is there!?{#ch28_2_098}"
    voice "ch28.2_si_051"
    si "……That's it! Let's go shopping,\nSaito-san!{#ch28_2_099}"
    voice "ch28.2_s_042"
    s "……Shopping?{#ch28_2_100}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.2_si_052"
    si "Yes, come to think of it, I completely\nforgot to buy the ingredients\nfor tonight's dinner.{#ch28_2_101}"
    s "…………{#ch28_2_102}"
    voice "ch28.2_si_053"
    si "Since we're here anyway, I'll cook\nmy hardest for you, Saito-san!{#ch28_2_103}"
    voice "ch28.2_s_043"
    s "Siesta……{#ch28_2_104}"
    th "She must be looking out for me……\nBut it also feels odd to hold back\nhere myself……{#ch28_2_t022}"
    $ show_sprites("サイト_笑い")
    voice "ch28.2_s_044"
    s "……All right!\nShall we go, then!{#ch28_2_105}"
    $ show_sprites("シエスタ_笑い")
    voice "ch28.2_si_054"
    si "Yes!{#ch28_2_106}"
    $ show_sprites("サイト_平常")
    voice "ch28.2_s_045"
    s "……Sorry, Siesta.{#ch28_2_107}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.2_si_055"
    si "……Yes?\nWhy so sudden?{#ch28_2_108}"
    voice "ch28.2_s_046"
    s "No, I just… felt like I made you\nfeel like you had to be considerate……{#ch28_2_109}"
    voice "ch28.2_si_056"
    si "What are you talking about?{#ch28_2_110}"
    voice "ch28.2_si_057"
    si "If anything, it was wrong of me to\nforget the shopping, and then say\nthere was nothing to do.{#ch28_2_111}"
    voice "ch28.2_si_058"
    si "So really, I should be the one\napologizing……{#ch28_2_112}"
    voice "ch28.2_s_047"
    s "Siesta… thank you.{#ch28_2_113}"
    $ show_sprites("シエスタ_悲しみ")
    voice "ch28.2_si_059"
    si "D-Don't say that!\nI've done nothing worth thanking\nme for……{#ch28_2_114}"
    voice "ch28.2_l_005"
    l "Mm…… mm……{#ch28_2_115}"
    $ show_sprites("サイト_悲しみ")
    voice "ch28.2_s_048"
    s "Oops — at this rate I'll end up\nwaking Louise.{#ch28_2_116}"
    $ show_sprites("サイト_平常")
    voice "ch28.2_s_049"
    s "Siesta, shall we go, then.{#ch28_2_117}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.2_si_060"
    si "……Yes, Saito-san.{#ch28_2_118}"
    stop sound
    stop music fadeout 2.0

    # scene end: 【移動】 市場→0308 / 裏通り→0309 / 街道→0310 / 街→0311.
    # moveinit/moveadd/move not ported; hub labels are defined in parts 28_4/28_5.
    $ sprite_choice([
        {"text": "The market", "target": "scene0308_ch28_4"},        # 市場
        {"text": "The back alley", "target": "scene0309_ch28_5"},     # 裏通り
        {"text": "The highroad", "target": "scene0310_ch28_5"},       # 街道
        {"text": "The town square", "target": "scene0311_ch28_5"},          # 街
    ])

    # printed → next scene 304: convergence / normal flow continues in part 28_3.
    jump ch28_3
