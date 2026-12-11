label start:
    $ current_room = "single bedroom"
    if first_day_story_stage == 0 and not first_day_encounters["morning"]:
        call first_day_morning_encounter

label explore_house:
    while True:
        call screen room_navigation with dissolve

        if current_room == "single bedroom" and first_day_story_stage == 0 and not first_day_encounters["morning"]:
            call first_day_morning_encounter
        elif current_room == "kitchen" and first_day_story_stage == 1 and not first_day_encounters["kitchen"]:
            call first_day_kitchen_encounter
        elif current_room == "outside1" and first_day_story_stage == 2 and not first_day_encounters["lib"]:
            call first_day_lib_encounter
        elif current_room == "backschool" and first_day_story_stage == 3 and not first_day_encounters["campus"]:
            call first_day_campus_encounter
        elif current_room == "hallway_it_2" and first_day_story_stage == 4 and not first_day_encounters["homeroom"]:
            call first_day_homeroom_encounter

        # Character encounter when entering the Lounge
        if current_room == "lounge" and not first_day_encounters["elena"]:
            $ first_day_encounters["elena"] = True
            scene lounge:
                xysize (config.screen_width, config.screen_height)
            show elena summeruni frown blush at char_fit with dissolve
            e "Oh! You found me in the lounge."
            hide elena with dissolve