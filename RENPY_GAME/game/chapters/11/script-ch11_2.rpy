# RENPY_GAME/game/chapters/11/script-ch11_2.rpy
# Part 11_2: canonical JA source chapter_11_scenes0126-0137.txt lines 455-896
# (scenes 0128-0130 up to `-> next scene 131`; 93 voices). EN base written from JA.
# JA/RU pairs live in tl/. Overlay K=128..130. End of part: jump ch11_3.
# PROVISIONAL by AGENTS 6: sprite tags from source tokens (tagname + true
# flags except 出/消去/左/右/中/中央); symbolic BGM/SE/BG names, no invented tK.
# 【移動】 targets move0134..0137_ch11_2 call scenes in part 11_4 via a flag.
#
label ch11_2:

label scene0128_ch11_2:
    call overlay_screen("title", "The Princess Who Never Laughs{#ch11_2_s01}") from _call_overlay_screen_128
    $ fade_fx("flblack", new_music="bgm29")
    th "When we told the castle guards we wanted an audience, they agreed right away. They must be really desperate.{#ch11_2_t001}"
    $ fade_fx("flblack")
    $ show_sprites("エレオノール 平常 ポーズＢ 貴族服")
    $ show_sprites("サイト 平常 ポーズＡ 貴族服")
    voice "ch11.2_s_001"
    s "They said we can see the princess. That was easier than I expected.{#ch11_2_n001}"
    voice "ch11.2_e_001"
    e "Well, shall we go?{#ch11_2_n002}"
    $ show_sprites(None)
    $ show_sprites("タバサ 平常 ポーズＢ 貴族服")
    voice "ch11.2_t_001"
    t "Not yet.{#ch11_2_n003}"
    $ show_sprites("エレオノール 呆れ")
    voice "ch11.2_e_002"
    e "What's wrong? If you dawdle, I'll leave without you.{#ch11_2_n004}"
    $ show_sprites(None)
    $ show_sprites("サイト")
    voice "ch11.2_s_002"
    s "They said they need some time before the audience.{#ch11_2_n005}"
    $ show_sprites("エレオノール 平常 ポーズＢ")
    voice "ch11.2_e_003"
    e "Well, if that's how it is, it can't be helped. I'll go have tea in the lower town. You wait here, Saito.{#ch11_2_n006}"
    $ show_sprites("サイト 呆れ")
    voice "ch11.2_s_003"
    s "W-Wait a moment! What if our audience time comes while you're gone?{#ch11_2_n007}"
    $ show_sprites("エレオノール ポーズＡ")
    voice "ch11.2_e_004"
    e "It's fine. These procedures always take time.{#ch11_2_n008}"
    $ show_sprites("サイト 疑念")
    voice "ch11.2_s_004"
    s "Is that how it works?{#ch11_2_n009}"
    $ show_sprites(None)
    $ show_sprites("キュルケ 平常 ポーズＢ 貴族服")
    voice "ch11.2_k_001"
    k "Heh. That's why I'm going to have tea with Mademoiselle Éléonore too.{#ch11_2_n010}"
    $ show_sprites("サイト 呆れ")
    voice "ch11.2_s_005"
    s "……Huh?{#ch11_2_n011}"
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＡ")
    voice "ch11.2_t_002"
    t "I'm going too.{#ch11_2_n012}"
    $ show_sprites("サイト 悲しみ")
    voice "ch11.2_s_006"
    s "H-Hey…! You're leaving me here alone?{#ch11_2_n013}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 笑い")
    voice "ch11.2_e_005"
    e "Yes. You shouldn't keep a lady waiting.{#ch11_2_n014}"
    $ show_sprites("サイト 疑念")
    voice "ch11.2_s_007"
    s "……{#ch11_2_n015}"
    th "I'm pretty sure that's not the right expression for this…{#ch11_2_t002}"
    $ show_sprites("サイト 呆れ")
    voice "ch11.2_s_008"
    s "I-I understand. But please come back on time, all right?{#ch11_2_n016}"
    $ fade_fx("flblack")
    th "　・　・　・{#ch11_2_t003}"
    stop music fadeout 2.0
    $ fade_fx("flblack")
