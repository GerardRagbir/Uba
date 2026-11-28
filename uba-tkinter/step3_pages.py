# ============================================================
# STOP 3 of 5 - step3_pages.py - more than one screen
# You came from: step2_login.py      Next stop: step4_lists.py
# ============================================================
# Run with: python step3_pages.py     (python3 step3_pages.py on Mac and Linux)
#
# The console app moved from the first menu to the passenger menu by
# calling pax_menu(user). This step does the same thing with windows.
# There is still only ONE window. A "page" is a function that wipes the
# window and draws its own widgets in it.

import tkinter as tk
from tkinter import messagebox

import storage

users = storage.load_users()

window = tk.Tk()
window.title("UBA Taxi Booking")
window.geometry("600x650")


# ---------- small helpers ----------
# NOTICE: in step 2 every box took three lines. We will draw dozens of
# them, so each kind of widget gets a small function of its own. This is
# the same reason the console app had ask() and ask_number().

def clear():
    # removes everything from the window, ready for the next page
    for widget in window.winfo_children():
        widget.destroy()


def heading(text):
    tk.Label(window, text=text, font=("Arial", 18, "bold")).pack(pady=10)


def label(text):
    tk.Label(window, text=text).pack()


def ask_box(prompt, hide=False):
    # draws a question and a text box, and gives back the BOX
    # NOTICE: the console ask() gave back the answer. This cannot, because
    # nothing has been typed yet. Use read() on the box later.
    tk.Label(window, text=prompt).pack()
    box = tk.Entry(window, width=30)
    if hide:
        box.config(show="*")
    box.pack()
    return box


def read(box):
    # what is in the box now, tidied the same way the console ask() did
    return box.get().strip().replace("|", "")


def button(text, command):
    tk.Button(window, text=text, width=30, command=command).pack(pady=3)


def message(text):
    messagebox.showinfo("UBA", text)


def find_user(username):
    for user in users:
        if user.username == username:
            return user
    return None


# ---------- the pages ----------

def start_page():
    clear()
    heading("UBA Taxi Booking")
    username_box = ask_box("Username")
    password_box = ask_box("Password", hide=True)

    # NOTICE: a function inside a function. login() is written in here so
    # that it can see username_box and password_box, which only exist
    # inside start_page(). Every page in this app is built this way:
    # draw the boxes, then write the function that reads them.
    def login():
        user = find_user(read(username_box))
        if user is None or not user.check_password(read(password_box)):
            message("Wrong username or password.")
            return
        # NOTICE: the console called pax_menu(user) here. So do we.
        menu_page(user)

    button("Log in", login)
    button("Exit", window.destroy)


def menu_page(user):
    clear()
    heading(user.role.upper() + " menu")
    label("Welcome, " + user.name + "!")
    label("(the menu buttons arrive in the next step)")

    # NOTICE: in the console, "0. Log out" was a return that dropped back
    # to the first menu. Here it is a button that draws the first page.
    button("Log out", start_page)


# draw the first page, then wait for clicks
start_page()
window.mainloop()

# TRY: log in as each kind of user and log out again.
# TRY: delete the line clear() from menu_page and log in. What do you see,
#      and why?
# TRY: add a third page, help_page, with a heading, two labels and a Back
#      button, and a "Help" button on the start page that opens it.
