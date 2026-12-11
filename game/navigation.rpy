default current_room = "single bedroom"
default navigation_debug = False
default debug_rect_start = None
default debug_rect_end = None

image location_acasia_entrance = "images/acasia_ENTRANCE.jpeg"
image location_eniv_hallway_1 = "images/enivHallway1.jpeg"
image location_hallway_it_2 = "images/hallway2_IT.jpeg"
image location_hallway_it_3 = "images/hallway3_IT.jpeg"
image location_hallway_outside_3 = "images/hallway3_OUTSIDE.jpeg"
image location_hallway_envisci_end = "images/hallwayEND_ENVISCI.jpeg"
image location_hallway_it_end = "images/hallwayEND_ITdep.jpeg"
image location_hallway_envisci_exit = "images/hallwayEXIT_ENVISCI.jpeg"
image location_hallway_outside_2 = "images/hallwayOUTSIDE2.jpeg"
image location_hallway_envisci = "images/hallway_ENVISCI.jpeg"
image location_hallway_it = "images/hallway_IT_department.jpeg.jpeg"
image location_hallway_outside = "images/hallway_OUTSIDE.jpeg"
image location_it_stairs = "images/stairs_IT_department.jpeg"
image location_backschool = "images/bg/backschool.png"
image location_bg01_hallway = "images/bg/bg01-hallway.jpg"
image location_bg02_dorm = "images/bg/bg02-dorm.jpg"
image location_farm = "images/bg/bg farm.png"
image location_shop = "images/bg/bg shop.png"
image location_town_square = "images/bg/bg town square.png"
image location_dorm_hallway = "images/bg/dorm_hallway.jpg"
image location_dorm_room = "images/bg/dorm_room.jpg"
image location_envisci_entrance = "images/bg/envisci_entrance.png"
image location_elibrary_outside = "images/bg/elib_OUTISE.jpeg"
image location_hallway_it_2_alt = "images/bg/hallway2_IT.jpeg"
image location_hallway_it_4 = "images/bg/hallway4_IT.jpeg"
define bottom = (0.250, 0.880, 0.500, 0.120)
define right = (0.910, 0.100, 0.090, 0.800)
define left = (0.000, 0.120, 0.090, 0.760)
define top = (0.139, 0.252, 0.362, 0.574)

