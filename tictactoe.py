game_field = [" ",  " ", " ", " ", " ", " ", " ", " ", " "]

x_moves = 0
o_moves = 0
x_win = 0
o_win = 0

# Function to draw the game field

def print_grid(current_cells):
    print(f"""
---------    
| {current_cells[0]} {current_cells[1]} {current_cells[2]} |
| {current_cells[3]} {current_cells[4]} {current_cells[5]} |
| {current_cells[6]} {current_cells[7]} {current_cells[8]} |
---------
""")

print_grid(game_field)


def define_index(row, col):
    """Function to define array value, that used to change it on user value if arr value is empty"""
    index = ( row - 1 ) * 3 + (col - 1)
    return index

# Function to check who won

def result(arr):
    global x_win, o_win
    winning_lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for line in winning_lines:
        a, b, c = line
        if arr[a] == arr[b] == arr[c] and arr[a] != " ":
            if arr[a] == "X":
                x_win = True
                print("X Wins")
                return True
            elif arr[a] == "0":
                o_win = True
                print("0 Wins")
                return True

    if game_field.count(" ") == 0:
        print("Draw. There is no more space.")
        return True

    return False

# Function to validate the entered values

def check_user_move():
    while True:
        user_move = input("Enter your move: ").split()

        if len(user_move) != 2 or not (user_move[0].isdigit() and user_move[1].isdigit()):
            print("You should enter numbers!")
            continue

        x = int(user_move[0])
        y = int(user_move[1])

        if not (1 <= x <= 3 and 1 <= y <= 3):
            print("Coordinates should be from 1 to 3!")
            continue

        user_index = define_index(x, y)

        if game_field[user_index] != " ":
            print("This cell is occupied! Choose another one!")
            continue

        return user_index

# Main loop to play

while True:
    move = check_user_move()

    if x_moves == o_moves:
        game_field[move] = "X"
        x_moves += 1
    elif x_moves > o_moves:
        game_field[move] = "0"
        o_moves += 1

    print_grid(game_field)

    if result(game_field):
        break


