# Program to arrange clothes in an almirah
# Goal: easy to find clothes and use space properly

# Step 1: Store clothes information
# Format: (Cloth Name, Category, Usage Frequency)

clothes_list = [
    ("Shirt", "Formal", "High"),
    ("Jeans", "Casual", "High"),
    ("Kurta", "Traditional", "Medium"),
    ("Blazer", "Formal", "Low"),
    ("T-Shirt", "Casual", "Medium"),
    ("Sherwani", "Traditional", "Low")
]

# Step 2: Create shelves
# Middle shelf  -> frequently used clothes
# Upper shelf   -> sometimes used clothes
# Lower shelf   -> rarely used clothes

middle_shelf = []
upper_shelf = []
lower_shelf = []

# Step 3: Place each cloth on the correct shelf
for cloth_name, category, usage in clothes_list:

    cloth_details = f"{cloth_name} ({category})"

    if usage == "High":
        middle_shelf.append(cloth_details)

    elif usage == "Medium":
        upper_shelf.append(cloth_details)

    else:  # usage == "Low"
        lower_shelf.append(cloth_details)

# Step 4: Display the final arrangement
print(" Almirah Arrangement\n")

print("Middle Shelf (Most Used):")
for cloth in middle_shelf:
    print("-", cloth)

print("\nUpper Shelf (Medium Used):")
for cloth in upper_shelf:
    print("-", cloth)

print("\nLower Shelf (Least Used):")
for cloth in lower_shelf:
    print("-", cloth)
