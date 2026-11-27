# 1) GUI for Basic Mathematical Operations

from tkinter import *

root = Tk()
root.title("Calculator")
root.geometry("300x300")

def calculate(op):
    a = float(e1.get())
    b = float(e2.get())

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        result = a / b

    Label(root, text="Result: " + str(result)).pack()

Label(root, text="First Number").pack()
e1 = Entry(root)
e1.pack()

Label(root, text="Second Number").pack()
e2 = Entry(root)
e2.pack()

Button(root, text="Add", command=lambda: calculate("+")).pack()
Button(root, text="Subtract", command=lambda: calculate("-")).pack()
Button(root, text="Multiply", command=lambda: calculate("*")).pack()
Button(root, text="Divide", command=lambda: calculate("/")).pack()

root.mainloop()


# 2) Write a Python script to read CSV data file and visualize
# data in charts by using GUI.

import tkinter as tk
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

root = tk.Tk()
root.title("CSV Data Visualization")
root.geometry("600x500")

def show_chart():
    df = pd.read_csv("data.csv")

    fig, ax = plt.subplots()
    df.plot(kind="bar", ax=ax)

    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.draw()
    canvas.get_tk_widget().pack()

Button(root, text="Show Chart", command=show_chart).pack()

root.mainloop()


# 3) Write a Python script to Create Login Form using GUI.

from tkinter import *

root = Tk()
root.title("Login Form")
root.geometry("300x250")

def login():
    if username.get() == "admin" and password.get() == "1234":
        Label(root, text="Login Successful").pack()
    else:
        Label(root, text="Invalid Login").pack()

Label(root, text="Username").pack()
username = Entry(root)
username.pack()

Label(root, text="Password").pack()
password = Entry(root, show="*")
password.pack()

Button(root, text="Login", command=login).pack()

root.mainloop()


# 4) Write a Python script to Create Registration Form using GUI.

from tkinter import *

root = Tk()
root.title("Registration Form")
root.geometry("300x300")

def register():
    Label(root, text="Registration Successful").pack()

Label(root, text="Name").pack()
name = Entry(root)
name.pack()

Label(root, text="Email").pack()
email = Entry(root)
email.pack()

Label(root, text="Password").pack()
password = Entry(root, show="*")
password.pack()

Button(root, text="Register", command=register).pack()

root.mainloop()


# 5) Write a Python script to read student marks from CSV file,
# analyze the information and display results using GUI.

import tkinter as tk
import pandas as pd

root = tk.Tk()
root.title("Student Marks Analysis")
root.geometry("400x300")

def analyze():
    df = pd.read_csv("students.csv")

    avg = df["Marks"].mean()
    high = df["Marks"].max()
    low = df["Marks"].min()

    result = "Average Marks: " + str(avg)
    result += "\nHighest Marks: " + str(high)
    result += "\nLowest Marks: " + str(low)

    Label(root, text=result).pack()

Button(root, text="Analyze Marks", command=analyze).pack()

root.mainloop()


# 6) Write a Python script to demonstrate Menu and Progress Bar
# controls of GUI.

from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Menu and Progress Bar")
root.geometry("400x300")

def start():
    progress["value"] = 0
    for i in range(100):
        progress["value"] = i + 1
        root.update_idletasks()

menu = Menu(root)
root.config(menu=menu)

file = Menu(menu, tearoff=0)
menu.add_cascade(label="File", menu=file)
file.add_command(label="New")
file.add_command(label="Open")
file.add_command(label="Exit", command=root.destroy)

progress = ttk.Progressbar(root, length=250, maximum=100)
progress.pack(pady=30)

Button(root, text="Start Progress", command=start).pack()

root.mainloop()