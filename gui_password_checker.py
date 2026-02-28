import tkinter as tk
from tkinter import ttk
import re

# Password Strength Function
def check_strength(event=None):

    password = entry.get()
    score = 0

    # Length
    if len(password) >= 8:
        score += 20

    if len(password) >= 12:
        score += 20

    # Uppercase
    if re.search("[A-Z]", password):
        score += 15

    # Lowercase
    if re.search("[a-z]", password):
        score += 15

    # Numbers
    if re.search("[0-9]", password):
        score += 15

    # Special Characters
    if re.search("[@#$%^&*!]", password):
        score += 15


    # Update Progress Bar
    progress['value'] = score

    # Strength Label + Colors
    if score < 40:
        result.config(text="Weak Password", fg="red")

    elif score < 70:
        result.config(text="Medium Password", fg="orange")

    else:
        result.config(text="Strong Password", fg="green")


# Window
root = tk.Tk()
root.title("Advanced Password Checker")
root.geometry("400x300")

title = tk.Label(root,text="PASSWORD CHECKER",
font=("Arial",16))
title.pack(pady=10)


# Password Entry
entry = tk.Entry(root,width=30,show="*",
font=("Arial",12))
entry.pack(pady=10)

entry.bind("<KeyRelease>", check_strength)


# Progress Bar
progress = ttk.Progressbar(root,
length=300,
maximum=100)

progress.pack(pady=20)


# Result Label
result = tk.Label(root,
text="Enter Password",
font=("Arial",12))

result.pack(pady=10)


root.mainloop()
