default current_room = "outside1"

define ROOMS = {
    "outside1": {
        "name": "Front Yard",
        "bg": "outside1",
        "exits": [
            {"label": "Enter House (Front Door)", "target": "entrance", "rect": (0.312, 0.398, 0.053, 0.194), "type": "door"},
        ]
    },
    "entrance": {
        "name": "Entrance Foyer",
        "bg": "entrance",
        "exits": [
            {"label": "Go Outside (Front Door)", "target": "outside1", "rect": (0.368, 0.132, 0.170, 0.628), "type": "door"},
            {"label": "Enter Main Hallway ->",   "target": "hallway",  "rect": (0.900, 0.100, 0.100, 0.800), "type": "hallway"},
        ]
    },
    "hallway": {
        "name": "Main Hallway",
        "bg": "hallway",
        "exits": [
            {"label": "Single Bedroom",         "target": "single bedroom", "rect": (0.000, 0.040, 0.250, 0.940), "type": "door"},
            {"label": "Bathroom",               "target": "bathroom",       "rect": (0.745, 0.120, 0.150, 0.670), "type": "door"},
            {"label": "To Lounge & Kitchen ->", "target": "lounge",         "rect": (0.910, 0.100, 0.090, 0.800), "type": "hallway"},
            {"label": "v Back to Entrance",     "target": "entrance",       "rect": (0.250, 0.880, 0.500, 0.120), "type": "hallway"},
        ]
    },
    "single bedroom": {
        "name": "Single Bedroom",
        "bg": "single bedroom",
        "exits": [
            {"label": "v Exit to Hallway", "target": "hallway", "rect": (0.250, 0.880, 0.500, 0.120), "type": "hallway"},
        ]
    },
    "bathroom": {
        "name": "Bathroom",
        "bg": "bathroom",
        "exits": [
            {"label": "v Exit to Hallway", "target": "hallway", "rect": (0.250, 0.880, 0.500, 0.120), "type": "hallway"},
        ]
    },
    "lounge": {
        "name": "Lounge",
        "bg": "lounge",
        "exits": [
            {"label": "<- Back to Hallway",  "target": "hallway",        "rect": (0.000, 0.120, 0.090, 0.760), "type": "hallway"},
            {"label": "Master Bedroom ->",   "target": "master bedroom", "rect": (0.910, 0.100, 0.090, 0.420), "type": "door"},
            {"label": "Dining & Kitchen ->", "target": "dining_kitchen", "rect": (0.910, 0.540, 0.090, 0.360), "type": "hallway"},
        ]
    },
    "master bedroom": {
        "name": "Master Bedroom",
        "bg": "master bedroom",
        "exits": [
            {"label": "v Exit to Lounge", "target": "lounge", "rect": (0.250, 0.880, 0.500, 0.120), "type": "hallway"},
        ]
    },
    "dining_kitchen": {
        "name": "Dining Room",
        "bg": "dining_kitchen",
        "exits": [
            {"label": "<- Back to Lounge",      "target": "lounge",  "rect": (0.000, 0.120, 0.090, 0.760), "type": "hallway"},
            {"label": "Step Closer to Kitchen", "target": "kitchen", "rect": (0.560, 0.220, 0.360, 0.520), "type": "hallway"},
        ]
    },
    "kitchen": {
        "name": "Kitchen",
        "bg": "kitchen",
        "exits": [
            {"label": "v Back to Dining Area", "target": "dining_kitchen", "rect": (0.250, 0.880, 0.500, 0.120), "type": "hallway"},
        ]
    },
}

screen room_navigation():
    default hovered_exit = None
    $ room_data = ROOMS[current_room]

    # Full-screen room background (no center menu box)
    add room_data["bg"]:
        xysize (config.screen_width, config.screen_height)

    # Top-left current room indicator
    frame:
        xpos 30
        ypos 25
        padding (22, 10)
        background "#121420cc"
        text "[room_data['name']]" size 28 color "#ffffff" bold True

    # Interactive door and hallway hotspots
    for exit_spot in room_data["exits"]:
        $ rx, ry, rw, rh = exit_spot["rect"]
        $ is_door = (exit_spot["type"] == "door")
        $ glow_color = "#ffe680" if is_door else "#66d9ff"

        button:
            xpos rx
            ypos ry
            xsize rw
            ysize rh
            padding (0, 0)

            # Subtle resting tint + bright glow when hovered
            background (glow_color + "18")
            hover_background (glow_color + "55")

            hovered SetScreenVariable("hovered_exit", exit_spot)
            unhovered SetScreenVariable("hovered_exit", None)
            action [SetVariable("current_room", exit_spot["target"]), Return("moved")]

            # Crisp glowing border around the door/hallway when highlighted
            if hovered_exit == exit_spot:
                fixed:
                    xfill True
                    yfill True
                    add Solid(glow_color):
                        xysize (rw, 4)
                        align (0.0, 0.0)
                    add Solid(glow_color):
                        xysize (rw, 4)
                        align (0.0, 1.0)
                    add Solid(glow_color):
                        xysize (4, rh)
                        align (0.0, 0.0)
                    add Solid(glow_color):
                        xysize (4, rh)
                        align (1.0, 0.0)

    # Top-center banner showing where the highlighted door/hallway leads
    if hovered_exit is not None:
        frame:
            xalign 0.5
            ypos 25
            padding (26, 12)
            background "#121420e6"
            text "[hovered_exit['label']]" size 28 color "#ffe680" bold True