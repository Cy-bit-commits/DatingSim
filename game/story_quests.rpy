label story_wake_up:
    scene dorm_room at fullscreen_background with fade
    narr "BEEP. BEEP. BEEP."
    narr "You slap your hand across the nightstand, silencing your fifth alarm. Your roommate's side of the shared dorm room is already empty."
    narr "7:35 AM. Your first class starts at 8:00."
    narr "Your side of the room is still a minefield of unpacked boxes. Your school bag sits half-open by the desk. You have time for a quick breakfast before rushing to class."

    menu:
        "Check your pencil case and grab a spare pen.":
            $ has_spare_pen = True
            narr "You dig through a box and find two working black pens. Future you might thank you for this."
        "Check your wallet for your Student ID and campus card.":
            $ school_money += 20
            narr "Your Student ID is buried under an old receipt, along with a crumpled 20g bill."
        "Grab your bag and head straight to the common kitchen.":
            narr "Confidence is half the battle. You sling your bag over one shoulder."

    $ main_quest_step = "go_to_kitchen"
    narr "Your phone updates: Go to the dorm common kitchen and get some breakfast before class."
    return

label story_kitchen:
    scene kitchen with dissolve
    narr "The dorm's common kitchen is quiet for the moment. The fridge hums beside a counter scattered with the usual communal mugs and breakfast supplies."
    narr "Your stomach growls. It's 7:40 AM. You need to eat quickly if you're going to make it to class."

    menu:
        "Make a quick breakfast with the eggs and toast.":
            narr "You scramble an egg, toast a slice of bread, and eat standing at the counter. It's simple, warm, and just enough to get you going."
            $ energy = min(max_energy, energy + 10)
        "Grab a piece of toast and eat it on the way.":
            narr "You take a piece of toast for the walk and eat it as you hurry out of the kitchen."
            $ energy = min(max_energy, energy + 5)
        "Grab an apple to save for later.":
            $ has_apple = True
            narr "You pocket an apple for later. It will have to hold you over until lunch."
        "Skip breakfast and leave now.":
            narr "You decide there isn't time to eat and hurry out. Hopefully you won't regret it before lunch."

    $ main_quest_step = "meet_cyrus"
    narr "Your phone updates: Head back into the dorm hallway. You hear someone rushing down the corridor."
    return

label story_meet_cyrus:
    $ met_characters["cyrus"] = True
    scene dorm_hallway with dissolve
    narr "You step into the dorm hallway just as Cyrus rushes around the corner, one shoe half on and his bag hanging open."
    show cyrus neutral at char_fit
    c "Morning! Please tell me you know which way the campus is. I slept through my alarm, and my notes are still somewhere in my room."
    menu:
        "Offer to head to campus together.":
            c "You're a lifesaver. Come on—we can panic about the first lecture while we're walking."
            $ affection["cyrus"] += 2
        "Point him toward the campus exit and hurry after him.":
            c "Right, that way! If we make it before attendance, breakfast is on me next time."
            $ affection["cyrus"] += 1
    hide cyrus
    $ main_quest_step = "go_to_school"
    narr "Your phone updates: Leave the dorm and head to campus."
    return

label story_arrive_campus:
    $ met_characters["eileen"] = True
    scene backschool with dissolve
    narr "You and Cyrus hurry out of the dorm and reach campus just in time. Students stream toward the main building."
    show cyrus neutral at char_fit_right
    c "Made it! I'm going to grab a seat before Feb notices I'm late."
    hide cyrus
    narr "Near the campus entrance, Eileen catches your eye and gives you a small wave."
    narr "She's in your class, looking much more prepared for the morning than either you or Cyrus."
    show eileen happy at char_fit
    e "Oh. It's you."
    e "You made it just in time. I was starting to think the dorm alarm system had failed everyone today."

    menu:
        "Tell her you nearly overslept.":
            e "At least you made it. Try setting two alarms tonight, okay?"
            $ affection["eileen"] += 2
        "Joke that breakfast was worth the rush.":
            e "You chose breakfast over being on time? ...Actually, fair enough. Just don't make it a habit."
            $ affection["eileen"] += 2
        "Ask if the main building is this way.":
            e "Straight through those doors, then follow the crowd. Our classroom is on the second floor."

    hide eileen
    $ main_quest_step = "meet_mika"
    narr "Your phone updates: Go into the main building and find the school hallway."
    return

