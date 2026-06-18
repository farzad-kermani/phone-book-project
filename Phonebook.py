# =============== IMPORTS ===============
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import sqlite3
from sqlite3 import Error
import ContactsPage

# =============== FUNCTIONS ===============


def ShowContacts(e=None):
    try:
        connection = sqlite3.connect("PhonebookDB.db")
    except Error as e:
        print(f"The error '{e}' occurred")

    cursor = connection.cursor()
    sql = "select * from tblLogin"
    try:
        cursor.execute(sql)
        result = cursor.fetchall()
        usernames = []
        passwords = []
        for row in result:
            usernames.append(row[1])
            passwords.append(row[2])
    except Error as e:
        print(f"The error '{e}' occurred")

    if entryUsername.get() in usernames and entryPassword.get() in passwords:
        ContactsPage.Contacts(win)
    else:
        messagebox.showerror("ERROR", "Wrong username or password!")
    connection.close()


def SignupPage(e):
    messagebox.showinfo('Oops', 'you cannot sign up yet....')


def HelpPage():
    messagebox.showinfo(
        'Help', 'Please send me an email, if you need help (zjavid8@gmail.com)')


# =============== MAIN DESIGN ===============

win = Tk()
win.resizable(False, False)
win.title('Phonebook')
win.geometry('400x290')
win.iconbitmap('applogo.ico')
win.bind('<Return>', ShowContacts)

menubar = Menu(win)
file = Menu(menubar, tearoff=0)
file.add_command(label='Login', command=ShowContacts)
file.add_command(label='Sign up', command=lambda e=None: SignupPage(e))
file.add_separator()
file.add_command(label='Exit', command=win.destroy)
menubar.add_cascade(label="File", menu=file)

help1 = Menu(menubar, tearoff=0)
help1.add_command(label='Help', command=HelpPage)
help1.add_command(label='About', command=lambda: messagebox.showinfo(
    "AboutPhonebook", "This is a Phone Book Application made by Zeynab Javid, Version 1.0"))
menubar.add_cascade(label="Help", menu=help1)
win.config(menu=menubar)

pic = PhotoImage(file='user-login.png')
lbWelcome = ttk.Label(win, text="Welcome to Phonebook", foreground="blue", image=pic,
                      font=('Caveat', 14), compound='top')
lbWelcome.place(x=130, y=10)
lbUsername = ttk.Label(win, text="Username:")
lbUsername.place(x=70, y=150)
entryUsername = ttk.Entry(win, width=30)
entryUsername.place(x=140, y=150)
entryUsername.focus_set()
lbPassword = ttk.Label(win, text="Password:")
lbPassword.place(x=70, y=180)
entryPassword = ttk.Entry(win, width=30, show="*")
entryPassword.place(x=140, y=180)
btnLogin = ttk.Button(win, text="Login", command=ShowContacts)
btnLogin.place(x=170, y=210)
lbSignup = ttk.Label(win, text="New User? Sign Up",
                     foreground="blue", font=('Cambria', 10, 'italic'))
lbSignup.bind('<Button-1>', SignupPage)
lbSignup.place(x=158, y=240)

# =============== RUN ===============

win.mainloop()
