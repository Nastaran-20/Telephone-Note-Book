import tkinter as tk
from tkinter import ttk
from Windows.Add_Window import AddWindow
from Windows.Delete_Window import DeleteWindow
from Windows.Update_Window import UpdateWindow
from Windows.Search_Number_Window import SearchNumberWindow


class Master(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("SELECT !")
        self.geometry("430x50+600+300")

        ttk.Button(self,text="Add Number",command=self.show_add_window).pack(ipadx=10,ipady=10,side="left",)

        ttk.Button(self,text="Delete Number",command=self.show_del_window).pack(ipady=10,ipadx=10,side="left")

        ttk.Button(self,text="Update Number",command=self.show_update_window).pack(ipadx=10,ipady=10,side="left")

        ttk.Button(self,text="Search Number",command=self.show_search_window).pack(ipady=10,ipadx=10,side="left")

    def show_add_window(self):
        add_win=AddWindow(self)


    def show_del_window(self):
        del_win=DeleteWindow(self)

    def show_update_window(self):
        update_win=UpdateWindow(self)

    def show_search_window(self):
        search_win=SearchNumberWindow(self)





