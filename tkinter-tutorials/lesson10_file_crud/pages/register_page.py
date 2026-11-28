# pages/register_page.py - the form that creates a new account
#
# This is the C of CRUD: Create. It is the login form with more boxes and
# more checks. Find the same four steps in register_clicked.

import tkinter as tk

import validation
from models import User
from style import Style
from widgets import make_button, make_card, make_entry, make_label


class RegisterPage(tk.Frame):

    def __init__(self, parent, app):
        super().__init__(parent, bg=Style.BACKGROUND)
        self.app = app

        card = make_card(self)
        card.pack(pady=40)

        make_label(card, "Create an account", font=Style.FONT_HEADING).grid(
            row=0, column=0, columnspan=2, pady=(0, 15))

        make_label(card, "Your name").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.name_box = make_entry(card)
        self.name_box.grid(row=1, column=1, padx=5, pady=5)

        make_label(card, "Username").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.username_box = make_entry(card)
        self.username_box.grid(row=2, column=1, padx=5, pady=5)

        make_label(card, "Password").grid(row=3, column=0, sticky="e", padx=5, pady=5)
        self.password_box = make_entry(card, hide=True)
        self.password_box.grid(row=3, column=1, padx=5, pady=5)

        make_label(card, "Password again").grid(row=4, column=0, sticky="e", padx=5, pady=5)
        self.again_box = make_entry(card, hide=True)
        self.again_box.grid(row=4, column=1, padx=5, pady=5)

        self.message = make_label(card, "", colour=Style.ERROR, font=Style.FONT_SMALL)
        self.message.config(wraplength=300)
        self.message.grid(row=5, column=0, columnspan=2, pady=(5, 0))

        make_button(card, "Create account", self.register_clicked, main=True).grid(
            row=6, column=0, columnspan=2, sticky="ew", pady=(15, 5))

        # NOTICE: this page does not import LoginPage. It asks the app to
        # show the login. The README explains why that matters (part 6).
        make_button(card, "Back to log in", self.app.show_login).grid(
            row=7, column=0, columnspan=2, sticky="ew")

        self.name_box.focus()

    def register_clicked(self) -> None:
        # ----- 1. READ the boxes -----
        name = self.name_box.get().strip()
        username = self.username_box.get().strip().lower()
        password = self.password_box.get()
        again = self.again_box.get()

        # ----- 2. CHECK what was typed -----
        problem = validation.check_name(name)
        if problem != "":
            self.show_problem(problem, self.name_box)
            return

        problem = validation.check_new_username(username)
        if problem != "":
            self.show_problem(problem, self.username_box)
            return

        problem = validation.check_new_password(password)
        if problem != "":
            self.show_problem(problem, self.password_box)
            return

        problem = validation.check_same(password, again)
        if problem != "":
            self.show_problem(problem, self.again_box)
            return

        # ----- 3. CHECK it against what we know, and 4. ACT -----
        # NOTICE: the "is that username taken?" check is inside add_user,
        # not here. The store is the one place that can be sure, so it
        # answers True or False and we choose the message.
        user = User(username, password, name)
        if not self.app.store.add_user(user):
            self.show_problem("That username is taken. Please choose another.",
                              self.username_box)
            return

        # the account exists. Log them straight in.
        self.app.log_in(user)

    def show_problem(self, text: str, box: tk.Entry) -> None:
        self.message.config(text=text, fg=Style.ERROR)
        box.focus()
