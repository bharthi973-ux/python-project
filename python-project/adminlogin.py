from tkinter import *
from tkinter import messagebox
from menu import *
import sqlite3


def loginpage():
    un=e1.get()
    pw=e2.get()

    try:
        con=sqlite3.connect("cat.db")
        cur=con.cursor()
        query="select * from adminlogin"
        cur.execute(query)
        row=cur.fetchone()
        if(un==row[0] and pw==row[1]):
            r=messagebox.showinfo("Login", "Login Successfully")
            if(r=='ok'):
                menudetails()
        else:
            messagebox.showinfo("Failed", "Login Failed,Try Again!")

    except sqlite3.Error as err:
        print(err)

    finally:
        con.close()

def login():
    win=Tk()
    win.geometry("900x600")
    global e1, e2

    Label(win, text="Username", font=("Arial",25)).place(x=100, y=100)
    e1=Entry(win, font=("Aerial",25))
    e1.place(x=300, y=100)

    Label(win, text="paswword", font=("Aerial",25)).place(x=100, y=200)
    e2=Entry(win, font=("Aerial",25))
    e2.place(x=300, y=200)

    Button(win, text="login", font=("Aerial",25),command=loginpage).place(x=200, y=300)

login()
