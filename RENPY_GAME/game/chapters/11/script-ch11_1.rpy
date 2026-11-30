# RENPY_GAME/game/chapters/11/script-ch11_1.rpy
# Part 11_1: canonical JA source chapter_11_scenes0126-0137.txt lines 1-454
# (scenes 0126-0127 up to `-> next scene 128`; 94 voices). EN base from JA.
# JA/RU pairs live in tl/. Overlay K=126..127. End of part: jump ch11_2 (STUB).
# PROVISIONAL by AGENTS 6: sprite tags from source tokens (tagname + true
# flags except 出/消去/左/右/中/中央); symbolic BGM/SE/BG names, no invented tK.
#
label ch11:

label scene0126_ch11_1:
    call overlay_screen("title", "The Princess Who Never Laughs{#ch11_1_s01}") from _call_overlay_screen_126
    $ fade_fx("flblack", new_music="bgma03")
    voice "ch11_e_001"
    e "How long are you going to sleep! What good is an underling who oversleeps!{#ch11_1_n001}"
    voice "ch11_s_001"
    s "Snore… snore…{#ch11_1_n002}"
    voice "ch11_e_002"
    e "I'll count to five starting now, so wake up before I'm done!{#ch11_1_n003}"
    voice "ch11_e_003"
    e "Five… four… three… two… one… zero!{#ch11_1_n004}"
    voice "ch11_s_002"
    s "Mmh… snore… snore…{#ch11_1_n005}"
    voice "ch11_e_004"
    e "Heh heh heh… That's quite some nerve.{#ch11_1_n006}"
    voice "ch11_e_005"
    e "Why, you—! Get up, I said!{#ch11_1_n007}"
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    $ hit_fx()  # JA SE seb24 (hit)
    voice "ch11_s_003"
    s "Guh!!{#ch11_1_n008}"
    $ fade_fx("flblack")
    $ show_sprites("エレオノール ポーズＡ 呆れ 貴族服")
    $ show_sprites("サイト ポーズＡ 貴族服 疑念")
    voice "ch11_s_004"
    s "I-It hurts!!{#ch11_1_n009}"
    $ update_sympathy(5, char_key="eleonore")
    voice "ch11_e_006"
    e "Good morning.{#ch11_1_n010}"
    voice "ch11_s_005"
    s "Sleepy. Good night. Zzz…{#ch11_1_n011}"
    $ fade_fx("flblack")
    voice "ch11_s_006"
    s "…{#ch11_1_n012}"
    voice "ch11_e_007"
    e "You finally wake up and go right back to sleep! Get up this instant!{#ch11_1_n013}"
    $ fade_fx("stage")
    $ shake_fx(strength=2)
    $ fade_fx("stage")
    $ hit_fx()  # JA SE seb24 (hit)
    voice "ch11_s_007"
    s "Guh! Cough!{#ch11_1_n014}"
    $ fade_fx("flblack")
    $ show_sprites("エレオノール ポーズＡ 怒り 貴族服")
    $ show_sprites("サイト ポーズＡ 貴族服 疑念")
    s "…{#ch11_1_n015}"
    $ show_sprites("サイト ポーズＢ 疑念")
    s "…{#ch11_1_n016}"
    $ show_sprites("サイト 呆れ")
    th "Ah, huh? Where… is this?{#ch11_1_t001}"
    $ show_sprites("サイト ポーズＡ 悲しみ")
    voice "ch11_s_008"
    s "Ow… my head hurts something awful…{#ch11_1_n017}"
    $ show_sprites("エレオノール 呆れ ポーズＢ")
    voice "ch11_e_008"
    e "Hmph, naturally. I'm the one who hit you.{#ch11_1_n018}"
    $ show_sprites("エレオノール 怒り")
    voice "ch11_e_009"
    e "But that's because you wouldn't get up quickly. Consider it your own fault for getting hit!{#ch11_1_n019}"
    $ show_sprites("サイト 疑念")
    voice "ch11_s_009"
    s "My own fault, huh…{#ch11_1_n020}"
    $ show_sprites("エレオノール ポーズＡ")
    voice "ch11_e_010"
    e "Do you have a complaint or something!?{#ch11_1_n021}"
    $ show_sprites("サイト 悲しみ")
    voice "ch11_s_010"
    s "N-No, that's not it… I'm just a bit confused… Where are we?{#ch11_1_n022}"
    $ show_sprites("エレオノール ポーズＡ 呆れ")
    voice "ch11_e_011"
    e "Hah? Honestly…! What are you blabbering about?!{#ch11_1_n023}"
    $ show_sprites("サイト 呆れ ポーズＢ")
    voice "ch11_s_011"
    s "Whoa, no violence! I'll remember, just give me a second.{#ch11_1_n024}"
    $ show_sprites("エレオノール ポーズＢ")
    voice "ch11_e_012"
    e "Oh? Did I hit you too hard?{#ch11_1_n025}"
    $ show_sprites("エレオノール 平常")
    voice "ch11_e_013"
    e "It can't be helped. I'll explain slowly, so calm down and listen.{#ch11_1_n026}"
    $ show_sprites("サイト ポーズＡ")
    voice "ch11_s_012"
    s "…Ah. Yes.{#ch11_1_n027}"
    $ show_sprites("エレオノール ポーズＡ")
    voice "ch11_e_014"
    e "This is an inn, and I'm Éléonore.{#ch11_1_n028}"
    voice "ch11_e_015"
    e "And our profession is proud bounty hunting!{#ch11_1_n029}"
    $ show_sprites("サイト ポーズＢ")
    voice "ch11_s_013"
    s "…Bounty hunters?{#ch11_1_n030}"
    $ show_sprites("エレオノール ポーズＢ 笑い")
    voice "ch11_e_016"
    e "Yes, we're a special team that can pull off anything as long as the price is right.{#ch11_1_n031}"
    $ show_sprites("エレオノール 平常 ポーズＢ")
    voice "ch11_e_017"
    e "Incidentally, I'm the leader of the team. You're a plain member.{#ch11_1_n032}"
    voice "ch11_e_018"
    e "Cleaning, laundry and other odd jobs are your work. So far, so good?{#ch11_1_n033}"
    $ show_sprites("サイト ポーズＢ 疑念")
    voice "ch11_s_014"
    s "Y-Yes…{#ch11_1_n034}"
    $ show_sprites("サイト 平常")
    th "Ah, now I remember. In this book, we really were bounty hunters.{#ch11_1_t002}"
    $ show_sprites("エレオノール 平常 ポーズＡ")
    voice "ch11_e_019"
    e "So we came here to make this country's princess laugh, didn't we?{#ch11_1_n035}"
    $ show_sprites("エレオノール ポーズＢ")
    voice "ch11_e_020"
    e "The princess is always prickly and never laughs, so they say no one will have her.{#ch11_1_n036}"
    voice "ch11_e_021"
    e "So the king issued a proclamation offering a huge reward to anyone who could make her laugh. He figured if she laughed, she could get married.{#ch11_1_n037}"
    th "Treating her ''never laughing'' like an illness… something like that, huh?{#ch11_1_t003}"
    $ show_sprites("エレオノール 呆れ")
    voice "ch11_e_022"
    e "Though I doubt it's as simple as suitors showing up the moment she laughs.{#ch11_1_n038}"
    $ show_sprites("サイト 呆れ")
    voice "ch11_s_015"
    s "…Hm? What do you mean?{#ch11_1_n039}"
    $ show_sprites("エレオノール 平常")
    voice "ch11_e_023"
    e "But surely she could get married without laughing. That means there must be some other problem, don't you think?{#ch11_1_n040}"
    $ show_sprites("サイト 平常")
    voice "ch11_s_016"
    s "Another problem? Like a bad personality?{#ch11_1_n041}"
    $ show_sprites("エレオノール ポーズＢ")
    voice "ch11_e_024"
    e "Hmm. That's probably it.{#ch11_1_n042}"
    $ show_sprites("サイト 呆れ")
    voice "ch11_s_017"
    s "Ugh… I'd say never laughing is a pretty big problem in itself.{#ch11_1_n043}"
    $ show_sprites("サイト 悲しみ")
    voice "ch11_s_018"
    s "Being around a girl who never laughs gets suffocating, and you start feeling like you've had enough…{#ch11_1_n044}"
    $ show_sprites("エレオノール 怒り")
    voice "ch11_e_025"
    e "I-I've had enough!?{#ch11_1_n045}"
    voice "ch11_s_019"
    s "U-Um, why are you making that scary face…?{#ch11_1_n046}"
    $ fade_fx("flblack")
    voice "ch11_e_026"
    e "I don't know why, but hearing ''I've had enough'' makes me angry!{#ch11_1_n047}"
    voice "ch11_e_027"
    e "Why, you—!{#ch11_1_n048}"
    $ hit_fx()  # JA SE seb24 (hit)
    $ fade_fx("stage")
    $ shake_fx(strength=1)
    $ fade_fx("stage")
    voice "ch11_s_020"
    s "Guh!!{#ch11_1_n049}"
    stop music fadeout 2.0
    $ fade_fx("flblack")

