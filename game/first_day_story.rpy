default first_day_encounters = {
    "morning": False,
    "kitchen": False,
    "lib": False,
    "campus": False,
    "homeroom": False,
    "elena": False,
}
default first_day_story_stage = 0
default first_day_has_spare_pen = False
default first_day_has_apple = False
default first_day_affection = {
    "lib": 0,
    "eileen": 0,
    "cyrus": 0,
    "ms_feb": 0,
    "mika": 0,
}

image first_day_sprite_lib = "images/sprites/lib.png"
image first_day_sprite_eileen = "images/sprites/eileen happy.png"
image first_day_sprite_cyrus = "images/sprites/cyrus neutral.png"
image first_day_sprite_ms_feb = "images/sprites/feb neutral.png"
image first_day_sprite_mika = "images/sprites/mika neutral.png"

define first_day_narrator = Character(None)
define first_day_lib = Character("Lib", color="#c6a5ff")
define first_day_eileen = Character("Eileen", color="#79d68d")
define first_day_cyrus = Character("Cyrus", color="#74c9ef")
define first_day_ms_feb = Character("Ms. Feb", color="#e9b7ff")
define first_day_mika = Character("Mika", color="#ffc77d")

transform first_day_left:
    xalign 0.2
    yalign 1.0
    zoom 0.62

transform first_day_center:
    xalign 0.5
    yalign 1.0
    zoom 0.62

transform first_day_right:
    xalign 0.8
    yalign 1.0
    zoom 0.62

label first_day_morning_encounter:
    $ first_day_encounters["morning"] = True
    scene expression Transform(ROOMS[current_room]["bg"], xysize=(config.screen_width, config.screen_height)) with dissolve

    first_day_narrator "BEEP. BEEP. BEEP."
    first_day_narrator "Your fifth alarm finally wins. It's 7:15 AM, and orientation starts at eight."
    first_day_narrator "Your bag is open beside a stack of moving boxes. You have time to check one thing before heading out."

    menu:
        "Pack a spare pen.":
            $ first_day_has_spare_pen = True
            first_day_narrator "You find two working pens and tuck one into your bag. Day-one paperwork will not defeat you."
        "Check your student ID and wallet.":
            $ gold += 20
            first_day_narrator "Your student ID is buried under an old receipt. A forgotten 20g bill is tucked behind it."
        "Trust your memory and head downstairs.":
            first_day_narrator "You grab your bag and decide confidence counts as preparation."

    $ first_day_story_stage = 1
    first_day_narrator "When you are ready to continue the morning, use the navigation exits to walk to the kitchen. You can explore other rooms first."
    return

label first_day_kitchen_encounter:
    $ first_day_encounters["kitchen"] = True
    scene expression Transform(ROOMS[current_room]["bg"], xysize=(config.screen_width, config.screen_height)) with dissolve

    first_day_narrator "The kitchen is quiet except for the clock and your stomach. You have a few minutes before you need to leave."
    menu:
        "Eat toast and drink a glass of water.":
            first_day_narrator "You eat quickly. Your tie is crooked, but at least you are no longer running on panic alone."
        "Take an apple for later.":
            $ first_day_has_apple = True
            first_day_narrator "You pocket an apple. It can stand in for lunch if the cafeteria prices are as bad as everyone says."
        "Skip breakfast and leave early.":
            first_day_narrator "You decide an empty stomach is a problem for future you."

    $ first_day_story_stage = 2
    first_day_narrator "When you are ready, use the navigation exits to walk back outside. The next part of the morning is waiting in the front yard."
    return