label scene0129_ch11_2:
    call overlay_screen("title", "The Princess Who Never Laughs{#ch11_2_s02}") from _call_overlay_screen_129
    $ fade_fx("flblack", new_music="bgmb07")
    $ show_sprites("エレオノール 呆れ ポーズＢ 貴族服")
    $ show_sprites("サイト 平常 ポーズＢ 貴族服")
    voice "ch11.2_e_006"
    e "Honestly. Making us wait outside the castle, then making us wait inside it too. What are they thinking?{#ch11_2_n017}"
    $ show_sprites("サイト 疑念")
    voice "ch11.2_s_009"
    s "Even so, I wasn't the only one waiting out in the cold…{#ch11_2_n018}"
    $ show_sprites("エレオノール ポーズＡ")
    voice "ch11.2_e_007"
    e "Saito, I'm not complaining about waiting itself.{#ch11_2_n019}"
    $ show_sprites("エレオノール 呆れ")
    voice "ch11.2_e_008"
    e "I'm criticizing this castle's system that makes people wait.{#ch11_2_n020}"
    $ show_sprites("エレオノール ポーズＢ")
    voice "ch11.2_e_009"
    e "At this rate, they'll never respond quickly in an emergency.{#ch11_2_n021}"
    $ show_sprites("サイト 呆れ")
    voice "ch11.2_s_010"
    s "No, that's a bit of an exaggeration…{#ch11_2_n022}"
    voice "ch11.2_e_010"
    e "No, it's baked into this place. That sort of thing doesn't change even when it matters.{#ch11_2_n023}"
    $ show_sprites("エレオノール ポーズＡ")
    voice "ch11.2_e_011"
    e "In other words, I'm worried about this country's future. Understand?{#ch11_2_n024}"
    $ show_sprites("サイト 疑念")
    th "It sounds like a stretch, but arguing would only drag this out. I'll just agree.{#ch11_2_t004}"
    $ show_sprites("サイト 平常")
    voice "ch11.2_s_011"
    s "Y-Yes, I understand.{#ch11_2_n025}"
    $ show_sprites("エレオノール 平常 ポーズＢ")
    voice "ch11.2_e_012"
    e "As long as you understand.{#ch11_2_n026}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    s "……{#ch11_2_n027}"
    $ show_sprites(None)
    $ show_sprites("キュルケ 平常 ポーズＢ 貴族服")
    voice "ch11.2_k_002"
    k "Hey, Darling. I'm bored, so would it be all right if I took a walk around the castle?{#ch11_2_n028}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch11.2_s_012"
    s "No, wandering off on your own is a bad idea. The guard told us to wait right here…{#ch11_2_n029}"
    $ show_sprites("キュルケ ポーズＡ")
    voice "ch11.2_k_003"
    k "Don't be so stuffy.{#ch11_2_n030}"
    voice "ch11.2_k_004"
    k "Once we're inside the castle, we're guests. Walking around a bit won't bring down any punishment.{#ch11_2_n031}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch11.2_s_013"
    s "That's not the point, is it? Sister, say something…{#ch11_2_n032}"
    $ show_sprites("サイト ポーズＡ 怒り")
    voice "ch11.2_s_014"
    s "Wait — hmm? Sister?{#ch11_2_n033}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    th "She's gone!? Don't tell me she went wandering too?{#ch11_2_t005}"
    voice "ch11.2_k_005"
    k "Then let's regroup later.{#ch11_2_n034}"
    $ show_sprites(None)
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch11.2_s_015"
    s "H-Hey!{#ch11_2_n035}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch11.2_s_016"
    s "Tabitha, stop Kirche… wait, Tabitha's gone too!{#ch11_2_n036}"
    $ show_sprites("サイト 疑念")
    th "Honestly! Every single one of them does as they please…!{#ch11_2_t006}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch11.2_s_017"
    s "Sigh…{#ch11_2_n037}"
    th "Sighing won't help. I have to find everyone before something happens…{#ch11_2_t007}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

    $ ch11_move_state = None
    $ sprite_choice([
        {"char": "saito", "text": "Corridor{#ch11_2_c01}", "target": "move0134_ch11_2"},
        {"char": "saito", "text": "Waiting Room{#ch11_2_c02}", "target": "move0135_ch11_2"},
        {"char": "saito", "text": "Corridor{#ch11_2_c03}", "target": "move0136_ch11_2"},
        {"char": "saito", "text": "Dining Hall{#ch11_2_c04}", "target": "move0137_ch11_2"},
    ])

label scene0130_ch11_2:
    call overlay_screen("title", "The Princess Who Never Laughs{#ch11_2_s03}") from _call_overlay_screen_130
    $ fade_fx("flblack", new_music="bgmb07")
    $ show_sprites("サイト 平常 ポーズＢ 貴族服")
    th "Ah — where am I…?{#ch11_2_t008}"
    $ show_sprites("サイト 呆れ")
    th "I've ended up in the same kind of place again.{#ch11_2_t009}"
    th "Where's the audience hall…?{#ch11_2_t010}"
    $ show_sprites("サイト ポーズＡ 疑念")
    th "Actually, where the hell am I walking?{#ch11_2_t011}"
    s "……{#ch11_2_n038}"
    $ show_sprites("サイト 平常 ポーズＡ")
    th "Looks like I've gotten lost.{#ch11_2_t012}"
    th "If I don't get to the audience hall fast, they'll all give me a hard time.{#ch11_2_t013}"
    $ show_sprites(None)
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    voice "ch11.2_unk_001"
    unk "……{#ch11_2_n039}"
    th "Oh, someone's walking this way. I'll ask them.{#ch11_2_t014}"
    $ show_sprites("ルイズ 平常 ポーズＡ 貴族服")
    $ show_sprites("サイト ポーズＢ 貴族服 悲しみ")
    voice "ch11.2_s_018"
    s "U-Um…{#ch11_2_n040}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch11.2_unk_002"
    unk "You're in the way! Move!{#ch11_2_n041}"
    $ hit_fx()  # JA SE seb24 (hit)
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ fade_fx("stage")
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch11.2_s_019"
    s "Whoa!?{#ch11_2_n042}"
    th "She kicked me out of nowhere!? And it's Louise… What's she doing here?{#ch11_2_t015}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch11.2_unk_003"
    unk "Hmph! Hmph! Hmph!{#ch11_2_n043}"
    th "What is with her…{#ch11_2_t016}"
    voice "ch11.2_unk_004"
    unk "What is with everyone!? All of them…!{#ch11_2_n044}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch11.2_unk_005"
    unk "Does everything exist just to put me in a bad mood!?{#ch11_2_n045}"
    $ show_sprites("サイト ポーズＢ 疑念")
    th "She's being prickly…{#ch11_2_t017}"
    $ show_sprites("サイト 平常 ポーズＡ")
    th "Could Louise be the princess who never laughs? No, that can't be…{#ch11_2_t018}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    th "By now the princess should be in the audience hall, and she ought to be a bit older.{#ch11_2_t019}"
    th "Maybe she's just another challenger, like us. Or maybe she's merely a maid.{#ch11_2_t020}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch11.2_unk_006"
    unk "Hey!{#ch11_2_n046}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch11.2_s_020"
    s "Y-Yes?{#ch11_2_n047}"
    voice "ch11.2_unk_007"
    unk "You were looking at my chest just now, weren't you!?{#ch11_2_n048}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch11.2_s_021"
    s "That's, um…{#ch11_2_n049}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch11.2_unk_008"
    unk "No, there's no use dodging the question. You definitely looked.{#ch11_2_n050}"
    voice "ch11.2_unk_009"
    unk "If you looked at my chest with lewd eyes, that's a beheading!{#ch11_2_n051}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch11.2_s_022"
    s "Eh…?{#ch11_2_n052}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch11.2_unk_010"
    unk "I-In other words — death!{#ch11_2_n053}"
    $ show_sprites("サイト ポーズＢ 悲しみ")
    voice "ch11.2_s_023"
    s "Death!?{#ch11_2_n054}"
    $ show_sprites("サイト 怒り ポーズＢ")
    voice "ch11.2_s_024"
    s "N-No, no no no! I wasn't looking at you with any lewd eyes, I swear!{#ch11_2_n055}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch11.2_unk_011"
    unk "Hmph! How suspicious!{#ch11_2_n056}"
    $ show_sprites("サイト ポーズＢ 疑念")
    th "I'll pass on being executed for looking at a chest flat as a board.{#ch11_2_t021}"
    th "Though I wouldn't want to be executed for a big chest either…{#ch11_2_t022}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    th "Maybe I should run before she says anything else.{#ch11_2_t023}"
    voice "ch11.2_s_025"
    s "……{#ch11_2_n057}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch11.2_unk_012"
    unk "What's wrong with you!?{#ch11_2_n058}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    th "No — maybe I should explain things to Louise and ask her where the audience hall is…{#ch11_2_t024}"

    $ choice_result = None
    menu:
        "Talk to her amicably{#ch11_2_c05}":
            $ choice_result = "c1"
        "Just ask what I need{#ch11_2_c06}":
            $ choice_result = "c2"
        "Run away{#ch11_2_c07}":
            $ choice_result = "c3"

    if choice_result == "c1":
        $ show_sprites("サイト 平常 ポーズＢ")
        voice "ch11.2_s_026"
        s "Sorry. You were so cute I couldn't help staring.{#ch11_2_n059}"
        $ show_sprites("ルイズ 照れ ポーズＢ")
        $ update_sympathy(10, char_key="louise")
        $ tndl(80)
        voice "ch11.2_unk_013"
        unk "……Eh?{#ch11_2_n060}"
        $ show_sprites("サイト ポーズＢ 笑い")
        voice "ch11.2_s_027"
        s "That's all it was. I didn't have any lewd thoughts. …Will you believe me?{#ch11_2_n061}"
        $ show_sprites("ルイズ 呆れ ポーズＢ")
        voice "ch11.2_unk_014"
        unk "I-It's kind of creepy.{#ch11_2_n062}"
        $ show_sprites("サイト ポーズＡ 疑念")
        th "She's pulling away. Did I blow it?{#ch11_2_t025}"
        $ show_sprites("サイト 平常 ポーズＡ")
        voice "ch11.2_s_028"
        s "A-Anyway, I came here to meet the princess. So I'm not some suspicious character.{#ch11_2_n063}"
        voice "ch11.2_s_029"
        s "And I got lost… Can you tell me where the audience hall is?{#ch11_2_n064}"
        jump sel_join_0130_ch11_2
    elif choice_result == "c2":
        $ show_sprites("サイト 平常 ポーズＢ")
        voice "ch11.2_s_030"
        s "Really, I have no lewd thoughts. I came here to see the princess.{#ch11_2_n065}"
        $ show_sprites("ルイズ 呆れ ポーズＢ")
        $ update_sympathy(-10, char_key="louise")  # JA "-?"; events_full: f.like_riz-=10
        $ tndl(-80)
        voice "ch11.2_unk_015"
        unk "Mm…{#ch11_2_n066}"
        $ show_sprites("サイト 平常 ポーズＡ")
        voice "ch11.2_s_031"
        s "Sorry to ask, but can you tell me where the audience hall is? I'm lost.{#ch11_2_n067}"
        jump sel_join_0130_ch11_2
    else:
        $ show_sprites("サイト ポーズＢ 疑念")
        th "All right, time to run.{#ch11_2_t026}"
        $ show_sprites("ルイズ 平常 ポーズＢ")
        voice "ch11.2_unk_016"
        unk "If you run, I'll call for help.{#ch11_2_n068}"
        $ show_sprites("サイト ポーズＡ 呆れ")
        voice "ch11.2_s_032"
        s "……{#ch11_2_n069}"
        $ show_sprites("サイト 平常 ポーズＢ")
        voice "ch11.2_s_033"
        s "I wasn't planning to run at all. I'm just in a bit of a hurry.{#ch11_2_n070}"
        $ show_sprites("ルイズ ポーズＡ 呆れ")
        voice "ch11.2_unk_017"
        unk "In a hurry?{#ch11_2_n071}"
        voice "ch11.2_s_034"
        s "Y-Yes. I have to get to the audience hall, but I lost my way…{#ch11_2_n072}"
        $ show_sprites("ルイズ 平常 ポーズＢ")

label sel_join_0130_ch11_2:
    voice "ch11.2_unk_018"
    unk "The audience hall… you want to go there?{#ch11_2_n073}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch11.2_s_035"
    s "Yeah.{#ch11_2_n074}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch11.2_unk_019"
    unk "More importantly, you're going to listen to me.{#ch11_2_n075}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch11.2_s_036"
    s "B-But I…{#ch11_2_n076}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch11.2_unk_020"
    unk "The answer is ''hai'' or ''yes''.{#ch11_2_n077}"
    voice "ch11.2_s_037"
    s "……{#ch11_2_n078}"
    $ show_sprites("サイト ポーズＡ 疑念")
    th "What's with this selfish streak…{#ch11_2_t027}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch11.2_unk_021"
    unk "Meeting the princess doesn't matter that much, does it?{#ch11_2_n079}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch11.2_s_038"
    s "Sorry, but it does matter. My livelihood depends on it.{#ch11_2_n080}"
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch11.2_unk_022"
    unk "……Livelihood?{#ch11_2_n081}"
    $ show_sprites("ルイズ 平常 ポーズＡ")
    voice "ch11.2_unk_023"
    unk "I see…{#ch11_2_n082}"
    voice "ch11.2_unk_024"
    unk "If you listen to my story, I'll take you to the audience hall. How's that?{#ch11_2_n083}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    th "Hmm. What should I do…?{#ch11_2_t028}"
    th "I don't think I'll find it by wandering blindly. …Well, I might as well humor her.{#ch11_2_t029}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch11.2_s_039"
    s "So what's this story? Did something happen?{#ch11_2_n084}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch11.2_unk_025"
    unk "Something happens every single day! Nothing but irritating things.{#ch11_2_n085}"
    voice "ch11.2_unk_026"
    unk "I went to eat lunch a moment ago, and there was nothing set out for me!{#ch11_2_n086}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch11.2_s_040"
    s "Hm? Is that… bullying or something?{#ch11_2_n087}"
    $ show_sprites("ルイズ ポーズＡ 呆れ")
    voice "ch11.2_unk_027"
    unk "Hah? Don't be ridiculous.{#ch11_2_n088}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch11.2_unk_028"
    unk "Apparently they didn't make any because I said I didn't need lunch. But normally you'd make some just in case, wouldn't you?{#ch11_2_n089}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch11.2_unk_029"
    unk "What do you think about this irritating situation?{#ch11_2_n090}"
    $ show_sprites("サイト ポーズＢ 疑念")
    th "That's just plain selfishness…{#ch11_2_t030}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch11.2_unk_030"
    unk "You look like you want to say something.{#ch11_2_n091}"
    voice "ch11.2_unk_031"
    unk "But there's still plenty more that's irritating. You're going to hear all of it.{#ch11_2_n092}"
    $ show_sprites("ルイズ ポーズＡ 怒り")
    voice "ch11.2_unk_032"
    unk "Last night was awful. The bed was made so sloppily!{#ch11_2_n093}"
    voice "ch11.2_unk_033"
    unk "And in the morning, Father's beard wasn't trimmed properly. It was maddening!{#ch11_2_n094}"
    $ show_sprites("ルイズ 怒り ポーズＢ")
    voice "ch11.2_unk_034"
    unk "On top of being kept waiting, the lunch they finally brought was ridiculously salty!{#ch11_2_n095}"
    $ show_sprites("サイト ポーズＡ 呆れ")
    th "So they did prepare lunch after all…{#ch11_2_t031}"
    th "I expected something far more serious. It's all so trivial…{#ch11_2_t032}"
    $ fade_fx("flblack")
    th "　・　・　・{#ch11_2_t033}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

    jump ch11_3

# 【移動】 (JA 644-647): four targets now call the real scenes 0134-0137 in
# part 11_4. `call` must end with `return` (sprite_choice uses renpy.call).
label move0134_ch11_2:
    $ ch11_move_state = 0
    call ch11_move_00 from _call_ch11_2_move_00
    return

label move0135_ch11_2:
    $ ch11_move_state = 1
    call ch11_move_01 from _call_ch11_2_move_01
    return

label move0136_ch11_2:
    $ ch11_move_state = 2
    call ch11_move_02 from _call_ch11_2_move_02
    return

label move0137_ch11_2:
    $ ch11_move_state = 3
    call ch11_move_03 from _call_ch11_2_move_03
    return

label ch11_move_00:
    call scene0134_ch11_4 from _call_ch11_2_move_00_scene
    $ ch11_move_state = "done0"
    return

label ch11_move_01:
    call scene0135_ch11_4 from _call_ch11_2_move_01_scene
    $ ch11_move_state = "done1"
    return

label ch11_move_02:
    call scene0136_ch11_4 from _call_ch11_2_move_02_scene
    $ ch11_move_state = "done2"
    return

label ch11_move_03:
    call scene0137_ch11_4 from _call_ch11_2_move_03_scene
    $ ch11_move_state = "done3"
    return
