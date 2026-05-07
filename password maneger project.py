class account:
    def __init__(self,site,user_name,password):
        self.site=site
        self.user_name=user_name
        self.password=password

    def display(self):
        print("site : ",self.site)
        print("user_name : ",self.user_name)
        print("password : ",self.password)

    def update_password(self,new_password):
        self.password=new_password

class password_maneger:
    def __init__(self):
        self.accounts=[]

    def add_account(self,account):
        self.accounts.append(account)

    def show_accounts(self):
        if len(self.accounts)==0:
            print("there is no account yet ")
        else:
            for account in self.accounts:
                account.display()

    def delate_account(self,account):
        if account in self.accounts:
            self.accounts.remove(account)
            print("your ",account.site," account has removed")
        else:
            print("account not found")
    
    def search_account(self,site_name):
        for account in self.accounts:
            if account.site==site_name:
                account.display()
                return
        print("not found")

import tkinter as tk
from tkinter import messagebox

class password_manegerGUI:
    def __init__(self, window, manager):
        self.window = window
        self.manager = manager

        window.title("Password Manager")
        window.geometry("400x400")

        #Inputs 
        tk.Label(window, text="Application").grid(row=0, column=0)
        self.site_entry = tk.Entry(window)
        self.site_entry.grid(row=0, column=1)

        tk.Label(window, text="User Name").grid(row=1, column=0)
        self.user_name_entry = tk.Entry(window)
        self.user_name_entry.grid(row=1, column=1)

        tk.Label(window, text="Password").grid(row=2, column=0)
        self.password_entry = tk.Entry(window)
        self.password_entry.grid(row=2, column=1)

        #Buttons
        tk.Button(window, text="Add", command=self.add_account).grid(row=3, column=0)
        tk.Button(window, text="Delete", command=self.delete_account).grid(row=3, column=1)
        tk.Button(window, text="Search", command=self.search_account).grid(row=3, column=2)
        tk.Button(window, text="Edit Password", command=self.edit_password).grid(row=4, column=3)
        
        #Listbox
        self.listbox = tk.Listbox(window, width=50)
        self.listbox.grid(row=4, column=0, columnspan=3)
        self.refresh_list()

    #Add 
    def add_account(self):
        site = self.site_entry.get()
        username = self.user_name_entry.get()
        password = self.password_entry.get()

        if site == "" or username == "" or password == "":
            messagebox.showerror("Error", "Fill all fields")
            return
        
        for acc in self.manager.accounts:
            if acc.site == site:
                messagebox.showerror("Error", "Account already exists")
                return    

        new_account = account(site, username, password)
        self.manager.add_account(new_account)

        self.refresh_list()
        messagebox.showinfo("Done", "Account Added")

    #Delete 
    def delete_account(self):
        selected = self.listbox.curselection()

        if not selected:
            messagebox.showerror("Error", "Select account first")
            return

        index = selected[0]
        self.manager.accounts.pop(index)

        self.refresh_list()
        messagebox.showinfo("Done", "Account Deleted")

    # Search
    def search_account(self):
        site = self.site_entry.get()

        for acc in self.manager.accounts:
            if acc.site == site:
                messagebox.showinfo(
                    "Found",
                    f"Site: {acc.site}\nUser: {acc.user_name}\nPassword: {acc.password}"
                )
                return

        messagebox.showerror("Error", "Not Found")

    #Edit Password 
    def edit_password(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showerror("Error", "Select an account first")
            return
        new_pass = self.password_entry.get()
        if new_pass == "":
            messagebox.showerror("Error", "Enter new password")
            return
        index = selected[0]
        self.manager.accounts[index].update_password(new_pass)
        self.refresh_list()
        messagebox.showinfo("Done", "Password Updated")

    #Refresh List
    def refresh_list(self):
        self.listbox.delete(0, tk.END)

        for acc in self.manager.accounts:
            self.listbox.insert(tk.END, f"{acc.site} | {acc.user_name}")

if __name__ == "__main__":
    window = tk.Tk()
    manager = password_maneger()
    app = password_manegerGUI(window, manager)
    window.mainloop()     
