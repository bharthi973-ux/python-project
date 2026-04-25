from tkinter import *
from tkinter import messagebox
import sqlite3

def getbal():
    acno = e1.get()

    try:
        con = sqlite3.connect("cat.db")
        cur = con.cursor()

        q1 = "select balance from account where acno=?"
        t1 = (acno,)
        cur.execute(q1, t1)
        row = cur.fetchone()
        bal = row[0]

        messagebox.showinfo("Balance", "Your Balance is: "+str(bal))
    except sqlite3.Error as err:
        print(err)

    finally:
        con.close()


def getbalance():
    global e1

    win = Tk()
    win.geometry("900x600")

    Label(win, text="Acno", font=("Arial", 25)).place(x=100, y=100)
    e1 = Entry(win, font=("Arial", 25), width=15)
    e1.place(x=380, y=100)

    Button(win, text="OK", font=("Arial", 25), command=getbal).place(x=300, y=200)
