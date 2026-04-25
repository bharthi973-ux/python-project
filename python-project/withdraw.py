from tkinter import *
from tkinter import messagebox
import sqlite3

def withdraw1():
    acno = e1.get()
    amount = float(e2.get())

    try:
        con = sqlite3.connect("cat.db")
        cur = con.cursor()

        q1 = "select acname, balance from account where acno=?"
        t1 = (acno,)
        cur.execute(q1, t1)
        row = cur.fetchone()
        acname = row[0]
        bal = row[1]

        q2 = "update account set balance = balance-? where acno=?"
        t2 = (amount, acno)
        cur.execute(q2, t2)

        q3 = "insert into transactions VALUES (?, ?, ?, ?, ?)"
        t3 = (acno, acname, 0.0, amount, bal - amount)
        cur.execute(q3, t3)

        con.commit()
        messagebox.showinfo("Withdraw", "Withdraw Successfully")

    except sqlite3.Error as err:
        print(err)

    finally:
        con.close()


def withdraw():
    global e1, e2

    win = Tk()
    win.geometry("900x600")

    Label(win, text="Acno", font=("Arial", 25)).place(x=100, y=100)
    e1 = Entry(win, font=("Arial", 25), width=15)
    e1.place(x=380, y=100)

    Label(win, text="Deposit", font=("Arial", 25)).place(x=100, y=200)
    e2 = Entry(win, font=("Arial", 25), width=15)
    e2.place(x=380, y=200)

    Button(win, text="OK", font=("Arial", 25), command=withdraw1).place(x=300, y=300)

