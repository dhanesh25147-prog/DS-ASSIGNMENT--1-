# Program to pack luggage for a 4-day trip
# Trip plan:
# Day 1 - Sonamarg (cold, sightseeing)
# Day 2 - Gulmarg (very cold, snow activities)
# Day 3 - Pahalgam (moderate cold, sightseeing)
# Day 4 - Airport (light & easy clothes)

# Step 1: List items based on trip needs
# Format: (Item Name, Item Type, Usage Priority)

items_to_pack = [
    ("Thermal Wear", "Warm", "High"),
    ("Winter Jacket", "Warm", "High"),
    ("Sweater", "Warm", "Medium"),
    ("Jeans", "Casual", "High"),
    ("T-Shirts", "Casual", "Medium"),
    ("Snow Boots", "Footwear", "High"),
    ("Comfort Shoes", "Footwear", "Medium"),
    ("Scarf & Gloves", "Accessories", "High"),
    ("Formal Shirt", "Delicate", "Low"),
    ("Sleepwear", "Casual", "Low")
]

# Step 2: Create sections in the luggage bag
# Bottom section  -> heavy items
# Middle section  -> daily-use clothes
# Top section     -> delicate / light items

bottom_section = []
middle_section = []
top_section = []

# Step 3: Pack items using simple rules
for item_name, item_type, usage in items_to_pack:

    # Heavy items like shoes go at the bottom
    if item_type == "Footwear":
        bottom_section.append(item_name)

    # Frequently used items go in the middle
    elif usage == "High":
        middle_section.append(item_name)

    # Light or less-used items go on top
    else:
        top_section.append(item_name)

# Step 4: Show final packing order
print(" Luggage Packing Plan for 4-Day Trip\n")

print("Bottom Section (Heavy Items):")
for item in bottom_section:
    print("-", item)

print("\nMiddle Section (Daily Use Items):")
for item in middle_section:
    print("-", item)

print("\nTop Section (Light / Delicate Items):")
for item in top_section:
    print("-", item)
