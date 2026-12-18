# ============================================================
# Chapter 32, part 3 - script-ch32_3.rpy (side-scene container).
# JA canon: chapter_32_scenes0342-0352.txt, scenes 0349+0350+0351+0352
# (M00-M03), reached from the hub in ch32_1 (scene 0345 sprite_choice);
# the main flow ends in part 2. 130 talk() + 56 thoughts + 4 menus (12 choices).
# PROVISIONAL: sprite tags, symbolic BG/BGM/CG, title tags K=226..229.
# ============================================================

label ch32_3:

    # All content of this part is sprite_choice side scenes (scenes 0349-0352,
    # reached from the hub in ch32_1); the main flow ends in part 2.
    return

# Hub target from scene 0345 sprite_choice; must end with return.
label scene0349_ch32_3:

    call overlay_screen("title", "Cattleya's Trial{#ch32_3_title1}") from _call_overlay_screen_226
    $ fade_fx("酒場 昼", hide=True, new_music="bgmb10")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("c_基本服_平常_poseB_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    voice "ch32.3_c_001"
    c "Oh my, are you having a meal?{#ch32_3_n001}"
    voice "ch32.3_s_001"
    s "Yes.\nNow that I think about it, I haven't eaten properly today…{#ch32_3_n002}"
    voice "ch32.3_s_002"
    s "Come to think of it, big sister, aren't you hungry?{#ch32_3_n003}"
    $ show_sprites("c_悲しみ")
    voice "ch32.3_c_002"
    c "Yes, now that you mention it, you're right.\nBut what should we do once we go inside?{#ch32_3_n004}"
    th "(Oh, I see. She's used to living in a manor or a castle, so she doesn't know places like this…){#ch32_3_t001}"
    $ show_sprites("s_poseB")
    voice "ch32.3_s_003"
    s "That spot over there is empty.\nLet's sit down.\nIt's fine to just take a seat anywhere here.{#ch32_3_n005}"
    th "(But I should pull out her chair and let her sit. As a gentleman, I ought to do these things properly.){#ch32_3_t002}"
    $ show_sprites("c_平常_poseA")
    voice "ch32.3_c_003"
    c "Well, thank you.{#ch32_3_n006}"
    th "(It seems the manager himself came out from the back to take our order.){#ch32_3_t003}"
    th "(Well, Cattleya is — no matter how you look at it — a noble lady.){#ch32_3_t004}"
    voice "ch32.3_c_004"
    c "It's my first time here, so I don't really know which one is good.\nMay I leave it to you, Saito-san?{#ch32_3_n007}"
    $ show_sprites("s_悲しみ")
    voice "ch32.3_s_004"
    s "Eh, me!?{#ch32_3_n008}"
    $ show_sprites("s_平常_poseA")
    th "(Here it comes. This is definitely a test!){#ch32_3_t005}"
    voice "ch32.3_s_005"
    s "Um… w-well, if that's the case…{#ch32_3_n009}"
    $ choice_result = None
    menu:
        "The shop's signature dish{#ch32_3_e01}":
            $ choice_result = "c1"
        "Something light to eat{#ch32_3_e02}":
            $ choice_result = "c2"
        "Ask the manager for his advice{#ch32_3_e03}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch32.3_s_006"
        s "Then, may I have the dish this shop is most confident in.{#ch32_3_n010}"
        $ show_sprites("s_悲しみ")
        voice "ch32.3_s_007"
        s "Eh, ah, yes, it's fine.\nI wouldn't complain to the shop just because I didn't like it…{#ch32_3_n011}"
        $ show_sprites("c_呆れ")
        voice "ch32.3_c_005"
        c "Oh my, are there really people who do such things?{#ch32_3_n012}"
        $ show_sprites("s_poseB")
        voice "ch32.3_s_008"
        s "That is… well, even nobles come in all sorts…{#ch32_3_n013}"
        jump sel_join_349_ch32_3
    elif choice_result == "c2":
        voice "ch32.3_s_009"
        s "Let me see… Then, could we have something light — nothing too heavy?{#ch32_3_n014}"
        voice "ch32.3_c_006"
        c "Oh my, you didn't have to be so considerate.\nBut thank you.{#ch32_3_n015}"
        jump sel_join_349_ch32_3
    else:
        th "(I read before in a cooking manga that in situations like this, it's best not to put on airs and just ask the shop honestly…){#ch32_3_t006}"
        voice "ch32.3_s_010"
        s "What kind of dish would please us?{#ch32_3_n016}"
        th "(Lowering my voice, I add that she's rather frail, so nothing too heavy.){#ch32_3_t007}"
        th "(At that, the manager recommended about three dishes to us.){#ch32_3_t008}"
        $ show_sprites("c_笑い")
        voice "ch32.3_c_007"
        c "Oh my, the second one looks interesting.{#ch32_3_n017}"
        voice "ch32.3_s_011"
        s "Then let's go with that.\nI'll take the first one.{#ch32_3_n018}"
        $ show_sprites("c_平常")
        voice "ch32.3_c_008"
        c "…Saito-san, do you happen to know him?{#ch32_3_n019}"
        $ show_sprites("s_平常_poseB")
        voice "ch32.3_s_012"
        s "No, this is my first time here.{#ch32_3_n020}"
        voice "ch32.3_s_013"
        s "Since it's my first time, I thought it surer to tell them your preferences and be told what they'd recommend.{#ch32_3_n021}"
        voice "ch32.3_c_009"
        c "Oh my.\nI didn't know one could do it that way.{#ch32_3_n022}"
        voice "ch32.3_s_014"
        s "Well… you could call it the wisdom of everyday life…{#ch32_3_n023}"
        th "(Hardly wisdom gleaned from a cooking manga…){#ch32_3_t009}"
        jump sel_join_349_ch32_3

label sel_join_349_ch32_3:
    th "(And then… while we waited, the food arrived.){#ch32_3_t010}"
    $ show_sprites("c_poseB_笑い")
    voice "ch32.3_c_010"
    c "Oh my.{#ch32_3_n024}"
    voice "ch32.3_s_015"
    s "It's not quite up to the castle's cooking, but…{#ch32_3_n025}"
    voice "ch32.3_c_011"
    c "No, it looks very delicious.{#ch32_3_n026}"
    voice "ch32.3_c_012"
    c "And besides, meals are always so quiet… eating here, amid all this chattering, feels rather strange.{#ch32_3_n027}"
    voice "ch32.3_s_016"
    s "Ah, I see… Then let's eat.{#ch32_3_n028}"
    $ show_sprites("c_poseA")
    voice "ch32.3_c_013"
    c "Let's eat.{#ch32_3_n029}"
    th "(The meal was thoroughly satisfying.){#ch32_3_t011}"
    th "(And midway through, they even brought over some fruit on the house from the manager…){#ch32_3_t012}"
    th "(Perhaps because of Cattleya's gentle atmosphere, the whole shop seemed wrapped in calm…){#ch32_3_t013}"
    th "(In the end, we left the shop feeling truly good.){#ch32_3_t014}"

    return  # sprite_choice target returns to hub

# Hub target from scene 0345 sprite_choice; must end with return.
label scene0350_ch32_3:

    call overlay_screen("title", "Cattleya's Trial{#ch32_3_title2}") from _call_overlay_screen_227
    $ fade_fx("市場 昼", hide=True, new_music="bgmb10")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("c_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    th "(If we're talking shopping, this is the place.){#ch32_3_t015}"
    voice "ch32.3_c_014"
    c "So this is the market, then.{#ch32_3_n030}"
    voice "ch32.3_c_015"
    c "It's my first time here.{#ch32_3_n031}"
    voice "ch32.3_c_016"
    c "I've only ever passed by in a carriage and seen it through the window… but arriving on my own feet, it's quite different.{#ch32_3_n032}"
    voice "ch32.3_s_017"
    s "Yes… there are so many people, it's lively, and there's so much stuff — it becomes fun.{#ch32_3_n033}"
    $ show_sprites("c_poseB_笑い")
    voice "ch32.3_c_017"
    c "I can understand why Louise spoke of it so happily.{#ch32_3_n034}"
    th "(Her eyes shining, looking all around…){#ch32_3_t016}"
    $ show_sprites("s_poseB")
    th "(She isn't running around, but she seems quite excited.){#ch32_3_t017}"
    th "(Her face is slightly flushed too, and somehow… well… quite alluring…){#ch32_3_t018}"
    $ show_sprites("s_怒り")
    th "(N-no! No such thoughts with her right here, Saito!){#ch32_3_t019}"
    $ show_sprites("s_poseA")
    th "(Wait… my face is red — oh, come on!){#ch32_3_t020}"
    $ show_sprites("s_悲しみ")
    voice "ch32.3_s_018"
    s "Are you all right?\nAre you tired from the crowd?{#ch32_3_n035}"
    $ show_sprites("c_poseA")
    voice "ch32.3_c_018"
    c "Yes, there's no need to worry.\nI'm having a lovely time.{#ch32_3_n036}"
    th "(She does seem a bit unsteady… I hope she's really all right.){#ch32_3_t021}"
    $ show_sprites("c_平常")
    voice "ch32.3_c_019"
    c "Oh, there are apples.\nAnd such a great quantity too.{#ch32_3_n037}"
    $ show_sprites("s_平常")
    voice "ch32.3_s_019"
    s "Is it your first time seeing them piled high like mountains?{#ch32_3_n038}"
    voice "ch32.3_c_020"
    c "Yes.\nI'm used to seeing them in baskets, but…{#ch32_3_n039}"
    voice "ch32.3_c_021"
    c "Might I have one?{#ch32_3_n040}"
    $ show_sprites("s_poseB")
    voice "ch32.3_s_020"
    s "Ah, yes. Then… I'll pick out the tasty ones for you.{#ch32_3_n041}"
    voice "ch32.3_c_022"
    c "Oh my — so some are delicious and some are not?{#ch32_3_n042}"
    voice "ch32.3_s_021"
    s "Yes, well… naturally.{#ch32_3_n043}"
    th "(Only the tasty ones ever make it to Cattleya's table, after all.){#ch32_3_t022}"
    voice "ch32.3_c_023"
    c "Then, if you please, the delicious one… that is what I would like to ask…{#ch32_3_n044}"
    $ show_sprites("c_poseB_悲しみ")
    voice "ch32.3_c_024"
    c "There are so many here — how can you tell which one is tasty?{#ch32_3_n045}"
    $ show_sprites("s_悲しみ")
    voice "ch32.3_s_022"
    s "Umm…{#ch32_3_n046}"
    voice "ch32.3_s_023"
    s "Uh, um… well, that would be…{#ch32_3_n047}"
    $ choice_result = None
    menu:
        "Color, I suppose.{#ch32_3_e04}":
            $ choice_result = "c1"
        "Shape, I suppose.{#ch32_3_e05}":
            $ choice_result = "c2"
        "Taste, I suppose.{#ch32_3_e06}":
            $ choice_result = "c3"
    if choice_result == "c1":
        $ show_sprites("s_笑い")
        voice "ch32.3_s_024"
        s "After all, pretty ones are bound to taste good too!{#ch32_3_n048}"
        th "(Just as Cattleya is a wonderful woman… just kidding!){#ch32_3_t023}"
        jump sel_join_350_ch32_3
    elif choice_result == "c2":
        $ show_sprites("s_笑い")
        voice "ch32.3_s_025"
        s "Shape, I say.\nBig and well-proportioned ones are the strongest!{#ch32_3_n049}"
        th "(Somehow that sounds a bit lewd… no, no — such thoughts are forbidden!){#ch32_3_t024}"
        jump sel_join_350_ch32_3
    else:
        voice "ch32.3_s_026"
        s "Taste is what matters, so until someone tries it, this much I can't say…{#ch32_3_n050}"
        voice "ch32.3_s_027"
        s "Anything made by someone who has made good food before is likely to be tasty, I'd think…{#ch32_3_n051}"
        jump sel_join_350_ch32_3

label sel_join_350_ch32_3:
    $ show_sprites("s_poseA_呆れ")
    th "(While I was saying all that, the old fellow at the stall ribbed me for it.){#ch32_3_t025}"
    th "(\"Don't spout nonsense just because you're out with a girl, kid…\" — wait…){#ch32_3_t026}"
    th "(And apparently vivid color isn't the deciding factor.){#ch32_3_t027}"
    th "(As for shape — too big is usually coarse, and too small often lacks sweetness.){#ch32_3_t028}"
    th "(The key, they say, is the fragrance — and not the apple itself, but how fresh the stem is.){#ch32_3_t029}"
    th "(So the ones that are heavy and juicy, fragrant, with fresh stems — those were said to be perfectly ripened.){#ch32_3_t030}"
    $ show_sprites("s_平常")
    voice "ch32.3_s_028"
    s "I see…{#ch32_3_n052}"
    $ show_sprites("c_平常_poseA")
    voice "ch32.3_c_025"
    c "So there are all kinds of differences, even with just apples.{#ch32_3_n053}"
    voice "ch32.3_s_029"
    s "Yes.{#ch32_3_n054}"
    voice "ch32.3_c_026"
    c "Then, may I take that apple?{#ch32_3_n055}"
    $ show_sprites("s_poseB_悲しみ")
    voice "ch32.3_s_030"
    s "Sure.\nAh — I'll have to peel it… and giving it whole wouldn't do… hmm, what shall I do.{#ch32_3_n056}"
    th "(In the end, Derflinger got called into action.){#ch32_3_t031}"
    th "(I complained about cutting an apple myself, but when he found out it was for Cattleya, he completely changed his tune.){#ch32_3_t032}"
    $ show_sprites("c_笑い")
    voice "ch32.3_c_027"
    c "Oh my, this is delicious.{#ch32_3_n057}"
    $ show_sprites("s_poseA_笑い")
    voice "ch32.3_s_031"
    s "The old man was right, after all.{#ch32_3_n058}"
    th "(Truly, the expert knows best…){#ch32_3_t033}"

    return  # sprite_choice target returns to hub

# Hub target from scene 0345 sprite_choice; must end with return.
label scene0351_ch32_3:

    call overlay_screen("title", "Cattleya's Trial{#ch32_3_title3}") from _call_overlay_screen_228
    $ fade_fx("街 昼", hide=True, new_music="bgmb10")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("c_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    th "(Cattleya walks along, looking all around.){#ch32_3_t034}"
    th "(She seems unable to stop enjoying the town she's seeing on her own feet.){#ch32_3_t035}"
    $ show_sprites("c_poseB_悲しみ")
    voice "ch32.3_c_028"
    c "Oh my…?{#ch32_3_n059}"
    th "(Flapping, rustling — the sound of a bird's wings…){#ch32_3_t036}"
    $ show_sprites("s_悲しみ")
    th "(It's hardly graceful, to say the least… and it's coming from below, from the ground itself…){#ch32_3_t037}"
    $ show_sprites("c_怒り")
    voice "ch32.3_c_029"
    c "Ah!{#ch32_3_n060}"
    $ show_sprites("s_poseB")
    th "(A little bird had fallen to the ground.){#ch32_3_t038}"
    th "(Had it been attacked by something? Feathers were scattered everywhere, and there seemed to be blood.){#ch32_3_t039}"
    $ show_sprites("c_poseA_悲しみ")
    voice "ch32.3_c_030"
    c "Oh my…!{#ch32_3_n061}"
    th "(Could this be the perfect chance for them to test what I would do?){#ch32_3_t040}"
    th "(B-but I've never treated an injured bird…){#ch32_3_t041}"
    voice "ch32.3_c_031"
    c "‥‥‥‥!{#ch32_3_n062}"
    th "(Cattleya crouched down and cupped the little bird in her hands…){#ch32_3_t042}"
    th "(She closed her eyes and chanted a spell.){#ch32_3_t043}"
    $ show_sprites("s_怒り")
    voice "ch32.3_s_032"
    s "Wha…!?{#ch32_3_n063}"
    th "(Light was born in Cattleya's hands, swelling —!?){#ch32_3_t044}"
    voice "ch32.3_c_032"
    c "‥‥‥‥。{#ch32_3_n064}"
    $ show_sprites("s_悲しみ")
    th "(Cattleya, in a posture like prayer, keeping her mind focused…){#ch32_3_t045}"
    th "(Those hands… gently… opened…){#ch32_3_t046}"
    $ show_sprites("s_平常_poseA")
    voice "ch32.3_s_033"
    s "O… ooh!{#ch32_3_n065}"
    th "(It flew off… the bird that was bleeding to death just moments ago — flying merrily!){#ch32_3_t047}"
    $ show_sprites("c_平常_poseB")
    voice "ch32.3_c_033"
    c "Phew…{#ch32_3_n066}"
    $ show_sprites("s_笑い")
    voice "ch32.3_s_034"
    s "That's amazing, Cattleya-san!{#ch32_3_n067}"
    voice "ch32.3_c_034"
    c "Fufu… it flew away lively… that's a relief…\nAh, ah…!{#ch32_3_n068}"
    $ show_sprites("s_怒り")
    th "(She staggered!){#ch32_3_t048}"
    $ show_sprites("s_poseB_悲しみ")
    voice "ch32.3_s_035"
    s "Whoa!?{#ch32_3_n069}"
    $ show_sprites("c_poseA_悲しみ")
    voice "ch32.3_c_035"
    c "I-it's fine… I just felt a bit dizzy…{#ch32_3_n070}"
    voice "ch32.3_s_036"
    s "Dizziness? You're deathly pale!?{#ch32_3_n071}"
    voice "ch32.3_c_036"
    c "After using magic, it's always like this… so I'm used to it, it's fine…{#ch32_3_n072}"
    $ show_sprites("c_poseB")
    voice "ch32.3_c_037"
    c "A little rest and I'll be able to walk again in no time.{#ch32_3_n073}"
    voice "ch32.3_s_037"
    s "I'll go fetch a drink or something.{#ch32_3_n074}"
    voice "ch32.3_c_038"
    c "No, I'm fine…{#ch32_3_n075}"
    $ show_sprites("c_呆れ")
    voice "ch32.3_c_039"
    c "But because of times like this, big sister Eleonore and my mother often scold me…{#ch32_3_n076}"
    voice "ch32.3_c_040"
    c "But when I see something hurt, I simply can't hold back.{#ch32_3_n077}"
    $ show_sprites("c_poseA")
    voice "ch32.3_c_041"
    c "What do you think, from where you stand? Should I hold back a bit more? Or…?{#ch32_3_n078}"
    $ show_sprites("s_poseA")
    voice "ch32.3_s_038"
    s "Well… that…{#ch32_3_n079}"
    $ choice_result = None
    menu:
        "I think you're fine just as you are.{#ch32_3_e07}":
            $ choice_result = "c1"
        "I think your sisters know best.{#ch32_3_e08}":
            $ choice_result = "c2"
        "I don't know.{#ch32_3_e09}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch32.3_s_039"
        s "I think staying as you are is fine.{#ch32_3_n080}"
        voice "ch32.3_s_040"
        s "It's true that sometimes you take ill or collapse, worrying your sisters… but…{#ch32_3_n081}"
        voice "ch32.3_s_041"
        s "I very much understand the feeling of not being able to abandon a wounded living thing, like that little bird just now.{#ch32_3_n082}"
        $ show_sprites("c_平常")
        voice "ch32.3_c_042"
        c "…Thank you.{#ch32_3_n083}"
        $ show_sprites("s_poseB")
        voice "ch32.3_s_042"
        s "Though I do understand your sisters' concern as well… Louise was quite troubled about it, too.{#ch32_3_n084}"
        voice "ch32.3_c_043"
        c "Yes, you're right… I'll be careful.\nAs much as I can.{#ch32_3_n085}"
        jump sel_join_351_ch32_3
    elif choice_result == "c2":
        $ show_sprites("s_呆れ_poseB")
        voice "ch32.3_s_043"
        s "It may sound harsh… but I think your sisters' concern is more justified.{#ch32_3_n086}"
        voice "ch32.3_s_044"
        s "I greatly understand the feeling that you want to heal the wounded, Cattleya-san, and I think it's important… but…{#ch32_3_n087}"
        voice "ch32.3_s_045"
        s "But if you yourself end up collapsing and getting hurt because of it, that wouldn't do, I'd think…{#ch32_3_n088}"
        voice "ch32.3_s_046"
        s "If you could no longer move, then when someone truly in need of that power appeared, you might not be there in time…{#ch32_3_n089}"
        voice "ch32.3_s_047"
        s "For no one knows when or to whom something like what happened with Louise this time might happen…{#ch32_3_n090}"
        $ show_sprites("c_悲しみ")
        voice "ch32.3_c_044"
        c "…You're right… Indeed, if something like this time's incident were to happen…{#ch32_3_n091}"
        voice "ch32.3_c_045"
        c "And besides, you are all at war, Louise included…{#ch32_3_n092}"
        voice "ch32.3_s_048"
        s "Yes…{#ch32_3_n093}"
        jump sel_join_351_ch32_3
    else:
        $ show_sprites("s_呆れ_poseB")
        voice "ch32.3_s_049"
        s "Honestly, I don't know.\nI think the desire to heal the wounded is very important… but…{#ch32_3_n094}"
        voice "ch32.3_s_050"
        s "But what your sisters say — their concern for you — is also quite reasonable…{#ch32_3_n095}"
        voice "ch32.3_s_051"
        s "Whether that is good or bad, I cannot judge.{#ch32_3_n096}"
        voice "ch32.3_s_052"
        s "It isn't a matter of good or bad, but of what you choose to do… I think that is what matters.{#ch32_3_n097}"
        $ show_sprites("c_悲しみ")
        voice "ch32.3_c_046"
        c "That's so… Indeed, you're right.\nWhat I should do…{#ch32_3_n098}"
        jump sel_join_351_ch32_3

label sel_join_351_ch32_3:
    $ show_sprites("c_平常_poseB")
    voice "ch32.3_c_047"
    c "Forgive me for asking something so odd. But thank you.\nMy heart feels lighter now.{#ch32_3_n099}"
    $ show_sprites("s_poseA_悲しみ")
    voice "ch32.3_s_053"
    s "No… that was all I had to offer…{#ch32_3_n100}"
    voice "ch32.3_c_048"
    c "That's quite enough.\nFufu.{#ch32_3_n101}"

    return  # sprite_choice target returns to hub

# Hub target from scene 0345 sprite_choice; must end with return.
label scene0352_ch32_3:

    call overlay_screen("title", "Cattleya's Trial{#ch32_3_title4}") from _call_overlay_screen_229
    $ fade_fx("街道 昼", hide=True, new_music="bgmb10")  # symbolic BG/BGM PROVISIONAL
    $ show_sprites("c_基本服_平常_poseA_left")
    $ show_sprites("s_基本服_平常_poseA_right")
    th "(A little away from the center of town, various shops line the road as well.){#ch32_3_t049}"
    voice "ch32.3_c_049"
    c "Oh my, there's a shop that sells books.{#ch32_3_n102}"
    voice "ch32.3_s_054"
    s "It's true…{#ch32_3_n103}"
    $ show_sprites("c_poseB")
    voice "ch32.3_c_050"
    c "I do like books quite a lot.\nBut that was only because I never got to go out.{#ch32_3_n104}"
    $ show_sprites("s_poseB")
    voice "ch32.3_s_055"
    s "Ah… I see…{#ch32_3_n105}"
    $ show_sprites("c_笑い")
    voice "ch32.3_c_051"
    c "That's why it made me so happy to be able to go to the library here.{#ch32_3_n106}"
    voice "ch32.3_s_056"
    s "I can relate to that feeling.{#ch32_3_n107}"
    voice "ch32.3_s_057"
    s "I get happy myself when I visit a big bookstore.{#ch32_3_n108}"
    voice "ch32.3_c_052"
    c "Oh my, Saito-san, do you enjoy books too?{#ch32_3_n109}"
    voice "ch32.3_s_058"
    s "Yes.{#ch32_3_n110}"
    th "(They're mostly manga… but they're still books, right? Yeah.){#ch32_3_t050}"
    $ show_sprites("c_poseA")
    voice "ch32.3_c_053"
    c "Saito-san, what kind of books do you like?{#ch32_3_n111}"
    $ show_sprites("s_呆れ")
    voice "ch32.3_s_059"
    s "Eh!?\nUm, well…{#ch32_3_n112}"
    th "(Even if I said manga, they probably wouldn't get it…){#ch32_3_t051}"
    th "(Or rather, to begin with, would even Japanese book genres be understood here?){#ch32_3_t052}"
    $ show_sprites("s_怒り")
    th "(…Wait!){#ch32_3_t053}"
    th "(Maybe this is part of the test!?){#ch32_3_t054}"
    th "(In that case, I'd better answer seriously…){#ch32_3_t055}"
    $ show_sprites("s_平常_poseA")
    voice "ch32.3_s_060"
    s "Um… as for what I'm fond of…{#ch32_3_n113}"
    $ choice_result = None
    menu:
        "Historical ones.{#ch32_3_e10}":
            $ choice_result = "c1"
        "Adventure ones.{#ch32_3_e11}":
            $ choice_result = "c2"
        "Romance ones.{#ch32_3_e12}":
            $ choice_result = "c3"
    if choice_result == "c1":
        voice "ch32.3_s_061"
        s "Historical ones, I suppose.\nThe rise and fall of many kingdoms, the curious fates of all sorts of people…{#ch32_3_n114}"
        $ show_sprites("c_平常")
        voice "ch32.3_c_054"
        c "Oh my.{#ch32_3_n115}"
        voice "ch32.3_s_062"
        s "What I especially like is the story of three nations contending with each other…{#ch32_3_n116}"
        jump sel_join_352_ch32_3
    elif choice_result == "c2":
        voice "ch32.3_s_063"
        s "Adventure ones, I suppose.{#ch32_3_n117}"
        voice "ch32.3_s_064"
        s "An expedition advancing into uncharted lands to search for ancient creatures, a story of only children washing up on some island and doing their best…{#ch32_3_n118}"
        voice "ch32.3_c_055"
        c "Oh my, oh my — so you're a boy after all.{#ch32_3_n119}"
        $ show_sprites("s_笑い")
        voice "ch32.3_s_065"
        s "In the story of going to an island where old pirate treasure is hidden, the enemy pirates were the most dashing…{#ch32_3_n120}"
        $ show_sprites("c_平常")
        jump sel_join_352_ch32_3
    else:
        $ show_sprites("s_照れ")
        voice "ch32.3_s_066"
        s "Actually, romance ones as well…{#ch32_3_n121}"
        voice "ch32.3_c_056"
        c "Oh my, how lovely.{#ch32_3_n122}"
        th "(The harem-type ones especially…){#ch32_3_t056}"
        $ show_sprites("c_平常")
        jump sel_join_352_ch32_3

label sel_join_352_ch32_3:
    voice "ch32.3_c_057"
    c "It would be rude to say so, but… Saito-san, you are surprisingly learned.{#ch32_3_n123}"
    $ show_sprites("s_poseB_笑い")
    voice "ch32.3_s_067"
    s "Hahaha, no.\nWell… a familiar has to be useful to its master, you see.{#ch32_3_n124}"
    $ show_sprites("c_poseB")
    voice "ch32.3_c_058"
    c "I'm fond of natural histories and travelogues. Since I couldn't go out much, I love books that write about all sorts of things from all sorts of countries.{#ch32_3_n125}"
    voice "ch32.3_c_059"
    c "Like the flowers that bloom only in the forests of Albion, the carnival of Romalia, the forests and lakes of Germania, and the tens of thousands of migratory birds that stop there…{#ch32_3_n126}"
    $ show_sprites("s_平常")
    voice "ch32.3_s_068"
    s "Ah… I do like things like that.{#ch32_3_n127}"
    $ show_sprites("c_笑い")
    voice "ch32.3_c_060"
    c "Louise and you have seen quite a lot of places by now, haven't you?\nNext time, would you tell me about them slowly?{#ch32_3_n128}"
    $ show_sprites("s_poseA_笑い")
    voice "ch32.3_s_069"
    s "Yes! Together with Louise!{#ch32_3_n129}"
    voice "ch32.3_c_061"
    c "Yes, together.{#ch32_3_n130}"

    return  # sprite_choice target returns to hub