define ROOMS = {


    "outside1": {
        "name": "Front Yard",
        "bg": "outside1",
        "exits": [
            {"label": "Enter House (Front Door)", "target": "entrance", "rect": (0.312, 0.398, 0.053, 0.194), "type": "door"},
            {"label": "School",   "target": "backschool",  "rect": right, "type": "hallway"},
        ]
    },
    "entrance": {
        "name": "Entrance Foyer",
        "bg": "entrance",
        "exits": [
            {"label": "Go Outside (Front Door)", "target": "outside1", "rect": (0.368, 0.132, 0.170, 0.628), "type": "door"},
            {"label": "Enter Main Hallway ->",   "target": "hallway",  "rect": right, "type": "hallway"},
        ]
    },
    "hallway": {
        "name": "Main Hallway",
        "bg": "hallway",
        "exits": [
            {"label": "Single Bedroom",         "target": "single bedroom", "rect": (0.000, 0.040, 0.250, 0.940), "type": "door"},
            {"label": "Bathroom",               "target": "bathroom",       "rect": (0.745, 0.120, 0.150, 0.670), "type": "door"},
            {"label": "To Lounge & Kitchen ->", "target": "lounge",         "rect": right, "type": "hallway"},
            {"label": "v Back to Entrance",     "target": "entrance",       "rect": bottom, "type": "hallway"},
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
            {"label": "<- Back to Hallway",  "target": "hallway",        "rect": left, "type": "hallway"},
            {"label": "Master Bedroom ->",   "target": "master bedroom", "rect": right, "type": "door"},
            {"label": "Dining & Kitchen ->", "target": "dining_kitchen", "rect": right, "type": "hallway"},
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
            {"label": "<- Back to Lounge",      "target": "lounge",  "rect": left, "type": "hallway"},
            {"label": "Step Closer to Kitchen", "target": "kitchen", "rect": right, "type": "hallway"},
        ]
    },
    "kitchen": {
        "name": "Kitchen",
        "bg": "kitchen",
        "exits": [
            {"label": "v Back to Dining Area", "target": "dining_kitchen", "rect": (0.250, 0.880, 0.500, 0.120), "type": "hallway"},
        ]
    },
    "acasia_entrance": {
        "name": "Acasia Entrance",
        "bg": "location_acasia_entrance",
        "exits": [],
    },
    "eniv_hallway_1": {
        "name": "Environmental Science Hallway 1",
        "bg": "location_eniv_hallway_1",
        "exits": [],
    },
    "hallway_it_2": {
        "name": "IT Department Hallway 2",
        "bg": "location_hallway_it_2",
        "exits": [
            {"label": "IT Department Hallway 3", "target": "hallway_it_3", "rect": right, "type": "hallway"},
            {"label": "IT Department Hallway", "target": "hallway_it_department", "rect": bottom, "type": "hallway"}
        ###   {"label": "LAB 2", "target": "lab_2", "rect": left, "type": "door"}
        ],
    },
    "hallway_it_2_alt": {
        "name": "IT Department Hallway 2 (Alternate)",
        "bg": "location_hallway_it_2_alt",
        "exits": [],
    },
    "hallway_it_3": {
        "name": "IT Department Hallway 3",
        "bg": "location_hallway_it_3",
        "exits": [
            {"label": "IT Department Hallway 4", "target": "hallway_it_4", "rect": right, "type": "hallway"},
            {"label": "IT Department Hallway 2", "target": "hallway_it_2", "rect": bottom, "type": "hallway"}
        ],
    },
    "hallway_it_4": {
        "name": "IT Department Hallway 4",
        "bg": "location_hallway_it_4",
        "exits": [
            {"label": "IT Department Hallway 3", "target": "hallway_it_3", "rect": bottom, "type": "hallway"},
            {"label": "IT Department Hallway End", "target": "hallway_it_end", "rect": right, "type": "hallway"}
        ],
    },
    "hallway_it_department": {
        "name": "IT Department Hallway",
        "bg": "location_hallway_it",
        "exits": [
            {"label": "IT Department Stairs", "target": "stairs_IT_department", "rect": bottom, "type": "hallway"},
            {"label": "IT Hallway", "target": "hallway_it_2", "rect": left, "type": "hallway"}
        ],
    },
    "hallway_it_end": {
        "name": "End of IT Department Hallway",
        "bg": "location_hallway_it_end",
        "exits": [
            {"label": "IT Department Hallway 4", "target": "hallway_it_4", "rect": bottom, "type": "hallway"},
        ],
    },
    "stairs_IT_department": {
        "name": "IT Department Stairs",
        "bg": "location_it_stairs",
        "exits": [
            {"label": "IT Department Hallway", "target": "hallway_it_department", "rect": right, "type": "hallway"},
            {"label": "Environmental Science Hallway", "target": "hallway_envisci", "rect": bottom, "type": "hallway"}
        ],
    },
    "hallway_envisci": {
        "name": "Environmental Science Hallway",
        "bg": "location_hallway_envisci",
        "exits": [
            {"label": "IT Department", "target": "stairs_IT_department", "rect": right, "type": "hallway"},
            {"label": "Environmental Science Entrance", "target": "envisci_entrance", "rect": bottom, "type": "hallway"}

        ],
    },
    "hallway_envisci_end": {
        "name": "End of Environmental Science Hallway",
        "bg": "location_hallway_envisci_end",
        "exits": [],
    },
    "hallway_envisci_exit": {
        "name": "Environmental Science Hallway Exit",
        "bg": "location_hallway_envisci_exit",
        "exits": [],
    },
    "envisci_entrance": {
        "name": "Environmental Science Entrance",
        "bg": "location_envisci_entrance",
        "exits": [
            {"label": "BackSchool", "target": "backschool", "rect": bottom, "type": "hallway"},
            {"label": "Environmental Science Hallway", "target": "hallway_envisci", "rect": top, "type": "hallway"}
        ],
    },
    "hallway_outside": {
        "name": "Outside Hallway",
        "bg": "location_hallway_outside",
        "exits": [
            {"label": "IT Department", "target": "stairs_IT_department", "rect": right, "type": "hallway"},
            {"label": "Environmental Science Entrance", "target": "envisci_entrance", "rect": top   , "type": "hallway"}
        ],
    },
    "hallway_outside_2": {
        "name": "Outside Hallway 2",
        "bg": "location_hallway_outside_2",
        "exits": [],
    },
    "hallway_outside_3": {
        "name": "Outside Hallway 3",
        "bg": "location_hallway_outside_3",
        "exits": [],
    },
    "elibrary_outside": {
        "name": "Library Exterior",
        "bg": "location_elibrary_outside",
        "exits": [],
    },
    "backschool": {
        "name": "Back of School",
        "bg": "location_backschool",
        "exits": [
            {"label": "Environmental Science Dep", "target": "envisci_entrance", "rect": (0.001, 0.608, 0.071, 0.190), "type": "hallway"},
            {"label": "Home", "target": "outside1", "rect": (0.250, 0.880, 0.500, 0.120), "type": "hallway"},
        ],
    },
    "bg01_hallway": {
        "name": "Hallway (BG01)",
        "bg": "location_bg01_hallway",
        "exits": [],
    },
    "bg02_dorm": {
        "name": "Dorm Area (BG02)",
        "bg": "location_bg02_dorm",
        "exits": [],
    },
    "dorm_hallway": {
        "name": "Dorm Hallway",
        "bg": "location_dorm_hallway",
        "exits": [],
    },
    "dorm_room": {
        "name": "Dorm Room",
        "bg": "location_dorm_room",
        "exits": [],
    },
    "farm": {
        "name": "Farm",
        "bg": "location_farm",
        "exits": [],
    },
    "shop": {
        "name": "Shop",
        "bg": "location_shop",
        "exits": [],
    },
    "town_square": {
        "name": "Town Square",
        "bg": "location_town_square",
        "exits": [],
    },
}

