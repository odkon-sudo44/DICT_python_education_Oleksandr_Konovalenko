import random

user_name = input("Enter your name: ")
print(f"Hello, {user_name}")

def find_user(user_to_find):
    try:
        with open("rating.txt", "r") as file:
            for line in file:
                if user_to_find == line.split()[0]:
                    name, score = line.split()
                    return int(score)
    except FileNotFoundError:
        pass
    return 0

def computer_choice(programs_options):
    return random.choice(programs_options)

def define_winner(user_option, computer_option, options):
    global user_rating

    new_option = options[options.index(user_option) + 1:] + options[:options.index(user_option)]

    if user_option == computer_option:
        user_rating += 50
        print(f"There is a draw ({computer_option})")
    elif computer_option in new_option[:len(new_option) // 2]:
        print(f"Sorry, but the computer chose {computer_option}")
    else:
        user_rating += 100
        print(f"Well done. The computer chose {computer_option} and failed")


user_rating = find_user(user_name)
game_options_input = input(">")

if game_options_input == "":
    game_options = ["rock", "paper", "scissors"]
else:
    game_options = game_options_input.split(",")

print("Okay, let's start")

while True:
    user = input(">")

    if user == "!rating":
        print(f"Your rating: {user_rating}")
        continue
    if user == "!exit":
        print("Bye!")
        break
    elif user not in game_options:
        print("Invalid input")
        continue

    computer = computer_choice(game_options)
    define_winner(user, computer, game_options)