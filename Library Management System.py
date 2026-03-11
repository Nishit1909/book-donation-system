
import tkinter as tk
import mysql.connector
from tkinter import *
from tkinter import messagebox

ids = []
mail = []
name = []
ph = []
password = []

db = mysql.connector.connect(host="localhost", user='root', password="your_mysql_password", db="database_school")
cursor = db.cursor()

cursor.execute("select * from user")

id_name = tk.Tk()

# fetching all the mail id's and its details
mail_id = cursor.fetchall()
for i in mail_id:
    ids.append(i)

for m in ids:
    mail.append(m[4])
    name.append(m[1])
    password.append(m[5])
    ph.append(m[2])


# confirming user loging and storing user data
def get_val(eml, pw):
    global g, x
    e = eml.get()
    p = pw.get()

    if e in mail:
        x = e
        g = mail.index(e)

        if password[g] == p:
            option()
        else:
            messagebox.showinfo("info", "INCORRECT PASSWORD")
            id_name.deiconify()
    else:
        messagebox.showinfo("info", "EMAIL  NOT FOUND")
        id_name.deiconify()


def option():
    global dnto
    dnto = tk.Tk()
    dnto.geometry("340x350")
    dnto.title("OPTIONS")

    donate = tk.Button(dnto, text="DONATOR ", bg='cyan', command=lambda: [dnto.withdraw(), donat()])
    donate.place(x=80, y=50, width=120)

    request = tk.Button(dnto, text="REQUESTOR ", bg='cyan', command=lambda: [dnto.withdraw(), requst()])
    request.place(x=80, y=100, width=120)

    log_out = tk.Button(dnto, text="LOG OUT ", bg='cyan', command=lambda: [dnto.destroy(), id_name.deiconify()])
    log_out.place(x=250, y=290, width=80)

    dnto.mainloop()

    cursor.execute("SELECT * FROM request")
    r = cursor.fetchall()
    for i in r:
        if i not in req:
            req.append(i)


def donat():
    global dnt
    dnt = tk.Tk()
    dnt.geometry("340x350")
    dnt.title("OPTIONS")

    donate = tk.Button(dnt, text="MY DONATION", bg='cyan', command=lambda: [dnt.withdraw(), my_don()])
    donate.place(x=80, y=50, width=120)

    request = tk.Button(dnt, text="REQUEST LIST ", bg='cyan', command=lambda: [dnt.withdraw(), requst_lst()])
    request.place(x=80, y=100, width=120)

    back = tk.Button(dnt, text="BACK ", bg='cyan', command=lambda: [dnt.destroy(), dnto.deiconify()])
    back.place(x=20, y=290, width=80)

    log_out = tk.Button(dnt, text="LOG OUT ", bg='cyan', command=lambda: [dnt.destroy(), id_name.deiconify()])
    log_out.place(x=250, y=290, width=80)

    dnt.mainloop()


def requst():
    global dnt1
    dnt1 = tk.Tk()
    dnt1.geometry("340x350")
    dnt1.title("OPTIONS")

    donate = tk.Button(dnt1, text="MY  REQUESTS ", bg='cyan', command=lambda: [dnt1.withdraw(), my_req()])
    donate.place(x=80, y=50, width=120)

    request = tk.Button(dnt1, text="DONATION LIST ", bg='cyan', command=lambda: [dnt1.withdraw(), donor_lst()])
    request.place(x=80, y=100, width=120)

    back = tk.Button(dnt1, text="BACK ", bg='cyan', command=lambda: [dnt1.destroy(), dnto.deiconify()])
    back.place(x=20, y=290, width=80)

    log_out = tk.Button(dnt1, text="LOG OUT ", bg='cyan', command=lambda: [dnt1.destroy(), id_name.deiconify()])
    log_out.place(x=250, y=290, width=80)

    dnt1.mainloop()