init python:
    import os
    import time

    def log_uncaught_exception(traceback_exception):
        log_dir = renpy.config.logdir or renpy.config.basedir
        log_path = os.path.join(log_dir, "game_errors.txt")
        traceback_text = traceback_exception.full or str(traceback_exception)

        try:
            with open(log_path, "a", encoding="utf-8") as error_log:
                error_log.write("\n\n===== {} =====\n".format(time.strftime("%Y-%m-%d %H:%M:%S")))
                error_log.write(traceback_text)
                error_log.write("\n")
        except OSError as error:
            renpy.log("Could not write game_errors.txt: {}".format(error))

        return False

    config.exception_handler = log_uncaught_exception

    def toggle_navigation_debug():
        store.navigation_debug = not store.navigation_debug
        store.debug_rect_start = None
        store.debug_rect_end = None

    def record_navigation_debug_point():
        point = renpy.get_mouse_pos()

        if store.debug_rect_start is None or store.debug_rect_end is not None:
            store.debug_rect_start = point
            store.debug_rect_end = None
        else:
            store.debug_rect_end = point

    def copy_navigation_rect(rect):
        rect_text = "({:.3f}, {:.3f}, {:.3f}, {:.3f})".format(*rect)
        renpy.put_clipboard_text(rect_text)
        renpy.notify("Copied rect: {}".format(rect_text))

    def get_navigation_exits(room_id):
        overrides = getattr(persistent, "navigation_rect_overrides", None) or {}
        exits = []

        for index, exit_spot in enumerate(ROOMS[room_id]["exits"]):
            exit_copy = exit_spot.copy()
            override_key = "{}:{}".format(room_id, index)
            exit_copy["rect"] = overrides.get(override_key, exit_spot["rect"])
            exits.append(exit_copy)

        return exits

    def apply_navigation_rect(room_id, exit_index, rect):
        if getattr(persistent, "navigation_rect_overrides", None) is None:
            persistent.navigation_rect_overrides = {}

        override_key = "{}:{}".format(room_id, exit_index)
        persistent.navigation_rect_overrides[override_key] = tuple(rect)
        renpy.save_persistent()
        renpy.notify("Updated the rectangle for {}.".format(ROOMS[room_id]["exits"][exit_index]["label"]))

    def reset_navigation_rect(room_id, exit_index):
        if not getattr(persistent, "navigation_rect_overrides", None):
            return

        override_key = "{}:{}".format(room_id, exit_index)
        persistent.navigation_rect_overrides.pop(override_key, None)
        renpy.save_persistent()
        renpy.notify("Restored the original rectangle.")

