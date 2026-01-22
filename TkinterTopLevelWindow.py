from tkinter import *
root = Tk()
root.title("Top Level Window Example")
root.geometry("300x200")

def open_top_level():
    top = Toplevel(root)
    top.title("This is a Top Level Window")
    top.geometry("250x150")

button = Button(root, text="Open Top Level Window", command=open_top_level)
button.pack(pady=50)


root.mainloop()
