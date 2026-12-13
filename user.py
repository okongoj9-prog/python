import tkinter as tk

window = tk.Tk()
window.title("User Input")
window.geometry("400x300")

def show_text():
    name = entry.get()
    label.config(text=f"Hello, {name}!")

entry = tk.Entry(window)
entry.pack()

button = tk.Button(window, text="Greet Me", command=show_text,)
#button.color("blue")
button.pack()

label = tk.Label(window, text="")
label.pack()

window.mainloop()