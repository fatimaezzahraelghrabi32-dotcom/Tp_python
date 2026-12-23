from data import items
from management import add_item,delete_item,update_stock

def display_menu():
    print("\n=====Warehouse management system====")
    print("1.Add item")
    print("2.Delete item")
    print("3.Update stock")
    print("4.Display items")
    print("5.Exit")

def main():
    while True :
        display_menu()

        choise=input("choise an option:")
        if choise =="1":
            item={
                  "item_code": input("Enter item code: "),
                "name": input("Enter item name: "),
                "category": input("Enter category: "),
                "location": input("Enter location: "),
                "quantity": int(input("Enter quantity: ")),
                "minimum_level": int(input("Enter minimum level: "))
            }
            add_item(item)

        elif choise == "2":
            code = input("Enter item code to delete: ")
            delete_item(code)

        elif choise == "3":
            code = input("Enter item code: ")
            change = int(input("Enter stock change: "))
            update_stock(code, change)

        elif choise == "4":
            for item in items:
                print(item)

        elif choise == "5":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

