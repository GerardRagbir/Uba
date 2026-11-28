# pages/account_page.py - what you see once you are logged in
#
# This page is the U and the D of CRUD: Update (change your name or your
# password) and Delete (remove your account).

import tkinter as tk
from tkinter import messagebox

import validation
from style import Style
from widgets import make_button, make_card, make_entry, make_label


class AccountPage(tk.Frame):

    def __init__(self, parent, app):
        super().__init__(parent, bg=Style.BACKGROUND)
        self.app = app

        # NOTICE: the page reads who is logged in from the app. The login
        # page put them there, by calling app.log_in(user).
        user = self.app.user

        card = make_card(self)
        card.pack(pady=30)

        make_label(card, "My account", font=Style.FONT_HEADING).grid(
            row=0, column=0, columnspan=2)
        make_label(card, "Logged in as " + user.username, colour=Style.MUTED).grid(
            row=1, column=0, columnspan=2, pady=(0, 15))

        # ----- change your name -----
        make_label(card, "Your name").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.name_box = make_entry(card)
        self.name_box.grid(row=2, column=1, padx=5, pady=5)
        # NOTICE: the box starts with the present name already in it. When
        # a form changes something that exists, show what is there now.
        self.name_box.insert(0, user.name)

        make_button(card, "Save name", self.save_name_clicked).grid(
            row=3, column=0, columnspan=2, sticky="ew", pady=(0, 15))

        # ----- change your password -----
        make_label(card, "New password").grid(row=4, column=0, sticky="e", padx=5, pady=5)
        self.password_box = make_entry(card, hide=True)
        self.password_box.grid(row=4, column=1, padx=5, pady=5)

        make_label(card, "Password again").grid(row=5, column=0, sticky="e", padx=5, pady=5)
        self.again_box = make_entry(card, hide=True)
        self.again_box.grid(row=5, column=1, padx=5, pady=5)

        make_button(card, "Change password", self.change_password_clicked).grid(
            row=6, column=0, columnspan=2, sticky="ew")

        self.message = make_label(card, "", font=Style.FONT_SMALL)
        self.message.config(wraplength=300)
        self.message.grid(row=7, column=0, columnspan=2, pady=10)

        make_button(card, "Log out", self.app.log_out, main=True).grid(
            row=8, column=0, columnspan=2, sticky="ew", pady=(0, 5))
        make_button(card, "Delete my account", self.delete_clicked).grid(
            row=9, column=0, columnspan=2, sticky="ew")

    # ---------- UPDATE ----------

    def save_name_clicked(self) -> None:
        name = self.name_box.get().strip()                      # 1. read

        problem = validation.check_name(name)                   # 2. check
        if problem != "":
            self.show_problem(problem, self.name_box)
            return

        # NOTICE: change the object, then hand the whole object to the
        # store. The object in memory and the line in the file must
        # always agree, so the two lines stay together.
        user = self.app.user
        user.name = name                                        # 3. change
        if not self.app.store.update_user(user):                # 4. save
            self.show_problem("Your account could not be found.", self.name_box)
            return

        self.app.show_who()
        self.show_done("Your name was saved.")

    def change_password_clicked(self) -> None:
        password = self.password_box.get()
        again = self.again_box.get()

        problem = validation.check_new_password(password)
        if problem != "":
            self.show_problem(problem, self.password_box)
            return

        problem = validation.check_same(password, again)
        if problem != "":
            self.show_problem(problem, self.again_box)
            return

        user = self.app.user
        user.password = password
        if not self.app.store.update_user(user):
            self.show_problem("Your account could not be found.", self.password_box)
            return

        self.password_box.delete(0, "end")
        self.again_box.delete(0, "end")
        self.show_done("Your password was changed.")

    # ---------- DELETE ----------

    def delete_clicked(self) -> None:
        # NOTICE: deleting cannot be undone, so we ask first. askyesno
        # shows a pop-up with Yes and No, and returns True or False. This
        # is the right use of a pop-up: a question that must be answered
        # before anything else happens.
        sure = messagebox.askyesno(
            "Delete my account",
            "Delete the account " + self.app.user.username + "? This cannot be undone.")
        if not sure:
            return

        if not self.app.store.delete_user(self.app.user.username):
            self.show_problem("Your account could not be deleted.", self.name_box)
            return

        # the account is gone, so nobody is logged in any more
        self.app.log_out()
        self.app.set_status("The account was deleted.")

    # ---------- messages ----------

    def show_problem(self, text: str, box: tk.Entry) -> None:
        self.message.config(text=text, fg=Style.ERROR)
        box.focus()

    def show_done(self, text: str) -> None:
        self.message.config(text=text, fg=Style.SUCCESS)
