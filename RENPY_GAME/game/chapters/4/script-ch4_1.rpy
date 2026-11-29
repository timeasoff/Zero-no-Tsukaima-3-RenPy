# RENPY_GAME/game/chapters/4/script-ch4_1.rpy
# Part 4_1: canonical JA source chapter_04_scenes0034-0045.txt lines 1-608
# (scenes 0034-0037, 134 voices). EN base written from JA; JA/RU live in tl/.
# Choice targets/sympathy deltas: events_full chapter_04_scenes0034-0045.txt
# (seladd 1811-1813; f.like_ere+=5 / cat+=10 / tav+=10 / riz-=10 at 70/86/1106/1829).
# BG/CG/sprites/BGM/SE/LAYER: ported by the renpy-examples convention with
# JA symbolic names; id-to-asset mapping unproven -> PROVISIONAL
# (see WORKFLOW/reports/ch4/etalon.md). Operator order: fx -> sprites -> voice.

label ch4:

    call overlay_screen("title", "Tale of the Three Sisters{#ch4_1_s35}") from _call_overlay_screen_35
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgma19")  # PROVISIONAL: JA BGM bgma19, no numeric K
    $ show_sprites("サイト タキシード 平常 ポーズＢ")
    voice "ch4_s_001"
    s "Thank you very much~{#ch4_1_001}"
    # JA line 40 【好感度】ere +; events_full 70: f.like_ere+=5
    $ update_sympathy(5, char_key="eleonore")
    $ show_sprites(None)
    $ show_sprites("サイト タキシード 平常 ポーズＡ")
    $ show_sprites(("サイト タキシード 平常 ポーズＡ", "エレオノール 平常 ポーズＢ 貴族服"))
    voice "ch4_e_001"
    e "Saito, you're becoming quite the gentleman, aren't you?{#ch4_1_002}"
    # JA line 45 【好感度】cat +; events_full 86: f.like_cat+=10
    $ update_sympathy(10, char_key="cattleya")
    $ show_sprites(None)
    $ show_sprites("カトレア ポーズＡ 笑い 貴族服")
    voice "ch4_c_001"
    c "Looks like it. Hee hee.{#ch4_1_003}"
    $ show_sprites("サイト タキシード ポーズＢ 笑い")
    voice "ch4_s_002"
    s "Oh, is that so? Thank you, hehe…{#ch4_1_004}"
    th "When we entered this book, we all got separated.{#ch4_1_t01}"
    th "I wandered around and ended up in a café—and there were the two sisters, working as waitresses at Louise's café.{#ch4_1_t02}"
    th "Apparently, just like in the real world, they're set up as Louise's sisters.{#ch4_1_t03}"
    th "Thanks to the sisters' kindness, I got to work here as a live-in part-timer.{#ch4_1_t04}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 怒り 貴族服")
    voice "ch4_l_001"
    l "Saito! What are you doing, fawning over them?{#ch4_1_005}"
    $ show_sprites("サイト 呆れ")
    voice "ch4_s_003"
    s "Huh?! I wasn't fawning over anyone!{#ch4_1_006}"
    $ show_sprites("ルイズ 呆れ ポーズＢ 貴族服")
    voice "ch4_l_002"
    l "Really? I thought I caught you giving my sisters odd looks.{#ch4_1_007}"
    $ show_sprites("サイト タキシード 平常 ポーズＡ")
    voice "ch4_s_004"
    s "You're imagining it. Now then, I'd better get to work.{#ch4_1_008}"
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    voice "ch4_l_003"
    l "Wait, Saito.{#ch4_1_009}"
    $ show_sprites("サイト タキシード 呆れ ポーズＢ")
    voice "ch4_s_005"
    s "What? Is there something else?{#ch4_1_010}"
    $ show_sprites("ルイズ 平常 ポーズＢ 貴族服")
    voice "ch4_l_004"
    l "Today's the day, you know. I won't excuse any slacking off.{#ch4_1_011}"
    $ show_sprites("サイト タキシード ポーズＢ 疑念")
    voice "ch4_s_006"
    s "Operation day? What operation…?{#ch4_1_012}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 怒り ポーズＢ 貴族服")
    $ show_sprites(("エレオノール 怒り ポーズＢ 貴族服", "カトレア ポーズＡ 貴族服 悲しみ"))
    voice "ch4_e_002"
    e "……{#ch4_1_013}"
    voice "ch4_c_002"
    c "……{#ch4_1_014}"
    th "I could feel both of them staring. They were definitely thinking…{#ch4_1_t05}"
    th "This idiot! He's supposed to just play along here. That's the whole point!{#ch4_1_t06}"
    th "Sorry, but could you just go along with me?{#ch4_1_t07}"
    th "That's what they're saying, I know it… Why do the same words feel so different?{#ch4_1_t08}"
    $ show_sprites(None)
    $ show_sprites("サイト タキシード 平常 ポーズＢ")
    $ show_sprites(("サイト タキシード 平常 ポーズＢ", "ルイズ 呆れ ポーズＢ 貴族服"))
    voice "ch4_s_007"
    s "Ah—right. I get it.{#ch4_1_015}"
    $ show_sprites(("サイト タキシード 平常 ポーズＢ", "ルイズ 平常 ポーズＡ 貴族服"))
    voice "ch4_l_005"
    l "Really? Well, fine.{#ch4_1_016}"
    $ show_sprites(("サイト 疑念", "ルイズ 平常 ポーズＡ 貴族服"))
    voice "ch4_s_008"
    s "Whew. I managed to bluff my way through.{#ch4_1_017}"
    $ show_sprites(None)
    $ show_sprites("カトレア ポーズＢ 笑い 貴族服")
    voice "ch4_c_003"
    c "Nice work, Saito-san.{#ch4_1_018}"
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＢ 笑い 貴族服")
    voice "ch4_e_003"
    e "You're quicker-witted than I expected, for Saito.{#ch4_1_019}"
    $ show_sprites("サイト タキシード 平常 ポーズＢ")
    voice "ch4_s_009"
    s "Ahaha, thank you.{#ch4_1_020}"
    th "She glared at me so ferociously I couldn't say a word. Well, I couldn't exactly say it out loud…{#ch4_1_t09}"
    $ show_sprites("サイト 疑念")
    $ show_sprites("エレオノール ポーズＡ 貴族服 疑念")
    voice "ch4_e_004"
    e "Did you say something?{#ch4_1_021}"
    $ show_sprites("サイト タキシード 平常 ポーズＢ")
    voice "ch4_s_010"
    s "No, nothing at all!{#ch4_1_022}"
    $ show_sprites("エレオノール 平常 ポーズＢ 貴族服")
    voice "ch4_e_005"
    e "By the way, is my glare really that harsh?{#ch4_1_023}"
    $ show_sprites("サイト タキシード 呆れ ポーズＢ")
    voice "ch4_s_011"
    s "You heard my inner voice, didn't you?!{#ch4_1_024}"
    $ show_sprites("エレオノール 怒り ポーズＢ 貴族服")
    voice "ch4_e_006"
    e "I'm going to punish you properly, so come over here a moment!{#ch4_1_025}"
    $ show_sprites("サイト タキシード ポーズＢ 悲しみ")
    voice "ch4_s_012"
    s "Eh, wait! I'm sorry, I apologize!{#ch4_1_026}"
    $ show_sprites("エレオノール ポーズＡ 怒り 貴族服")
    voice "ch4_e_007"
    e "Never mind that, come here!{#ch4_1_027}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ 貴族服")
    voice "ch4_c_004"
    c "Saito-san, let's just be honest about this.{#ch4_1_028}"
    voice "ch4_s_013"
    s "What?! Not Sister Cattleya too?!{#ch4_1_029}"
