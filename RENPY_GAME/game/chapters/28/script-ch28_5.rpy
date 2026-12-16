# ============================================================
# Chapter 28, part 5 - script-ch28_5.rpy
# JA canon: chapter_28_scenes0302-0311.txt, scenes 0309+0310+0311.
# 141 talk() (all voiced) + 16 thoughts + 3 menus (9 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM, title tags, K=180..185.
# ============================================================

label ch28_5:

    call overlay_screen("title", "Siesta and Rivel{#ch28_5_title1}") from _call_overlay_screen_180
    $ fade_fx("裏街道 昼", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("シエスタ_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_poseA_呆れ_right")
    voice "ch28.5_s_001"
    s "You can buy things in a place like this?{#ch28_5_n001}"
    voice "ch28.5_si_001"
    si "Yes, but…\nIs something wrong with that?{#ch28_5_n002}"
    voice "ch28.5_s_002"
    s "No… it's just…\nThis doesn't feel much like a place\nto buy dinner ingredients.{#ch28_5_n003}"
    $ show_sprites("シエスタ_呆れ")
    voice "ch28.5_si_002"
    si "Haa…{#ch28_5_n004}"
    th "This is a back alley, isn't it?\nIt looks like the kind of place where\nshady deals go down…{#ch28_5_t001}"
    th "But Siesta doesn't seem to mind at all…{#ch28_5_t002}"
    voice "ch28.5_s_003"
    s "Say…\nWhat exactly are you planning to buy here?{#ch28_5_n005}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.5_si_003"
    si "Here?\nSpices.{#ch28_5_n006}"
    voice "ch28.5_si_004"
    si "We could go to the market, but\nsince we're here, I thought I'd get\nsomething good.{#ch28_5_n007}"
    voice "ch28.5_si_005"
    si "When it comes to spices in Tristain,\nthere's a shop here that's—\nwell, the best there is.{#ch28_5_n008}"
    $ show_sprites("サイト_疑念")
    voice "ch28.5_s_004"
    s "Huh… I see.{#ch28_5_n009}"
    $ show_sprites("シエスタ_怒り")
    voice "ch28.5_si_006"
    si "You don't believe me, do you, Saito?\nIt's exactly in places like this that\nhidden gems are found!{#ch28_5_n010}"
    $ show_sprites("サイト_悲しみ")
    voice "ch28.5_s_005"
    s "I-Is that so?{#ch28_5_n011}"
    voice "ch28.5_si_007"
    si "Yes! The shops that do business quietly,\nout of the public eye, are the ones\nwhere old-fashioned good things survive!{#ch28_5_n012}"
    $ show_sprites("サイト_呆れ")
    voice "ch28.5_s_006"
    s "I-Indeed…{#ch28_5_n013}"
    $ show_sprites("サイト_平常")
    voice "ch28.5_s_007"
    s "Siesta, you really know this town well.\nI thought you hardly ever left the academy.{#ch28_5_n014}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.5_si_008"
    si "Yes.\nActually, my uncle told me\nabout this shop.{#ch28_5_n015}"
    voice "ch28.5_s_008"
    s "From your uncle?{#ch28_5_n016}"
    $ show_sprites("シエスタ_poseB")
    voice "ch28.5_si_009"
    si "Yes. He runs a tavern.\nIt's quite famous, actually.{#ch28_5_n017}"
    voice "ch28.5_si_010"
    si "So on his days off…\nonce in a while, I come into town\nto help him out.{#ch28_5_n018}"
    $ show_sprites("サイト_poseB")
    voice "ch28.5_s_009"
    s "Huh…\nSo Siesta has an uncle.{#ch28_5_n019}"
    voice "ch28.5_si_011"
    si "I have a cousin, too.\nShe's a year younger than me,\nbut she's cute and very dependable.{#ch28_5_n020}"
    $ show_sprites("サイト_笑い")
    voice "ch28.5_s_010"
    s "Your cousin… is a girl?{#ch28_5_n021}"
    $ show_sprites("シエスタ_poseA_悲しみ")
    voice "ch28.5_si_012"
    si "Yes, but…{#ch28_5_n022}"
    $ show_sprites("サイト_平常_poseA")
    voice "ch28.5_s_011"
    s "Huh… a girl, eh…{#ch28_5_n023}"
    $ show_sprites("サイト_照れ")
    th "If she's Siesta's cousin,\nher hair must be black too, right?{#ch28_5_t003}"
    th "And since Siesta says she's cute,\nher looks must be…{#ch28_5_t004}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.5_si_013"
    si "Saito…{#ch28_5_n024}"
    th "Well, I definitely need to get to know her…\n— Ah!{#ch28_5_t005}"
    $ show_sprites("シエスタ_笑い")
    voice "ch28.5_si_014"
    si "Saito…\nWh-what were you thinking about?{#ch28_5_n025}"
    $ show_sprites("サイト_poseB_笑い")
    voice "ch28.5_s_012"
    s "Eh!?\nI-It's, um…\nA-Hahahaha!!{#ch28_5_n026}"
    voice "ch28.5_si_015"
    si "Laughing won't get you off the hook.\nCome on, answer me.{#ch28_5_n027}"
    voice "ch28.5_s_013"
    s "U-Ugh…\nW-Well…{#ch28_5_n028}"
    $ choice_result = None
    menu:
        "Oh, I was thinking about her uncle!{#ch28_5_e01}":
            $ choice_result = "c1"
        "I-It was about her cousin…{#ch28_5_e02}":
            $ choice_result = "c2"
        "It's got to be Siesta!{#ch28_5_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト_平常_poseA")
        voice "ch28.5_s_014"
        s "I was… I was thinking about\nSiesta's uncle, okay?!{#ch28_5_n029}"
        $ show_sprites("シエスタ_疑念")
        voice "ch28.5_si_016"
        si "…Really?{#ch28_5_n030}"
        voice "ch28.5_s_015"
        s "O-Of course!\nI was wondering what he's like,\nwhat kind of work he does!{#ch28_5_n031}"
        voice "ch28.5_si_017"
        si "……{#ch28_5_n032}"
        $ show_sprites("サイト_悲しみ")
        voice "ch28.5_s_016"
        s "…Siesta?{#ch28_5_n033}"
        $ show_sprites("シエスタ_悲しみ")
        voice "ch28.5_si_018"
        si "U-Um… Saito…{#ch28_5_n034}"
        $ show_sprites("サイト_平常")
        voice "ch28.5_s_017"
        s "Hmm?{#ch28_5_n035}"
        voice "ch28.5_si_019"
        si "Would you…\nI mean, would you happen to want\nto meet your uncle?{#ch28_5_n036}"
        $ show_sprites("サイト_悲しみ")
        voice "ch28.5_s_018"
        s "Huh?\nN-No, I don't particularly…{#ch28_5_n037}"
        $ show_sprites("シエスタ_平常_poseB")
        voice "ch28.5_si_020"
        si "I-I see…\nI'm glad.{#ch28_5_n038}"
        $ show_sprites("サイト_呆れ_poseB")
        th "If Siesta doesn't want to introduce her,\nwhat kind of person is her uncle?{#ch28_5_t006}"
        jump sel_join_309_ch28_5
    elif choice_result == "c2":
        $ show_sprites("サイト_poseA_悲しみ")
        voice "ch28.5_s_019"
        s "W-Well… you see…\nI was thinking about your cousin…\njust a little…{#ch28_5_n039}"
        $ show_sprites("シエスタ_poseB_疑念")
        voice "ch28.5_si_021"
        si "Hmmm, is that so.\nWhy?{#ch28_5_n040}"
        voice "ch28.5_s_020"
        s "W-Well, it's just…\nI thought she'd surely be cute…{#ch28_5_n041}"
        $ show_sprites("シエスタ_平常_poseA")
        voice "ch28.5_si_022"
        si "Yes.\nEven I think Jessica is cute.{#ch28_5_n042}"
        voice "ch28.5_s_021"
        s "So her name's Jessica.{#ch28_5_n043}"
        voice "ch28.5_si_023"
        si "And she's cheerful and good-natured, too…{#ch28_5_n044}"
        $ show_sprites("サイト_笑い")
        voice "ch28.5_s_022"
        s "Are you serious?!!!{#ch28_5_n045}"
        $ show_sprites("シエスタ_疑念")
        voice "ch28.5_si_024"
        si "……{#ch28_5_n046}"
        $ show_sprites("サイト_呆れ_poseB")
        voice "ch28.5_s_023"
        s "Ah…{#ch28_5_n047}"
        voice "ch28.5_si_025"
        si "……{#ch28_5_n048}"
        $ show_sprites("サイト_poseA_悲しみ")
        voice "ch28.5_s_024"
        s "I-I'm sorry…\nI was wrong.{#ch28_5_n049}"
        th "When Siesta glares at me in silence…\nit's terrifying!{#ch28_5_t007}"
        jump sel_join_309_ch28_5
    else:
        $ show_sprites("サイト_poseA_笑い")
        voice "ch28.5_s_025"
        s "Of course!\nIt's you I was thinking about, Siesta!{#ch28_5_n050}"
        $ show_sprites("シエスタ_poseA_悲しみ")
        voice "ch28.5_si_026"
        si "Really?\nCan you swear you're not lying?{#ch28_5_n051}"
        $ show_sprites("サイト_怒り")
        voice "ch28.5_s_026"
        s "I swear, I swear!\nI'm swearing with all my might!{#ch28_5_n052}"
        $ show_sprites("サイト_笑い")
        voice "ch28.5_s_027"
        s "Siesta helping out at the tavern…\nI bet you look absolutely adorable.{#ch28_5_n053}"
        voice "ch28.5_si_027"
        si "……{#ch28_5_n054}"
        voice "ch28.5_s_028"
        s "If you said 'Here's your meal, sorry to keep you waiting'\nwith that smile, I'd fall over on the spot.{#ch28_5_n055}"
        $ show_sprites("シエスタ_照れ")
        voice "ch28.5_si_028"
        si "…Oh!\nSaito!\nDon't say such embarrassing things!{#ch28_5_n056}"
        $ show_sprites("サイト_悲しみ")
        th "I'll just keep the fact that I was thinking\nabout her cousin a secret…{#ch28_5_t008}"
        $ show_sprites("シエスタ_平常")
        voice "ch28.5_si_029"
        si "But if Saito says so…\nnext time I go to help, maybe you could come too…{#ch28_5_n057}"
        $ show_sprites("サイト_平常")
        voice "ch28.5_s_029"
        s "Yeah.\nIf the chance comes up…{#ch28_5_n058}"
        $ show_sprites("シエスタ_笑い")
        voice "ch28.5_si_030"
        si "Yes!{#ch28_5_n059}"
        jump sel_join_309_ch28_5

