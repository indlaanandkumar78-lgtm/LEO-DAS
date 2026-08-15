
from tkinter import *

root = Tk()

root.title("leo das")
root.geometry("1200x800")


label = Label(root,text="ENTER YOUR NAME").pack(pady = 20)
entry = Entry(root).pack(20)
label = Label(root,text="ENTER PASSWORD").pack(pady=20)
entry = Entry(root).pack(20)

root.mainloop() 
