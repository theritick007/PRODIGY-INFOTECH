"""
Task-04: Implement a Sudoku Solver
Solves Sudoku puzzles automatically using backtracking algorithm.
"""

def is_valid(board, row, col, num):
    """Check if placing num at (row, col) is valid"""
    # Check row
    if num in board[row]:
        return False

    # Check column
    if num in [board[i][col] for i in range(9)]:
        return False

    # Check 3x3 box
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False

    return True

def solve_sudoku(board):
    """Solve Sudoku using backtracking"""
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        if solve_sudoku(board):
                            return True
                        board[row][col] = 0
                return False
    return True

def print_sudoku(board):
    """Print Sudoku board in a readable format"""
    print("\n" + "+"*25)
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("+-------+-------+-------+")
        row_str = "| "
        for j in range(9):
            if j % 3 == 0 and j != 0:
                row_str += "| "
            row_str += str(board[i][j]) + " "
        row_str += "|"
        print(row_str)
    print("+"*25)

def input_sudoku():
    """Get Sudoku puzzle input from user"""
    print("\n" + "="*50)
    print("ENTER SUDOKU PUZZLE")
    print("="*50)
    print("Enter 9 rows of numbers (0 for empty cells)")
    print("Example: 5 3 0 0 7 0 0 0 0")
    print("="*50 + "\n")

    board = []
    for i in range(9):
        while True:
            row_input = input(f"Row {i+1}: ").strip()
            try:
                row = [int(x) for x in row_input.split()]
                if len(row) != 9:
                    print("Please enter exactly 9 numbers!")
                    continue
                if all(0 <= x <= 9 for x in row):
                    board.append(row)
                    break
                else:
                    print("Numbers must be between 0-9!")
            except ValueError:
                print("Invalid input! Please enter 9 space-separated numbers.")

    return board

def main():
    """Main program loop"""
    while True:
        print("\n" + "="*50)
        print("    SUDOKU SOLVER")
        print("="*50)
        print("1. Solve a Sudoku puzzle")
        print("2. Exit")
        print("="*50)

        choice = input("Enter your choice (1-2): ").strip()

        if choice == '1':
            board = input_sudoku()
            print("\nOriginal puzzle:")
            print_sudoku(board)

            if solve_sudoku(board):
                print("Solved puzzle:")
                print_sudoku(board)
            else:
                print("No solution exists for this puzzle!")

        elif choice == '2':
            print("Thank you for using Sudoku Solver!")
            break

        else:
            print("Invalid choice! Please enter 1-2.")

if __name__ == "__main__":
    main()

