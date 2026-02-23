# ============================================
# player.py — Player Stats & Equipment
# ============================================
# Manages the player dictionary: name, stats,
# gold, and equipped items.
# ============================================


def create_player():
    """Create and return a player dictionary from user input."""
    name = input("Enter your character name: ")
    char_class = input("Enter your character class (e.g., Warrior, Mage, Rogue): ")

    # Create and return the player dictionary
    player = {
        "name": name,
        "class": char_class,
        "level": 1,
        "health": 100,
        "attack": 15,
        "defense": 10,
        "gold": 100,
        "equipped": {"weapon": "Wooden Sword", "armor": "Cloth Tunic"}
    }

    return player

def show_player_stats(player):
    """Display all player stats in a formatted way."""
    print("\n📋 PLAYER STATS")
    print(f"  Name: {player['name']}")
    print(f"  Class: {player['class']}")
    print(f"  Level: {player['level']}")
    print(f"  Health: {player['health']}")
    print(f"  Attack: {player['attack']}")
    print(f"  Defense: {player['defense']}")
    print(f"  Gold: {player['gold']} 💰")
    print(f"  Equipped Weapon: {player['equipped']['weapon']}")
    print(f"  Equipped Armor: {player['equipped']['armor']}")

def equip_item(inventory, player):
    """Let the player equip a weapon or armor from inventory."""
    choice = input("Would you like to equip a 'weapon' or 'armor'? ").lower().strip()

    category_map = {"weapon": "weapons", "armor": "armor"}
    category = category_map.get(choice)

    if category and category in inventory and len(inventory[category]) > 0:
        print(f"\nAvailable {category.capitalize()}:")
        for item in inventory[category]:
            print(f"  - {item['name']}")

        item_to_equip = input(f"\nWhich {choice} would you like to equip? ").strip()

        found = False
        for item in inventory[category]:
            if item["name"].lower() == item_to_equip.lower():
                player["equipped"][choice] = item["name"]
                print(f"✅ Equipped {item['name']}!")
                found = True
                break

        if not found:
            print(f"❌ {item_to_equip} is not in your inventory.")

    else:
        print(f"❌ No items available in that category!")
