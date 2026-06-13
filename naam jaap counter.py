#Naam Jaap Counter

from tkinter import *

count = 0

def add():
    global count
    count += 1
    label.config(text=count)

def reset():
    global count
    count = 0
    label.config(text=count)

root = Tk()
root.title("Naam Jaap Counter")

label = Label(root, text="0", font=("Arial", 40))
label.pack(pady=20)

Button(root, text="+1 Jaap", command=add).pack(pady=10)
Button(root, text="Reset", command=reset).pack()

root.mainloop()

