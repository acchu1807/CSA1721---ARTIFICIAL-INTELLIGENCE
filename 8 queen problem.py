N = 8
board = [-1] * N
def solve(row):
    if row == N:
        return True
    for col in range(N):
        safe = True
        for i in range(row):
            if board[i] == col or abs(board[i]-col) == abs(i-row):
                safe = False
        if safe:
            board[row] = col

            if solve(row + 1):
                return True
    return False
solve(0)
for i in range(N):
    for j in range(N):
        print("Q" if board[i] == j else ".", end=" ")
    print()
