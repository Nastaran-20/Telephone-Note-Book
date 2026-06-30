import sqlite3
from tkinter import messagebox


conn=sqlite3.connect("phonebook.db")
cur=conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS CONTACTS(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    NAME  TEXT,
    LAST_NAME TEXT,
    PHONE_NUMBER TEXT,
    GENDER TEXT)""")

def add_contact(name, last_name, phone_number, gender):
    cur.execute("""
            INSERT INTO CONTACTS 
            (NAME, LAST_NAME, PHONE_NUMBER, GENDER )
            VALUES(? , ? , ? , ?)""", (name, last_name, phone_number, gender))

    conn.commit()
    messagebox.showinfo("Success",
                        "Add number is successfully.")

def delete_contact(name,last_name):
    cur.execute("""
        DELETE FROM CONTACTS WHERE 
        NAME= ?  AND  LAST_NAME= ? """,(name,last_name))

    if cur.rowcount==0:
        messagebox.showerror("Error",
                             "Contact Not Found.")
    else:
        conn.commit()
        messagebox.showinfo("Success",
                            "Contact deleted successfully.")


def update_contact(name,last_name,new_number):
    cur.execute("""
        UPDATE CONTACTS 
        SET PHONE_NUMBER=? 
        WHERE NAME=? AND LAST_NAME=?""",(new_number,name,last_name))

    if cur.rowcount==0:
        messagebox.showerror("Error",
                             "Contact Not Found")
    else:
        messagebox.showinfo("Success",
                            "Phone Number Changed.")


def search_contact(name,last_name):
    cur.execute("""
        SELECT PHONE_NUMBER , GENDER
        FROM CONTACTS 
        WHERE NAME=? AND LAST_NAME=?""",(name,last_name))
    return cur.fetchone()



