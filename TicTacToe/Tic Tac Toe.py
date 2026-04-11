import tkinter as tk
import math

board = [" " for _ in range(9)]
buttons = []

def check_winner(player):
    win_conditions = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False

def is_draw():
    return " " not in board

def minimax(is_maximizing):
    if check_winner("O"):
        return 1
    if check_winner("X"):
        return -1
    if is_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score

def ai_move():
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    make_move(move, "O")

def make_move(index, player):
    if board[index] == " ":
        board[index] = player
        buttons[index].config(text=player)

        if check_winner(player):
            status_label.config(text=f"{player} Wins! 🎉")
            disable_buttons()
            return
        elif is_draw():
            status_label.config(text="It's a Draw!")
            return

        if player == "X":
            root.after(500, ai_move)

def disable_buttons():
    for btn in buttons:
        btn.config(state="disabled")

def reset_game():
    global board
    board = [" " for _ in range(9)]
    status_label.config(text="Your Turn (X)")
    for btn in buttons:
        btn.config(text="", state="normal")

root = tk.Tk()
root.title("Tic-Tac-Toe AI")
root.geometry("300x400")
root.config(bg="#1e1e2f")

tk.Label(root, text="Tic-Tac-Toe AI",
         font=("Arial", 16, "bold"),
         bg="#1e1e2f", fg="white").pack(pady=10)

status_label = tk.Label(root, text="Your Turn (X)",
                        font=("Arial", 12),
                        bg="#1e1e2f", fg="#00ffcc")
status_label.pack()

frame = tk.Frame(root, bg="#1e1e2f")
frame.pack()

for i in range(9):
    btn = tk.Button(frame, text="",
                    font=("Arial", 20),
                    width=5, height=2,
                    bg="#2c2c3e", fg="white",
                    command=lambda i=i: make_move(i, "X"))
    btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    buttons.append(btn)

tk.Button(root, text="Restart",
          command=reset_game,
          bg="#00ffcc", fg="black",
          font=("Arial", 10, "bold")).pack(pady=10)

root.mainloop()