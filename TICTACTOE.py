import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")

player = "O"
buttons = [[None for _ in range(3)] for _ in range(3)]

# 🏆 Score variables
score_x = 0
score_o = 0

# 🏆 Score label
score_label = tk.Label(root, text="X: 0   O: 0", font=("Arial", 16))
score_label.grid(row=0, column=0, columnspan=3)

# ✅ Reset Game
def reset_game():
    global player
    player = "O"
    for i in range(3):
        for j in range(3):
            buttons[i][j]["text"] = ""
            buttons[i][j]["fg"] = "black"
            buttons[i][j]["bg"] = "SystemButtonFace"

# 🏆 Update Score
def update_score():
    score_label.config(text=f"X: {score_x}   O: {score_o}")

# 🎨 Highlight
def highlight(cells):
    for r, c in cells:
        buttons[r][c]["bg"] = "lightgreen"

# ✅ Check Winner
def check_winner():
    # Rows
    for i in range(3):
        if buttons[i][0]["text"] == buttons[i][1]["text"] == buttons[i][2]["text"] != "":
            highlight([(i,0),(i,1),(i,2)])
            return True

    # Columns
    for i in range(3):
        if buttons[0][i]["text"] == buttons[1][i]["text"] == buttons[2][i]["text"] != "":
            highlight([(0,i),(1,i),(2,i)])
            return True

    # Diagonals
    if buttons[0][0]["text"] == buttons[1][1]["text"] == buttons[2][2]["text"] != "":
        highlight([(0,0),(1,1),(2,2)])
        return True

    if buttons[0][2]["text"] == buttons[1][1]["text"] == buttons[2][0]["text"] != "":
        highlight([(0,2),(1,1),(2,0)])
        return True

    return False

# 🟡 Draw Detection
def check_draw():
    for i in range(3):
        for j in range(3):
            if buttons[i][j]["text"] == "":
                return False
    return True

# ✅ Button Click
def on_click(r, c):
    global player, score_x, score_o

    if buttons[r][c]["text"] != "":
        return

    buttons[r][c]["text"] = player

    # 🎨 Colors
    if player == "X":
        buttons[r][c]["fg"] = "orange"
    else:
        buttons[r][c]["fg"] = "blue"

    # 🏆 Check win
    if check_winner():
        if player == "X":
            score_x += 1
        else:
            score_o += 1

        update_score()
        messagebox.showinfo("Game Over", f"Player {player} wins!")
        reset_game()
        return

    # 🟡 Check draw
    if check_draw():
        messagebox.showinfo("Game Over", "It's a Draw!")
        reset_game()
        return

    # 🔁 Switch player
    player = "X" if player == "O" else "O"

# Create Grid
for i in range(3):
    for j in range(3):
        btn = tk.Button(root, text="", font=("Arial", 24), width=5, height=2,
                        command=lambda r=i, c=j: on_click(r, c))
        btn.grid(row=i+1, column=j)
        buttons[i][j] = btn

# 🔄 Restart Button
restart_btn = tk.Button(root, text="Restart Game", font=("Arial", 14), command=reset_game)
restart_btn.grid(row=4, column=0, columnspan=3, sticky="nsew")

root.mainloop()
