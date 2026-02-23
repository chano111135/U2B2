# ============================================
# inventory.py — Core Inventory Management
# ============================================
# Manages the inventory dictionary. The inventory
# is a dict where keys are categories (strings)
# and values are lists of item dictionaries.
#
# Structure:
# {
#     "weapons": [{"name": "Iron Sword", "damage": 20, "qty": 1}, ...],
#     "potions": [{"name": "Health Potion", "effect": "heal", "qty": 3}, ...],
#     "armor":   [{"name": "Iron Shield", "defense": 15, "qty": 1}, ...],
#     "materials": [{"name": "Wood", "qty": 10}, ...]
# }
# ============================================


def create_starter_inventory():
    """Create and return the starting inventory dictionary."""
    inventory = {
        "weapons": [
            {"name": "Wooden Sword", "damage": 10, "qty": 1}
        ],
        "potions": [
            {"name": "Health Potion", "effect": "heal", "qty": 3},
            {"name": "Mana Potion", "effect": "mana", "qty": 2}
        ],
        "armor": [
            {"name": "Cloth Tunic", "defense": 5, "qty": 1}
        ],
        "materials": [
            {"name": "Wood", "qty": 5},
            {"name": "Stone", "qty": 3}

def show_inventory(inventory):
    """Display all items organized by category."""
    for category, items in inventory.items():
        print(f"\n{category.upper()}")
        for item in items:
            details = ", ".join(f"{k}: {v}" for k, v in item.items() if k not in ["name", "qty"])
            print(f"  - {item['name']} (x{item['qty']}) [{details}]")

def add_item(inventory):
    """Add an item to a category, or increase qty if it exists."""
    category = input("Enter category (e.g., weapons, potions, materials): ").lower()
    name = input("Enter item name: ")
    quantity = int(input("Enter quantity: "))

    if category not in inventory:
        inventory[category] = []
    found = False
    for item in inventory[category]:
        if item["name"].lower() == name.lower():
            item["qty"] += quantity
            print(f"✅ Updated {item['name']} — now have {item['qty']}!")
            found = True
            break
    if not found:
        new_item = {"name": name, "qty": quantity}
        inventory[category].append(new_item)
        print(f"✅ Added {quantity}x {name} to {category}!")

def use_item(inventory, player):
    """Use a potion from inventory to affect player stats."""
    if "potions" not in inventory or not inventory["potions"]:
        print("❌ No potions available!")
        return
    for potion in inventory["potions"]:
        print(f"  {potion['name']} x{potion['qty']}")
        choice = input("\nWhich potion would you like to use? ").strip(
            
        potion_found["qty"] -= 1
        if potion_found["effect"] == "heal":
            player["health"] += 25
        print(f"💚 Healed! Health: {player['health']}")
        elif potion_found["effect"] == "mana":
        player["attack"] += 15
        print(f"💙 Mana surge! Attack: {player['attack']}")
        if potion_found["qty"] == 0:
            inventory["potions"].remove(potion_found)

def count_total_items(inventory):
    """Count the total number of items across all categories."""
    total = 0
    for category, items in inventory.items():
        # For each item, add its "qty" to total
        for item in items:
            total += item["qty"]

    return total
