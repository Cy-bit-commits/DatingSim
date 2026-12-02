label start:
    $ current_room = "outside1"

label explore_house:
    while True:
        call screen room_navigation with dissolve

        # Character encounter when entering the Lounge
        if current_room == "lounge":
            scene lounge:
                xysize (config.screen_width, config.screen_height)
            show elena summeruni frown blush at char_fit with dissolve
            e "Oh! You found me in the lounge."
            hide elena with dissolve