# JA line 153 -> scene 35; events_full next(BK2A_01.ks)
label ch4_1_s35:

    call overlay_screen("title", "Tale of the Three Sisters{#ch4_1_s36}") from _call_overlay_screen_36
    stop music fadeout 2.0
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgma12")  # PROVISIONAL: JA BGM bgma12, no numeric K
    $ show_sprites(("エレオノール 平常 ポーズＢ 貴族服", "カトレア 平常 ポーズＡ 貴族服"))
    $ show_sprites(("エレオノール 平常 ポーズＢ 貴族服", "サイト タキシード 呆れ ポーズＢ"))
    voice "ch4_s_014"
    s "Ow, ouch! Please don't pull my ear!{#ch4_1_030}"
    $ show_sprites(("エレオノール 平常 ポーズＡ 貴族服", "サイト タキシード 呆れ ポーズＢ"))
    voice "ch4_e_008"
    e "Hmph. Well, Louise can't hear us here, so I suppose it's all right.{#ch4_1_031}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ 貴族服")
    voice "ch4_c_005"
    c "Indeed.{#ch4_1_032}"
    $ show_sprites(("カトレア 平常 ポーズＡ 貴族服", "サイト タキシード 平常 ポーズＡ"))
    voice "ch4_s_015"
    s "Huh? What do you mean…?{#ch4_1_033}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＢ 貴族服")
    voice "ch4_e_009"
    e "You're slow. I brought you here to explain how this book's world works.{#ch4_1_034}"
    $ show_sprites(("エレオノール 平常 ポーズＢ 貴族服", "サイト タキシード 平常 ポーズＡ"))
    voice "ch4_s_016"
    s "I see, that's how it is… We couldn't exactly discuss it openly in front of Louise, could we?{#ch4_1_035}"
    $ show_sprites(("エレオノール 平常 ポーズＢ 貴族服", "サイト タキシード 平常 ポーズＢ"))
    voice "ch4_s_017"
    s "So, what's the situation in this world?{#ch4_1_036}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＢ 貴族服")
    voice "ch4_c_006"
    c "Apparently, the three of us sisters are supposed to be phantom thieves.{#ch4_1_037}"
    $ show_sprites(("カトレア 平常 ポーズＢ 貴族服", "サイト タキシード ポーズＡ 怒り"))
    voice "ch4_s_018"
    s "P-phantom thieves?! And a beautiful trio of sisters at that? Wait, phantom thieves are… criminals, aren't they?!{#ch4_1_038}"
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＡ 怒り 貴族服")
    voice "ch4_e_010"
    e "Shh! You're too loud!{#ch4_1_039}"
    $ show_sprites(("エレオノール ポーズＡ 怒り 貴族服", "サイト タキシード ポーズＡ 悲しみ"))
    voice "ch4_s_019"
    s "Sorry…{#ch4_1_040}"
    $ show_sprites(("エレオノール 呆れ ポーズＢ 貴族服", "サイト タキシード ポーズＡ 悲しみ"))
    voice "ch4_e_011"
    e "It's unbearable to think of myself as a common thief, but…{#ch4_1_041}"
    $ show_sprites(("エレオノール 平常 ポーズＢ 貴族服", "サイト タキシード ポーズＡ 悲しみ"))
    voice "ch4_e_012"
    e "This is only a fictional story. I'll just have to put up with it.{#ch4_1_042}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＢ 貴族服")
    voice "ch4_c_007"
    c "And tonight, we're supposed to steal a certain treasure.{#ch4_1_043}"
    $ show_sprites(("カトレア 平常 ポーズＢ 貴族服", "サイト タキシード 平常 ポーズＡ"))
    voice "ch4_s_020"
    s "I see. So tonight's the night. And what's my role in all this?{#ch4_1_044}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＡ 貴族服")
    voice "ch4_e_013"
    e "Looks like you're supporting the three sisters. Work hard for Louise's sake.{#ch4_1_045}"
    $ show_sprites(("エレオノール 平常 ポーズＡ 貴族服", "サイト タキシード 平常 ポーズＢ"))
    voice "ch4_s_021"
    s "Oh—yes, understood. I'll do my best.{#ch4_1_046}"
    $ show_sprites(None)
    $ show_sprites("カトレア ポーズＡ 笑い 貴族服")
    voice "ch4_c_008"
    c "Yes, please do your best.{#ch4_1_047}"
    $ show_sprites(("カトレア ポーズＡ 笑い 貴族服", "サイト タキシード ポーズＢ 笑い"))
    voice "ch4_s_022"
    s "Yes, I'll do my best~{#ch4_1_048}"
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＡ 呆れ 貴族服")
    voice "ch4_e_014"
    e "Honestly, I hate making Louise do something so dangerous, but there's no other way to finish the book.{#ch4_1_049}"
    $ show_sprites("エレオノール ポーズＡ 怒り 貴族服")
    voice "ch4_e_015"
    e "I'm sure you understand, but if Louise were to get hurt even slightly…{#ch4_1_050}"
    $ show_sprites(("エレオノール ポーズＡ 怒り 貴族服", "サイト タキシード 怒り ポーズＢ"))
    voice "ch4_s_023"
    s "Y-yes! I understand perfectly!{#ch4_1_051}"
    $ show_sprites(("エレオノール ポーズＡ 怒り 貴族服", "サイト タキシード ポーズＡ 怒り"))
    voice "ch4_s_024"
    s "I, Hiraga Saito, will risk my life to protect Louise!{#ch4_1_052}"
    $ show_sprites(("エレオノール 平常 ポーズＢ 貴族服", "サイト タキシード ポーズＡ 怒り"))
    voice "ch4_e_016"
    e "Well, risking your life for your master is only natural for a familiar.{#ch4_1_053}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＢ 貴族服")
    voice "ch4_c_009"
    c "Saito-san, please take care of us.{#ch4_1_054}"
    $ show_sprites(("カトレア 平常 ポーズＢ 貴族服", "サイト タキシード ポーズＢ 笑い"))
    voice "ch4_s_025"
    s "Yes, leave it to me!{#ch4_1_055}"
    th "Easy for me to say… but can I really help phantom thieves?{#ch4_1_t10}"
    play sound seb12  # PROVISIONAL: JA SE seb12
    $ show_sprites(("カトレア 平常 ポーズＢ 貴族服", "サイト 悲しみ"))
    voice "ch4_l_006"
    l "There you are. Saito, what are you slacking off for?{#ch4_1_056}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 呆れ 貴族服")
    $ show_sprites(("ルイズ ポーズＡ 呆れ 貴族服", "サイト タキシード 平常 ポーズＢ"))
    voice "ch4_s_026"
    s "No, I wasn't really slacking off, was I?{#ch4_1_057}"
    voice "ch4_l_007"
    l "What else would you call sneaking out back and chatting with my sisters?{#ch4_1_058}"
    $ show_sprites(("ルイズ 怒り ポーズＢ 貴族服", "サイト タキシード 平常 ポーズＢ"))
    voice "ch4_l_008"
    l "You didn't… h-h-hit on my sisters, did you?{#ch4_1_059}"
    $ show_sprites(("ルイズ 照れ ポーズＢ 貴族服", "サイト タキシード 平常 ポーズＢ"))
    voice "ch4_l_009"
    l "I… I mean… nobody's ever done that to me…{#ch4_1_060}"
    $ show_sprites(("ルイズ 照れ ポーズＢ 貴族服", "サイト ポーズＡ 怒り"))
    voice "ch4_s_027"
    s "D-don't be ridiculous! Why would I do that?{#ch4_1_061}"
    $ show_sprites(("ルイズ ポーズＡ 怒り 貴族服", "サイト ポーズＡ 怒り"))
    voice "ch4_l_010"
    l "What do you mean, ridiculous? You're the ridiculous one!{#ch4_1_062}"
    $ show_sprites(("ルイズ 平常 ポーズＢ 貴族服", "サイト ポーズＡ 怒り"))
    voice "ch4_l_011"
    l "Anyway, you're the apprentice, so you have to work harder than everyone else at the café, got it?{#ch4_1_063}"
    $ show_sprites(("ルイズ 平常 ポーズＢ 貴族服", "サイト 悲しみ"))
    voice "ch4_s_028"
    s "I'm an apprentice? Of what—the phantom thieves?{#ch4_1_064}"
    $ show_sprites(("ルイズ 呆れ", "サイト 悲しみ"))
    voice "ch4_l_012"
    l "What else would there be?{#ch4_1_065}"
    $ show_sprites(("ルイズ 呆れ", "サイト タキシード 呆れ ポーズＢ"))
    voice "ch4_s_029"
    s "Oh. Right. I'm the apprentice…{#ch4_1_066}"
    $ show_sprites(("ルイズ 呆れ", "サイト タキシード ポーズＢ 悲しみ"))
    voice "ch4_s_030"
    s "I mean, do phantom thieves even have apprentices?{#ch4_1_067}"
    $ show_sprites(("ルイズ 怒り", "サイト タキシード ポーズＢ 悲しみ"))
    voice "ch4_l_013"
    l "Stop complaining and get moving, will you?!{#ch4_1_068}"
    $ show_sprites(("ルイズ 怒り", "サイト タキシード ポーズＡ 悲しみ"))
    voice "ch4_s_031"
    s "Ye-yes!{#ch4_1_069}"
