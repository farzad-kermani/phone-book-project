# =============== IMPORTS ===============
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import sqlite3
from sqlite3 import Error

# =============== SETTINGS and GLOBAL VARIABLES ===============

try:
    connection = sqlite3.connect("PhonebookDB.db")
except Error as e:
    print(f"The error '{e}' occurred")
cursor = connection.cursor()

contacts = []
counter = 0
newRec = False
editRec = False


# =============== MAIN FUNCTION ===============

def Contacts(win):
    winContacts = Toplevel(win)
    winContacts.geometry("400x250")
    winContacts.title("Contacts Page")
    winContacts.resizable(0, 0)
    winContacts.iconbitmap('applogo.ico')
    # winContacts.attributes('-topmost', True)

    pid = StringVar(winContacts)
    name = StringVar(winContacts)
    lastname = StringVar(winContacts)
    tel = StringVar(winContacts)
    cell = StringVar(winContacts)
    addr = StringVar(winContacts)
    searchstr = StringVar(winContacts)

    # =============== INTERNAL FUNCTIONS ===============
    def fetch_data(sql):
        global contacts
        try:
            cursor.execute(sql)
            contacts = cursor.fetchall()
        except Error as e:
            print(f"The error '{e}' occurred")

    def show_data(sql="select * from tblPhonebook"):
        fetch_data(sql)
        global contacts
        global counter
        # print(contacts)
        if contacts == []:
            return
        pid.set(str(contacts[counter][0]))
        name.set(contacts[counter][1])
        lastname.set(contacts[counter][2])
        tel.set(contacts[counter][3])
        cell.set(contacts[counter][4])
        addr.set(contacts[counter][5])

    def new():
        global newRec
        newRec = True
        pid.set('')
        name.set('')
        lastname.set('')
        addr.set('')
        tel.set('')
        cell.set('')

        entryName.config(state='normal')
        entryLastName.config(state='normal')
        entrytell.config(state='normal')
        entrycell.config(state='normal')
        entryAddr.config(state='normal')

    def edit():
        global editRec
        editRec = True
        entryName.config(state='normal')
        entryLastName.config(state='normal')
        entrytell.config(state='normal')
        entrycell.config(state='normal')
        entryAddr.config(state='normal')

    def delete():
        ans = messagebox.askyesno(
            'Delete Confirmation', 'Are you sure you want to delete this record?')
        if ans == False:
            return
        sql = f"delete from tblPhonebook where PID={pid.get()}"
        try:
            cursor.execute(sql)
            connection.commit()
            messagebox.showinfo(
                'Delete', 'One record has been deleted successfully')
        except Error as e:
            print(f"The error '{e}' occurred")
            connection.rollback()
        show_data()

    def submit():
        global newRec
        global editRec
        if lastname.get() == '' or tel.get() == '' or cell.get() == '':
            messagebox.showerror(
                'Error', 'Last Name, Phone Number and Cell Number must be filled')
            return
        if newRec:
            sql = f"""insert into tblPhonebook (pname,plastname,tell,cell,addr) values
              ( '{name.get()}', '{lastname.get()}' , '{tel.get()}','{cell.get()}' ,'{addr.get()}') """
            newRec = False
        elif editRec:
            sql = f"""update tblPhonebook set pname='{name.get()}' , plastname='{lastname.get()}',
              tell='{tel.get()}', cell='{cell.get()}' , addr='{addr.get()}' 
              where PID= {pid.get()}"""
            editRec = False
        else:
            return
        try:
            cursor.execute(sql)
            connection.commit()
        except Error as e:
            print(f"The error '{e}' occurred")
            connection.rollback()
        show_data()
        entryName.config(state='disable')
        entryLastName.config(state='disable')
        entrytell.config(state='disable')
        entrycell.config(state='disable')
        entryAddr.config(state='disable')

    def cancel():
        show_data()
        entryName.config(state='disable')
        entryLastName.config(state='disable')
        entrytell.config(state='disable')
        entrycell.config(state='disable')
        entryAddr.config(state='disable')

    def next_rec():
        global counter
        if counter == len(contacts)-1:
            return
        counter += 1
        show_data()

    def prev_rec():
        global counter
        if counter == 0:
            return
        counter -= 1
        show_data()

    def first_rec():
        global counter
        counter = 0
        show_data()

    def last_rec():
        global counter
        counter = len(contacts)-1
        show_data()

    def search():
        global counter
        choice = menuvalue.get()
        string = searchstr.get()
        if string == '':
            return
        if choice == 'ID':
            sql = f"select * from tblPhonebook where PID={string}"
        elif choice == 'Last Name':
            sql = f"select * from tblPhonebook where plastname like '%{string}%'"
        else:
            sql = f"select * from tblPhonebook where tell like '%{string}%'"
        counter = 0
        show_data(sql)

    # =============== CONTACTS DESIGN ===============

    lbfr1 = LabelFrame(winContacts, width=250,
                       height=190, text='Contacts Information')
    lbfr1.place(x=10, y=10)

    lbID = Label(lbfr1, text="ID:")
    lbID.place(x=5, y=10)
    entryID = ttk.Entry(lbfr1, width=20, textvariable=pid, state='disable')
    entryID.place(x=110, y=10)
    lbName = Label(lbfr1, text="Name:")
    lbName.place(x=5, y=35)
    entryName = ttk.Entry(lbfr1, width=20, textvariable=name, state='disable')
    entryName.place(x=110, y=35)
    lbLastName = Label(lbfr1, text="*Last Name:")
    lbLastName.place(x=5, y=60)
    entryLastName = ttk.Entry(
        lbfr1, width=20, textvariable=lastname, state='disable')
    entryLastName.place(x=110, y=60)
    lbtell = Label(lbfr1, text="*Phone Number:")
    lbtell.place(x=5, y=85)
    entrytell = ttk.Entry(lbfr1, width=20, textvariable=tel, state='disable')
    entrytell.place(x=110, y=85)
    lbcell = Label(lbfr1, text="*Cell Number:")
    lbcell.place(x=5, y=110)
    entrycell = ttk.Entry(lbfr1, width=20, textvariable=cell, state='disable')
    entrycell.place(x=110, y=110)
    lbAddr = Label(lbfr1, text="Address:")
    lbAddr.place(x=5, y=135)
    entryAddr = ttk.Entry(
        lbfr1, width=20, textvariable=addr, state='disable')
    entryAddr.place(x=110, y=135)

    fr2 = Frame(winContacts, width=100, height=240)
    fr2.place(x=270, y=10)
    btnnew = ttk.Button(fr2, width=15, text='New', command=new)
    btnnew.pack(padx=5, pady=1)
    btnedit = ttk.Button(fr2, width=15, text='Edit', command=edit)
    btnedit.pack(padx=5, pady=1)
    btndel = ttk.Button(fr2, width=15, text='Delete', command=delete)
    btndel.pack(padx=5, pady=1)
    btnsubmit = ttk.Button(fr2, width=15, text='Submit', command=submit)
    btnsubmit.pack(padx=5, pady=1)
    btncancel = ttk.Button(fr2, width=15, text='Cancel', command=cancel)
    btncancel.pack(padx=5, pady=1)

    lbchoose = Label(fr2, text='Serach By:')
    lbchoose.pack(padx=5, pady=3)
    menuvalue = StringVar(fr2)
    searchlist = ['ID', 'Last Name', 'Phone No']
    menuchoose = ttk.OptionMenu(
        fr2, menuvalue, searchlist[1], * searchlist)
    menuchoose.pack(padx=5)
    entrySearch = ttk.Entry(fr2, width=15, textvariable=searchstr)
    entrySearch.pack(padx=5, pady=1)
    btnSearch = ttk.Button(fr2, width=15, text='Search', command=search)
    btnSearch.pack(padx=5, pady=1)

    fr3 = Frame(winContacts, width=250, height=50)
    fr3.place(x=10, y=200)
    btnfirst = ttk.Button(fr3, width=7, text='First', command=first_rec)
    btnfirst.pack(padx=5, pady=10, side='left')
    btnprev = ttk.Button(fr3, width=7, text='Prev', command=prev_rec)
    btnprev.pack(padx=5, pady=10, side='left')
    btnnext = ttk.Button(fr3, width=7, text='Next', command=next_rec)
    btnnext.pack(padx=5, pady=10, side='left')
    btnlast = ttk.Button(fr3, width=7, text='Last', command=last_rec)
    btnlast.pack(padx=5, pady=10, side='left')

    # =============== RUN ===============

    show_data()
    winContacts.mainloop()
    connection.close()
