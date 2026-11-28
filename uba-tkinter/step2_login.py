# ============================================================
# STOP 2 of 5 - step2_login.py - the console login, moved into a window
# You came from: step1_window.py     Next stop: step3_pages.py
# ============================================================
# Run with: python step2_login.py     (python3 step2_login.py on Mac and Linux)
#
# This is the first piece of the real app. Here is login() from
# uba-basic/main.py. Keep it in view while you read the code below.
#
#     def login():
#         username = ask("Username: ")
#         password = ask("Password: ")
#         user = find_user(username)
#         if user is not None and user.check_password(password):
#             print("\nWelcome, " + user.name + "!")
#             return user
#         print("Wrong username or password.")
#         return None

import tkinter as tk
from tkinter import messagebox

# NOTICE: the same storage.py and the same models.py as the console app.
# Neither file knows or cares that a window is involved.
import storage

users = storage.load_users()


# copied from uba-basic/main.py without changing a character
def find_user(username):
    for user in users:
        if user.username == username:
            return user
    return None


window = tk.Tk()
window.title("UBA Taxi Booking")
window.geometry("300x200")

# NOTICE: each ask("...") from the console became TWO widgets: a Label to
# show the question and an Entry (a text box) to type the answer into.
# The Entry is kept in a variable so that login() can read it later.
tk.Label(window, text="Username").pack()
username_box = tk.Entry(window)
username_box.pack()

tk.Label(window, text="Password").pack()
password_box = tk.Entry(window, show="*")     # show="*" hides the typing
password_box.pack()


def login():
    # NOTICE: the console asked the question and got the answer on one
    # line. A window cannot do that. The boxes were drawn earlier, and
    # only now, when the button is clicked, do we .get() what is in them.
    username = username_box.get().strip()
    password = password_box.get().strip()

    # these two lines are the same as the console version
    user = find_user(username)
    if user is not None and user.check_password(password):
        # each print() became a pop-up message
        messagebox.showinfo("UBA", "Welcome, " + user.name + "!")
        return
    messagebox.showinfo("UBA", "Wrong username or password.")


tk.Button(window, text="Log in", command=login).pack()

window.mainloop()

# TRY: log in as gerard / pax123, then with a wrong password.
# TRY: count the lines inside login() that are the same as the console
#      version, and the lines that changed. What kind of line changed?
# TRY: move the line that makes the button to above "def login():" and run
#      it. Read the error from the bottom up. Why does the order matter?