screen room_navigation():
    default hovered_exit = None
    $ room_data = ROOMS[current_room]
    $ room_exits = get_navigation_exits(current_room)

    key "K_F3" action Function(toggle_navigation_debug)
    key "K_F4" action Show("room_teleport")

    # Full-screen room background (no center menu box)
    add room_data["bg"]:
        xysize (config.screen_width, config.screen_height)

    if navigation_debug:
        timer 0.1 repeat True action NullAction()
        button:
            xpos 0
            ypos 0
            xsize config.screen_width
            ysize config.screen_height
            background None
            hover_background None
            action Function(record_navigation_debug_point)

        for exit_spot in room_exits:
            $ rx, ry, rw, rh = exit_spot["rect"]
            add Solid("#00eaff30"):
                xpos rx
                ypos ry
                xsize rw
                ysize rh
            add Solid("#00eaff"):
                xpos rx
                ypos ry
                xsize rw
                ysize 3
            add Solid("#00eaff"):
                xpos rx
                ypos ry
                xsize 3
                ysize rh
            add Solid("#00eaff"):
                xpos rx
                ypos (ry + rh)
                xsize rw
                ysize 3
            add Solid("#00eaff"):
                xpos (rx + rw)
                ypos ry
                xsize 3
                ysize rh

    # Top-left current room indicator
    frame:
        xpos 30
        ypos 25
        padding (22, 10)
        background "#121420cc"
        text "[room_data['name']]" size 28 color "#ffffff" bold True

    frame:
        xalign 1.0
        xoffset -30
        ypos 25
        padding (12, 8)
        background "#121420cc"
        hbox:
            spacing 12
            textbutton ("Debug: ON (F3)" if navigation_debug else "Debug: OFF (F3)"):
                action Function(toggle_navigation_debug)
            textbutton "Teleport (F4)":
                action Show("room_teleport")

    # Interactive door and hallway hotspots
    if not navigation_debug:
        for exit_spot in room_exits:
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

    if navigation_debug:
        $ mouse_x, mouse_y = renpy.get_mouse_pos()

        if debug_rect_start is not None and debug_rect_end is not None:
            $ start_x, start_y = debug_rect_start
            $ end_x, end_y = debug_rect_end
            $ rect_x = min(start_x, end_x) / float(config.screen_width)
            $ rect_y = min(start_y, end_y) / float(config.screen_height)
            $ rect_w = abs(end_x - start_x) / float(config.screen_width)
            $ rect_h = abs(end_y - start_y) / float(config.screen_height)
            add Solid("#ff4fd855"):
                xpos rect_x
                ypos rect_y
                xsize rect_w
                ysize rect_h
            add Solid("#ff4fd8"):
                xpos rect_x
                ypos rect_y
                xsize rect_w
                ysize 3
            add Solid("#ff4fd8"):
                xpos rect_x
                ypos rect_y
                xsize 3
                ysize rect_h
            add Solid("#ff4fd8"):
                xpos (rect_x + rect_w)
                ypos rect_y
                xsize 3
                ysize rect_h
            add Solid("#ff4fd8"):
                xpos rect_x
                ypos (rect_y + rect_h)
                xsize rect_w
                ysize 3

        frame:
            xpos 30
            ypos 90
            xsize 620
            padding (18, 14)
            background "#121420e8"
            vbox:
                spacing 8
                text "NAVIGATION DEBUG" size 24 color "#00eaff" bold True
                text "Room: [current_room]  |  [room_data['name']]" size 18
                text "Cursor: [mouse_x], [mouse_y] px  |  ([round(mouse_x / float(config.screen_width), 3)], [round(mouse_y / float(config.screen_height), 3)])" size 16
                text "Click two corners, then set the measured rect on an exit below." size 16

                if debug_rect_start is None:
                    text "First corner: not set" size 16 color "#ff9bea"
                elif debug_rect_end is None:
                    $ start_x, start_y = debug_rect_start
                    text "First corner: ([round(start_x / float(config.screen_width), 3)], [round(start_y / float(config.screen_height), 3)]) - click the opposite corner." size 16 color "#ff9bea"
                else:
                    hbox:
                        spacing 12
                        text "Suggested rect: ([round(rect_x, 3)], [round(rect_y, 3)], [round(rect_w, 3)], [round(rect_h, 3)])" size 18 color "#ff9bea" bold True
                        textbutton "Copy":
                            action Function(copy_navigation_rect, (rect_x, rect_y, rect_w, rect_h))

                text "Current exits:" size 18 bold True
                if room_exits:
                    for exit_index, exit_spot in enumerate(room_exits):
                        vbox:
                            spacing 2
                            text "[exit_spot['label']] -> [exit_spot['target']]: [exit_spot['rect']]" size 15
                            hbox:
                                spacing 8
                                textbutton "Copy":
                                    action Function(copy_navigation_rect, exit_spot["rect"])
                                if debug_rect_start is not None and debug_rect_end is not None:
                                    textbutton "Set rect":
                                        action Function(apply_navigation_rect, current_room, exit_index, (rect_x, rect_y, rect_w, rect_h))
                                if "{}:{}".format(current_room, exit_index) in (getattr(persistent, "navigation_rect_overrides", None) or {}):
                                    textbutton "Reset":
                                        action Function(reset_navigation_rect, current_room, exit_index)
                else:
                    text "No exits are connected in this location." size 16 color "#ffdb70"

                textbutton "Clear measured corners":
                    action [SetVariable("debug_rect_start", None), SetVariable("debug_rect_end", None)]

