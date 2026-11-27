import random

def starting_menu():
    print("===== SERPENT'S SHRINE =====")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")
    print()
    
    

def main_menu(player_name, health, gold, rooms_explored):
    print("===== MAIN MENU =====")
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

def venture(health, gold, item_box):
    roll = random.randint(1, 10)
    if roll <= 4:
        fight_monster()
    elif roll >= 5 and roll <= 7:
        gold_found = random.randint(10, 30)
        gold += gold_found
        print(f"You discovered a treasure chest! You found {gold_found} gold!")
    elif roll > 7 and roll < 10:
        print("Thank the gods! You received a healing potion!")
        item_box.append("Healing Potion")
    else:
        print("The room is empty. Better try another room.")
    return health, gold

def fight_monster(health):
    monster_type = random.randint(1, 3)
    if monster_type == 1:
        monster = "Two Headed Viper"
    elif monster_type == 2:
        monster = "Naga"
    else:
        monster = "Snakeman"
    print(f"This room feels off. Suddenly a {monster} appears!")
        

def main():
    starting_menu()
    try:
        menu_choice = int(input("Enter your choice: "))
    except: ValueError
    if menu_choice < 1 or menu_choice > 3:
        print("Please enter a number from 1-3.")
    elif menu_choice == 1:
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
    elif menu_choice == 2:
        print("Loading Game")
        load_game()
    elif menu_choice == 3:
        return


if __name__ == "__main__":
    main()