label story_meet_mika:
    $ met_characters["mika"] = True
    scene placeholder_school_hallway with dissolve
    narr "7:52 AM. The main building is full of squeaking sneakers and students who already know where they're going."
    narr "You check your schedule: Room 2-B. Before you can ask for directions, someone rounds the corner and collides with your shoulder."
    narr "Hand-drawn flyers, seed packets, and a clipboard scatter across the floor."
    show mika neutral at char_fit
    ch "Aah! I'm so sorry! Watch out—don't step on the chamomile!"
    narr "Mika, with dirt smudged on her cheek and a green armband, drops to her knees to gather everything."

    menu:
        "Kneel down and help gather the flyers and seed packets.":
            narr "You collect the packets and hand them back in a neat stack."
            ch "You actually saved them! Most people just walk right over them. I'm Mika, president of the Gardening Club."
            ch "Well, president of a club that needs three more signatures by Friday or the student council turns our greenhouse into storage."
            ch "Here, take these Turnip Seeds as a thank-you! If you grow anything at home, bring it by the courtyard!"
            $ affection["mika"] += 2
            $ inventory["turnip_seed"] = inventory.get("turnip_seed", 0) + 1
        "Help Mika up and ask for directions to Room 2-B.":
            ch "Thanks! Room 2-B? Second floor, past the stairwell on the left. Good luck—Feb starts roll call right on the dot!"
            $ affection["mika"] += 1

    hide mika
    $ main_quest_step = "attend_class"
    narr "Your phone updates: Go to Classroom 2-B."
    return

label story_classroom:
    $ met_characters["cyrus"] = True
    scene placeholder_classroom_2b with dissolve
    narr "8:02 AM. You slip into the only open desk in the second-to-last row just as the bell rings."
    narr "Eileen sits to your left, posture rigid. Cyrus, a messy-haired student, is already slouching over his desk."
    show eileen happy at char_fit_left
    show cyrus neutral at char_fit_right
    m "Psst. Hey, new transfer, right? I'm Cyrus. Tell me you didn't read the summer reading list either."
    hide cyrus
    hide eileen
    show feb neutral at char_fit
    mr "All right, everyone, settle down! Welcome to Class 2-B. Before I hand out the homeroom forms, tell us your name and one thing you're looking forward to this term."
    narr "Your heart drops into your shoes. You have about twelve seconds to invent a personality."
    hide feb
    show lib at char_fit_left
    lib_char "I'm Lib, by the way. I sit near the windows. Good luck with the forms."
    hide lib
    show eileen happy at char_fit_left
    show cyrus neutral at char_fit_right

    menu:
        "Keep it safe: \"I just moved to town. I'm looking forward to a quiet semester.\"":
            narr "A few classmates nod politely. Cyrus gives you a silent thumbs-up under his desk."
        "Mention your new house and garden.":
            narr "You explain that you're fixing up the garden at your new place."
            narr "Mika perks up. Eileen glances over with a faint, surprised look."
            $ affection["mika"] += 1
            $ affection["eileen"] += 1
        "Panic and say \"You too\" when Feb says good morning.":
            narr "Half the class stifles a laugh. You sink lower in your chair and know you'll remember this at 2:00 AM."

    hide eileen
    hide cyrus
    show feb neutral at char_fit
    mr "Please fill out your emergency contact and club registration forms."
    hide feb
    show eileen happy at char_fit_left
    show cyrus neutral at char_fit_right
    m "Bro... please tell me you have a pen. I brought a highlighter and a dead Sharpie."
    e "Tch. Why won't this ink flow now of all times?"
    narr "Eileen shakes her gel pen, refusing to admit she needs a backup."

    if has_spare_pen:
        menu:
            "Quietly slide your spare pen onto Eileen's desk.":
                e "...I didn't ask for your help. It's just a temporary clog."
                narr "She takes the pen anyway and mutters a barely audible thank-you."
                $ affection["eileen"] += 2
            "Toss your spare pen to Cyrus.":
                m "Lifesaver! I owe you one—seriously, name your price at lunch."
                $ affection["cyrus"] += 2
    else:
        narr "You check your own bag and realize you didn't bring a spare either."
        narr "All three of you end up sharing one stubby wooden pencil."
        $ affection["eileen"] += 1
        $ affection["cyrus"] += 1

    hide eileen
    hide cyrus
    $ main_quest_step = "eat_lunch"
    narr "Your phone updates: Go to the cafeteria for lunch."
    return

