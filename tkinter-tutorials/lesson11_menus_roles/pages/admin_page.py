# pages/admin_page.py - what an admin sees after logging in
#
# Two pages in one file. They belong together: UsersPage is only ever
# reached from AdminMenu.

from tkinter import messagebox

from pages.account_page import AccountPage
from pages.base_page import BasePage


class AdminMenu(BasePage):

    def build(self) -> None:
        self.add_heading("Admin menu")
        self.add_text("Welcome, " + self.app.user.name + ".")

        self.add_button("All users", lambda: self.app.show_page(UsersPage), main=True)
        self.add_button("My account", lambda: self.app.show_page(AccountPage))
        self.add_button("Log out", self.app.log_out)


class UsersPage(BasePage):

    def build(self) -> None:
        self.add_heading("All users")

        # NOTICE: the list of objects is kept in self, in the same order
        # as the rows on the screen. Row 2 of the box is self.users[2].
        # That is how a click on a row becomes a User.
        self.users = self.app.store.read_users()

        # NOTICE: one loop, no "if". Each user describes itself: a
        # customer gives a phone, a driver gives a plate. The loop does
        # not ask which kind it is holding.
        lines = []
        for user in self.users:
            lines.append(user.describe())
        self.box = self.add_list(lines)

        self.add_message()
        self.add_button("Delete the selected user", self.delete_clicked)
        self.add_button("Back to the menu", self.app.show_menu, main=True)

    def delete_clicked(self) -> None:
        # ----- 1. READ: which row was clicked? -----
        row = self.chosen_row(self.box)

        # ----- 2. CHECK -----
        if row == -1:
            self.show_problem("Click a user in the list first.")
            return
        user = self.users[row]
        if user.username == self.app.user.username:
            self.show_problem("You cannot delete yourself here. Use My account.")
            return

        sure = messagebox.askyesno("Delete user", "Delete " + user.describe() + "?")
        if not sure:
            return

        # ----- 3. CHANGE and SAVE -----
        self.app.store.delete_user(user.username)

        # ----- 4. DRAW THE PAGE AGAIN -----
        # NOTICE: we do not take one row out of the box. We ask for the
        # whole page again, and it builds itself from the file. The screen
        # can then never disagree with the data.
        self.app.show_page(UsersPage)
        self.app.set_status(user.username + " was deleted.")
