from data import items

def add_item(item):
    for i in items:
        if i["item_code"]==item["item_code"]:
            print("item already exists")
            return
    items.append(item)
    print("item added sucessfully")        

def delete_item(item_code):
    for i in items:
        if i["item_code"]==item_code:
            items.remove(i)
            print("item deleted successfully")
            return
    print("item not found")   

def update_stock(item_code,change):
    for i in items:
        if i["item_code"]==item_code:
            if i["quantity"]+change<0:
                print("invalid quantity")
                return
            i["quantity"]=i["quantity"]+change
            print("stock update successfully")
            return
print("item not found")
