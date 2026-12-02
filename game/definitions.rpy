# Characters
define e = Character("Elena", color="#ff99aa")

# Scales tall sprites to fit the screen height on any display size
transform char_fit:
    xalign 0.5      # Centered horizontally
    yalign 1.0      # Anchored to the bottom of the screen
    zoom 1.0
    xysize (int(config.screen_width * 0.8), int(config.screen_height * 1.92))
    fit "contain"   # Keeps her original proportions intact

# Automatically applies char_fit to every "elena" sprite
define config.tag_transform = {
    "elena": char_fit,
}
# Static Item Database
define ITEMS = {
    "turnip_seed": {"name": "Turnip Seeds", "buy": 20, "sell": 10},
    "turnip":      {"name": "Fresh Turnip", "buy": 0,  "sell": 60},
    "bouquet":     {"name": "Wildflower Bouquet", "buy": 80, "sell": 40},
}

# Dynamic Game State (Tracked by Ren'Py Save/Rollback)
default day = 1
default season = "Spring"
default gold = 150
default energy = 100
default max_energy = 100

default inventory = {"turnip_seed": 2}
default affection = {"elena": 0}
default talked_today = False
default gifted_today = False
default at_home = True