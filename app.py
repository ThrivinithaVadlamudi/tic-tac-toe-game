board = []
for i in range(3):
    board.append(input("Enter input:").split())
winner=""
for i in range(3):
     if board[i][0] == board[i][1] == board[i][2]:
        winner = board[i][0]
for i in range(3):
    if board[0][i] == board[1][i] == board[2][i]:
        winner = board[0][i]
if board[0][0] == board[1][1] == board[2][2]:
    winner = board[0][0]
if board[0][2] == board[1][1] == board[2][0]:
    winner = board[0][2]
if winner == "X":
    print("Abhinav Wins")
elif winner == "O":
    print("Anjali Wins")
else:
    print("Draw")