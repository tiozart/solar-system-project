def display_grid(grid):
    print()
    for row in grid:
        print(" | ".join(row))
    print()


def check_win(grid, player):
    # Check rows
    for row in grid:
        if all(cell == player for cell in row):
            return True

    # Check columns
    for col in range(3):
        if all(grid[row][col] == player for row in range(3)):
            return True

    return False


def grid_full(grid):
    for row in grid:
        if " " in row:
            return False
    return True


def main():
    grid = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

    current_player = "O"  # Noughts start

    display_grid(grid)

    while True:
        print(f"Player {current_player}'s turn")
        row = int(input("Enter row (0-2): "))
        col = int(input("Enter column (0-2): "))

        if grid[row][col] != " ":
            print("That square is already taken. Try again.")
            continue

        grid[row][col] = current_player
        display_grid(grid)

        if check_win(grid, current_player):
            print(f"Player {current_player} wins!")
            break

        if grid_full(grid):
            print("The game is a draw.")
            break

        # Switch player
        current_player = "X" if current_player == "O" else "O"


if __name__ == "__main__":
    main()