label first_day_lib_encounter:
    $ first_day_encounters["lib"] = True
    scene expression Transform(ROOMS[current_room]["bg"], xysize=(config.screen_width, config.screen_height)) with dissolve
    show first_day_sprite_lib at first_day_right

    first_day_narrator "Someone is standing by the mailbox with a schedule held upside down. They notice you looking and quickly turn it around."
    first_day_lib "I knew it was upside down. I was checking whether the printing was readable both ways."
    first_day_narrator "The excuse arrives so quickly that you decide not to challenge it."
    first_day_lib "I'm Lib. I live nearby, and apparently we are both going to the same school."

    menu:
        "Introduce yourself and offer to walk together.":
            first_day_lib "All right. But if we get lost, we're blaming the schedule."
            $ first_day_affection["lib"] += 2
        "Gently point out the schedule is still upside down.":
            first_day_lib "It is not. ...Fine, maybe the map is upside down. I knew that."
            $ first_day_affection["lib"] += 1
        "Say hello and let Lib head out first.":
            first_day_lib "See you at school, then. Try not to follow the map."

    first_day_narrator "Lib starts toward campus, then slows down enough for you to catch up if you choose."
    $ first_day_story_stage = 3
    first_day_narrator "When you are ready, use the School exit from the front yard to reach campus. You can explore elsewhere first."
    hide first_day_sprite_lib
    return

label first_day_campus_encounter:
    $ first_day_encounters["campus"] = True
    scene expression Transform(ROOMS[current_room]["bg"], xysize=(config.screen_width, config.screen_height)) with dissolve
    show first_day_sprite_cyrus at first_day_right
    show first_day_sprite_eileen at first_day_left

    first_day_narrator "The campus entrance is busy with students comparing schedules. Cyrus is trying to fold a campus map along a crease that does not exist."
    first_day_cyrus "Good news: I found the school. Bad news: the map says I may have found it by accident."
    first_day_narrator "Eileen steps over to help him flatten the map."
    first_day_eileen "I'm Eileen. We met briefly on the way in, right? I'm glad you both made it."
    first_day_cyrus "Cyrus. I was definitely not lost."
    first_day_eileen "You were holding the map upside down."
    first_day_cyrus "That was a deliberate test. You both passed."

    first_day_eileen "I help run the gardening club. We have until Friday to get enough signatures to keep our greenhouse."
    first_day_eileen "Mika has the forms, I have the plan, and somehow I keep carrying both the forms and the plan."

    menu:
        "Offer to help Eileen find club members.":
            first_day_eileen "Really? That would help a lot. Even talking to people is a start."
            $ first_day_affection["eileen"] += 2
        "Ask Cyrus if he found the homeroom.":
            first_day_cyrus "Not yet. But I found three vending machines and a very convincing staircase."
            $ first_day_affection["cyrus"] += 1
        "Ask them where the temporary homeroom is.":
            first_day_eileen "The classroom wing is closed today. Ms. Feb is setting up in one of the wide hallways."
            $ first_day_affection["eileen"] += 1

    first_day_cyrus "We should all compare schedules before the bell. If anyone gets lost, we can pretend it was a group activity."
    first_day_narrator "You now know where to find Cyrus and Eileen. Neither of them insists that you follow them."
    $ first_day_story_stage = 4
    first_day_narrator "When you are ready, use the connected navigation exits to reach IT Department Hallway 2. Ms. Feb is setting up the temporary homeroom there."
    hide first_day_sprite_eileen
    hide first_day_sprite_cyrus
    return

