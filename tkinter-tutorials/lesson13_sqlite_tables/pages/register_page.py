# pages/register_page.py - the form that creates a new account
#
# Lesson 11: the new user says whether they are a customer or a driver,
# and the last box of the form changes to suit.

import validation
from models import make_user
from pages.base_page import BasePage
from widgets import make_entry, make_label


class RegisterPage(BasePage):

    def build(self) -> None:
        self.add_heading("Create an account")

        # NOTICE: only two choices. Nobody can register as an admin. If
        # they could, anybody could make themselves one. The admin account
        # is put in by whoever sets the system up.
        self.role = self.add_choice("I am a", ["customer", "driver"], self.role_changed)

        self.name_box = self.add_field("Your name")
        self.username_box = self.add_field("Username")
        self.password_box = self.add_field("Password", hide=True)
        self.again_box = self.add_field("Password again", hide=True)

        # NOTICE: this row is built by hand, because we need to keep the
        # LABEL as well as the box: its words change with the role.
        # add_field only gives back the box. The helper methods save
        # typing. They are not a cage.
        self.extra_label = make_label(self.card, "Phone")
        self.extra_label.grid(row=self.row, column=0, sticky="e", padx=5, pady=5)
        self.extra_box = make_entry(self.card)
        self.extra_box.grid(row=self.row, column=1, padx=5, pady=5)
        self.row = self.row + 1

        self.add_message()
        self.add_button("Create account", self.register_clicked, main=True)
        self.add_button("Back to log in", self.app.show_login)

        self.name_box.focus()

    def role_changed(self) -> None:
        # called when one of the round buttons is clicked
        if self.role.get() == "driver":
            self.extra_label.config(text="Vehicle plate")
        else:
            self.extra_label.config(text="Phone")
        self.extra_box.delete(0, "end")

    def register_clicked(self) -> None:
        # ----- 1. READ the boxes -----
        role = self.role.get()
        name = self.name_box.get().strip()
        username = self.username_box.get().strip().lower()
        password = self.password_box.get()
        again = self.again_box.get()
        extra = self.extra_box.get().strip()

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

        # the last box is checked by a different rule for each role
        if role == "driver":
            extra = extra.upper()           # plates are written in capitals
            problem = validation.check_plate(extra)
        else:
            problem = validation.check_phone(extra)
        if problem != "":
            self.show_problem(problem, self.extra_box)
            return

        # ----- 3. CHECK it against what we know, and 4. ACT -----
        # make_user gives back a Customer or a Driver, whichever was asked for
        user = make_user(role, username, password, name, extra)
        if not self.app.store.add_user(user):
            self.show_problem("That username is taken. Please choose another.",
                              self.username_box)
            return

        self.app.log_in(user)
