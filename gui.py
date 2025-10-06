# gui.py
import tkinter as tk
from tkinter import simpledialog, messagebox
from key_utils import get_fernet
from storage import load_passwords, save_passwords

fernet = get_fernet()

def refresh_list():
    listbox.delete(0, tk.END)
    for site in load_passwords().keys():
        listbox.insert(tk.END, site)

def add():
    site = simpledialog.askstring("Add", "Site name:")
    if not site:
        return
    username = simpledialog.askstring("Add", "Username:")
    pwd = simpledialog.askstring("Add", "Password:")
    if not pwd:
        return
    pwds = load_passwords()
    pwds[site] = {"username": username, "password": fernet.encrypt(pwd.encode()).decode()}
    save_passwords(pwds)
    refresh_list()

def view():
    sel = listbox.curselection()
    if not sel:
        messagebox.showinfo("Info", "Select a site first.")
        return
    site = listbox.get(sel[0])
    details = load_passwords().get(site, {})
    try:
        pwd = fernet.decrypt(details.get("password","").encode()).decode()
    except Exception:
        pwd = "<decryption error>"
    messagebox.showinfo(site, f"Username: {details.get('username')}\nPassword: {pwd}")

def delete():
    sel = listbox.curselection()
    if not sel:
        return
    site = listbox.get(sel[0])
    pwds = load_passwords()
    if site in pwds:
        del pwds[site]
        save_passwords(pwds)
        refresh_list()

root = tk.Tk()
root.title("Password Manager")
listbox = tk.Listbox(root, width=50)
listbox.pack(padx=10, pady=10)
btnframe = tk.Frame(root)
btnframe.pack(pady=5)

tk.Button(btnframe, text="Add", width=10, command=add).pack(side=tk.LEFT, padx=5)
tk.Button(btnframe, text="View", width=10, command=view).pack(side=tk.LEFT, padx=5)
tk.Button(btnframe, text="Delete", width=10, command=delete).pack(side=tk.LEFT, padx=5)
tk.Button(btnframe, text="Refresh", width=10, command=refresh_list).pack(side=tk.LEFT, padx=5)

refresh_list()
root.mainloop()