# JA line 310 -> scene 36; events_full next(BK2A_02.ks)
label ch4_1_s36:

    call overlay_screen("title", "Tale of the Three Sisters{#ch4_1_s37}") from _call_overlay_screen_37
    stop music fadeout 2.0
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgma19")  # PROVISIONAL: JA BGM bgma19, no numeric K
    $ show_sprites(("ルイズ 怒り", "サイト タキシード 平常 ポーズＡ"))
    voice "ch4_s_032"
    s "Sorry to keep you waiting. Welcome~{#ch4_1_070}"
    $ show_sprites(None)
    $ show_sprites("サイト")
    $ show_sprites(("サイト", "ギーシュ スーツ 平常 ポーズＡ"))
    voice "ch4_g_001"
    g "My, aren't the usual beautiful three sisters going to greet me today?{#ch4_1_071}"
    $ show_sprites(("サイト", "ギーシュ スーツ ポーズＢ 悲しみ"))
    voice "ch4_g_002"
    g "Being greeted by such a scruffy guy makes me want to turn right back around.{#ch4_1_072}"
    $ show_sprites(("サイト タキシード ポーズＡ 呆れ", "ギーシュ スーツ ポーズＢ 悲しみ"))
    voice "ch4_s_033"
    s "Gah! Guiche! What are you doing here?{#ch4_1_073}"
    $ show_sprites(("サイト タキシード ポーズＡ 呆れ", "ギーシュ スーツ 平常 ポーズＢ"))
    voice "ch4_g_003"
    g "I'm the assistant. I just followed my superior here.{#ch4_1_074}"
    $ show_sprites(("サイト タキシード ポーズＡ 呆れ", "ギーシュ スーツ 平常 ポーズＢ"))
    voice "ch4_s_034"
    s "Superior? Who's your superior?{#ch4_1_075}"
    # JA line 346 【好感度】tav +; events_full 1106: f.like_tav+=10
    $ update_sympathy(10, char_key="tabitha")
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ 平常 ポーズＡ")
    voice "ch4_t_001"
    t "…Me.{#ch4_1_076}"
    $ show_sprites("サイト タキシード ポーズＡ 笑い")
    voice "ch4_s_035"
    s "Tabitha! So you came too, Tabitha.{#ch4_1_077}"
    $ show_sprites("サイト タキシード ポーズＡ 呆れ")
    voice "ch4_s_036"
    s "But what on earth is that outfit for?{#ch4_1_078}"
    $ show_sprites("タバサ スーツ 平常 ポーズＢ")
    voice "ch4_t_002"
    t "…Lend me your ear.{#ch4_1_079}"
    $ show_sprites("サイト タキシード 平常 ポーズＢ")
    voice "ch4_s_037"
    s "Oh. Is it an embarrassing role you can't tell everyone about?{#ch4_1_080}"
    voice "ch4_t_003"
    t "No.{#ch4_1_081}"
    voice "ch4_s_038"
    s "Then what is it?{#ch4_1_082}"
    voice "ch4_t_004"
    t "A detective.{#ch4_1_083}"
    $ show_sprites("サイト タキシード 呆れ ポーズＢ")
    voice "ch4_s_039"
    s "Hah!? You mean you're supposed to catch Louise and the others?{#ch4_1_084}"
    voice "ch4_t_005"
    t "Yes.{#ch4_1_085}"
    $ show_sprites("サイト タキシード ポーズＡ 悲しみ")
    voice "ch4_s_040"
    s "Which means Louise and I have to outsmart you, doesn't it?{#ch4_1_086}"
    voice "ch4_t_006"
    t "It does.{#ch4_1_087}"
    th "Can we really pull that off? I'm starting to worry…{#ch4_1_t11}"
    $ show_sprites("サイト タキシード ポーズＡ 疑念")
    $ show_sprites(None)
    $ show_sprites("ギーシュ スーツ ポーズＢ 笑い")
    voice "ch4_g_004"
    g "Tabitha's brains plus my intellect—together, we're unbeatable. Don't think you can get through us.{#ch4_1_088}"
    th "Guiche's the weak link. But Tabitha's probably already figured that out…{#ch4_1_t12}"
    th "Damn… This is a tough one…{#ch4_1_t13}"
    $ show_sprites("サイト ポーズＢ")
    $ show_sprites("サイト 悲しみ")
    $ show_sprites("ギーシュ スーツ 平常 ポーズＡ")
    voice "ch4_g_005"
    g "You look deep in thought. Well, I can't go easy on you, but I'm looking forward to our showdown.{#ch4_1_089}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch4_s_041"
    s "Ah… yes.{#ch4_1_090}"
    $ show_sprites(None)
    $ show_sprites("ルイズ ポーズＡ 怒り 貴族服")
    voice "ch4_l_014"
    l "Hey, Saito! Did you take their order?{#ch4_1_091}"
    $ show_sprites("サイト 笑い")
    voice "ch4_s_042"
    s "Ah… um, what would you like?{#ch4_1_092}"
    $ show_sprites(None)
    $ show_sprites("タバサ スーツ 平常 ポーズＡ")
    voice "ch4_t_007"
    t "A cake set. Mont Blanc and a Darjeeling second flush.{#ch4_1_093}"
    $ show_sprites(None)
    $ show_sprites("ギーシュ スーツ 平常 ポーズＡ")
    voice "ch4_g_006"
    g "I'll have the Darjeeling first flush. That's the fancier one, isn't it?{#ch4_1_094}"
    $ show_sprites("サイト タキシード ポーズＡ 笑い")
    voice "ch4_s_043"
    s "Got it. Order up!{#ch4_1_095}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    voice "ch4_l_015"
    l "I heard you. You don't have to shout for me to know.{#ch4_1_096}"
    $ show_sprites("サイト タキシード ポーズＡ 悲しみ")
    voice "ch4_s_044"
    s "Oh. Really? Sorry…{#ch4_1_097}"
    $ show_sprites("ルイズ 呆れ")
    voice "ch4_l_016"
    l "Honestly, apprentices are such a handful. Just don't hold us back, okay?{#ch4_1_098}"
    $ show_sprites("サイト タキシード ポーズＢ 悲しみ")
    voice "ch4_s_045"
    s "Ugh… I'll try my best.{#ch4_1_099}"
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＡ 呆れ 貴族服")
    voice "ch4_e_017"
    e "And yet… that man is hopeless, isn't he…{#ch4_1_100}"
    $ show_sprites("サイト タキシード 平常 ポーズＡ")
    voice "ch4_s_046"
    s "Huh? What do you mean?{#ch4_1_101}"
    $ show_sprites("エレオノール ポーズＡ 貴族服 通常")
    voice "ch4_e_018"
    e "Darjeeling's second flush is considered the finest, you know.{#ch4_1_102}"
    $ show_sprites("エレオノール 呆れ ポーズＢ 貴族服")
    voice "ch4_e_019"
    e "Choosing it just because it's called 'first'—what an amateur.{#ch4_1_103}"
    $ show_sprites("サイト タキシード 呆れ ポーズＢ")
    voice "ch4_s_047"
    s "Hah… I see… Well, that's just like him.{#ch4_1_104}"
