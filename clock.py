import tkinter as tk
from time import strftime

# Creat window
root = tk.Tk()
root.title("Digital Clock")
root.geometry("400x150")
root.resizable(False, False)

# Function to update time
def time():
    current_time = strftime("%H:%M:%S %p\n%d-%m-%Y")
    label.config(text=current_time)
    label.after(1000, time)

# Lable for clock
label = tk.Label(
    root,
    font=("Calibri", 40, "bold"),
    background="black",
    foreground="cyan"
)

label.pack(anchor="center")

time() # call function
root.mainloop()