label scene0127_ch11_1:
    call overlay_screen("title", "The Princess Who Never Laughs{#ch11_1_s02}") from _call_overlay_screen_127
    $ fade_fx("flblack", new_music="bgma11")
    $ show_sprites("サイト ポーズＢ 貴族服 悲しみ")
    th "Ow, that hurts. I've got three lumps on my head.{#ch11_1_t004}"
    $ show_sprites(None)
    $ show_sprites("キュルケ ポーズＢ 笑い 貴族服")
    $ show_sprites("サイト")
    voice "ch11_k_001"
    k "Darling, good morning!!{#ch11_1_n050}"
    play sound seb15  # PROVISIONAL: JA SE seb15
    $ show_sprites("サイト ポーズＡ 呆れ")
    voice "ch11_s_021"
    s "E-Eek!{#ch11_1_n051}"
    $ show_sprites("サイト 照れ")
    th "Kirche's outrageous chest is pressed right against me. Wow, it's as big as ever.{#ch11_1_t005}"
    voice "ch11_s_022"
    s "G-Good morning… Kirche…{#ch11_1_n052}"
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＡ 貴族服 疑念")
    $ update_sympathy(10, char_key="tabitha")
    t "…{#ch11_1_n053}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch11_s_023"
    s "Of course I didn't forget you either, Tabitha.{#ch11_1_n054}"
    $ show_sprites("タバサ 平常")
    voice "ch11_t_001"
    t "Is that so…{#ch11_1_n055}"
    $ show_sprites("サイト ポーズＡ")
    th "Kirche and Tabitha are bounty hunters like us, too.{#ch11_1_t006}"
    th "But… I can't help feeling they're not suited to this job…{#ch11_1_t007}"
    $ show_sprites("サイト 呆れ")
    th "Make a girl who never laughs laugh — how am I supposed to do that…?{#ch11_1_t008}"
    $ fade_fx("flblack")
    th "　・　・　・{#ch11_1_t009}"
    $ fade_fx("flblack")
    $ show_sprites("エレオノール 平常 ポーズＢ 貴族服")
    $ show_sprites("キュルケ 平常 ポーズＡ 貴族服")
    voice "ch11_e_028"
    e "Now that Saito's finally awake, shall we think of a way to make the princess laugh? Any good ideas?{#ch11_1_n056}"
    $ show_sprites("キュルケ ポーズＡ 呆れ")
    voice "ch11_k_002"
    k "Mmm, let's see…{#ch11_1_n057}"
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＢ")
    t "…{#ch11_1_n058}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch11_s_024"
    s "I'd like to hear the opinion of another prickly older sister, if I may.{#ch11_1_n059}"
    $ show_sprites("エレオノール ポーズＡ 呆れ")
    voice "ch11_e_029"
    e "Prickly?{#ch11_1_n060}"
    $ show_sprites(None)
    $ show_sprites("キュルケ")
    voice "ch11_k_003"
    k "Mademoiselle Éléonore's harshness is way beyond prickly.{#ch11_1_n061}"
    $ show_sprites("エレオノール ポーズＢ")
    voice "ch11_e_030"
    e "I heard you. …Shall I pinch that mouth of yours for saying nasty things?{#ch11_1_n062}"
    $ show_sprites("キュルケ 笑い")
    voice "ch11_k_004"
    k "Eh? Ah, ha ha ha! So, Darling, any ideas for making the never-laughing princess laugh?{#ch11_1_n063}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＡ 疑念")
    th "It's fine to change the subject, but don't dump it on me out of nowhere…{#ch11_1_t010}"
    $ show_sprites("サイト 呆れ")
    th "Ugh. Ideas, huh…{#ch11_1_t011}"
    $ show_sprites("サイト 平常")
    th "I haven't got a single one. Maybe I should ask someone else…{#ch11_1_t012}"
    $ choice_result = None
    menu:
        "Ask my sister{#ch11_1_c01}":
            $ choice_result = "c1"
        "Ask Kirche{#ch11_1_c02}":
            $ choice_result = "c2"
        "Ask Tabitha{#ch11_1_c03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト 平常 ポーズＢ")
        voice "ch11_s_025"
        s "Sister, do you know any funny stories?{#ch11_1_n064}"
        $ show_sprites(None)
        $ show_sprites("エレオノール 呆れ ポーズＢ")
        $ show_sprites("サイト")
        $ update_sympathy(10, char_key="eleonore")
        $ tndl(-80)
        voice "ch11_e_031"
        e "If I did, I wouldn't be asking you, would I?{#ch11_1_n065}"
        $ show_sprites("サイト ポーズＢ 悲しみ")
        voice "ch11_s_026"
        s "…Fair enough.{#ch11_1_n066}"
        jump sel_join_0127_ch11_1
    elif choice_result == "c2":
        $ show_sprites("サイト 平常 ポーズＢ")
        voice "ch11_s_027"
        s "Kirche, do you know any interesting stories?{#ch11_1_n067}"
        $ show_sprites(None)
        $ show_sprites("キュルケ 平常 ポーズＡ")
        $ show_sprites("サイト")
        voice "ch11_k_005"
        k "Interesting stories? Hmm. I know a few naughty ones, though.{#ch11_1_n068}"
        $ show_sprites("サイト 呆れ ポーズＢ")
        voice "ch11_s_028"
        s "Naughty ones?{#ch11_1_n069}"
        $ show_sprites(None)
        $ show_sprites("タバサ 呆れ ポーズＢ")
        voice "ch11_t_002"
        t "Stories that are naughty and funny.{#ch11_1_n070}"
        $ show_sprites("サイト 照れ ポーズＡ")
        voice "ch11_s_029"
        s "N-Naughty!?{#ch11_1_n071}"
        $ show_sprites("サイト 呆れ ポーズＢ")
        voice "ch11_s_030"
        s "Ah, no… I don't think telling the princess that sort of story is a good idea.{#ch11_1_n072}"
        $ show_sprites(None)
        $ show_sprites("エレオノール ポーズＡ 呆れ")
        voice "ch11_e_032"
        e "Out of the question. I'm against getting laughs with vulgar stories.{#ch11_1_n073}"
        $ show_sprites(None)
        $ show_sprites("キュルケ 呆れ ポーズＢ")
        voice "ch11_k_006"
        k "Really? But they're pretty funny…{#ch11_1_n074}"
        jump sel_join_0127_ch11_1
    else:
        $ show_sprites("サイト 平常 ポーズＢ")
        voice "ch11_s_031"
        s "Tabitha, do you know any interesting stories? You read a lot, don't you?{#ch11_1_n075}"
        $ show_sprites(None)
        $ show_sprites("タバサ 平常 ポーズＢ")
        $ show_sprites("サイト")
        $ update_sympathy(10, char_key="tabitha")
        $ tndl(-80)
        voice "ch11_t_003"
        t "…I know a few.{#ch11_1_n076}"
        $ show_sprites("サイト ポーズＡ 笑い")
        voice "ch11_s_032"
        s "Oh! Then let's hear them.{#ch11_1_n077}"
        $ show_sprites("タバサ ポーズＡ 悲しみ")
        voice "ch11_t_004"
        t "…I think it's pointless.{#ch11_1_n078}"
        $ show_sprites("サイト 平常 ポーズＡ")
        voice "ch11_s_033"
        s "Huh?{#ch11_1_n079}"
        $ show_sprites("タバサ 平常 ポーズＢ")
        voice "ch11_t_005"
        t "Telling a funny story well takes a different talent.{#ch11_1_n080}"
        $ show_sprites("サイト 呆れ ポーズＢ")
        voice "ch11_s_034"
        s "I see… So no matter how funny the story is, if the teller's no good, nobody laughs…{#ch11_1_n081}"
        $ show_sprites("サイト 平常 ポーズＢ")
        voice "ch11_s_035"
        s "We're amateurs at that sort of thing, and Tabitha has a point.{#ch11_1_n082}"