def new_choice():
    book = input("ENTER THE NAME OF YOUR BOOK : ")
    author = input("ENTER THE NAME OF THE AUTHOR : ")
    condt = input("CONDITION (GOOD/BAD/OK) : ")
    nam = name[g]
    phn = ph[g]
    em = mail[g]

    sql = "INSERT INTO donor (BOOK_NAME,AUTHOR,condtn,NAME,PHONE_NUMBER,email)VALUES(%s,%s,%s,%s,%s,%s)"
    val = (book, author, condt, nam, phn, em)
    cursor.execute(sql, val)
    db.commit()

    messagebox.showinfo("info", "REQUEST CREATED SUCCESSFULLY!")

    dnto.deiconify()


def new_req():
    book = input("ENTER THE NAME OF YOUR BOOK : ")
    eml = mail[g]
    nam = name[g]
    phn = ph[g]

    sql = "INSERT INTO request (BOOK_NAME,NAME,PHONE_NUMBER,email) VALUES(%s,%s,%s,%s)"
    val = (book, nam, phn, eml)
    cursor.execute(sql, val)
    db.commit()

    messagebox.showinfo("info", "REQUEST CREATED SUCCESSFULLY!")

    dnto.deiconify()


def my_don():
    my_w = tk.Tk()
    my_w.geometry('1050x400')
    i = 1
    wy = 80
    wx = 20
    no = 0
    y = []
    z = []

    e = Label(my_w, width=20, text='BOOK NAME', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=0)
    e = Label(my_w, width=20, text='AUTHOR', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=1)
    e = Label(my_w, width=20, text='CONDITION', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=2)
    e = Label(my_w, width=20, text='DONOR', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=3)
    e = Label(my_w, width=20, text='MOBILE NO.', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=4)
    e = Label(my_w, width=20, text='EMAIL', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=5)

    cursor.execute("SELECT book_name,author, condtn,phone_number,name,email FROM donor")
    d = cursor.fetchall()

    print(d)
    if len(d) != 0:
        for req in d:
            # print(req[0])
            y.append(req[0])
            z.append(req[5])
            if req[5] == x:
                for j in range(1, len(req) + 1):  # Start from 1 to skip the donor ID
                    # print(req[j-1])
                    e = Label(my_w, width=20, height=2, text=req[j - 1], borderwidth=2, relief='ridge', anchor='w')
                    e.grid(row=i, column=j - 1)  # Adjust the column index to match the displayed data
                    no += 1
                    rm = tk.Button(my_w, text='REMOVE', bg='red',
                                   command=lambda: [remove_d(y[no - 1], z[no - 1]), my_w.destroy(), dnt.deiconify()])
                    rm.place(x=880, y=wx)

            else:
                e = Label(my_w, text='NO DONATION REQUEST')
                e.place(x=50, y=30)
            i += 1
            wy += 20
            wx += 40
            no = 0
    else:
        e = Label(my_w, text='NO DONATION REQUEST !!')
        e.place(x=50, y=50)

    donate = tk.Button(my_w, text="Create New", bg='cyan', command=lambda: [my_w.destroy(), new_choice()])
    donate.place(x=80, y=wy, width=120)

    back = tk.Button(my_w, text="BACK ", bg='cyan', command=lambda: [my_w.destroy(), dnt.deiconify()])
    back.place(x=20, y=290, width=80)

    log_out = tk.Button(my_w, text="LOG OUT ", bg='cyan', command=lambda: [my_w.destroy(), id_name.deiconify()])
    log_out.place(x=250, y=290, width=80)
    my_w.mainloop()


