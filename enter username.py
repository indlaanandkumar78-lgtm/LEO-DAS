
from tkinter import *

root = Tk()

root.title("leo das")
root.geometry("1200x800")


label = Label(root,text="ENTER YOUR NAME")
label.grid(row=0,column=0)
value = Entry(root)
value.grid(row=0,column=1)

def greet():
    a = value.get()
    Label(root,text=f"hello {a}").grid(row=2,column=0)

Button(root,text="click me",command=greet).grid(row=1,column=1)

root.mainloop() 