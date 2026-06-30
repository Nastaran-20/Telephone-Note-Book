import tkinter as tk
from tkinter import ttk
import tkinter.font as tkFont
from tkinter import messagebox
from contact import delete_contact

class DeleteWindow(tk.Toplevel):
    def __init__(self,master):
        super().__init__(master)
        self.title("Delete Number")
        self.geometry("300x150")
        self.frame=tk.Frame(self)
        self.frame.pack()

        self.font = tkFont.Font(family="Arial", weight="bold", size=12)
        self.NameVar=tk.StringVar()
        self.LastNameVar=tk.StringVar()

        ttk.Label(self.frame,text="Name",font=self.font).grid(row=0,column=0,ipadx=5,ipady=5)

        ttk.Entry(self.frame,textvariable=self.NameVar,font=self.font).grid(row=0,column=1,ipady=5,ipadx=5)

        ttk.Label(self.frame,text="LastName",font=self.font).grid(row=1,column=0,ipady=5,ipadx=5)

        ttk.Entry(self.frame,textvariable=self.LastNameVar,font=self.font).grid(row=1,column=1,ipadx=5,ipady=5)

        tk.Button(self,text="Delete",font="Times 15",bg="gray",fg="white",command=self.delete).pack(side="bottom")

        self.frame.grid_rowconfigure(1,pad=10)

        self.grab_set()

    def delete(self):
        name=self.NameVar.get()
        last_name=self.LastNameVar.get()

        if not name or not last_name:
            messagebox.showerror("Error",
                                 "Please complete all fields.")
            return
        delete_contact(name,last_name)