def my_req():
    my_w = tk.Tk()
    my_w.geometry('700x400')
    i = 1
    wy = 80
    no = 0
    wx = 20
    y = []
    z = []

    e = Label(my_w, width=20, text='BOOK NAME', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=0)
    e = Label(my_w, width=20, text='REQUESTOR', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=1)
    e = Label(my_w, width=20, text='PHONE NO.', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=2)
    e = Label(my_w, width=20, text='EMAIL', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=3)

    cursor.execute("SELECT * FROM request")
    d = cursor.fetchall()
    print(d)
    if len(d) != 0:
        for req in d:
            y.append(req[0])
            z.append(req[3])

            if req[3] == x:
                for j in range(len(req)):
                    e = Label(my_w, width=20, height=2, text=req[j], borderwidth=2, relief='ridge', anchor='w')
                    e.grid(row=i, column=j)
                    no += 1
                    rm = tk.Button(my_w, text='REMOVE', bg='red',
                                   command=lambda: [my_w.destroy(), remove_r(y[no - 1], z[no - 1]), dnt1.deiconify()])
                    rm.place(x=610, y=wx)
            else:
                e = Label(my_w, text='NO  REQUEST')
                e.place(x=50, y=20)
            i += 1
            wy += 20
            wx += 40
            no = 0
    else:
        e = Label(my_w, text='NO  REQUEST')
        e.place(x=50, y=20)

    donate = tk.Button(my_w, text="Create New", bg='cyan', command=lambda: [my_w.destroy(), new_req()])
    donate.place(x=80, y=wy, width=120)

    back = tk.Button(my_w, text="BACK ", bg='cyan', command=lambda: [my_w.destroy(), dnt1.deiconify()])
    back.place(x=20, y=290, width=80)

    log_out = tk.Button(my_w, text="LOG OUT ", bg='cyan', command=lambda: [my_w.destroy(), id_name.deiconify()])
    log_out.place(x=250, y=290, width=80)

    my_w.mainloop()


def donor_lst():
    my_w = tk.Tk()
    my_w.geometry('900x400')
    i = 1
    wy = 50

    e = Label(my_w, width=20, text='BOOK NAME', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=0)
    e = Label(my_w, width=20, text='AUTHOR', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=1)
    e = Label(my_w, width=20, text='CONDITION', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=2)
    e = Label(my_w, width=20, text='DONOR', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=3)
    e = Label(my_w, width=20, text='MOBILE NO.', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=4)
    e = Label(my_w, width=20, text='EMAIL.', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=5)
    cursor.execute("SELECT book_name,author, condtn,phone_number,name,email FROM donor")
    d = cursor.fetchall()

    for req in d:
        if len(d) != 0:
            for j in range(1, len(req) + 1):
                e = Label(my_w, width=20, text=req[j - 1], borderwidth=2, relief='ridge', anchor='w')
                e.grid(row=i, column=j - 1)
        else:
            e = Label(my_w, text='NO DONATION REQUEST')
            e.place(x=50, y=20)
        i += 1
        wy += 20

    back = tk.Button(my_w, text="BACK ", bg='cyan', command=lambda: [my_w.destroy(), dnt1.deiconify()])
    back.place(x=20, y=290, width=80)

    my_w.mainloop()


def requst_lst():
    my_w = tk.Tk()
    my_w.geometry('900x400')
    i = 1

    e = Label(my_w, width=20, text='BOOK NAME', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=0)
    e = Label(my_w, width=20, text='REQUESTOR', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=1)
    e = Label(my_w, width=20, text='MOBILE NO.', borderwidth=2, relief='ridge', anchor='w', bg='yellow')
    e.grid(row=0, column=2)

    cursor.execute("SELECT book_name,phone_number,name FROM request")
    d = cursor.fetchall()

    for req in d:
        if len(d) != 0:
            for j in range(1, len(req) + 1):
                e = Label(my_w, width=20, text=req[j - 1], borderwidth=2, relief='ridge', anchor='w')
                e.grid(row=i, column=j - 1)
        else:
            e = Label(my_w, text='NO  REQUEST')
            e.place(x=50, y=20)
        i += 1

    back = tk.Button(my_w, text="BACK ", bg='cyan', command=lambda: [my_w.destroy(), dnt.deiconify()])
    back.place(x=20, y=290, width=80)

    my_w.mainloop()


def remove_d(y, z):
    sql = 'DELETE FROM donor WHERE (BOOK_NAME= %s AND email= %s)'
    val = (y, z)
    print(sql)
    cursor.execute(sql, val)
    db.commit()

    messagebox.showinfo("info", "REQUEST REMOVED")


def remove_r(y, z):
    sql = 'DELETE FROM request WHERE (BOOK_NAME= %s AND email= %s)'
    val = (y, z)
    print(sql)
    cursor.execute(sql, val)
    db.commit()

    messagebox.showinfo("info", "REQUEST REMOVED")


