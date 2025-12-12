import tkinter as tk
from tkinter import ttk
window=tk.Tk()
window.title("Calculator")
val=tk.StringVar()
entry=ttk.Entry(window,textvariable=val,font=("Arial",20,"bold"))
entry.grid(row=0,column=0,columnspan=3)
val1=0
val2=0
symbol=''
def calc():
    global val1,val2,symbol
    val2=int(entry.get())
    val3=0
    if symbol=="+":
        val3=val1+val2
    elif symbol=="-":
        val3=val1-val2
    elif symbol=="X":
        val3=val1*val2
    elif symbol=="/":
        val3=val1/val2
    entry.delete('0','end')
    entry.insert('0',str(val3))
def capture_symbol(v):
    global val1,symbol
    val1=int(entry.get())
    symbol=v
    entry.delete('0','end')
def capture_num(v):
    x=entry.get()
    entry.delete('0','end')
    entry.insert('0',x+str(v))
b1=ttk.Button(text="1",command=lambda:capture_num(1))
b1.grid(row=1,column=0,padx=3,pady=3)
b2=ttk.Button(text="2",command=lambda:capture_num(2))
b2.grid(row=1,column=1,padx=3,pady=3)
b3=ttk.Button(text="3",command=lambda:capture_num(3))
b3.grid(row=1,column=2,padx=3,pady=3)
b4=ttk.Button(text="4",command=lambda:capture_num(4))
b4.grid(row=2,column=0,padx=3,pady=3)
b5=ttk.Button(text="5",command=lambda:capture_num(5))
b5.grid(row=2,column=1,padx=3,pady=3)
b6=ttk.Button(text="6",command=lambda:capture_num(6))
b6.grid(row=2,column=2,padx=3,pady=3)
b7=ttk.Button(text="7",command=lambda:capture_num(7))
b7.grid(row=3,column=0,padx=3,pady=3)
b8=ttk.Button(text="8",command=lambda:capture_num(8))
b8.grid(row=3,column=1,padx=3,pady=3)
b9=ttk.Button(text="9",command=lambda:capture_num(9))
b9.grid(row=3,column=2,padx=3,pady=3)
b10=ttk.Button(text="0",command=lambda:capture_num(0))
b10.grid(row=4,column=0,padx=3,pady=3)
b11=ttk.Button(text="=",command=calc)
b11.grid(row=4,column=1,padx=3,pady=3)
b12=ttk.Button(text="+",command=lambda:capture_symbol("+"))
b12.grid(row=4,column=2,padx=3,pady=3)
b13=ttk.Button(text="-",command=lambda:capture_symbol("-"))
b13.grid(row=5,column=0,padx=3,pady=3)
b14=ttk.Button(text="X",command=lambda:capture_symbol("X"))
b14.grid(row=5,column=1,padx=3,pady=3)
b15=ttk.Button(text="/",command=lambda:capture_symbol("/"))
b15.grid(row=5,column=2,padx=3,pady=3)
window.mainloop()