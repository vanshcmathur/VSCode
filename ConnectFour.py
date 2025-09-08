from tkinter import *
from tkinter import messagebox

root = Tk()
root.title('Vansh Mathur - Connect 4')
root.iconbitmap()

def b_click(b):
    global is_red, count
    col = int(b["text"][-1]) - 1
    for row in range(5, -1, -1):
        if dots[row][col] is None:
            if is_red:
                dots[row][col] = "red"
            else:
                dots[row][col] = "yellow"
            squares[row][col].configure(bg=dots[row][col])
            is_red = not is_red
            count += 1
            reprint()
            check_winner(row, col)
            break
    else:
        messagebox.showerror("Connect 4", "This column is full")

def disable_all_buttons():
    b1.config(state=DISABLED)
    b2.config(state=DISABLED)
    b3.config(state=DISABLED)
    b4.config(state=DISABLED)
    b5.config(state=DISABLED)
    b6.config(state=DISABLED)
    b7.config(state=DISABLED)

def check_winner(row, col):
    the_color = dots[row][col]
    for c in range(4):
        if all(dots[row][c+i] == the_color for i in range(4)):
            messagebox.showinfo(the_color.upper() + " WINS!", the_color.upper() + " WINS!")
            disable_all_buttons()
            return
    for r in range(3):
        if all(dots[r+i][col] == the_color for i in range(4)):
            messagebox.showinfo(the_color.upper() + " WINS!", the_color.upper() + " WINS!")
            disable_all_buttons()
            return
    for r in range(3, 6):
        for c in range(4):
            if all(dots[r-i][c+i] == the_color for i in range(4)):
                messagebox.showinfo(the_color.upper() + " WINS!", the_color.upper() + " WINS!")
                disable_all_buttons()
                return
    for r in range(3):
        for c in range(4):
            if all(dots[r+i][c+i] == the_color for i in range(4)):
                messagebox.showinfo(the_color.upper() + " WINS!", the_color.upper() + " WINS!")
                disable_all_buttons()
                return
    if count == 42:
        messagebox.showinfo("Tie Game", "It's a Tie!")
        disable_all_buttons()
    
def reprint():
    b1.config(bg=("#ff394c" if is_red else "#ffdd33"))
    b2.config(bg=("#ff394c" if is_red else "#ffdd33"))
    b3.config(bg=("#ff394c" if is_red else "#ffdd33"))
    b4.config(bg=("#ff394c" if is_red else "#ffdd33"))
    b5.config(bg=("#ff394c" if is_red else "#ffdd33"))
    b6.config(bg=("#ff394c" if is_red else "#ffdd33"))
    b7.config(bg=("#ff394c" if is_red else "#ffdd33"))
    b1.grid(row=0, column=0)
    b2.grid(row=0, column=1)
    b3.grid(row=0, column=2)
    b4.grid(row=0, column=3)
    b5.grid(row=0, column=4)
    b6.grid(row=0, column=5)
    b7.grid(row=0, column=6)
    for i in range(6):
        for j in range(7):
            squares[i][j].itemconfig(circles[i][j], fill=(dots[i][j] if dots[i][j] != None else "white"))
            squares[i][j].config(bg="#4444ff")
            squares[i][j].grid(row = i + 1, column = j)

def reset():
    global b1, b2, b3, b4, b5, b6, b7
    global is_red, count, dots, squares, circles
    is_red = True
    count = 0

    dots = [[None for _ in range (7)]for _ in range (6)]

    b1 = Button(root,text="Click for\nCol 1",font=("Helvetica",10,"bold"), height=2, width=6,bg="SystemButtonFace",command=lambda:b_click(b1))
    b2 = Button(root,text="Click for\nCol 2",font=("Helvetica",10,"bold"), height=2, width=6,bg="SystemButtonFace",command=lambda:b_click(b2))
    b3 = Button(root,text="Click for\nCol 3",font=("Helvetica",10,"bold"), height=2, width=6,bg="SystemButtonFace",command=lambda:b_click(b3))
    b4 = Button(root,text="Click for\nCol 4",font=("Helvetica",10,"bold"), height=2, width=6,bg="SystemButtonFace",command=lambda:b_click(b4))
    b5 = Button(root,text="Click for\nCol 5",font=("Helvetica",10,"bold"), height=2, width=6,bg="SystemButtonFace",command=lambda:b_click(b5))
    b6 = Button(root,text="Click for\nCol 6",font=("Helvetica",10,"bold"), height=2, width=6,bg="SystemButtonFace",command=lambda:b_click(b6))
    b7 = Button(root,text="Click for\nCol 7",font=("Helvetica",10,"bold"), height=2, width=6,bg="SystemButtonFace",command=lambda:b_click(b7))

    squares = [[Canvas(root, width=50, height=50, bg="#4444ff") for _ in range(7)] for _ in range(6)]
    circles = [[None for _ in range(7)] for _ in range(6)]
    for i in range(6):
        for j in range(7):
            # Draw a white circle in each square
            circles[i][j] = squares[i][j].create_oval(5, 5, 48, 48, fill="white")
    reprint()

# Create menu
my_menu = Menu(root)
root.config(menu=my_menu)

# Create options menu
options_menu = Menu(my_menu, tearoff=False)
my_menu.add_cascade(label="Options", menu=options_menu)
options_menu.add_command(label="Reset Game", command=reset)

reset()

root.mainloop()