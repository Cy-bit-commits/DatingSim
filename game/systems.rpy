init python:
    SEASONS = ["Spring", "Summer", "Fall", "Winter"]

    def advance_day():
        """Resets daily stats and advances the calendar."""
        global day, season, energy, talked_today, gifted_today
        day += 1
        if day > 14:
            day = 1
            next_idx = (SEASONS.index(season) + 1) % len(SEASONS)
            season = SEASONS[next_idx]

        energy = max_energy
        talked_today = False
        gifted_today = False

    def spend_energy(amount):
        """Returns True and deducts energy if the player has enough."""
        global energy
        if energy >= amount:
            energy -= amount
            return True
        renpy.notify("Not enough energy! Go to sleep.")
        return False

    def buy_item(item_id):
        """Deducts gold and adds 1 item to inventory."""
        global gold
        item = ITEMS[item_id]
        if gold >= item["buy"]:
            gold -= item["buy"]
            inventory[item_id] = inventory.get(item_id, 0) + 1
            renpy.notify("Bought 1x " + item["name"])
        else:
            renpy.notify("Not enough gold!")

    def process_gift(npc_id, item_id):
        """Consumes 1 item and returns a reaction code ('loved', 'liked', 'neutral')."""
        global gifted_today
        inventory[item_id] -= 1
        if inventory[item_id] <= 0:
            del inventory[item_id]
        gifted_today = True

        if item_id in ["turnip", "bouquet"]:
            affection[npc_id] += 15
            return "loved"
        else:
            affection[npc_id] += 5
            return "liked"