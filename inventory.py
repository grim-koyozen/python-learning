bag = ["Estus Flask", "Lifegem"]

while True:
    print(f"\nItems in bag: {len(bag)}")
    choice = input("Type 'add', 'show', 'drop' or 'leave':")

    if choice == "add":
            new_item = input("Item name: ")
            bag.append(new_item)
    elif choice == "show":
            for item in bag:
                print(f"- {item}")
    elif choice == "drop":
          remove_item = input("item name: ")
          bag.remove(remove_item)
    elif choice == "leave":
            break