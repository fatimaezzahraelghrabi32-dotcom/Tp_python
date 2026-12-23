from data import items
def display_items():
    if len(items) == 0:
        print("No items available")
        return
    for i in items:
        print("--------------------")
        print("Code:", i["item_code"])
        print("Name:", i["name"])
        print("Category:", i["category"])
        print("Location:", i["location"])
        print("Quantity:", i["quantity"])
        print("Minimum level:", i["minimum_level"])

def search_item(item_code):

    for i in items:
        if i["item_code"] == item_code:
            print("Item found")
            print("Name:", i["name"])
            print("Category:", i["category"])
            print("Location:", i["location"])
            print("Quantity:", i["quantity"])
            return

    print("Item not found")

def display_low_stock():
    found = False
    for i in items:
        if i["quantity"] <= i["minimum_level"]:
            print(i["name"], "-", i["quantity"])
            found = True

    if not found:
        print("No items with low stock")

def display_top_category():

    if len(items) == 0:
        print("No items available")
        return

    categories = {}

    for i in items:
        category = i["category"]

        if category in categories:
            categories[category] += 1
        else:
            categories[category] = 1

    top = max(categories, key=categories.get)

    print("Top category:", top)
    print("Number of items:", categories[top])