label sel_join_309_ch28_5:
    $ show_sprites("サイト_怒り_poseB")
    voice "ch28.5_s_030"
    s "More importantly, we need to go buy those spices!{#ch28_5_n060}"
    $ show_sprites("シエスタ_怒り_poseB")
    voice "ch28.5_si_031"
    si "Oh, right!\nWe don't want them to sell out.\nLet's hurry, Saito!{#ch28_5_n061}"
    voice "ch28.5_s_031"
    s "Ah!{#ch28_5_n062}"
    $ show_sprites("サイト_照れ_poseA")
    th "But Siesta's cousin, huh…\nI wonder what she's like?{#ch28_5_t009}"

    call overlay_screen("title", "Siesta and Rivel{#ch28_5_title2}") from _call_overlay_screen_181
    $ fade_fx("繁華街 昼", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("シエスタ_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch28.5_s_032"
    s "Hmm, looking around like this,\nthere really are all kinds of shops.{#ch28_5_n063}"
    voice "ch28.5_si_032"
    si "Of course.\nThis is the heart of the Kingdom of Tristain.{#ch28_5_n064}"
    voice "ch28.5_si_033"
    si "From the latest fashions\nto things you can't quite mention in public—\nthey've got everything.{#ch28_5_n065}"
    $ show_sprites("サイト_呆れ")
    voice "ch28.5_s_033"
    s "Things you can't mention in public?{#ch28_5_n066}"
    $ show_sprites("シエスタ_poseB")
    voice "ch28.5_si_034"
    si "Oh.\nThis looks nice…{#ch28_5_n067}"
    $ show_sprites("サイト_疑念")
    voice "ch28.5_s_034"
    s "No, what do you mean\n'can't mention in public'?{#ch28_5_n068}"
    voice "ch28.5_si_035"
    si "This shape…\nIt's really intriguing, isn't it?{#ch28_5_n069}"
    $ show_sprites("サイト_poseB")
    voice "ch28.5_s_035"
    s "Ignoring me, are you? Fine.\nThis is… don't tell me!{#ch28_5_n070}"
    $ choice_result = None
    menu:
        "An all-purpose knife… maybe?{#ch28_5_e04}":
            $ choice_result = "c1"
        "Don't tell me it's a potato peeler?{#ch28_5_e05}":
            $ choice_result = "c2"
        "Could it be… soap?{#ch28_5_e06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト_平常_poseA")
        voice "ch28.5_s_036"
        s "Could it be… this all-purpose knife?{#ch28_5_n071}"
        $ show_sprites("シエスタ_poseA_呆れ")
        voice "ch28.5_si_036"
        si "An all-purpose knife?\nIt looks like a regular knife to me…\nWhy does it have a hole in it?{#ch28_5_n072}"
        $ show_sprites("サイト_悲しみ")
        voice "ch28.5_s_037"
        s "Eh, that's… what was it again?\nI think it was to make it easier\nto remove vegetables stuck to the blade…{#ch28_5_n073}"
        voice "ch28.5_si_037"
        si "A hole for that?\nHmm, that's strange.{#ch28_5_n074}"
        voice "ch28.5_si_038"
        si "But if you take good care of your knife\nevery day, that wouldn't happen, would it?{#ch28_5_n075}"
        $ show_sprites("サイト_呆れ")
        voice "ch28.5_s_038"
        s "I-I see…{#ch28_5_n076}"
        jump sel_join_310_ch28_5
    elif choice_result == "c2":
        $ show_sprites("サイト_平常_poseA")
        voice "ch28.5_s_039"
        s "Wait…\nAre you talking about a potato peeler?{#ch28_5_n077}"
        $ show_sprites("シエスタ_poseA_笑い")
        voice "ch28.5_si_039"
        si "Yes, that's it!\nThis strange machine.\nIs it a peeler?{#ch28_5_n078}"
        $ show_sprites("シエスタ_平常")
        voice "ch28.5_si_040"
        si "It's wonderful…\nThe way it fits in your hand,\nand just the right size…{#ch28_5_n079}"
        $ show_sprites("シエスタ_照れ")
        voice "ch28.5_si_041"
        si "It looks so easy to use.\nAh… it's good… it's so good…{#ch28_5_n080}"
        $ show_sprites("サイト_疑念")
        th "Somehow… Siesta's eyes have\nthis dreamy-maiden look about them…{#ch28_5_t010}"
        $ show_sprites("サイト_平常_poseB")
        voice "ch28.5_s_040"
        s "But if it's just peeling,\na knife would do just fine.\nBetter not to buy unnecessary things…{#ch28_5_n081}"
        $ show_sprites("シエスタ_怒り_poseB")
        voice "ch28.5_si_042"
        si "It's not unnecessary!\nThis… this has…\ndreams in it!{#ch28_5_n082}"
        jump sel_join_310_ch28_5
    else:
        $ show_sprites("サイト_平常_poseA")
        voice "ch28.5_s_041"
        s "Could it be… soap?{#ch28_5_n083}"
        $ show_sprites("シエスタ_poseB_悲しみ")
        voice "ch28.5_si_043"
        si "Soap?\nWhat's that?{#ch28_5_n084}"
        $ show_sprites("サイト_悲しみ")
        th "Hmm.\nMaybe they don't have the technology\nto make soap here yet?{#ch28_5_t011}"
        $ show_sprites("サイト_平常")
        voice "ch28.5_s_042"
        s "Ah, you use it when washing your hands.\nRub it on your hands and then rinse,\nand the dirt comes off easily.{#ch28_5_n085}"
        $ show_sprites("シエスタ_平常")
        voice "ch28.5_si_044"
        si "There's such a strange thing?\nYou certainly have odd things here.{#ch28_5_n086}"
        voice "ch28.5_s_043"
        s "I thought you might like this, Siesta…{#ch28_5_n087}"
        $ show_sprites("シエスタ_怒り_poseB")
        voice "ch28.5_si_045"
        si "Saito…\nAre you saying I'm unclean?{#ch28_5_n088}"
        $ show_sprites("サイト_呆れ_poseB")
        voice "ch28.5_s_044"
        s "Huh!?\nWhy would you think…{#ch28_5_n089}"
        $ show_sprites("シエスタ_poseA")
        voice "ch28.5_si_046"
        si "Rather, you mean our relationship is unclean—\na corrupt and improper one!?{#ch28_5_n090}"
        $ show_sprites("サイト_poseA")
        voice "ch28.5_s_045"
        s "Huh?{#ch28_5_n091}"
        $ show_sprites("シエスタ_照れ")
        voice "ch28.5_si_047"
        si "Saito and I…\nin a corrupt relationship…\nHehe.{#ch28_5_n092}"
        $ show_sprites("サイト_疑念")
        th "Is that something to be happy about?{#ch28_5_t012}"
        jump sel_join_310_ch28_5

label sel_join_310_ch28_5:
    $ fade_fx("繁華街 昼", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("シエスタ_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_poseA_呆れ_right")
    th "Ever since then, she's been looking at\nall sorts of gadgets and asking the shopkeeper\nabout them. It's been about an hour.{#ch28_5_t013}"
    voice "ch28.5_s_046"
    s "S-Siesta…\nShouldn't we be going soon?{#ch28_5_n093}"
    voice "ch28.5_s_047"
    s "We can't stay here\nforever, you know…{#ch28_5_n094}"
    voice "ch28.5_si_048"
    si "Yes, you're right…\nWe still have things to buy,\nafter all.{#ch28_5_n095}"
    $ show_sprites("サイト_笑い")
    voice "ch28.5_s_048"
    s "Y-You're right…\nHahaha.{#ch28_5_n096}"

    call overlay_screen("title", "Siesta and Rivel{#ch28_5_title3}") from _call_overlay_screen_182
    $ fade_fx("街 昼", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("シエスタ_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch28.5_s_049"
    s "It's so lively here…{#ch28_5_n097}"
    voice "ch28.5_si_049"
    si "We're right under Her Majesty's nose, after all.\nOf course it's bustling.{#ch28_5_n098}"
    voice "ch28.5_s_050"
    s "Yeah.\nIt's nice to do this once in a while.\nIt should be a good change of pace.{#ch28_5_n099}"
    $ show_sprites("シエスタ_悲しみ")
    voice "ch28.5_si_050"
    si "…Saito.\nI have a favor to ask.{#ch28_5_n100}"
    $ show_sprites("サイト_笑い")
    voice "ch28.5_s_051"
    s "Hmm?\nYou can ask me anything.\nWithin my abilities, of course…{#ch28_5_n101}"
    voice "ch28.5_si_051"
    si "It's fine…\nIt's something only Saito can do.{#ch28_5_n102}"
    $ shake_fx(strength=1)
    voice "ch28.5_s_052"
    s "Whoa… whoa there!!{#ch28_5_n103}"
    $ show_sprites("サイト_呆れ")
    th "What's she doing all of a sudden,\ngrabbing my arm…{#ch28_5_t014}"
    th "W-Wait a second…\nWhich means the soft thing pressing\nagainst my arm right now is…?!{#ch28_5_t015}"
    $ show_sprites("サイト_照れ")
    voice "ch28.5_s_053"
    s "Hey!\nS-S-Siesta!?{#ch28_5_n104}"
    $ show_sprites("シエスタ_照れ_poseB")
    voice "ch28.5_si_052"
    si "While walking through town…\nI wanted to walk arm in arm\nwith you, Saito.{#ch28_5_n105}"
    voice "ch28.5_s_054"
    s "Ugh…{#ch28_5_n106}"
    voice "ch28.5_si_053"
    si "Walking like this…\nIt feels like we're on a date, doesn't it…?{#ch28_5_n107}"
    th "E-Erm…\nW-Well… from the outside, maybe it does\nlook that way?{#ch28_5_t016}"
    voice "ch28.5_si_054"
    si "Saito.\nHow do you think the townspeople\nsee us?{#ch28_5_n108}"
    $ show_sprites("サイト_怒り")
    voice "ch28.5_s_055"
    s "Pff!!!\nWhat's that supposed to mean!{#ch28_5_n109}"
    $ show_sprites("シエスタ_怒り")
    voice "ch28.5_si_055"
    si "I'm not accepting questions.\nAnswer me.{#ch28_5_n110}"
    $ show_sprites("サイト_呆れ_poseB")
    voice "ch28.5_s_056"
    s "W-Well… let me see…\nIn that case…{#ch28_5_n111}"
    $ choice_result = None
    menu:
        "S-Siblings, maybe…{#ch28_5_e07}":
            $ choice_result = "c1"
        "Well, maybe boyfriend and girlfriend…{#ch28_5_e08}":
            $ choice_result = "c2"
        "Maybe master and maid…{#ch28_5_e09}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト_poseA_笑い")
        voice "ch28.5_s_057"
        s "Maybe… brother and sister?{#ch28_5_n112}"
        $ show_sprites("シエスタ_poseA_悲しみ")
        voice "ch28.5_si_056"
        si "Do you dislike it that much, Saito?\nIf you hate it when I do this,\njust say so clearly…{#ch28_5_n113}"
        $ show_sprites("サイト_悲しみ")
        voice "ch28.5_s_058"
        s "N-No, that's not it at all!{#ch28_5_n114}"
        $ show_sprites("シエスタ_怒り")
        voice "ch28.5_si_057"
        si "Then what… oh!\nDon't tell me…{#ch28_5_n115}"
        $ show_sprites("シエスタ_照れ")
        voice "ch28.5_si_058"
        si "Saito…\nDon't tell me you actually want\na brother-and-sister situation?{#ch28_5_n116}"
        $ show_sprites("サイト_怒り")
        voice "ch28.5_s_059"
        s "Hah!?\nWhat the hell is that!!{#ch28_5_n117}"
        $ show_sprites("シエスタ_疑念")
        voice "ch28.5_si_059"
        si "You're looking for… how to put it…\na forbidden love, that kind of taboo!?{#ch28_5_n118}"
        $ show_sprites("シエスタ_怒り")
        voice "ch28.5_si_060"
        si "I understand.\nI'll become your little sister, Saito!\nI'll call you 'Big Brother Saito'!{#ch28_5_n119}"
        voice "ch28.5_s_060"
        s "Hey, hey, hey!!\nDon't take this in a weird direction!!{#ch28_5_n120}"
        $ show_sprites("シエスタ_照れ_poseB")
        voice "ch28.5_si_061"
        si "Big Brother.{#ch28_5_n121}"
        $ show_sprites("サイト_poseA_呆れ")
        voice "ch28.5_s_061"
        s "My fault…\nI'll take the usual Siesta, thanks…{#ch28_5_n122}"
        jump sel_join_311_ch28_5
    elif choice_result == "c2":
        $ show_sprites("サイト_照れ_poseA")
        voice "ch28.5_s_062"
        s "Well, when you think about it normally,\nI guess… boyfriend and girlfriend.{#ch28_5_n123}"
        $ show_sprites("シエスタ_poseA_怒り")
        voice "ch28.5_si_062"
        si "No!{#ch28_5_n124}"
        $ show_sprites("サイト_悲しみ")
        voice "ch28.5_s_063"
        s "Huh?{#ch28_5_n125}"
        voice "ch28.5_si_063"
        si "Boyfriend and girlfriend is too tame!\nLet's take the next step\nright away.{#ch28_5_n126}"
        voice "ch28.5_s_064"
        s "Eh?{#ch28_5_n127}"
        voice "ch28.5_si_064"
        si "Then you'd no longer belong to Miss Vallière,\nand you'd start a family with me…{#ch28_5_n128}"
        $ show_sprites("シエスタ_照れ")
        voice "ch28.5_si_065"
        si "A family with Saito… eep!{#ch28_5_n129}"
        jump sel_join_311_ch28_5
    else:
        $ show_sprites("サイト_平常_poseA")
        voice "ch28.5_s_065"
        s "Master and maid?\nI mean, you're dressed as a maid, after all.{#ch28_5_n130}"
        $ show_sprites("シエスタ_poseA_怒り")
        voice "ch28.5_si_066"
        si "…Tch.{#ch28_5_n131}"
        $ show_sprites("サイト_悲しみ")
        voice "ch28.5_s_066"
        s "S-Siesta?{#ch28_5_n132}"
        $ show_sprites("シエスタ_平常")
        voice "ch28.5_si_067"
        si "It's too ordinary. Not interesting.{#ch28_5_n133}"
        voice "ch28.5_s_067"
        s "O-Ordinary…?{#ch28_5_n134}"
        voice "ch28.5_si_068"
        si "The master of my heart…\nwell, there's only you, Saito…{#ch28_5_n135}"
        $ show_sprites("シエスタ_笑い")
        voice "ch28.5_si_069"
        si "Ah, if Saito is my master,\nthen of course there's time for punishment.{#ch28_5_n136}"
        voice "ch28.5_si_070"
        si "Would you… do this and that to me,\nlike you're supposed to…?{#ch28_5_n137}"
        $ show_sprites("シエスタ_照れ")
        voice "ch28.5_si_071"
        si "Ah, Master…\nI couldn't do that.\nBut, but, if it's you, Saito…{#ch28_5_n138}"
        $ show_sprites("サイト_疑念")
        voice "ch28.5_s_068"
        s "Heeey.{#ch28_5_n139}"
        jump sel_join_311_ch28_5

label sel_join_311_ch28_5:
    voice "ch28.5_si_072"
    si "Aah…\nD-Don't say that…\nI, but…{#ch28_5_n140}"
    $ show_sprites("サイト_poseA_悲しみ")
    voice "ch28.5_s_069"
    s "S-Siestaa, I'd like you to come back\nto yourself soon…\n…Haaah.{#ch28_5_n141}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    return  # E7: end of chapter 28


# Hub target from scene 0303 sprite_choice; must end with return.
label scene0309_ch28_5:

    call overlay_screen("title", "Siesta and Rivel{#ch28_5_title4}") from _call_overlay_screen_183
    $ fade_fx("裏街道 昼", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("シエスタ_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_poseA_呆れ_right")
    voice "ch28.5_s_001"
    s "You can buy things in a place like this?{#ch28_5_n142}"
    voice "ch28.5_si_001"
    si "Yes, but…\nIs something wrong with that?{#ch28_5_n143}"
    voice "ch28.5_s_002"
    s "No… it's just…\nThis doesn't feel much like a place\nto buy dinner ingredients.{#ch28_5_n144}"
    $ show_sprites("シエスタ_呆れ")
    voice "ch28.5_si_002"
    si "Haa…{#ch28_5_n145}"
    th "This is a back alley, isn't it?\nIt looks like the kind of place where\nshady deals go down…{#ch28_5_t001}"
    th "But Siesta doesn't seem to mind at all…{#ch28_5_t002}"
    voice "ch28.5_s_003"
    s "Say…\nWhat exactly are you planning to buy here?{#ch28_5_n146}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.5_si_003"
    si "Here?\nSpices.{#ch28_5_n147}"
    voice "ch28.5_si_004"
    si "We could go to the market, but\nsince we're here, I thought I'd get\nsomething good.{#ch28_5_n148}"
    voice "ch28.5_si_005"
    si "When it comes to spices in Tristain,\nthere's a shop here that's—\nwell, the best there is.{#ch28_5_n149}"
    $ show_sprites("サイト_疑念")
    voice "ch28.5_s_004"
    s "Huh… I see.{#ch28_5_n150}"
    $ show_sprites("シエスタ_怒り")
    voice "ch28.5_si_006"
    si "You don't believe me, do you, Saito?\nIt's exactly in places like this that\nhidden gems are found!{#ch28_5_n151}"
    $ show_sprites("サイト_悲しみ")
    voice "ch28.5_s_005"
    s "I-Is that so?{#ch28_5_n152}"
    voice "ch28.5_si_007"
    si "Yes! The shops that do business quietly,\nout of the public eye, are the ones\nwhere old-fashioned good things survive!{#ch28_5_n153}"
    $ show_sprites("サイト_呆れ")
    voice "ch28.5_s_006"
    s "I-Indeed…{#ch28_5_n154}"
    $ show_sprites("サイト_平常")
    voice "ch28.5_s_007"
    s "Siesta, you really know this town well.\nI thought you hardly ever left the academy.{#ch28_5_n155}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.5_si_008"
    si "Yes.\nActually, my uncle told me\nabout this shop.{#ch28_5_n156}"
    voice "ch28.5_s_008"
    s "From your uncle?{#ch28_5_n157}"
    $ show_sprites("シエスタ_poseB")
    voice "ch28.5_si_009"
    si "Yes. He runs a tavern.\nIt's quite famous, actually.{#ch28_5_n158}"
    voice "ch28.5_si_010"
    si "So on his days off…\nonce in a while, I come into town\nto help him out.{#ch28_5_n159}"
    $ show_sprites("サイト_poseB")
    voice "ch28.5_s_009"
    s "Huh…\nSo Siesta has an uncle.{#ch28_5_n160}"
    voice "ch28.5_si_011"
    si "I have a cousin, too.\nShe's a year younger than me,\nbut she's cute and very dependable.{#ch28_5_n161}"
    $ show_sprites("サイト_笑い")
    voice "ch28.5_s_010"
    s "Your cousin… is a girl?{#ch28_5_n162}"
    $ show_sprites("シエスタ_poseA_悲しみ")
    voice "ch28.5_si_012"
    si "Yes, but…{#ch28_5_n163}"
    $ show_sprites("サイト_平常_poseA")
    voice "ch28.5_s_011"
    s "Huh… a girl, eh…{#ch28_5_n164}"
    $ show_sprites("サイト_照れ")
    th "If she's Siesta's cousin,\nher hair must be black too, right?{#ch28_5_t003}"
    th "And since Siesta says she's cute,\nher looks must be…{#ch28_5_t004}"
    $ show_sprites("シエスタ_平常")
    voice "ch28.5_si_013"
    si "Saito…{#ch28_5_n165}"
    th "Well, I definitely need to get to know her…\n— Ah!{#ch28_5_t005}"
    $ show_sprites("シエスタ_笑い")
    voice "ch28.5_si_014"
    si "Saito…\nWh-what were you thinking about?{#ch28_5_n166}"
    $ show_sprites("サイト_poseB_笑い")
    voice "ch28.5_s_012"
    s "Eh!?\nI-It's, um…\nA-Hahahaha!!{#ch28_5_n167}"
    voice "ch28.5_si_015"
    si "Laughing won't get you off the hook.\nCome on, answer me.{#ch28_5_n168}"
    voice "ch28.5_s_013"
    s "U-Ugh…\nW-Well…{#ch28_5_n169}"
    $ choice_result = None
    menu:
        "Oh, I was thinking about her uncle!{#ch28_5_e01}":
            $ choice_result = "c1"
        "I-It was about her cousin…{#ch28_5_e02}":
            $ choice_result = "c2"
        "It's got to be Siesta!{#ch28_5_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト_平常_poseA")
        voice "ch28.5_s_014"
        s "I was… I was thinking about\nSiesta's uncle, okay?!{#ch28_5_n170}"
        $ show_sprites("シエスタ_疑念")
        voice "ch28.5_si_016"
        si "…Really?{#ch28_5_n171}"
        voice "ch28.5_s_015"
        s "O-Of course!\nI was wondering what he's like,\nwhat kind of work he does!{#ch28_5_n172}"
        voice "ch28.5_si_017"
        si "……{#ch28_5_n173}"
        $ show_sprites("サイト_悲しみ")
        voice "ch28.5_s_016"
        s "…Siesta?{#ch28_5_n174}"
        $ show_sprites("シエスタ_悲しみ")
        voice "ch28.5_si_018"
        si "U-Um… Saito…{#ch28_5_n175}"
        $ show_sprites("サイト_平常")
        voice "ch28.5_s_017"
        s "Hmm?{#ch28_5_n176}"
        voice "ch28.5_si_019"
        si "Would you…\nI mean, would you happen to want\nto meet your uncle?{#ch28_5_n177}"
        $ show_sprites("サイト_悲しみ")
        voice "ch28.5_s_018"
        s "Huh?\nN-No, I don't particularly…{#ch28_5_n178}"
        $ show_sprites("シエスタ_平常_poseB")
        voice "ch28.5_si_020"
        si "I-I see…\nI'm glad.{#ch28_5_n179}"
        $ show_sprites("サイト_呆れ_poseB")
        th "If Siesta doesn't want to introduce her,\nwhat kind of person is her uncle?{#ch28_5_t006}"
        jump sel_join_309_hub309
    elif choice_result == "c2":
        $ show_sprites("サイト_poseA_悲しみ")
        voice "ch28.5_s_019"
        s "W-Well… you see…\nI was thinking about your cousin…\njust a little…{#ch28_5_n180}"
        $ show_sprites("シエスタ_poseB_疑念")
        voice "ch28.5_si_021"
        si "Hmmm, is that so.\nWhy?{#ch28_5_n181}"
        voice "ch28.5_s_020"
        s "W-Well, it's just…\nI thought she'd surely be cute…{#ch28_5_n182}"
        $ show_sprites("シエスタ_平常_poseA")
        voice "ch28.5_si_022"
        si "Yes.\nEven I think Jessica is cute.{#ch28_5_n183}"
        voice "ch28.5_s_021"
        s "So her name's Jessica.{#ch28_5_n184}"
        voice "ch28.5_si_023"
        si "And she's cheerful and good-natured, too…{#ch28_5_n185}"
        $ show_sprites("サイト_笑い")
        voice "ch28.5_s_022"
        s "Are you serious?!!!{#ch28_5_n186}"
        $ show_sprites("シエスタ_疑念")
        voice "ch28.5_si_024"
        si "……{#ch28_5_n187}"
        $ show_sprites("サイト_呆れ_poseB")
        voice "ch28.5_s_023"
        s "Ah…{#ch28_5_n188}"
        voice "ch28.5_si_025"
        si "……{#ch28_5_n189}"
        $ show_sprites("サイト_poseA_悲しみ")
        voice "ch28.5_s_024"
        s "I-I'm sorry…\nI was wrong.{#ch28_5_n190}"
        th "When Siesta glares at me in silence…\nit's terrifying!{#ch28_5_t007}"
        jump sel_join_309_hub309
    else:
        $ show_sprites("サイト_poseA_笑い")
        voice "ch28.5_s_025"
        s "Of course!\nIt's you I was thinking about, Siesta!{#ch28_5_n191}"
        $ show_sprites("シエスタ_poseA_悲しみ")
        voice "ch28.5_si_026"
        si "Really?\nCan you swear you're not lying?{#ch28_5_n192}"
        $ show_sprites("サイト_怒り")
        voice "ch28.5_s_026"
        s "I swear, I swear!\nI'm swearing with all my might!{#ch28_5_n193}"
        $ show_sprites("サイト_笑い")
        voice "ch28.5_s_027"
        s "Siesta helping out at the tavern…\nI bet you look absolutely adorable.{#ch28_5_n194}"
        voice "ch28.5_si_027"
        si "……{#ch28_5_n195}"
        voice "ch28.5_s_028"
        s "If you said 'Here's your meal, sorry to keep you waiting'\nwith that smile, I'd fall over on the spot.{#ch28_5_n196}"
        $ show_sprites("シエスタ_照れ")
        voice "ch28.5_si_028"
        si "…Oh!\nSaito!\nDon't say such embarrassing things!{#ch28_5_n197}"
        $ show_sprites("サイト_悲しみ")
        th "I'll just keep the fact that I was thinking\nabout her cousin a secret…{#ch28_5_t008}"
        $ show_sprites("シエスタ_平常")
        voice "ch28.5_si_029"
        si "But if Saito says so…\nnext time I go to help, maybe you could come too…{#ch28_5_n198}"
        $ show_sprites("サイト_平常")
        voice "ch28.5_s_029"
        s "Yeah.\nIf the chance comes up…{#ch28_5_n199}"
        $ show_sprites("シエスタ_笑い")
        voice "ch28.5_si_030"
        si "Yes!{#ch28_5_n200}"
        jump sel_join_309_hub309

label sel_join_309_hub309:
    $ show_sprites("サイト_怒り_poseB")
    voice "ch28.5_s_030"
    s "More importantly, we need to go buy those spices!{#ch28_5_n201}"
    $ show_sprites("シエスタ_怒り_poseB")
    voice "ch28.5_si_031"
    si "Oh, right!\nWe don't want them to sell out.\nLet's hurry, Saito!{#ch28_5_n202}"
    voice "ch28.5_s_031"
    s "Ah!{#ch28_5_n203}"
    $ show_sprites("サイト_照れ_poseA")
    th "But Siesta's cousin, huh…\nI wonder what she's like?{#ch28_5_t009}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    return

# Hub target from scene 0303 sprite_choice; must end with return.
label scene0310_ch28_5:

    call overlay_screen("title", "Siesta and Rivel{#ch28_5_title5}") from _call_overlay_screen_184
    $ fade_fx("繁華街 昼", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("シエスタ_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch28.5_s_032"
    s "Hmm, looking around like this,\nthere really are all kinds of shops.{#ch28_5_n204}"
    voice "ch28.5_si_032"
    si "Of course.\nThis is the heart of the Kingdom of Tristain.{#ch28_5_n205}"
    voice "ch28.5_si_033"
    si "From the latest fashions\nto things you can't quite mention in public—\nthey've got everything.{#ch28_5_n206}"
    $ show_sprites("サイト_呆れ")
    voice "ch28.5_s_033"
    s "Things you can't mention in public?{#ch28_5_n207}"
    $ show_sprites("シエスタ_poseB")
    voice "ch28.5_si_034"
    si "Oh.\nThis looks nice…{#ch28_5_n208}"
    $ show_sprites("サイト_疑念")
    voice "ch28.5_s_034"
    s "No, what do you mean\n'can't mention in public'?{#ch28_5_n209}"
    voice "ch28.5_si_035"
    si "This shape…\nIt's really intriguing, isn't it?{#ch28_5_n210}"
    $ show_sprites("サイト_poseB")
    voice "ch28.5_s_035"
    s "Ignoring me, are you? Fine.\nThis is… don't tell me!{#ch28_5_n211}"
    $ choice_result = None
    menu:
        "An all-purpose knife… maybe?{#ch28_5_e04}":
            $ choice_result = "c1"
        "Don't tell me it's a potato peeler?{#ch28_5_e05}":
            $ choice_result = "c2"
        "Could it be… soap?{#ch28_5_e06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト_平常_poseA")
        voice "ch28.5_s_036"
        s "Could it be… this all-purpose knife?{#ch28_5_n212}"
        $ show_sprites("シエスタ_poseA_呆れ")
        voice "ch28.5_si_036"
        si "An all-purpose knife?\nIt looks like a regular knife to me…\nWhy does it have a hole in it?{#ch28_5_n213}"
        $ show_sprites("サイト_悲しみ")
        voice "ch28.5_s_037"
        s "Eh, that's… what was it again?\nI think it was to make it easier\nto remove vegetables stuck to the blade…{#ch28_5_n214}"
        voice "ch28.5_si_037"
        si "A hole for that?\nHmm, that's strange.{#ch28_5_n215}"
        voice "ch28.5_si_038"
        si "But if you take good care of your knife\nevery day, that wouldn't happen, would it?{#ch28_5_n216}"
        $ show_sprites("サイト_呆れ")
        voice "ch28.5_s_038"
        s "I-I see…{#ch28_5_n217}"
        jump sel_join_310_hub310
    elif choice_result == "c2":
        $ show_sprites("サイト_平常_poseA")
        voice "ch28.5_s_039"
        s "Wait…\nAre you talking about a potato peeler?{#ch28_5_n218}"
        $ show_sprites("シエスタ_poseA_笑い")
        voice "ch28.5_si_039"
        si "Yes, that's it!\nThis strange machine.\nIs it a peeler?{#ch28_5_n219}"
        $ show_sprites("シエスタ_平常")
        voice "ch28.5_si_040"
        si "It's wonderful…\nThe way it fits in your hand,\nand just the right size…{#ch28_5_n220}"
        $ show_sprites("シエスタ_照れ")
        voice "ch28.5_si_041"
        si "It looks so easy to use.\nAh… it's good… it's so good…{#ch28_5_n221}"
        $ show_sprites("サイト_疑念")
        th "Somehow… Siesta's eyes have\nthis dreamy-maiden look about them…{#ch28_5_t010}"
        $ show_sprites("サイト_平常_poseB")
        voice "ch28.5_s_040"
        s "But if it's just peeling,\na knife would do just fine.\nBetter not to buy unnecessary things…{#ch28_5_n222}"
        $ show_sprites("シエスタ_怒り_poseB")
        voice "ch28.5_si_042"
        si "It's not unnecessary!\nThis… this has…\ndreams in it!{#ch28_5_n223}"
        jump sel_join_310_hub310
    else:
        $ show_sprites("サイト_平常_poseA")
        voice "ch28.5_s_041"
        s "Could it be… soap?{#ch28_5_n224}"
        $ show_sprites("シエスタ_poseB_悲しみ")
        voice "ch28.5_si_043"
        si "Soap?\nWhat's that?{#ch28_5_n225}"
        $ show_sprites("サイト_悲しみ")
        th "Hmm.\nMaybe they don't have the technology\nto make soap here yet?{#ch28_5_t011}"
        $ show_sprites("サイト_平常")
        voice "ch28.5_s_042"
        s "Ah, you use it when washing your hands.\nRub it on your hands and then rinse,\nand the dirt comes off easily.{#ch28_5_n226}"
        $ show_sprites("シエスタ_平常")
        voice "ch28.5_si_044"
        si "There's such a strange thing?\nYou certainly have odd things here.{#ch28_5_n227}"
        voice "ch28.5_s_043"
        s "I thought you might like this, Siesta…{#ch28_5_n228}"
        $ show_sprites("シエスタ_怒り_poseB")
        voice "ch28.5_si_045"
        si "Saito…\nAre you saying I'm unclean?{#ch28_5_n229}"
        $ show_sprites("サイト_呆れ_poseB")
        voice "ch28.5_s_044"
        s "Huh!?\nWhy would you think…{#ch28_5_n230}"
        $ show_sprites("シエスタ_poseA")
        voice "ch28.5_si_046"
        si "Rather, you mean our relationship is unclean—\na corrupt and improper one!?{#ch28_5_n231}"
        $ show_sprites("サイト_poseA")
        voice "ch28.5_s_045"
        s "Huh?{#ch28_5_n232}"
        $ show_sprites("シエスタ_照れ")
        voice "ch28.5_si_047"
        si "Saito and I…\nin a corrupt relationship…\nHehe.{#ch28_5_n233}"
        $ show_sprites("サイト_疑念")
        th "Is that something to be happy about?{#ch28_5_t012}"
        jump sel_join_310_hub310

label sel_join_310_hub310:
    $ fade_fx("繁華街 昼", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("シエスタ_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_poseA_呆れ_right")
    th "Ever since then, she's been looking at\nall sorts of gadgets and asking the shopkeeper\nabout them. It's been about an hour.{#ch28_5_t013}"
    voice "ch28.5_s_046"
    s "S-Siesta…\nShouldn't we be going soon?{#ch28_5_n234}"
    voice "ch28.5_s_047"
    s "We can't stay here\nforever, you know…{#ch28_5_n235}"
    voice "ch28.5_si_048"
    si "Yes, you're right…\nWe still have things to buy,\nafter all.{#ch28_5_n236}"
    $ show_sprites("サイト_笑い")
    voice "ch28.5_s_048"
    s "Y-You're right…\nHahaha.{#ch28_5_n237}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    return

# Hub target from scene 0303 sprite_choice; must end with return.
label scene0311_ch28_5:

    call overlay_screen("title", "Siesta and Rivel{#ch28_5_title6}") from _call_overlay_screen_185
    $ fade_fx("街 昼", hide=True, new_music="bgm05")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("シエスタ_基本服_平常_poseA_left")
    $ show_sprites("サイト_基本服_平常_poseA_right")
    voice "ch28.5_s_049"
    s "It's so lively here…{#ch28_5_n238}"
    voice "ch28.5_si_049"
    si "We're right under Her Majesty's nose, after all.\nOf course it's bustling.{#ch28_5_n239}"
    voice "ch28.5_s_050"
    s "Yeah.\nIt's nice to do this once in a while.\nIt should be a good change of pace.{#ch28_5_n240}"
    $ show_sprites("シエスタ_悲しみ")
    voice "ch28.5_si_050"
    si "…Saito.\nI have a favor to ask.{#ch28_5_n241}"
    $ show_sprites("サイト_笑い")
    voice "ch28.5_s_051"
    s "Hmm?\nYou can ask me anything.\nWithin my abilities, of course…{#ch28_5_n242}"
    voice "ch28.5_si_051"
    si "It's fine…\nIt's something only Saito can do.{#ch28_5_n243}"
    $ shake_fx(strength=1)
    voice "ch28.5_s_052"
    s "Whoa… whoa there!!{#ch28_5_n244}"
    $ show_sprites("サイト_呆れ")
    th "What's she doing all of a sudden,\ngrabbing my arm…{#ch28_5_t014}"
    th "W-Wait a second…\nWhich means the soft thing pressing\nagainst my arm right now is…?!{#ch28_5_t015}"
    $ show_sprites("サイト_照れ")
    voice "ch28.5_s_053"
    s "Hey!\nS-S-Siesta!?{#ch28_5_n245}"
    $ show_sprites("シエスタ_照れ_poseB")
    voice "ch28.5_si_052"
    si "While walking through town…\nI wanted to walk arm in arm\nwith you, Saito.{#ch28_5_n246}"
    voice "ch28.5_s_054"
    s "Ugh…{#ch28_5_n247}"
    voice "ch28.5_si_053"
    si "Walking like this…\nIt feels like we're on a date, doesn't it…?{#ch28_5_n248}"
    th "E-Erm…\nW-Well… from the outside, maybe it does\nlook that way?{#ch28_5_t016}"
    voice "ch28.5_si_054"
    si "Saito.\nHow do you think the townspeople\nsee us?{#ch28_5_n249}"
    $ show_sprites("サイト_怒り")
    voice "ch28.5_s_055"
    s "Pff!!!\nWhat's that supposed to mean!{#ch28_5_n250}"
    $ show_sprites("シエスタ_怒り")
    voice "ch28.5_si_055"
    si "I'm not accepting questions.\nAnswer me.{#ch28_5_n251}"
    $ show_sprites("サイト_呆れ_poseB")
    voice "ch28.5_s_056"
    s "W-Well… let me see…\nIn that case…{#ch28_5_n252}"
    $ choice_result = None
    menu:
        "S-Siblings, maybe…{#ch28_5_e07}":
            $ choice_result = "c1"
        "Well, maybe boyfriend and girlfriend…{#ch28_5_e08}":
            $ choice_result = "c2"
        "Maybe master and maid…{#ch28_5_e09}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("サイト_poseA_笑い")
        voice "ch28.5_s_057"
        s "Maybe… brother and sister?{#ch28_5_n253}"
        $ show_sprites("シエスタ_poseA_悲しみ")
        voice "ch28.5_si_056"
        si "Do you dislike it that much, Saito?\nIf you hate it when I do this,\njust say so clearly…{#ch28_5_n254}"
        $ show_sprites("サイト_悲しみ")
        voice "ch28.5_s_058"
        s "N-No, that's not it at all!{#ch28_5_n255}"
        $ show_sprites("シエスタ_怒り")
        voice "ch28.5_si_057"
        si "Then what… oh!\nDon't tell me…{#ch28_5_n256}"
        $ show_sprites("シエスタ_照れ")
        voice "ch28.5_si_058"
        si "Saito…\nDon't tell me you actually want\na brother-and-sister situation?{#ch28_5_n257}"
        $ show_sprites("サイト_怒り")
        voice "ch28.5_s_059"
        s "Hah!?\nWhat the hell is that!!{#ch28_5_n258}"
        $ show_sprites("シエスタ_疑念")
        voice "ch28.5_si_059"
        si "You're looking for… how to put it…\na forbidden love, that kind of taboo!?{#ch28_5_n259}"
        $ show_sprites("シエスタ_怒り")
        voice "ch28.5_si_060"
        si "I understand.\nI'll become your little sister, Saito!\nI'll call you 'Big Brother Saito'!{#ch28_5_n260}"
        voice "ch28.5_s_060"
        s "Hey, hey, hey!!\nDon't take this in a weird direction!!{#ch28_5_n261}"
        $ show_sprites("シエスタ_照れ_poseB")
        voice "ch28.5_si_061"
        si "Big Brother.{#ch28_5_n262}"
        $ show_sprites("サイト_poseA_呆れ")
        voice "ch28.5_s_061"
        s "My fault…\nI'll take the usual Siesta, thanks…{#ch28_5_n263}"
        jump sel_join_311_hub311
    elif choice_result == "c2":
        $ show_sprites("サイト_照れ_poseA")
        voice "ch28.5_s_062"
        s "Well, when you think about it normally,\nI guess… boyfriend and girlfriend.{#ch28_5_n264}"
        $ show_sprites("シエスタ_poseA_怒り")
        voice "ch28.5_si_062"
        si "No!{#ch28_5_n265}"
        $ show_sprites("サイト_悲しみ")
        voice "ch28.5_s_063"
        s "Huh?{#ch28_5_n266}"
        voice "ch28.5_si_063"
        si "Boyfriend and girlfriend is too tame!\nLet's take the next step\nright away.{#ch28_5_n267}"
        voice "ch28.5_s_064"
        s "Eh?{#ch28_5_n268}"
        voice "ch28.5_si_064"
        si "Then you'd no longer belong to Miss Vallière,\nand you'd start a family with me…{#ch28_5_n269}"
        $ show_sprites("シエスタ_照れ")
        voice "ch28.5_si_065"
        si "A family with Saito… eep!{#ch28_5_n270}"
        jump sel_join_311_hub311
    else:
        $ show_sprites("サイト_平常_poseA")
        voice "ch28.5_s_065"
        s "Master and maid?\nI mean, you're dressed as a maid, after all.{#ch28_5_n271}"
        $ show_sprites("シエスタ_poseA_怒り")
        voice "ch28.5_si_066"
        si "…Tch.{#ch28_5_n272}"
        $ show_sprites("サイト_悲しみ")
        voice "ch28.5_s_066"
        s "S-Siesta?{#ch28_5_n273}"
        $ show_sprites("シエスタ_平常")
        voice "ch28.5_si_067"
        si "It's too ordinary. Not interesting.{#ch28_5_n274}"
        voice "ch28.5_s_067"
        s "O-Ordinary…?{#ch28_5_n275}"
        voice "ch28.5_si_068"
        si "The master of my heart…\nwell, there's only you, Saito…{#ch28_5_n276}"
        $ show_sprites("シエスタ_笑い")
        voice "ch28.5_si_069"
        si "Ah, if Saito is my master,\nthen of course there's time for punishment.{#ch28_5_n277}"
        voice "ch28.5_si_070"
        si "Would you… do this and that to me,\nlike you're supposed to…?{#ch28_5_n278}"
        $ show_sprites("シエスタ_照れ")
        voice "ch28.5_si_071"
        si "Ah, Master…\nI couldn't do that.\nBut, but, if it's you, Saito…{#ch28_5_n279}"
        $ show_sprites("サイト_疑念")
        voice "ch28.5_s_068"
        s "Heeey.{#ch28_5_n280}"
        jump sel_join_311_hub311

label sel_join_311_hub311:
    voice "ch28.5_si_072"
    si "Aah…\nD-Don't say that…\nI, but…{#ch28_5_n281}"
    $ show_sprites("サイト_poseA_悲しみ")
    voice "ch28.5_s_069"
    s "S-Siestaa, I'd like you to come back\nto yourself soon…\n…Haaah.{#ch28_5_n282}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack", hide=True)
    return
