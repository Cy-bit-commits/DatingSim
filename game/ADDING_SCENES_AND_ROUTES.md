# Adding Scenes and Navigation Routes

This project uses `navigation.rpy` for clickable locations. The `ROOMS` dictionary contains each location, its background, and the exits players can click. `script.rpy` runs the navigation screen, while `story_quests.rpy` contains story scenes that trigger when the player reaches the required location.

## Add a location and background

1. Put the background image in `images/bg/`. For example, `images/bg/cafe.jpg` is referred to in Ren'Py as `cafe` (the filename without its extension).
2. Open `navigation.rpy` and add a new entry inside `ROOMS`. Use a unique key; this is the location ID used by routes.

```renpy
"cafe": {
    "name": "Cafe",
    "bg": "cafe",
    "exits": [
        {"label": "Return to Front Yard", "target": "outside1", "rect": (0.250, 0.880, 0.500, 0.120), "type": "hallway"},
    ]
},
```

The `bg` value must match the Ren'Py image name. The room key (`cafe`) and display name (`Cafe`) can differ.

## Add a route between locations

Add an exit dictionary to the `"exits"` list for the room the player is leaving:

```renpy
{"label": "Visit the Cafe", "target": "cafe", "rect": (0.700, 0.300, 0.200, 0.400), "type": "door"},
```

- `label` is shown when the player hovers over the hotspot.
- `target` must exactly match a key in `ROOMS`. A typo or missing room causes navigation to fail.
- `rect` is `(x, y, width, height)`, with each value from `0.0` to `1.0` as a fraction of the screen. For example, `(0.7, 0.3, 0.2, 0.4)` covers the right-side area from 70% across and 30% down, spanning 20% of the width and 40% of the height.
- `type` is `"door"` or `"hallway"`; it controls the hotspot highlight color.

Routes are one-way entries. To let the player go back, add another exit in the destination room targeting the original room. Give every location a way out to avoid trapping the player.

## Trigger a quest scene at a location

Quest scenes are checked at the start of the `explore_house` loop, before the next navigation screen is shown. Add a location and quest-step condition in `script.rpy`:

```renpy
        elif current_room == "cafe" and main_quest_step == "visit_cafe":
            call story_visit_cafe
```

Write the scene in `story_quests.rpy`. At the end, update `main_quest_step` to the next objective and return:

```renpy
label story_visit_cafe:
    scene cafe with dissolve
    e "You made it to the cafe."
    $ main_quest_step = "go_to_school"
    return
```

Add the same quest step to the conditional text in `phone_quest` in `screens_hub.rpy`, so the player can check where to go. The scene will wait until the player manually navigates to the matching room.

Use a character already defined in `definitions.rpy`, or define a new character there and add its image files under `images/sprites/`.

## Check your changes

1. Make sure every exit's `target` exists as a key in `ROOMS` and every `bg` matches an image name or a placeholder image.
2. Run Ren'Py's **Check Script (Lint)** from the Launcher.
3. Start the game, click each new route, confirm the background and hotspot appear, and test the return route.

For the school exterior, `images/bg/backschool.png` is used as `"backschool"` in `navigation.rpy`. The school hallway, classroom, and cafeteria currently use placeholder backgrounds declared in `script.rpy`; replace those with your art when ready.