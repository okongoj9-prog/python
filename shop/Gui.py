
import tkinter as tk

window = tk.Tk()

window.title("My First GUI")
window.geometry("400x300")

def clicked():
    button.config(text="Clicked")

button = tk.Button(text="Click Me", command=clicked)
button.pack()

window.mainloop()