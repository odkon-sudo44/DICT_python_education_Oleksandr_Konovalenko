import random

def bot_desicion(pencils_amount):
    remainder = pencils_amount % 4

    if remainder == 0:
        return "3"
    elif remainder == 3:
        return "2"
    elif remainder == 2:
        return "1"
    else:
        if pencils_amount == 1:
            return "1"
        return str(random.randint(1, 3))


def start_game():
    user_name = input("Enter your name: ").capitalize()
    bot_name = "Jarvis"
    sticks = ...
    current_player = ...

    while True:
        pencils = input("How many pencils: ")
        amount_of_sticks = ...
        if pencils.isdigit():
            amount_of_pencils = int(pencils)
        else:
            print("The number of pencils should be numeric;")
            continue

        if amount_of_pencils < 1:
            print("The number of pencils should be positive")
            continue



        start_person = input(f"Who will be the first *{user_name}*,*{bot_name}*?: ")

        print(user_name, bot_name, start_person)

        if start_person.capitalize() not in [user_name, bot_name]:
            print(f"Choose between {user_name} and {bot_name}")
            continue

        sticks = "|" * amount_of_pencils
        amount_of_sticks = len(sticks)
        current_player = start_person

        print(sticks)
        print(f"{current_player} is going first!")
        break


    while len(sticks) > 0:
        if current_player == user_name:
            player_move = input(f"{current_player}'s turn: ")
        else:
            player_move = bot_desicion(amount_of_sticks)
            print(f"{current_player}'s turn: {player_move}")

        if player_move.isdigit():
            player_move = int(player_move)
        else:
            print("The number of pencils should be numeric")
            continue

        if player_move < 1 or player_move > 3:
            print("Possible values: '1', '2' or '3'")
            continue

        if len(sticks) < player_move:
            print("Too many pencils were taken.")
            continue

        sticks = "|" * (amount_of_sticks - player_move)
        amount_of_sticks = len(sticks)

        if len(sticks) == 0:
            if current_player == bot_name:
                print(f"{user_name} won!")
                break
            else:
                print(f"{bot_name} won!")
                break

        if len(sticks) > 0:
            print(sticks)

            if current_player == user_name:
                current_player = bot_name
            else:
                current_player = user_name
        else:
            break

start_game()

