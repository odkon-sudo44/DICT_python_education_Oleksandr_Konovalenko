import random

print("HANGMAN")

def validate_input(letter, used_letters):
    if len(letter) != 1:
        print("You should input a single letter")
        return False

    if not (letter.isalpha() and letter.islower()):
        print("Please enter a lowercase English letter")
        return False

    if letter in used_letters:
        print("You've already guessed this letter")
        return False

    return True

def play_game():
    words = ["python", "java", "javascript", "php"]
    word_to_guess = random.choice(words)
    hidden_word = list("-" * len(word_to_guess))
    lives = 8
    guessed_letters = set()

    while lives > 0:
        print()
        print("".join(hidden_word))

        user_input = input("Input a letter: > ").strip().lower()

        if not validate_input(user_input, guessed_letters):
            continue

        guessed_letters.add(user_input)

        if user_input in word_to_guess:
            for i in range(len(word_to_guess)):
                if word_to_guess[i] == user_input:
                    hidden_word[i] = user_input
        else:
            print("That letter doesn't appear in the word")
            lives -= 1

        if "-" not in hidden_word:
            print()
            print("".join(hidden_word))
            print("You guessed the word!")
            print("You survived!")
            break

    if lives == 0:
        print("You lost!")

while True:
    user_choice = input('Type "play" to play the game, "exit" to quit: > ')

    if user_choice == "play":
        play_game()
    elif user_choice == "exit":
        break