# pages/account_page.py - change your name or password, or delete your account
#
# Lesson 11: rebuilt on BasePage, and reached from a menu. The four
# methods that do the work are the same as in lesson 10.

from tkinter import messagebox

import validation
from pages.base_page import BasePage


class AccountPage(BasePage):

    def build(self) -> None:
        user = self.app.user

        self.add_heading("My account")
        # NOTICE: describe() gives a different sentence for each kind of
        # user, and this line does not need to know which kind it has.
        self.add_text(user.describe())

        self.name_box = self.add_field("Your name")
        self.name_box.insert(0, user.name)
        self.add_button("Save name", self.save_name_clicked)

        self.password_box = self.add_field("New password", hide=True)
        self.again_box = self.add_field("Password again", hide=True)
        self.add_button("Change password", self.change_password_clicked)

        self.add_message()
        self.add_button("Back to the menu", self.app.show_menu, main=True)
        self.add_button("Delete my account", self.delete_clicked)

    # ---------- UPDATE ----------

    def save_name_clicked(self) -> None:
        name = self.name_box.get().strip()                      # 1. read

        problem = validation.check_name(name)                   # 2. check
        if problem != "":
            self.show_problem(problem, self.name_box)
            return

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
        sure = messagebox.askyesno(
            "Delete my account",
            "Delete the account " + self.app.user.username + "? This cannot be undone.")
        if not sure:
            return

        if not self.app.store.delete_user(self.app.user.username):
            # NOTICE: lesson 14. The database refuses to delete a user
            # who still has bookings, so this message can now happen.
            self.show_problem("An account with bookings cannot be deleted.")
            return

        self.app.log_out()
        self.app.set_status("The account was deleted.")
