from tkinter import *
from createaccount import *
from viewbalance import *
from deposit import *
from withdraw import *
def menudetails():
    win = Tk()
    win.geometry("900x600")

    Button(win, text="Create Account", font=("Arial", 25), width=20, command=create).place(x=300, y=100)

    Button(win, text="View Balance", font=("Arial", 25), width=20,command=getbalance).place(x=300, y=200)

    Button(win, text="Deposit", font=("Arial", 25), width=20,command=deposit).place(x=300, y=300)

    Button(win, text="Withdraw", font=("Arial", 25), width=20,command=withdraw).place(x=300, y=400)

