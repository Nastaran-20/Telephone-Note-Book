import tkinter as tk
from tkinter import ttk
import tkinter.font as tkFont
from tkinter import messagebox
from contact import add_contact


class  AddWindow(tk.Toplevel):
    def __init__(self,master):
        super().__init__(master)
        self.title("Add Number")
        self.geometry("400x300")
        self.frame =(ttk.Frame(self))
        self.frame.pack()

        self.font = tkFont.Font(family="Arial", weight="bold", size=12)

        self.NameVar =tk.StringVar()
        self.LastNameVar =tk.StringVar()
        self.PhoneNumberVar =tk.StringVar()
        self.v =tk.StringVar(value=" ")

        ttk.Label(self.frame, text="Name: ", font=self.font).grid(ipady=10, ipadx=10, row=0, column=0)
        ttk.Entry(self.frame, textvariable=self.NameVar, font=self.font).grid(ipady=10, ipadx=10, row=0, column=1)
        ttk.Label(self.frame, text="Last Name :", font=self.font).grid(ipadx=10, ipady=10, row=1, column=0)
        ttk. Entry(self.frame, textvariable=self.LastNameVar, font=self.font).grid(ipadx=10, ipady=10, row=1, column=1)
        ttk. Label(self.frame, text="Phone Number: ", font=self.font).grid(ipadx=10, ipady=10, row=2, column=0)
        ttk.Entry(self.frame, textvariable=self.PhoneNumberVar, font=self.font).grid(ipady=10, ipadx=10, row=2, column=1)
        tk. Radiobutton(self.frame, text="Female", variable=self.v, value="female", font=self.font).grid(padx=10, ipady=10, row=3, column=0)
        tk. Radiobutton(self.frame, text="Male", variable=self.v, value="male", font=self.font).grid(padx=10, pady=10, row=3, column=1)

        tk. Button(self, text="ADD", font=("Times 15 "), bg="gray", fg="white",command=self.add).pack(side="bottom")
        for i in range(3):
            self.frame.grid_rowconfigure(i, pad=20)
        self.grab_set()

    def add(self):
        name=self.NameVar.get().title()
        last_name=self.LastNameVar.get().title()
        phone_number=self.PhoneNumberVar.get()

        if not name or not last_name or not phone_number:
            messagebox.showerror("Error",
                                 "Please complete all fields.")
            return
        if len(phone_number) != 11 or not phone_number.isdigit():
            messagebox.showerror("Error",
                                 "Phone number must contain 11 digits")
            return
        if self.v.get()==" ":
            messagebox.showerror("Error",
                                 "choose Male/Female")
            return
        add_contact(name,last_name,phone_number,self.v.get())







