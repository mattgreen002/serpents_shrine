import random

def main_menu(player_name, health, gold, rooms_explored):
    print("=====SERPENT'S SHRINE=====")
    print(f"Player: {player_name}")
    print(f"Health: {health}")
    print(f"Gold: {gold}")
    print(f"Rooms explored: {rooms_explored}/10")
    print()
    print()
    print("1. Venture into the abyss")
    print("2. View Item Box")
    print("3. Use Healing Potion")
    print("4. Save Game")
    print("5. Quit Game")
    print()

def venture():

def main():
    player_name = input("Enter your name: ")
    health = 100
    gold = 0
    rooms_explored = 0
    item_box = []
    while True:
        main_menu(player_name, health, gold, rooms_explored)
        try:
            choice = int(input("Make your choice: "))
        except ValueError:
            print("Please enter a number from 1-5.")
            continue
        if choice < 1 or choice > 5:
            print("Please enter a number from 1-5.")
            continue
        if choice == 1:
            venture()
        elif choice == 2:
            view_item_box(item_box)
        elif choice == 3:
            healing_potion()
        elif choice == 4:
            save_game()
        elif choice == 5:
            break


if __name__ == "__main__":
    main()