label first_day_homeroom_encounter:
    $ first_day_encounters["homeroom"] = True
    scene expression Transform(ROOMS[current_room]["bg"], xysize=(config.screen_width, config.screen_height)) with dissolve

    first_day_narrator "The classroom wing is closed while a leak is repaired. Ms. Feb has turned this wide hallway into an improvised homeroom, with folding chairs, a whiteboard, and a handwritten CLASS 2-B sign."
    first_day_narrator "It is not a real classroom, but the chairs are dry and the bell has not rung yet."

    show first_day_sprite_mika at first_day_left
    first_day_mika "Could you catch that? My timetable and the club flyers are making a break for it."
    first_day_narrator "Mika gathers a few papers from the floor. A green gardening-club armband peeks out from her bag."
    first_day_mika "I'm Mika, the club secretary. Eileen is the president. I'm supposed to keep the forms in order, which was going better before the hallway wind got involved."

    menu:
        "Help Mika sort the flyers and forms.":
            first_day_mika "Thank you! You saved the sign-up sheet. Eileen has been trying to find people willing to hear our greenhouse pitch."
            $ first_day_affection["mika"] += 2
        "Ask Mika where you should sit.":
            first_day_mika "Anywhere by the whiteboard. If you sit by the door, you might get drafted to hold it open."
            $ first_day_affection["mika"] += 1

    hide first_day_sprite_mika
    show first_day_sprite_lib at first_day_right
    first_day_lib "If you're wondering whether this is really our classroom, I've been checking the sign for three minutes."
    first_day_lib "I'm Lib. I already know the answer is yes. I'm hoping if I stare long enough, the room might change."

    menu:
        "Introduce yourself and admit you're new too.":
            first_day_lib "Then we're equally qualified to pretend we know where we're going."
            $ first_day_affection["lib"] += 2
        "Ask Lib to save you a seat.":
            first_day_lib "I can do that. Don't make me regret giving up my excellent view of the hallway."
            $ first_day_affection["lib"] += 1

    hide first_day_sprite_lib
    show first_day_sprite_mika at first_day_left
    show first_day_sprite_eileen at first_day_right
    show first_day_sprite_ms_feb at first_day_center
    first_day_ms_feb "Good morning, class. I'm Ms. Feb. Welcome to 2-B's temporary homeroom."
    first_day_ms_feb "The classroom is being repaired. I promise the hallway is temporary; the icebreaker is unfortunately part of the official schedule."
    first_day_ms_feb "Please tell us your name and one thing you hope to do this term."

    menu:
        "Say you hope to settle in and make a few friends.":
            first_day_narrator "The answer is simple and honest. Ms. Feb smiles, and Lib looks relieved that nobody was asked to juggle."
            $ first_day_affection["ms_feb"] += 2
            $ first_day_affection["lib"] += 1
        "Say you want to grow something in your garden.":
            first_day_narrator "Eileen sits up straighter. Mika is already reaching for a club form."
            first_day_eileen "That is exactly the kind of answer I like to hear."
            first_day_mika "I have a greenhouse form with your name on it. Metaphorically. I have not written on it yet."
            $ first_day_affection["eileen"] = first_day_affection["eileen"] + 1
            $ first_day_affection["mika"] += 1
        "Panic and say, 'You too,' after Ms. Feb says good morning.":
            first_day_narrator "A few people laugh kindly. Ms. Feb smiles as if she has heard much stranger answers."
            first_day_ms_feb "A perfectly understandable first-day response. We'll count that as enthusiasm."
            $ first_day_affection["ms_feb"] += 1

    first_day_ms_feb "Please fill in the emergency contact form. If you need a pen, ask someone nearby before attempting to borrow the whiteboard marker."
    hide first_day_sprite_ms_feb
    hide first_day_sprite_eileen
    hide first_day_sprite_mika
    show first_day_sprite_cyrus at first_day_right
    show first_day_sprite_eileen at first_day_left
    first_day_cyrus "I have a marker, a crayon, and something that might be a pen if I believe hard enough."
    first_day_eileen "My pen has stopped working. It was fine when I tested it at home."

    if first_day_has_spare_pen:
        menu:
            "Give your spare pen to Eileen.":
                first_day_eileen "I can manage on my own. ...But thank you. I'll return it after class."
                $ first_day_affection["eileen"] += 2
            "Give your spare pen to Cyrus.":
                first_day_cyrus "A real pen! I knew I was right to make friends before the paperwork."
                $ first_day_affection["cyrus"] += 2
            "Keep your spare pen.":
                first_day_narrator "You keep the spare in your bag. Eileen and Cyrus work out a shared pencil."
    else:
        first_day_narrator "You check your own bag. No spare pen. You, Eileen, and Cyrus manage to complete the forms by sharing one short pencil."
        $ first_day_affection["eileen"] += 1
        $ first_day_affection["cyrus"] += 1

    hide first_day_sprite_eileen
    hide first_day_sprite_cyrus
    show first_day_sprite_ms_feb at first_day_center
    first_day_ms_feb "Thank you for being patient with the room change. We will meet here again until the classroom is ready."
    first_day_ms_feb "You can stay and talk, or head out whenever you like. There is no required route through the building today."
    $ first_day_affection["ms_feb"] += 1
    $ first_day_story_stage = 5
    hide first_day_sprite_ms_feb
    return
