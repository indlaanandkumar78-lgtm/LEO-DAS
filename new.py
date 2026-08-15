
from tkinter import *

root = Tk()
root.title("Whether App")
root.geometry("1000x600")

label = Label(root,text="ENTER CITY NAME :-")
label.grid(row=0,column=0)
value = Entry(root)
value.grid(row=0,column=1)

def greet():
    a = value.get()
    Label(root,text=f"The whether in {a} is").grid(row=0,column=2)

Button(root,text="S E A R C H",command=greet).grid(row=1,column=1)

label1=Label(root,text="WIND")
label1.place(x=120,y=400)

label2=Label(root,text="HUMIDITY")
label2.place(x=225,y=400)

label3=Label(root,text="TEMPERATURE")
label3.place(x=430,y=400)

label4=Label(root,text="PRESSURE")
label4.place(x=650,y=400)

root.mainloop()
