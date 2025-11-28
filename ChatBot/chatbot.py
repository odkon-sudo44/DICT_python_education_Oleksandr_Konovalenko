BOT_NAME = "test_bot"
BIRTH_YEAR = "2025"

def greet():
    print(f"Hello! My name is {BOT_NAME}.")
    print(f"I was created in {BIRTH_YEAR}.")


def remind_name():
    """Ask for username."""
    print("Please, remind me your name.")
    username = input(">")
    print(f"What a great name you have, {username}")


def age_guesser():
    """Try to guess user`s age."""
    print("Let me guess your age.")
    print("Enter remainders of dividing your age by 3, 5 and 7.")

    remainder3 = int(input(">"))
    remainder5 = int(input(">"))
    remainder7 = int(input(">"))

    user_age = (remainder3 * 70 + remainder5 * 21 + remainder7 * 15) % 105

    print(f"Your age is {user_age}; that's a good time to start programming!")


def count_numbers():
    """Count entered numbers."""
    print("Now I will prove to you that I can count to any number you want.")

    number = int(input(">"))

    for number in range(number + 1):
        print(f"{number} !")

    print("Completed, have a nice day!")


def test_knowledge():
    """Test user`s knowledge of programming."""

    print("Let's test your programming knowledge.")
    print("Why do we use methods?")
    print("1. To repeat a statement multiple times.")
    print("2. To decompose a program into several small subroutines.")
    print("3. To determine the execution time of a program.")
    print("4. To interrupt the execution of a program.")

    while True:
        user_answer = int(input(">"))
        if user_answer == 2:
            print("Congratulations, have a nice day!")
            break
        else:
            print("Please, try again.")





greet()
remind_name()
age_guesser()
count_numbers()
test_knowledge()


