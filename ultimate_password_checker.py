import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
import re
import random
import string


# Password Strength Check
def check_strength(event=None):

    password = entry.get()
    score = 0

    if len(password) >= 8:
        score += 20

    if len(password) >= 12:
        score += 20

    if re.search("[A-Z]", password):
        score += 15

    if re.search("[a-z]", password):
        score += 15

    if re.search("[0-9]", password):
        score += 15

    if re.search("[@#$%^&*!]", password):
        score += 15


    progress['value'] = score


    if score < 40:
        result.config(text="Weak Password", fg="red")

    elif score < 70:
        result.config(text="Medium Password", fg="orange")

    else:
        result.config(text="Strong Password", fg="green")



# Show/Hide Password
def toggle_password():

    if entry.cget('show') == "*":
        entry.config(show="")
    else:
        entry.config(show="*")



# Generate Password
def generate_password():

    chars = string.ascii_letters + string.digits + "@#$%^&*!"

    password = ''.join(random.choice(chars) for i in range(12))

    entry.delete(0, tk.END)

    entry.insert(0,password)

    check_strength()



# Save Report
def save_report():

    password = entry.get()

    file = filedialog.asksaveasfilename(
        defaultextension=".txt"
    )

    if file:

        f=open(file,"w")

        f.write("Password: "+password+"\n")

        f.write("Strength: "+result.cget("text"))

        f.close()



# Window
root = tk.Tk()

root.title("Ultimate Password Checker")

root.geometry("450x400")

root.configure(bg="black")


title = tk.Label(
root,
text="CYBER PASSWORD CHECKER",
fg="lime",
bg="black",
font=("Courier",16))

title.pack(pady=10)



entry = tk.Entry(
root,
width=30,
show="*",
bg="black",
fg="lime",
insertbackground="lime",
font=("Courier",12))

entry.pack(pady=10)

entry.bind("<KeyRelease>",check_strength)



progress = ttk.Progressbar(
root,
length=300,
maximum=100)

progress.pack(pady=20)



result = tk.Label(
root,
text="Enter Password",
fg="lime",
bg="black",
font=("Courier",12))

result.pack(pady=10)



# Buttons
btn1 = tk.Button(
root,
text="Show / Hide Password",
command=toggle_password)

btn1.pack(pady=5)



btn2 = tk.Button(
root,
text="Generate Strong Password",
command=generate_password)

btn2.pack(pady=5)



btn3 = tk.Button(
root,
text="Save Report",
command=save_report)

btn3.pack(pady=5)



root.mainloop()