label story_lunch:
    scene placeholder_cafeteria with dissolve
    narr "12:15 PM. Your brain feels like fried static. The hot lunch special is sold out, and a basic sandwich costs 30g."

    if has_apple:
        menu:
            "Eat the apple from home.":
                $ has_apple = False
                narr "You eat the apple you packed this morning and save your money."
            "Buy the cafeteria sandwich (30g)." if school_money >= 30:
                $ school_money -= 30
                narr "You buy the expensive cafeteria sandwich."
            "Save your money and drink a cup of water.":
                narr "You grab a free cup of water and tighten your belt."
    elif school_money >= 30:
        menu:
            "Buy the cafeteria sandwich (30g).":
                $ school_money -= 30
                narr "You buy the expensive cafeteria sandwich."
            "Save your money and drink a cup of water.":
                narr "You grab a free cup of water and tighten your belt."
    else:
        narr "You don't have enough for the sandwich, so you grab a free cup of water and tighten your belt."

    narr "Now comes the real test: finding somewhere to sit without looking lost. You spot three familiar faces."
    menu:
        "Sit with Eileen by the window.":
            $ chosen_lunch_route = "eileen"
            $ affection["eileen"] += 2
            show eileen happy at char_fit
            e "There are fifty other chairs in this room, you know."
            narr "She shifts her bag off the chair beside her anyway."
            e "...Fine. Just don't talk with your mouth full. And tell me if your house's water heater works—ours has been acting up all week."
            narr "For the rest of lunch, she gives you honest advice about surviving Feb's pop quizzes."
        "Join Mika at the corner table.":
            $ chosen_lunch_route = "mika"
            $ affection["mika"] += 2
            show mika neutral at char_fit
            ch "Oh! Thank goodness, a friendly face! I only have one signature so far, and it's my own!"
            ch "You mentioned fixing up a garden at home. If you join as our off-campus grower, we can enter the Harvest Showcase next month!"
            narr "She sketches out a planting plan on the back of a napkin for the rest of lunch."
        "Slide into Cyrus's booth near the vending machines.":
            $ chosen_lunch_route = "cyrus"
            $ affection["cyrus"] += 2
            show cyrus neutral at char_fit
            m "Now that's what I call good instincts. Listen, I've been doing the math."
            m "The cafeteria charges 30g for a sad sandwich. If you grow fresh crops, I know people who'd buy snacks after practice."
            m "You grow it, I'll help move it, and we split the profits. Deal?"

    hide eileen
    hide mika
    hide cyrus
    $ main_quest_step = "meet_after_school"
    narr "Your phone updates: Go to the courtyard after the final bell."
    return

label story_courtyard:
    scene backschool with dissolve
    narr "3:45 PM. The final bell rings. Day one is over, and the afternoon sun turns gold as you head toward the front gate."

    if chosen_lunch_route == "eileen":
        show eileen happy at char_fit
        e "Hey. Don't forget we already have math homework. If you get stuck... I live two doors down. Not that I'm offering to tutor you!"
    elif chosen_lunch_route == "mika":
        show mika neutral at char_fit
        ch "Here—three extra Turnip Seed packets from the club shed! Plant them tonight and water them every morning!"
        $ inventory["turnip_seed"] = inventory.get("turnip_seed", 0) + 3
    elif chosen_lunch_route == "cyrus":
        show cyrus neutral at char_fit
        m "Advance payment from my first pre-order! Go buy some seeds and let's get this farming empire started."
        $ gold += 30

    hide eileen
    hide mika
    hide cyrus
    $ main_quest_step = "return_home"
    narr "Your phone updates: Return to your dorm to finish the first day."
    return

label story_return_home:
    scene dorm_hallway with dissolve
    narr "You make your way back to the dorm as the afternoon sun turns gold."
    narr "Day one of school is behind you. You can finally unpack, check in with your roommate, and prepare for tomorrow."
    $ at_home = True
    $ main_quest_step = "completed"
    return
