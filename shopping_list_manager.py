
def menu():
    print()
    print("=== Shopping List Manager ===")
    print()
    print("1 - Add item")
    print("2 - Mark item as purchased")
    print("3 - Show list")
    print("4 - Delete an item")
    print("5 - Exit")
    print()

# ------

import json

def load_seznam():
    try:
        with open("shop_list_manager.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
def save_seznam(seznam):
    with open("shop_list_manager.json", "w", encoding="utf-8") as file:
        json.dump(seznam, file)

# ------

def get_valid_number(number):
    try:
        number = int(number)
    except ValueError:
        return "invalid"
    
    if number < 0:
        return "invalid"
    
    return number


def get_valid_index(seznam, result):
    if len(seznam) == 0:
        return "empty"
    
    index = result - 1

    if index < 0 or index >= len(seznam):
        return "out_of_range"
    
    return index

# ------

def add_item(seznam, item):

    novy_seznam = {
        "name": item,
        "state": "nekoupeno"
    }

    seznam.append(novy_seznam)
    return "success"


def mark_as_purchased(seznam, number):
    result = get_valid_number(number)

    if result == "invalid":
        return "invalid"
    
    index = get_valid_index(seznam, result)

    if index in ["empty", "out_of_range"]:
        return index

    elif seznam[index]["state"] == "koupeno":
        return "already_purchased"
    
    seznam[index]["state"] = "koupeno"
    return "success"


def show_list(seznam):
    if len(seznam) == 0:
        print("List is empty.\n")

    for i, item in enumerate(seznam, start=1):
        print(f"{i} - {item["name"]} : {item["state"]}")


def delete_item(seznam, number):
    result = get_valid_number(number)

    if result == "invalid":
        return "invalid"
    
    index = get_valid_index(seznam, result)

    if index in ["empty", "out_of_range"]:
        return index
    
    seznam.pop(index)
    return "success"
       
# ------

def handle_choice(choice, seznam):
    if choice == "1": #add_item
        item = input("Which item do you wish to add?\n").strip()
        add_item(seznam, item)
        print(f"Item '{item}' has been successfully added to your list")
        save_seznam(seznam)


    elif choice == "2": #marking
        number = input("Which item do you wish to mark as purchased? (number of the item)\n").strip()
        result = mark_as_purchased(seznam, number)

        if result == "emtpy":
            print("List is empty\n")

        elif result == "invalid":
            print("Invalid number.\n")
        
        elif result == "out_of_range":
            print("This item is not on the list.\n")

        elif result == "already_purchased":
            print("This item is already purchased.\n")
        
        else:
            print("The status has been successfully changed.\n")
            save_seznam(seznam)


    elif choice == "3": #show_list
        show_list(seznam)

    elif choice == "4": #delete
        number = input("Type name of the item you want to delete:\n").strip()
        result = delete_item(seznam, number)

        if result == "empty":
            print("List is empty.\n")
        
        elif result == "invalid":
            print("Invalid number.\n")

        elif result == "out_of_range":
            print("This item is not on the list.\n")

        else:
            print("Item has been successfully deleted.\n")
            save_seznam(seznam)

    elif choice == "5":
        print("Ending the program...")
        return False

    else:
        print("Invalid input.\n")

    return True


def main():
    program_bezi = True
    seznam = load_seznam()

    while program_bezi:
        menu()
        choice = input("Choose an option:\n")
        program_bezi = handle_choice(choice, seznam)

if __name__ == "__main__":
    main()
