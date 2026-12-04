from ast import If


def main():
    print("This is an interactive shopping list.")
    print("You can add items to your shopping list, view the list, or remove items from the list.")
    shopping_list = []
    while True:
        print("what would you like to do?")
        print("1. View shopping list")
        print("2. Add item to shopping list")
        print("3. Remove item from shopping list")
        print("4. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            if len(shopping_list) == 0:
                print("The list is empty")
            else:
                print("Your shopping list:")
                for item, index in enumerate(shopping_list, start =1):
                    print(f"{index }. {item}")
        elif choice == "2":
            item = input ("Enter the item you want to add: ")
            shopping_list.append(item)
            print(f"{item} has been added to the shopping list.")
        elif choice == "3":
            if len(shopping_list) == 0:
                print("The list is emptyy")
            else:
                item = input("Enter the item you want to remove: ")
                shopping_list.remove(item)
        else:
            prinr("Thank you for using this program ,Goodbye")
            break

main()