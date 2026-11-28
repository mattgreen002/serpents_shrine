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

def venture(health, gold, item_box, rooms_explored):
    roll = random.randint(1, 10)
    if rooms_explored == 9 or roll <= 4:
        health, gold_earned = fight_monster(health, rooms_explored)
        gold += gold_earned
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

def fight_monster(health, rooms_explored):
    gold_earned = 0
    if rooms_explored == 9:
        monster = "King Python"
        monster_health = 75
        monster_type = 4
    else:
        monster_type = random.randint(1, 3)
        if monster_type == 1:
            monster = "Two Headed Viper"
            monster_health = 20
        elif monster_type == 2:
            monster = "Naga"
            monster_health = 30
        else:
            monster = "Snakeman"
            monster_health = 40
    print(f"This room feels off. Suddenly a {monster} appears!")
    while True:
        if monster_type == 4 and health == 1:
            prayer = input("You are on the brink of death, will you pray to the Serpent God? (y/n): ").lower()
            if prayer == "y":
                prayer_answered = random.randint(1,2)
                if prayer_answered == 1:
                    monster_health = 0
                    gold_earned = 10
                    print(f"Your prayers have been answered! The floor beneath {monster} opens up and the mighty beast falls to its death!")
                else:
                    health = 0
                    print("The Serpent God claims your life!")
                break
            elif prayer == "n":
                print("You choose to keep fighting. Good luck!")
            else:
                print("Please enter y or n.")
                continue
        print(f"Your health: {health}")
        print(f"{monster} health: {monster_health}")
        print("1. Attack")
        print("2. Run Away")
        try:
            choice = int(input("Enter your choice: "))
            if choice < 1 or choice > 2:
                print("Enter either 1 or 2.")
                continue
        except ValueError:
            print("Enter either 1 or 2.")
            continue
        if choice == 1:
            player_damage = random.randint(8, 15)
            monster_health -= player_damage
            print(f"You swing your sword and hit the {monster} right in the face for {player_damage} damage!")
            if monster_health <= 0:
                print(f"You removed the {monster} from this plane of existence!")
                gold_earned = 10
                print("Nice! You earned 10 gold!")
                break
        elif choice == 2:
            if monster_type == 4:
                print(f"{monster} blocks your escape!")
            else:
                escape = random.randint(1, 2)
                if escape == 1:
                    print("You managed to get the hell out of there!")
                    break
                else:
                    print("You're not going anywhere!")
        if monster_type == 1:
            damage = random.randint(3, 8)
        elif monster_type == 2:
            damage = random.randint(5, 10)
        elif monster_type == 3:
            damage = random.randint(7, 12)
        else:
            damage = random.randint(9, 15)
        health -= damage
        if health < 0:
            health = 0
        print(f"The {monster} lunges at you! You take {damage} damage!")
        if health <= 0:
            print(f"The {monster} ended you! I guess you weren't strong enough.")
            break
    return health, gold_earned

def view_item_box(item_box):
    print("===== ITEM BOX =====")
    print()
    if len(item_box) == 0:
        print("Your item box is empty.")
    else:
        for i, item in enumerate(item_box, start = 1):
            print(f"{i}. {item}")
    total_items = len(item_box)
    print(f"Total items: {total_items}")
    print()

def use_healing_potion(health, item_box):
    if "Healing Potion" not in item_box:
        print("You have no healing potions.")
    else:
        item_box.remove("Healing Potion")
        health_before_potion = health
        health += 25
        if health > 100:
            health = 100
        health_restored = health - health_before_potion
        potions_remaining = item_box.count("Healing Potion")
        print("You used a Healing Potion!")
        print(f"Health restored: {health_restored}")
        print(f"Current health: {health}")
        print(f"Healing potions remaining: {potions_remaining}")
    return health


def main():
    while True:
        starting_menu()
        try:
            menu_choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a number from 1-3.")
            continue 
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
                    health, gold = venture(health, gold, item_box, rooms_explored)
                    rooms_explored += 1
                    if health <= 0:
                        print(f"{player_name} has been lost to the Serpent's Shrine. S-S-S-So S-S-S-Sorry!")
                        print(f"Rooms explored: {rooms_explored}")
                        print(f"Remaining health: {health}")
                        print(f"Total gold: {gold}")
                        break
                    elif rooms_explored == 10:
                        print("===============")
                        print("CONGRATULATIONS")
                        print("===============")
                        print(f"{player_name} escaped Serpent's Shrine!")
                        print(f"Rooms explored: {rooms_explored}")
                        print(f"Remaining health: {health}")
                        print(f"Total gold: {gold}")
                        print(f"You win...this time!")
                        break
                elif choice == 2:
                    view_item_box(item_box)
                elif choice == 3:
                    health = use_healing_potion(health, item_box)
                elif choice == 4:
                    save_game()
                elif choice == 5:
                    break
        elif menu_choice == 2:
            print("Loading Game")
            load_game()
        elif menu_choice == 3:
            break


if __name__ == "__main__":
    main()