#root layout generation
from tkinter import *

root = Tk()
root.title("Team6")
root.geometry("800x600")

# Create widgets
title_label = Label(root, text="Project 1 of Team 6", font=("Monospace", 24)).grid(row=0, column=0, columnspan=2, pady=20)
name_label = Label(root, text="Enter your name", font=("Monospace", 18)).grid(row=1, column=0)
name_entry = Entry(root, font=("Monospace", 16)).grid(row=1, column=1)
password_label = Label(root, text="Enter your password", font=("Monospace", 18)).grid(row=2, column=0)
password_entry = Entry(root, font=("Monospace", 16)).grid(row=2, column=1)
submit_button = Button(root, text="Submit", font=("Monospace", 16)).grid(row=3, column=0, columnspan=2, pady=20)


root.mainloop()