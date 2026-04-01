import random

# Function to generate task for user

diff_lvl = ...
correct_answers = 0
questions = 5

def generate_task(mode):

    if mode == 1:
        first_num = random.randint(2, 9)
        second_num = random.randint(2, 9)

        operations = ["-", "+", "*"]

        data = {
            "x": first_num,
            "y": second_num,
            "operation": random.choice(operations)
        }

        x = data["x"]
        y = data["y"]
        operation = data["operation"]
        answer = ...

        print(f"{x} {operation} {y}")

        if operation == "+":
            answer = x + y
        elif operation == "-":
            answer = x - y
        elif operation == "*":
            answer = x * y

        return answer

    elif mode == 2:
        num_to_square = random.randint(11, 29)
        print(f"{num_to_square}")
        return num_to_square**2

    else:
        trig_tasks = [
            {"question": "sin(90°)", "answer": 1},
            {"question": "cos(180°)", "answer": -1},
            {"question": "tan(45°)", "answer": 1},
            {"question": "Degrees in Pi/2 radians", "answer": 90},
            {"question": "sin^2(x) + cos^2(x) =", "answer": 1}
        ]

        task = random.choice(trig_tasks)
        print(f"{task['question']}")
        return task['answer']

# Function to save user result

def result(user_decision):
    if user_decision in ["yes", "y", "Yes", "Y"]:
        user_name = input("What is your name? >")
        with open("results.txt", "a") as f:
            if diff_lvl == 1:
                description = "simple operations with numbers 2-9"
            elif diff_lvl == 2:
                description = "integral squares of 11-29"
            else:
                description = "trigonometric functions"

            f.write(f"{user_name}: {correct_answers}/5 in level {diff_lvl} ({description}) \n")
            print("The results are saved in \"results.txt\" .")

while True:
    try:
        print("""
    Which level do you want? Enter a number:
    1 - simple operations with numbers 2-9
    2 - integral squares of 11-29    
    3 - trigonometric functions
        """)
        diff_lvl = int(input(">"))
        print(diff_lvl)
        if diff_lvl < 1 or diff_lvl > 3:
            raise ValueError
    except ValueError as r:
        print("Incorrect format.")
        continue
    break

while questions != 0:

    questions -= 1

    correct_value = generate_task(diff_lvl)
    while True:
        try:
            user_answer = int(input("> "))
        except ValueError:
            print("Incorrect format.")
            continue
        else:
            if user_answer == correct_value:
                print("Right!")
                correct_answers += 1
                break
            else:
                print("Wrong!")
                break


print(f" Your mark is \n{correct_answers}/5. Would you like to save the result? Enter yes or no.")
result(input(">"))