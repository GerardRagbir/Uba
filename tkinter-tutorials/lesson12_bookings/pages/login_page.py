# pages/login_page.py - the login form
#
# Lesson 11: the same form, rebuilt on BasePage. Compare the build method
# with the __init__ of lesson 10: fifteen lines where there were thirty,
# and not one row number.

import validation
from pages.base_page import BasePage
from pages.register_page import RegisterPage


# NOTICE: LoginPage(BasePage), not LoginPage(tk.Frame). A LoginPage is a
# BasePage, and a BasePage is a Frame. Inheritance can be more than one
# step deep, and this file no longer needs to import tkinter at all.
class LoginPage(BasePage):

    # NOTICE: no __init__. BasePage's __init__ runs, and it calls this.
    def build(self) -> None:
        self.add_heading("Log in")
        self.username_box = self.add_field("Username")
        self.password_box = self.add_field("Password", hide=True)
        self.add_message()
        self.add_button("Log in", self.login_clicked, main=True)
        self.add_button("Create an account", lambda: self.app.show_page(RegisterPage))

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
        user = self.app.store.find_user(username)
        if user is None or not user.check_password(password):
            self.password_box.delete(0, "end")
            self.show_problem("Wrong username or password.", self.password_box)
            return

        # ----- 4. ACT -----
        # NOTICE: this line is the same as in lesson 10, and the app now
        # does something different with it. A customer, a driver and an
        # admin each land on their own menu, and this page knows nothing
        # about that.
        self.app.log_in(user)
