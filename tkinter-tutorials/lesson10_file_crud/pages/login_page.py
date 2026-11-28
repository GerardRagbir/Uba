# pages/login_page.py - the login form
#
# Lesson 10: the users now come from the store, and a successful login
# goes somewhere.

import tkinter as tk

import validation
from pages.register_page import RegisterPage
from style import Style
from widgets import make_button, make_card, make_entry, make_label


class LoginPage(tk.Frame):

    # parent  the widget this page sits inside (the body of the window)
    # app     the App, so that the page can talk to the rest of the app
    def __init__(self, parent, app):
        super().__init__(parent, bg=Style.BACKGROUND)
        self.app = app

        card = make_card(self)
        card.pack(pady=40)

        make_label(card, "Log in", font=Style.FONT_HEADING).grid(
            row=0, column=0, columnspan=2, pady=(0, 15))

        make_label(card, "Username").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.username_box = make_entry(card)
        self.username_box.grid(row=1, column=1, padx=5, pady=5)

        make_label(card, "Password").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.password_box = make_entry(card, hide=True)
        self.password_box.grid(row=2, column=1, padx=5, pady=5)

        self.message = make_label(card, "", colour=Style.ERROR, font=Style.FONT_SMALL)
        self.message.config(wraplength=300)
        self.message.grid(row=3, column=0, columnspan=2, pady=(5, 0))

        make_button(card, "Log in", self.login_clicked, main=True).grid(
            row=4, column=0, columnspan=2, sticky="ew", pady=(15, 5))

        # NOTICE: going to another page. We hand the app the CLASS of the
        # page we want, without brackets, and the app makes it. lambda is
        # needed because show_page takes an argument.
        make_button(card, "Create an account", lambda: self.app.show_page(RegisterPage)).grid(
            row=5, column=0, columnspan=2, sticky="ew")

        self.username_box.focus()
        self.username_box.bind("<Return>", self.enter_pressed)
        self.password_box.bind("<Return>", self.enter_pressed)

    def enter_pressed(self, event) -> None:
        self.login_clicked()

    def login_clicked(self) -> None:
        # ----- 1. READ the boxes -----
        username = self.username_box.get().strip().lower()
        password = self.password_box.get()

        # ----- 2. CHECK what was typed -----
        problem = validation.check_username(username)
        if problem != "":
            self.show_problem(problem, self.username_box)
            return

        problem = validation.check_password(password)
        if problem != "":
            self.show_problem(problem, self.password_box)
            return

        # ----- 3. CHECK it against what we know -----
        # NOTICE: this is the R of CRUD. In lesson 9 this line looked in a
        # dictionary written into the code. Now it asks the store, and the
        # store gives back a User object, or None.
        user = self.app.store.find_user(username)
        if user is None or not user.check_password(password):
            self.password_box.delete(0, "end")
            self.show_problem("Wrong username or password.", self.password_box)
            return

        # ----- 4. ACT -----
        # NOTICE: the page does not decide what comes after a login. It
        # tells the app who logged in, and the app decides.
        self.app.log_in(user)

    def show_problem(self, text: str, box: tk.Entry) -> None:
        self.message.config(text=text, fg=Style.ERROR)
        box.focus()