# sign_Up confirmation
def submitact(name, ph_no, address, email, password, x):
    name1 = name.get()
    ph_no1 = ph_no.get()
    add1 = address.get()
    e = email.get()
    p = password.get()

    if len(name1) != 0 and len(ph_no1) != 0 and len(add1) != 0 and len(e) != 0 and len(p) != 0:
        if e in mail:
            messagebox.showinfo("info", "EMAIL  ALREADY EXIST KINDLY LOGIN")
        else:
            if name1.isalnum() and add1.isalnum() and ph_no1.isdigit():
                if len(str(ph_no1)) == 10:

                    sql = "INSERT INTO user (NAME,PHONE_NUMBER,ADDRESS,EMAIL,PASSWORD) VALUES(%s,%s,%s,%s,%s)"
                    val = (name.get(), ph_no.get(), address.get(), e, p)
                    cursor.execute(sql, val)
                    db.commit()
                    messagebox.showinfo("info", "KINDLY LOGIN")
                    id_name.deiconify()
                    x.destroy()

                else:
                    messagebox.showinfo("info", "INVALID PHONE NO.")
                    root.deiconify()
            else:
                messagebox.showinfo("info", "ENTERED VALUE/S ARE INVALID")
                root.deiconify()
    else:
        messagebox.showinfo("info", "VALUE/S ARE MISSING")
        root.deiconify()


# sign_up window
def signup():
    global root
    root = tk.Tk()
    root.geometry("300x300")
    root.title("USER DETAILS")

    frstrow = tk.Label(root, text="NAME -", )
    frstrow.place(x=50, y=20)
    name = tk.Entry(root, width=35)
    name.place(x=160, y=20, width=100)
    secrow = tk.Label(root, text="PHONE NO. -")
    secrow.place(x=50, y=50)

    ph_no = tk.Entry(root, width=35)
    ph_no.place(x=160, y=50, width=100)

    thrdrow = tk.Label(root, text='ADDRESS:- ')
    thrdrow.place(x=50, y=80)

    address = tk.Entry(root, width=35)
    address.place(x=160, y=80, width=100)

    fourthrow = tk.Label(root, text='EMAIL_ID:- ')
    fourthrow.place(x=50, y=110)

    email = tk.Entry(root, width=35)
    email.place(x=160, y=110, width=100)

    fifrow = tk.Label(root, text='CREATE PASSWORD: ')
    fifrow.place(x=50, y=140)

    password = tk.Entry(root, show='*', width=35)
    password.place(x=160, y=140, width=100)

    submitbtn = tk.Button(root, text="SUBMIT", bg='cyan', command=lambda: [id_name.withdraw(), root.withdraw(),
                                                                           submitact(name, ph_no, address, email,
                                                                                     password, root)])
    submitbtn.place(x=150, y=185, width=55)

    root.mainloop()


# login window
def login():
    log = tk.Tk()
    log.geometry('300x300')
    log.title("LOGIN")

    frstrow = tk.Label(log, text="EMAIL -", )
    frstrow.place(x=50, y=20)
    name = tk.Entry(log, width=35)
    name.place(x=150, y=20, width=100)
    secrow = tk.Label(log, text="PASSWORD -")
    secrow.place(x=50, y=50)
    passw = tk.Entry(log, show='*', width=35)
    passw.place(x=150, y=50, width=100)

    submitbtn = tk.Button(log, text="SUBMIT", bg='cyan',
                          command=lambda: [id_name.withdraw(), log.withdraw(), get_val(name, passw)])
    submitbtn.place(x=150, y=135, width=55)

    log.mainloop()


#############

id_name.geometry("300x300")
id_name.title("SIGN UP ")

login = tk.Button(id_name, text="LOGIN ", bg='cyan', command=login)
login.place(x=80, y=50, width=120)

sign_up = tk.Button(id_name, text="SIGN UP ", bg='cyan', command=signup)
sign_up.place(x=80, y=100, width=120)

id_name.mainloop()





