# JA line 447 -> scene 37; events_full next(BK2A_03.ks)
label ch4_1_s37:

    call overlay_screen("title", "Tale of the Three Sisters{#ch4_1_s38}") from _call_overlay_screen_38
    th "Phew, cleaning the café takes quite a while…{#ch4_1_t14}"
    th "But why am I the only one stuck cleaning up? It'd be faster if everyone helped.{#ch4_1_t15}"
    th "Still, I don't actually mind cleaning. Guess it's because I'm used to it.{#ch4_1_t16}"
    stop music fadeout 2.0
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgma13")  # PROVISIONAL: JA BGM bgma13, no numeric K
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ show_sprites("サイト タキシード ポーズＡ 悲しみ")
    voice "ch4_l_017"
    l "Saito, what are you doing? Hurry up!{#ch4_1_105}"
    $ show_sprites("サイト 平常")
    voice "ch4_s_048"
    s "Ah, Louise… Sorry, I haven't finished cleaning yet.{#ch4_1_106}"
    play sound seb12  # PROVISIONAL: JA SE seb12
    $ show_sprites(None)
    $ show_sprites("サイト タキシード ポーズＡ 悲しみ")
    $ show_sprites(("サイト タキシード ポーズＡ 悲しみ", "ルイズ ポーズＡ 怒り 貴族服"))
    voice "ch4_l_018"
    l "It's time to gather! The others are already assembled. Hurry!{#ch4_1_107}"
    $ show_sprites(("サイト 呆れ ポーズＢ", "ルイズ ポーズＡ 怒り 貴族服"))
    voice "ch4_s_049"
    s "Ah, was it that time already? My bad, my bad.{#ch4_1_108}"
    voice "ch4_l_019"
    l "Honestly… What do you think you're doing, keeping me waiting?{#ch4_1_109}"
    $ show_sprites(("サイト 平常 ポーズＢ", "ルイズ ポーズＡ 怒り 貴族服"))
    voice "ch4_s_050"
    s "I'll be right there as soon as I put away the cleaning supplies.{#ch4_1_110}"
    voice "ch4_l_020"
    l "Then hurry up.{#ch4_1_111}"
    play sound seb13  # PROVISIONAL: JA SE seb13
    $ show_sprites(None)
    $ show_sprites("サイト タキシード 怒り ポーズＢ")
    voice "ch4_s_051"
    s "Tch, who does she think she is? She's acting just like the usual Louise.{#ch4_1_112}"
    $ show_sprites("サイト ポーズＡ 疑念")
    voice "ch4_s_052"
    s "…Though I suppose that's all right too…{#ch4_1_113}"
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ show_sprites("サイト タキシード 平常 ポーズＡ")
    voice "ch4_s_053"
    s "Sorry to keep you waiting…{#ch4_1_114}"
    stop music fadeout 0.5
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    stop music fadeout 0.0
    $ fade_fx("flblack", new_music="bgmb05")  # PROVISIONAL: JA BGM bgmb05, no numeric K
    $ fade_fx("ev32", type="cg")  # PROVISIONAL: JA ev32
    $ dissolve_fx("ev32a", type="cg")  # PROVISIONAL: JA ev32a
    $ fade_fx("flblack")  # PROVISIONAL: JA flblack
    $ flash_fx("flwhite", duration=1)  # PROVISIONAL: JA flwhite
    $ show_sprites(("ルイズ ポーズＡ 怒り 魔法少女", "サイト タキシード 平常 ポーズＡ"))
    $ show_sprites(("ルイズ ポーズＡ 怒り 魔法少女", "サイト タキシード ポーズＢ 疑念"))
    voice "ch4_l_021"
    l "You're late! For an apprentice, you sure kept us waiting!{#ch4_1_115}"
    voice "ch4_s_054"
    s "Ah, yes, sorry. B-but… um…{#ch4_1_116}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＢ 魔法少女")
    voice "ch4_e_020"
    e "What's wrong?{#ch4_1_117}"
    $ show_sprites(None)
    $ show_sprites("カトレア 平常 ポーズＡ 魔法少女")
    voice "ch4_c_010"
    c "Is something the matter?{#ch4_1_118}"
    $ show_sprites(("カトレア 平常 ポーズＡ 魔法少女", "サイト 照れ"))
    voice "ch4_s_055"
    s "Ugh—not just Louise, but the sisters are dressed like that too?{#ch4_1_119}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 照れ ポーズＢ 魔法少女")
    voice "ch4_l_022"
    l "W-what? Don't stare at me like that.{#ch4_1_120}"
    $ show_sprites(("ルイズ 照れ ポーズＢ 魔法少女", "サイト ポーズＡ"))
    voice "ch4_s_056"
    s "I can't help it—wait, why are you dressed like that anyway?!{#ch4_1_121}"
    $ show_sprites(("ルイズ ポーズＡ 呆れ 魔法少女", "サイト ポーズＡ"))
    voice "ch4_l_023"
    l "Why? Because we're phantom thieves, of course!{#ch4_1_122}"
    # JA lines 570-572; events_full 1811-1814 seladd/select
    $ choice_result = None
    menu:
        "Say they should wear something more decent!{#ch4_1_c01}":
            $ choice_result = "a"
        "Say it's hard to know where to look!{#ch4_1_c02}":
            $ choice_result = "b"
        "Say there's no help for it{#ch4_1_c03}":
            $ choice_result = "c"
    if choice_result == "a":
        $ show_sprites(("ルイズ ポーズＡ 呆れ 魔法少女", "サイト タキシード ポーズＡ 呆れ"))
        voice "ch4_s_057"
        s "Wear something more decent! You stand out too much!{#ch4_1_123}"
        # JA line 577 【好感度】riz -?; events_full 1829: f.like_riz-=10
        $ update_sympathy(-10, char_key="louise")
        # JA line 578 【好感度】tundere -80; meka ne realizovana (OPEN)
        $ tndl(-80)  # JA ツンデレパラメータ
        $ show_sprites(("ルイズ ポーズＡ 怒り 魔法少女", "サイト タキシード ポーズＡ 呆れ"))
        voice "ch4_l_024"
        l "What? Are you trying to find fault with my design?{#ch4_1_124}"
        $ show_sprites(("ルイズ ポーズＡ 怒り 魔法少女", "サイト タキシード ポーズＡ 悲しみ"))
        voice "ch4_s_058"
        s "Did Louise design that?{#ch4_1_125}"
        $ show_sprites(("ルイズ 平常", "サイト タキシード ポーズＡ 悲しみ"))
        voice "ch4_l_025"
        l "That's what I've been telling you.{#ch4_1_126}"
        $ show_sprites(("ルイズ 平常", "サイト タキシード ポーズＢ 笑い"))
        voice "ch4_s_059"
        s "The design isn't bad. No—it's actually good.{#ch4_1_127}"
        $ show_sprites(("ルイズ 平常", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4_s_060"
        s "But a phantom thief isn't supposed to be found, you know?{#ch4_1_128}"
        voice "ch4_s_061"
        s "Dressing so flashily makes you easier to spot, doesn't it?{#ch4_1_129}"
        $ show_sprites(("ルイズ ポーズＢ 悲しみ 魔法少女", "サイト タキシード 平常 ポーズＡ"))
        voice "ch4_l_026"
        l "I-it's fine. As long as we don't get found, that's all that matters.{#ch4_1_130}"
        $ show_sprites(("ルイズ ポーズＢ 悲しみ 魔法少女", "サイト タキシード ポーズＡ 呆れ"))
        voice "ch4_s_062"
        s "No, that's not the point…{#ch4_1_131}"
        $ show_sprites(None)
        $ show_sprites("エレオノール ポーズＢ 魔法少女 疑念")
        voice "ch4_e_021"
        e "…Saito?{#ch4_1_132}"
        $ show_sprites(("エレオノール ポーズＢ 魔法少女 疑念", "サイト タキシード ポーズＡ 怒り"))
        voice "ch4_s_063"
        s "Eep!? It's nothing!{#ch4_1_133}"
        $ show_sprites(("エレオノール 平常 ポーズＢ 魔法少女", "サイト タキシード ポーズＡ 怒り"))
        voice "ch4_e_022"
        e "As long as you understand.{#ch4_1_134}"
        th "I got glared at again…{#ch4_1_t17}"
        # JA line 608; events_full 1955 goto(*sel_join) -> ch4_2 (PROVISIONAL)
        jump ch4_2

    else:
        # branches *sel1_2 / *sel1_3 lie beyond line 608 -> ch4_2 (PROVISIONAL)
        jump ch4_2
