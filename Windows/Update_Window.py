import tkinter as tk
from tkinter import ttk
import tkinter.font as  tkFont
from tkinter import messagebox
from contact import update_contact


class UpdateWindow(tk.Toplevel):
    def __init__(self,master):
        super().__init__(master)
        self.title("Change Number")
        self.geometry("350x200")
        self.frame=tk.Frame(self)
        self.frame.pack()

        self.font = tkFont.Font(family="Arial", weight="bold", size=12)

        self.NameVar=tk.StringVar()
        self.LastNameVar=tk.StringVar()
        self.NewNumberVar=tk.StringVar()

        ttk.Label(self.frame,text="Name",font=self.font).grid(row=0,column=0,ipadx=5,ipady=5)

        ttk.Entry(self.frame,textvariable=self.NameVar,font=self.font).grid(row=0,column=1,ipadx=5,ipady=5)

        ttk.Label(self.frame,text="LastName",font=self.font).grid(row=1,column=0,ipady=5,ipadx=5)

        ttk.Entry(self.frame, textvariable=self.LastNameVar, font=self.font).grid(row=1, column=1, ipadx=5, ipady=5)

        ttk.Label(self.frame,text="New Number",font=self.font).grid(row=2,column=0,ipady=5,ipadx=5)

        ttk.Entry(self.frame,textvariable=self.NewNumberVar,font=self.font).grid(row=2,column=1,ipadx=5,ipady=5)

        tk.Button(self,text="Change",font="Times 15",bg="gray",fg="white",command=self.update).pack(side="bottom")

        for i in range(3):
            self.frame.grid_rowconfigure(i,pad=10)

        self.grab_set()

    def update(self):
        name=self.NameVar.get()
        last_name=self.LastNameVar.get()
        new_number=self.NewNumberVar.get()

        if not name or not last_name or not new_number:
            messagebox.showerror("Error",
                                 "Please complete all fields.")
            return
        if len(new_number)!=11 or not new_number.isdigit():
            messagebox.showerror("Error",
                                 "Phone number must contain 11 digits")
            return
        update_contact(name,last_name,update_contact)










