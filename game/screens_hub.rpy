# Always-visible HUD bar at the top of the screen
screen hud_bar():
    zorder 50
    frame:
        xfill True
        padding (25, 12)
        hbox:
            spacing 40
            text "Day [day] - [season]" bold True
            text "Gold: [gold]g" color "#ffd700"
            text "Energy: [energy]/[max_energy]" color "#7cfc00"
            text "Elena Hearts: [affection['elena']]" color "#ff99aa"

# Main Town Map Hub (Replaces walking)
# Main Town Map Hub
screen town_map():
    if at_home:
        add "outside1":
            xysize (config.screen_width, config.screen_height)
    else:
        add "bg town square":
            xysize (config.screen_width, config.screen_height)

    frame:
        xalign 0.5
        yalign 0.5
        padding (40, 40)
        background "#1a1a2ecc"
        vbox:
            spacing 20
            xalign 0.5
            text ("Home — Where to?" if at_home else "Town — Where to?") size 34 xalign 0.5

            # Only available when at home
            if at_home:
                textbutton "Explore Inside House" action Return("house")
                textbutton "Farm Field (Tend Crops - 25 Energy)" action Return("farm")
                textbutton "Farmhouse Bed (Sleep & Next Day)" action Return("sleep")
            else:
                textbutton "Return Home" action [SetVariable("at_home", True), Return("home")]

            null height 10
            textbutton "General Store (Buy Seeds & Gifts)" action [SetVariable("at_home", False), Return("shop")]
            textbutton "Town Square (Visit Elena)" action [SetVariable("at_home", False), Return("elena")]
# General Store Screen
screen shop_screen():
    modal True
    add "bg shop"

    frame:
        xalign 0.5
        yalign 0.5
        padding (40, 40)
        background "#1a1a2ecc"
        vbox:
            spacing 18
            text "General Store" size 32
            for item_id, data in ITEMS.items():
                if data["buy"] > 0:
                    $ owned = inventory.get(item_id, 0)
                    textbutton "Buy [data['name']] - [data['buy']]g (Owned: [owned])":
                        action Function(buy_item, item_id)
            null height 15
            textbutton "Leave Shop" action Return()