label sel_join_0127_ch11_1:
    $ show_sprites(None)
    $ show_sprites("キュルケ ポーズＢ 笑い")
    voice "ch11_k_007"
    k "Right. How about putting on some sort of act?{#ch11_1_n083}"
    $ show_sprites(None)
    $ show_sprites("キュルケ")
    $ show_sprites("エレオノール ポーズＡ 呆れ")
    voice "ch11_e_033"
    e "I'm warning you, anything vulgar is out.{#ch11_1_n084}"
    $ show_sprites("キュルケ ポーズＡ 怒り")
    voice "ch11_k_008"
    k "I haven't said anything yet!{#ch11_1_n085}"
    $ show_sprites("エレオノール 怒り ポーズＢ")
    voice "ch11_e_034"
    e "Hmph, the fact that you're angry means you were going to do something vulgar, doesn't it?{#ch11_1_n086}"
    $ show_sprites("キュルケ 怒り ポーズＢ")
    voice "ch11_k_009"
    k "Wh—!{#ch11_1_n087}"
    $ show_sprites(None)
    $ show_sprites("タバサ ポーズＡ 呆れ")
    voice "ch11_t_006"
    t "No fighting. It won't settle anything.{#ch11_1_n088}"
    $ show_sprites(None)
    $ show_sprites("サイト ポーズＢ 疑念")
    voice "ch11_s_036"
    s "…{#ch11_1_n089}"
    th "I don't think talking like this is going to get us anywhere…{#ch11_1_t013}"
    $ show_sprites("サイト 平常 ポーズＡ")
    voice "ch11_s_037"
    s "We're not getting anywhere like this, are we? How about focusing on knowing our enemy first?{#ch11_1_n090}"
    $ show_sprites(None)
    $ show_sprites("キュルケ 呆れ ポーズＢ")
    $ show_sprites("サイト")
    voice "ch11_k_010"
    k "The enemy? You don't mean we have to defeat something, do you?{#ch11_1_n091}"
    $ show_sprites(None)
    $ show_sprites("エレオノール 平常 ポーズＢ")
    voice "ch11_e_035"
    e "…I see.{#ch11_1_n092}"
    $ show_sprites("エレオノール 平常 ポーズＡ")
    voice "ch11_e_036"
    e "In this case, the enemy is the one we need to make laugh — in other words, we need to learn what the princess is like. That's a rare good idea from you.{#ch11_1_n093}"
    $ show_sprites("サイト ポーズＢ 笑い")
    voice "ch11_s_038"
    s "H-Ha ha ha, thank you very much.{#ch11_1_n094}"
    $ show_sprites("サイト 平常 ポーズＢ")
    voice "ch11_s_039"
    s "Even if we come up with a great idea for making someone laugh, that doesn't mean the princess will actually laugh, does it?{#ch11_1_n095}"
    $ show_sprites(None)
    $ show_sprites("キュルケ 呆れ ポーズＢ")
    voice "ch11_k_011"
    k "But will it be that easy to meet her? She's a princess.{#ch11_1_n096}"
    $ show_sprites(None)
    $ show_sprites("エレオノール ポーズＡ")
    voice "ch11_e_037"
    e "It'll be fine. Since they're holding an event like this, they'll probably let us see her, won't they?{#ch11_1_n097}"
    voice "ch11_s_040"
    s "Well, I don't know how it'll turn out, but let's go and see anyway.{#ch11_1_n098}"
    stop music fadeout 2.0
    $ fade_fx("flblack")
    jump ch11_2

    return
