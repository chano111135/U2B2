# ============================================
# shop.py — The Item Shop
# ============================================
# The shop is a list of dictionaries. Each dict
# represents an item for sale with name, price,
# category, and stat info.
# ============================================


def create_shop():
    """Create and return the shop inventory (list of dicts)."""
    shop = [
        {"name": "Iron Sword", "price": 50, "category": "weapons", "damage": 20},
        {"name": "Steel Shield", "price": 40, "category": "armor", "defense": 15},
        {"name": "Health Potion", "price": 15, "category": "potions", "effect": "heal"},
        {"name": "Mana Potion", "price": 20, "category": "potions", "effect": "mana"},
        {"name": "Fire Staff", "price": 80, "category": "weapons", "damage": 35},
        {"name": "Dragon Armor", "price": 120, "category": "armor", "defense": 30}

def show_shop(shop):
    """Display all items available in the shop."""
    print("🏪 SHOP")
    for item in shop:
        if "damage" in item:
            stat = f"Damage: {item['damage']}"
        elif "defense" in item:
            stat = f"Defense: {item['defense']}"
        elif "effect" in item:
            stat = f"Effect: {item['effect']}"
        else:
            stat = ""
        print(f"  {item['name']} — {item['price']} gold ({stat})")

def buy_item(inventory, shop, player):
    """Let the player buy an item from the shop."""
    display_shop(shop)
    choice = input("\nWhich item would you like to buy? ").strip()

    item_found = None
    for item in shop:
        if item["name"].lower() == choice.lower():
            item_found = item
            break

    if item_found:
        price = item_found["price"]
        name = item_found["name"]
        category = item_found["category"]

        if player["gold"] >= price:
            # Subtract price from player["gold"]
            player["gold"] -= price

            if category not in inventory:
                inventory[category] = []

            owned_item = None
            for inv_item in inventory[category]:
                if inv_item["name"].lower() == name.lower():
                    owned_item = inv_item
                    break

            if owned_item:
                owned_item["qty"] += 1
            else:
                new_item = item_found.copy()
                new_item["qty"] = 1
                new_item.pop("price", None)
                inventory[category].append(new_item)

            print(f"✅ Bought {name} for {price} gold! (Gold remaining: {player['gold']})")
        else:
            print(f"❌ Not enough gold! You need {price} but have {player['gold']}.")
    else:
        print("❌ Item not found in shop!")

def sell_item(inventory, shop, player):
    """Let the player sell an item from inventory."""
    category = input("Enter category to sell from (e.g., weapons, potions): ").lower().strip()

    if category in inventory and inventory[category]:
        print(f"\nItems in {category.upper()}:")
        for item in inventory[category]:
            print(f"  - {item['name']} (x{item['qty']})")

        choice = input("\nWhich item would you like to sell? ").strip()

        item_found = None
        for item in inventory[category]:
            if item["name"].lower() == choice.lower():
                item_found = item
                break

        if item_found:
            sell_price = item_found.get("price", 20) // 2

            item_found["qty"] -= 1

            player["gold"] += sell_price

            if item_found["qty"] <= 0:
                inventory[category].remove(item_found)

            print(f"💰 Sold {item_found['name']} for {sell_price} gold! (Gold: {player['gold']})")
        else:
            print("❌ Item not found in that category.")

    else:
        print(f"❌ Category '{category}' not found or is empty.")