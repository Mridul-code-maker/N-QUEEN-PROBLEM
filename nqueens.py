# The main function to solve the N-Queens problem
def solve_n_queens(n):
    # Create an empty board
    board = [['.'] * n for _ in range(n)]
    
    # This list will store all the valid solutions
    solutions = []

    # Start the backtracking process from the first row (row 0)
    backtrack(board, 0, n, solutions)
    return solutions

# The recursive backtracking function
def backtrack(board, row, n, solutions):
    # Base case: if all queens are placed, we found a solution
    if row == n:
        # Format the solution board to be added to the list
        solution = ["".join(row) for row in board]
        solutions.append(solution)
        return

    # Try to place a queen in each column of the current row
    for col in range(n):
        # Check if it's safe to place a queen at this position
        if is_safe(board, row, col, n):
            # Place the queen
            board[row][col] = 'Q'
            
            # Move on to the next row with the queen placed
            backtrack(board, row + 1, n, solutions)
            
            # Backtrack: remove the queen to try other possibilities
            board[row][col] = '.'

# A helper function to check if a position is safe for a queen
def is_safe(board, row, col, n):
    # Check if there is a queen in the same column
    for i in range(row):
        if board[i][col] == 'Q':
            return False
    
    # Check if there is a queen in the upper-left diagonal
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 'Q':
            return False
        i -= 1
        j -= 1
    
    # Check if there is a queen in the upper-right diagonal
    i, j = row, col
    while i >= 0 and j < n:
        if board[i][j] == 'Q':
            return False
        i -= 1
        j += 1
        
    return True

# This part will run the code and print the solutions
if __name__ == "__main__":
    try:
        # We will solve for N=4 as a simple example
        n = int(input("Enter the number of queens (e.g., 4, 8): "))
        solutions = solve_n_queens(n)

        if solutions:
            print(f"Found {len(solutions)} solution(s) for {n} queens:")
            for s in solutions:
                for row in s:
                    print(row)
                print("-" * n)
        else:
            print(f"No solutions found for {n} queens.")
            
    except ValueError:
        print("Invalid input. Please enter a whole number.")
