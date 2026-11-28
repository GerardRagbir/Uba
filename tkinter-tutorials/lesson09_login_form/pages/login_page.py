# pages/login_page.py - the login form
#
# A page is a Frame that fills the body of the window. The App makes one
# and packs it. Everything about logging in lives in this file.

import tkinter as tk

# NOTICE: this file is inside the pages folder, and style.py is not. The
# import still works, because Python looks in the folder of the file you
# RAN, which is main.py's folder. See the README, part 2.
import validation
from style import Style
from widgets import make_button, make_card, make_entry, make_label

# NOTICE: the users are written straight into the code, for this lesson
# only, so that the form can be studied on its own. A real app must never
# do this. Lesson 10 moves them into a file.
USERS = {
    "gerard": "pax123",
    "kwame": "drive123",
    "admin": "admin123",
}


# NOTICE: the same idea as "class App(tk.Tk)". A LoginPage IS a Frame, with
# a login form built into it.
class LoginPage(tk.Frame):

    # parent  the widget this page sits inside (the body of the window)
    # app     the App, so that the page can talk to the rest of the app
    def __init__(self, parent, app):
        super().__init__(parent, bg=Style.BACKGROUND)
        self.app = app

        card = make_card(self)
        card.pack(pady=40)

        #                 column 0        column 1
        #     row 0   [           Log in            ]
        #     row 1   [ Username ]  [ text box      ]
        #     row 2   [ Password ]  [ text box      ]
        #     row 3   [   the message, if any       ]
        #     row 4   [           Log in            ]

        make_label(card, "Log in", font=Style.FONT_HEADING).grid(
            row=0, column=0, columnspan=2, pady=(0, 15))

        make_label(card, "Username").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.username_box = make_entry(card)
        self.username_box.grid(row=1, column=1, padx=5, pady=5)

        make_label(card, "Password").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.password_box = make_entry(card, hide=True)
        self.password_box.grid(row=2, column=1, padx=5, pady=5)

        # NOTICE: the message has a place of its own in the form, empty
        # until it is needed. wraplength makes long text wrap on to a
        # second line after that many pixels.
        self.message = make_label(card, "", colour=Style.ERROR, font=Style.FONT_SMALL)
        self.message.config(wraplength=300)
        self.message.grid(row=3, column=0, columnspan=2, pady=(5, 0))

        make_button(card, "Log in", self.login_clicked, main=True).grid(
            row=4, column=0, columnspan=2, sticky="ew", pady=(15, 0))

        # put the typing cursor in the first box, ready to go
        self.username_box.focus()

        # NOTICE: bind connects a KEY to a method. "<Return>" is the Enter
        # key. People expect Enter to submit a form.
        self.username_box.bind("<Return>", self.enter_pressed)
        self.password_box.bind("<Return>", self.enter_pressed)

    # NOTICE: a method called by bind is always handed one extra argument,
    # the event, which describes what happened (which key, where the mouse
    # was). A method called by a button's command is handed nothing. So
    # this one has an event parameter and login_clicked does not.
    def enter_pressed(self, event) -> None:
        self.login_clicked()

    def login_clicked(self) -> None:
        # ----- 1. READ the boxes -----
        # NOTICE: .strip() takes spaces off both ends, and .lower() makes
        # capitals small. People type "Gerard " without meaning anything by
        # it. Tidy the input before you judge it. The password is NOT
        # tidied: a space or a capital in a password is part of it.
        username = self.username_box.get().strip().lower()
        password = self.password_box.get()

        # ----- 2. CHECK what was typed -----
        # each check gives back "" or a message. The first message wins.
        problem = validation.check_username(username)
        if problem != "":
            self.show_problem(problem, self.username_box)
            return

        problem = validation.check_password(password)
        if problem != "":
            self.show_problem(problem, self.password_box)
            return

        # ----- 3. CHECK it against what we know -----
        # NOTICE: one message for "no such user" AND for "wrong password".
        # Saying which one it was would tell a stranger which usernames
        # exist.
        if username not in USERS or USERS[username] != password:
            self.password_box.delete(0, "end")      # empty the password box
            self.show_problem("Wrong username or password.", self.password_box)
            return

        # ----- 4. ACT -----
        # any line down here can trust that everything above was fine
        self.message.config(text="Welcome, " + username + "!", fg=Style.SUCCESS)
        self.app.set_status("Logged in as " + username + ".")
        self.username_box.delete(0, "end")
        self.password_box.delete(0, "end")

    def show_problem(self, text: str, box: tk.Entry) -> None:
        # say what is wrong, in red, and put the cursor where the fix is
        self.message.config(text=text, fg=Style.ERROR)
        box.focus()
        self.app.set_status("Not logged in.")

# TRY: log in as gerard with pax123. Then try each of these, and say
#      which line of login_clicked stopped you:
#          nothing in either box
#          ger ard          (with a space in the middle)
#          gerard and a wrong password
#          GERARD and pax123
# TRY: run this file by itself: python pages/login_page.py
#      (python pages\login_page.py on Windows also works). Read the error.
#      Then read part 2 of the README.
# TRY: take the event parameter off enter_pressed and press Enter in a
#      box. Read the error in the terminal. You have seen it before.
# TRY: add a "Show password" button that switches the stars off with
#      self.password_box.config(show="").
