# ============================================================
# Chapter 26, part 1 - script-ch26_1.rpy
# JA canon: chapter_26_scenes0286-0291.txt, scenes 0286-0289 = 51+43+15+2 = 111 voices.
# label ch26_1; jump ch26_2 (PROVISIONAL stub). JA verbatim from events_full.
# Sympathy: 0286 sel1_1 tndl+60, sel1_3 tndl-60, sel1_2 none;
#   0287 sel1_2 anl+10+ere+10+tndl-80, sel1_3 ere-10+anl-10+tndl+80, sel1_1 none.

label ch26_1:

    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb02"
    th "In the morning, I woke everyone up and gathered them in the drawing room.{#ch26_1_t001}"
    th "To talk about yesterday's boy. Anyway, I want even a shred of information……{#ch26_1_t002}"
    $ fade_fx("flblack")
    $ show_sprites("кирке_基本服_呆れ_poseA_left")
    $ show_sprites("табита_基本服_平常_poseA_right")
    voice "ch26.1_k_001"
    k "Well, I don't know. I've walked through the library several times, but I've never seen such a boy.{#ch26_1_001}"
    $ show_sprites("табита hide")
    $ show_sprites("сиеста_基本服_呆れ_poseA_left")
    voice "ch26.1_t_001"
    t "Same.{#ch26_1_002}"
    voice "ch26.1_si_001"
    si "I was in the kitchen every day, but I never saw anyone like that.{#ch26_1_003}"
    $ show_sprites("табита hide")
    $ show_sprites("тифания_基本服_呆れ_poseA_right")
    voice "ch26.1_tf_001"
    tf "Me too……{#ch26_1_004}"
    $ show_sprites("allchar hide")
    $ show_sprites("текст_基本服_平常_poseA_left")
    $ show_sprites("сайт_基本服_悲しみ_poseA_right")
    voice "ch26.1_s_001"
    s "I see…… No one has seen him.{#ch26_1_005}"
    voice "ch26.1_tex_001"
    tex "Well, probably. Even I, with my long service here, have never met him.{#ch26_1_006}"
    $ show_sprites("текст hide")
    $ show_sprites("табита_平常_left")
    voice "ch26.1_t_002"
    t "But, the people involved……{#ch26_1_007}"
    $ show_sprites("табита hide")
    $ show_sprites("кирке_left")
    voice "ch26.1_s_002"
    s "Yeah. The Old Books too, and about Louise's memories.{#ch26_1_008}"
    voice "ch26.1_k_002"
    k "What about Rivel? Doesn't she know anything?{#ch26_1_009}"
    $ show_sprites("сайт hide")
    $ show_sprites("текст_right")
    voice "ch26.1_tex_002"
    tex "No, I haven't asked yet.{#ch26_1_010}"
    $ show_sprites("кирке_呆れ")
    voice "ch26.1_k_003"
    k "Why not? She's the librarian, isn't she? She must have seen him.{#ch26_1_011}"
    $ show_sprites("текст hide")
    $ show_sprites("сайт_悲しみ_poseB_right")
    th "That's a normal question to ask. But, I wonder if I should tell everyone that Rivel seems suspicious?{#ch26_1_t003}"
    menu:
        "Tell them{#ch26_1_c01}":
            th "……Yeah, now that we've come this far, I should tell them. I want everyone's cooperation too.{#ch26_1_t004}"
            $ tndl(60)
            $ show_sprites("сайт_poseA")
            voice "ch26.1_s_003"
            s "Actually, about Rivel…… there's something I think I should tell everyone about……{#ch26_1_012}"
            $ show_sprites("кирке hide")
            $ show_sprites("текст_悲しみ_left")
            voice "ch26.1_tex_003"
            tex "Wait.{#ch26_1_013}"
            voice "ch26.1_s_004"
            s "Huh?{#ch26_1_014}"
            voice "ch26.1_tex_004"
            tex "We've come this far. We can't keep hiding it anymore.{#ch26_1_015}"
            voice "ch26.1_tex_005"
            tex "Then let me tell the story. That's my way of drawing the line.{#ch26_1_016}"
            voice "ch26.1_s_005"
            s "……I understand.{#ch26_1_017}"
            jump ch26_1_0286_join
        "Don't tell them{#ch26_1_c02}":
            $ show_sprites("サイト_poseA")
            th "Better not to tell them yet. The work of entering the Old Books is still going on.{#ch26_1_t005}"
            th "There's no proof that Dampierre and Rivel are connected.{#ch26_1_t006}"
            th "If everyone starts suspecting Rivel here, it will cause problems……{#ch26_1_t007}"
            $ show_sprites("кирке_poseB")
            voice "ch26.1_k_004"
            k "What's wrong, darling?{#ch26_1_018}"
            $ show_sprites("サイト_平常")
            voice "ch26.1_s_006"
            s "Huh? Ah, no…… Rivel is…… um.{#ch26_1_019}"
            $ show_sprites("кирке hide")
            $ show_sprites("текст_悲しみ_left")
            voice "ch26.1_tex_006"
            tex "……I'll tell everyone about the master.{#ch26_1_020}"
            voice "ch26.1_s_007"
            s "Is that all right, Texte?{#ch26_1_021}"
            voice "ch26.1_tex_007"
            tex "Yeah. Now that we've come this far, I can't stay silent.{#ch26_1_022}"
            voice "ch26.1_tex_008"
            tex "Besides, it's a story about my master.{#ch26_1_023}"
            voice "ch26.1_s_008"
            s "……I understand.{#ch26_1_024}"
            jump ch26_1_0286_join
        "Consult Texte{#ch26_1_c03}":
            $ tndl(-60)
            th "For now, it'd be better to consult Texte. After all, it's about his master……{#ch26_1_t008}"
            $ show_sprites("allchar hide")
            $ show_sprites("サイト_呆れ_poseA_right")
            $ show_sprites("текст_left")
            voice "ch26.1_s_009"
            s "Hey, Texte, what should we do? Should we tell them?{#ch26_1_025}"
            $ show_sprites("текст_呆れ")
            voice "ch26.1_tex_009"
            tex "Calm down, Saito. If you keep acting like this, something will happen and it'll be bad.{#ch26_1_026}"
            $ show_sprites("サイト_悲しみ")
            voice "ch26.1_s_010"
            s "S-sorry.{#ch26_1_027}"
            $ show_sprites("текст_平常")
            voice "ch26.1_tex_010"
            tex "Never mind, I'll tell everyone about the master.{#ch26_1_028}"
            voice "ch26.1_tex_011"
            tex "Actually, it's about that boy……{#ch26_1_029}"
            jump ch26_1_0286_join
    $ fade_fx("flblack")
    stop music fadeout 0.5
    play music "bgmb24"
    th "With that, Texte began telling everyone about how Rivel had been meeting someone.{#ch26_1_t009}"
    th "And also that, from the situation, he thought the someone she met might be this boy.{#ch26_1_t010}"
    $ fade_fx("flblack", hide=True)
    $ show_sprites("кирке_基本服_呆れ_poseA_left")
    $ show_sprites("サイト_悲しみ_poseA_right")
    voice "ch26.1_k_005"
    k "……I see. She's certainly suspicious, but still just suspicious. You're not sure, are you?{#ch26_1_030}"
    $ show_sprites("サイト_悲しみ")
    voice "ch26.1_s_011"
    s "……Yeah.{#ch26_1_031}"
    $ show_sprites("кирке_悲しみ_poseB")
    voice "ch26.1_k_006"
    k "Normally we should confront Rivel, but to enter the Old Books we need her cooperation……{#ch26_1_032}"
    $ show_sprites("кирке_poseA")
    voice "ch26.1_k_007"
    k "It's a complicated situation.{#ch26_1_033}"
    $ show_sprites("кирке hide")
    $ show_sprites("табита_呆れ_left")
    voice "ch26.1_t_003"
    t "Complicated.{#ch26_1_034}"
    $ show_sprites("サイト_悲しみ_poseB")
    voice "ch26.1_s_012"
    s "Yeah. And I have no idea what his purpose is.{#ch26_1_035}"
    $ show_sprites("табита hide")
    $ show_sprites("кирке_平常_poseA_left")
    voice "ch26.1_k_008"
    k "By the way, darling, do you still plan to continue entering the Old Books as before?{#ch26_1_036}"
    $ show_sprites("サイト_平常_poseA")
    voice "ch26.1_s_013"
    s "I think that's all we can do. To save Louise, there's no other way for now.{#ch26_1_037}"
    $ show_sprites("кирке_呆れ_poseB")
    voice "ch26.1_k_009"
    k "Hmm, that's true, but……{#ch26_1_038}"
    $ show_sprites("кирке hide")
    $ show_sprites("табита_平常_left")
    voice "ch26.1_t_004"
    t "'Light the cave to bring out the troll.'{#ch26_1_039}"
    $ show_sprites("サイト_悲しみ")
    voice "ch26.1_s_014"
    s "Huh? What's that?{#ch26_1_040}"
    $ show_sprites("табита hide")
    $ show_sprites("сиеста_悲しみ_poseA_left")
    voice "ch26.1_si_002"
    si "Um…… What Miss Tabitha said is a proverb from this country.{#ch26_1_041}"
    $ show_sprites("сиеста_呆れ")
    voice "ch26.1_si_003"
    si "It means doing something unnecessary that leads to bad results.{#ch26_1_042}"
    th "Like poking the bush and making the snake come out. Apparently every world has proverbs with similar meanings.{#ch26_1_t011}"
    $ show_sprites("сиеста hide")
    $ show_sprites("кирке_呆れ_poseA_left")
    voice "ch26.1_k_010"
    k "In other words, what Tabitha wants to say is that completing all the Old Books is one of the boy's purposes.{#ch26_1_043}"
    voice "ch26.1_k_011"
    k "But what would happen just from completing the books?{#ch26_1_044}"
    $ show_sprites("サイト hide")
    $ show_sprites("табита_悲しみ_poseB_right")
    voice "ch26.1_t_005"
    t "I don't know. But getting caught in the opponent's scheme is dangerous.{#ch26_1_045}"
    $ show_sprites("кирке hide")
    $ show_sprites("сиеста_悲しみ_poseB_left")
    voice "ch26.1_si_004"
    si "But unless we complete all the Old Books, Miss Valiere's memories won't come back, will they……{#ch26_1_046}"
    $ show_sprites("табита hide")
    $ show_sprites("тифания_怒り_poseB_right")
    voice "ch26.1_tf_002"
    tf "We can't stop here.{#ch26_1_047}"
    $ show_sprites("сиеста hide")
    $ show_sprites("кирке_悲しみ_poseA_left")
    voice "ch26.1_k_012"
    k "It depends on today's results. If nothing changes for Louise after this, we'll have no choice but to change our minds……{#ch26_1_048}"
    $ show_sprites("тифания hide")
    $ show_sprites("サイト_悲しみ_poseB_right")
    voice "ch26.1_s_015"
    s "Sorry for always worrying you, but I'm counting on you.{#ch26_1_049}"
    $ show_sprites("кирке_平常")
    voice "ch26.1_k_013"
    k "Yeah.{#ch26_1_050}"
    $ show_sprites("кирке hide")
    $ show_sprites("табита_平常_poseA_left")
    voice "ch26.1_t_006"
    t "I understand.{#ch26_1_051}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb21"
    $ show_sprites("анриетта_基本服_悲しみ_poseA_left")
    $ show_sprites("сайт_基本服_悲しみ_poseA_right")
    voice "ch26.1_h_001"
    h "I see…… Rivel……{#ch26_1_052}"
    voice "ch26.1_s_016"
    s "Yeah.{#ch26_1_053}"
    $ show_sprites("allchar hide")
    $ show_sprites("элеонор_基本服_呆れ_poseA_left")
    $ show_sprites("катрея_基本服_悲しみ_poseB_right")
    voice "ch26.1_c_001"
    c "What on earth is she thinking……?{#ch26_1_054}"
    voice "ch26.1_e_001"
    e "It's like Louise is being held hostage. We can't act rashly.{#ch26_1_055}"
    $ show_sprites("катрея hide")
    $ show_sprites("сайт_怒り_right")
    voice "ch26.1_s_017"
    s "But Rivel is definitely hiding something. Right now, I just want any information.{#ch26_1_056}"
    $ show_sprites("サイト_悲しみ")
    voice "ch26.1_s_018"
    s "Your Highness, don't you happen to know anything?{#ch26_1_057}"
    $ show_sprites("элеонор hide")
    $ show_sprites("анриетта_呆れ_left")
    voice "ch26.1_h_002"
    h "Let me see……{#ch26_1_058}"
    $ show_sprites("サイト_悲しみ")
    voice "ch26.1_s_019"
    s "For example……{#ch26_1_059}"
    voice "ch26.1_s_020"
    s "How did she become the librarian of this library? Can you tell me? Perhaps we might learn something from that.{#ch26_1_060}"
    voice "ch26.1_h_003"
    h "Let me see……{#ch26_1_061}"
    $ show_sprites("サイト_悲しみ")
    voice "ch26.1_s_021"
    s "Haven't you heard anything suspicious about Rivel's work? Like she's plotting something.{#ch26_1_062}"
    voice "ch26.1_h_004"
    h "No such reports have come in.{#ch26_1_063}"
    $ show_sprites("サイト_悲しみ")
    voice "ch26.1_s_022"
    s "I see……{#ch26_1_064}"
    $ show_sprites("анриетта hide")
    $ show_sprites("катрея_基本服_poseA_right")
    voice "ch26.1_c_002"
    c "How about the circumstances of how Miss Rivel became the librarian?{#ch26_1_065}"
    $ show_sprites("элеонор_left")
    voice "ch26.1_e_002"
    e "Yes. When anyone takes up a position, they should report their background to His Majesty.{#ch26_1_066}"
    voice "ch26.1_h_005"
    h "If so, we should be able to investigate to some extent. Let's send more people to look into it.{#ch26_1_067}"
    $ show_sprites("サイト_笑い")
    voice "ch26.1_s_023"
    s "Thank you very much!{#ch26_1_068}"
    voice "ch26.1_s_024"
    s "Do you happen to know her type? Like, does she like boys?{#ch26_1_069}"
    $ show_sprites("элеонор_怒り")
    voice "ch26.1_e_003"
    e "Are you a fool? His Majesty couldn't possibly know such a thing!{#ch26_1_070}"
    voice "ch26.1_e_004"
    e "Such a question is downright insolent!{#ch26_1_071}"
    $ show_sprites("サイト_悲しみ")
    voice "ch26.1_s_025"
    s "S-spare me the whip! I was joking, joking.{#ch26_1_072}"
    $ show_sprites("анриетта_left")
    voice "ch26.1_h_006"
    h "Let me see…… I think we could investigate how she became the librarian.{#ch26_1_073}"
    voice "ch26.1_h_007"
    h "If that's all you need……{#ch26_1_074}"
    $ show_sprites("サイト_悲しみ")
    voice "ch26.1_s_026"
    s "Please. Right now, I just want any information.{#ch26_1_075}"
    voice "ch26.1_h_008"
    h "She…… lost her father in a war with the Protestants when she was young, and since then she was raised under her mother as the next head of the Cresson family.{#ch26_1_076}"
    $ show_sprites("анриетта_悲しみ")
    voice "ch26.1_h_009"
    h "But, from the grief and worry of losing her husband, her mother also died of an epidemic soon after……{#ch26_1_077}"
    voice "ch26.1_h_010"
    h "Since then, a branch family relative became her guardian and raised her.{#ch26_1_078}"
    $ show_sprites("элеонор_平常")
    voice "ch26.1_e_005"
    e "I don't know which branch family, but I imagine her days were full of hardship.{#ch26_1_079}"
    $ show_sprites("катрея_悲しみ")
    voice "ch26.1_c_003"
    c "What do you mean? Sister?{#ch26_1_080}"
    $ show_sprites("элеонор hide")
    $ show_sprites("デルфリンガー_平常")
    voice "ch26.1_df_001"
    df "It's a common story, you know. The branch family trying to take over the main family.{#ch26_1_081}"
    $ show_sprites("анриетта_悲しみ")
    voice "ch26.1_h_011"
    h "……It's sad, but it seems that was the case.{#ch26_1_082}"
    voice "ch26.1_h_012"
    h "Since then, they say Rivel threw herself into books……{#ch26_1_083}"
    $ show_sprites("デルфリンガー hide")
    $ show_sprites("サイト_悲しみ")
    voice "ch26.1_df_002"
    df "So that means, this librarian position was forced on her by that branch family, right?{#ch26_1_084}"
    voice "ch26.1_df_003"
    df "It looks like a sinecure either way. Ha, how unpleasant, nobles are.{#ch26_1_085}"
    $ show_sprites("サイト_怒り")
    voice "ch26.1_s_027"
    s "Hey, Derf! We're in front of the princess.{#ch26_1_086}"
    $ show_sprites("анриетта_平常")
    voice "ch26.1_h_013"
    h "It's fine, familiar. It's certainly true that I made her suffer due to my own inadequacy.{#ch26_1_087}"
    $ show_sprites("элеонор_怒り")
    voice "ch26.1_e_006"
    e "That's not true! Even a king has limits when supervising all the nobles in the kingdom.{#ch26_1_088}"
    $ show_sprites("катрея_平常")
    voice "ch26.1_c_004"
    c "That's right, Your Majesty. Please don't blame yourself too much.{#ch26_1_089}"
    $ show_sprites("анриетта_悲しみ")
    voice "ch26.1_h_014"
    h "‥‥‥‥。{#ch26_1_090}"
    $ show_sprites("サイト_悲しみ")
    voice "ch26.1_s_028"
    s "……Now I know about Rivel's past, but I can't just keep feeling sorry for her.{#ch26_1_091}"
    $ show_sprites("анриетта_平常")
    voice "ch26.1_h_015"
    h "Yes, you're right. If we release the Old Books today and Louise's memories don't come back……{#ch26_1_092}"
    voice "ch26.1_h_016"
    h "We'll need to hear the full story from Rivel.{#ch26_1_093}"
    $ show_sprites("サイト_悲しみ")
    voice "ch26.1_s_029"
    s "Yeah……{#ch26_1_094}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb19"
    $ show_sprites("リーヴル_基本服_平常_poseB_left")
    $ show_sprites("サイト_基本服_悲しみ_poseA_right")
    th "And today, it's time to enter the books again. Rivel is in her usual good spirits.{#ch26_1_t012}"
    $ show_sprites("リーヴル_基本服_平常_poseA_left")
    voice "ch26.1_riv_001"
    riv "It seems everyone has gathered.{#ch26_1_095}"
    voice "ch26.1_riv_002"
    riv "The Old Books with protective wards have decreased considerably. If things continue like this, we may soon be able to restore Louise's magic.{#ch26_1_096}"
    th "I reached for a book, as usual. It was……{#ch26_1_t013}"
    $ show_sprites("サイト hide")
    $ show_sprites("キュルケ_基本服_平常_poseA_left")
    voice "ch26.1_k_014"
    k "Hey? Can I ask one thing?{#ch26_1_097}"
    $ show_sprites("リーヴル_poseB_left")
    voice "ch26.1_riv_003"
    riv "Yes, what is it?{#ch26_1_098}"
    voice "ch26.1_k_015"
    k "Louise's magic will come back. That's wonderful.{#ch26_1_099}"
    voice "ch26.1_k_016"
    k "But will that complete everything? Or will another troublesome incident occur?{#ch26_1_100}"
    voice "ch26.1_riv_004"
    riv "What do you mean by that?{#ch26_1_101}"
    voice "ch26.1_k_017"
    k "Well? Just a question.{#ch26_1_102}"
    $ show_sprites("リーヴル_平常")
    voice "ch26.1_riv_005"
    riv "That people living is a calamity, and always a continuous series of troubles, big or small — I think that's the case.{#ch26_1_103}"
    voice "ch26.1_riv_006"
    riv "Whether or not one is involved with the Old Books. Am I wrong?{#ch26_1_104}"
    voice "ch26.1_k_018"
    k "I'm not asking about your philosophy. What I want to know is what will happen next in this library.{#ch26_1_105}"
    voice "ch26.1_riv_007"
    riv "Well, I don't know what will happen. Of course, I don't want it to happen either.{#ch26_1_106}"
    voice "ch26.1_k_019"
    k "I see. Sorry for asking such a strange question at a time like this.{#ch26_1_107}"
    $ show_sprites("リーヴル_平常_poseA")
    voice "ch26.1_riv_008"
    riv "No, it's fine. Now then, Saito. Please choose a book.{#ch26_1_108}"
    $ show_sprites("サイト_笑い")
    voice "ch26.1_s_030"
    s "Yeah.{#ch26_1_109}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    stop music fadeout 0.0
    play music "bgmb02"
    $ fade_fx("flblack")
    $ show_sprites("リーヴル_基本服_平常_poseA_center")
    voice "ch26.1_riv_009"
    riv "I see, so this time it's this book. Understood.{#ch26_1_110}"
    voice "ch26.1_riv_010"
    riv "Then everyone, have a good journey tonight……{#ch26_1_111}"
    stop sound
    stop music fadeout 2.0
    $ fade_fx("flblack")
    $ show_sprites(None)
    $ fade_fx("flblack", hide=True)
    return
    label ch26_1_0286_join:
