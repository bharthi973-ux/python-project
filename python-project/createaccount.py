from tkinter import *
from tkinter import messagebox
import sqlite3

def create_acct():
    acno = e1.get()
    acname = e2.get()
    actype = e3.get()
    balance = e4.get()

    try:
        con = sqlite3.connect("cat.db")
        cur = con.cursor()

        query = "INSERT INTO account VALUES (?, ?, ?, ?)"
        tup = (acno, acname, actype, balance)
        cur.execute(query, tup)

        query1 = "INSERT INTO transactions VALUES (?, ?, ?, ?, ?)"
        tup1 = (acno, acname, balance, 0, balance)
        cur.execute(query1, tup1)

        con.commit()
        messagebox.showinfo("Success", "Account Created Successfully")

    except sqlite3.Error as err:
        print(err)

    finally:
        con.close()

def create():
    win = Tk()
    win.geometry("900x600")
    global e1, e2, e3, e4

    Label(win, text="Acno", font=("Arial", 25)).place(x=100, y=100)
    e1 = Entry(win, font=("Arial", 25))
    e1.place(x=300, y=100)

    Label(win, text="Acname", font=("Arial", 25)).place(x=100, y=200)
    e2 = Entry(win, font=("Arial", 25))
    e2.place(x=300, y=200)

    Label(win, text="Actype", font=("Arial", 25)).place(x=100, y=300)
    e3 = Entry(win, font=("Arial", 25))
    e3.place(x=300, y=300)

    Label(win, text="Balance", font=("Arial", 25)).place(x=100, y=400)
    e4 = Entry(win, font=("Arial", 25))
    e4.place(x=300, y=400)

    Button(win, text="Create Account", font=("Arial", 20), command=create_acct).place(x=300, y=500)
    win.mainloop()