screen room_teleport():
    modal True
    zorder 200
    default teleport_search = ""

    key "K_ESCAPE" action Hide("room_teleport")

    add "#000000b3"

    frame:
        xalign 0.5
        yalign 0.5
        xsize 760
        ysize 850
        padding (28, 24)
        background "#171923"

        vbox:
            spacing 14
            hbox:
                xfill True
                text "Teleport to a location" size 30 bold True
                null width 20
                textbutton "Close":
                    xalign 1.0
                    action Hide("room_teleport")

            text "Current location: [ROOMS[current_room]['name']]" size 18 color "#bbbbbb"

            text "Search locations by name or ID:" size 16
            input:
                value ScreenVariableInputValue("teleport_search")
                xfill True
                length 40
                copypaste True

            viewport:
                xfill True
                ysize 700
                scrollbars "vertical"
                mousewheel True
                draggable True

                vbox:
                    spacing 6
                    $ search_term = teleport_search.strip().lower()
                    $ matching_rooms = [
                        (room_id, room_data)
                        for room_id, room_data in ROOMS.items()
                        if search_term in room_id.lower() or search_term in room_data["name"].lower()
                    ]

                    if matching_rooms:
                        for room_id, room_data in sorted(matching_rooms):
                            textbutton "[room_data['name']]  ([room_id])":
                                xfill True
                                action [SetVariable("current_room", room_id), Hide("room_teleport")]
                    else:
                        text "No locations match '[teleport_search]'." color "#ffdb70"

            text "F4 opens this list. Escape closes it." size 16 color "#aaaaaa"