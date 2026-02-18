import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("Tic Tac Toe")

current_player = "X"
buttons = []

def check_winner():
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for condition in win_conditions:
        if buttons[condition[0]]["text"] == buttons[condition[1]]["text"] == buttons[condition[2]]["text"] != "":
            return True
    return False

def button_click(index):
    global current_player
    
    if buttons[index]["text"] == "":
        buttons[index]["text"] = current_player
        
        if check_winner():
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            window.quit()
        else:
            current_player = "O" if current_player == "X" else "X"

for i in range(9):
    button = tk.Button(window, text="", width=10, height=3,
                       command=lambda i=i: button_click(i))
    button.grid(row=i//3, column=i%3)
    buttons.append(button)

window.mainloop()
