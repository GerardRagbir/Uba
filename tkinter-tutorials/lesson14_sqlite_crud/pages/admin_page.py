# pages/admin_page.py - everything an admin can do
#
# Three pages: the menu, the list of users, and the list of all bookings.

from tkinter import messagebox

from pages.account_page import AccountPage
from pages.base_page import BasePage


class AdminMenu(BasePage):

    def build(self) -> None:
        self.add_heading("Admin menu")
        self.add_text("Welcome, " + self.app.user.name + ".")

        self.add_button("All bookings", lambda: self.app.show_page(AllBookingsPage), main=True)
        self.add_button("All users", lambda: self.app.show_page(UsersPage))
        self.add_button("My account", lambda: self.app.show_page(AccountPage))
        self.add_button("Log out", self.app.log_out)


class AllBookingsPage(BasePage):

    def build(self) -> None:
        self.add_heading("All bookings")

        # NOTICE: the admin sees everything, so there is no "if" in this
        # loop. Compare it with the customer's and the driver's loops:
        # the three pages differ only in which bookings they keep.
        lines = []
        total = 0
        for booking in self.app.store.read_bookings():
            lines.append(booking.describe() + "  for " + booking.customer)
            if booking.status == "completed":
                total = total + booking.fare
        self.add_list(lines, height=12)

        self.add_text("Fares from completed trips: TT$" + str(total))
        self.add_button("Back to the menu", self.app.show_menu, main=True)


class UsersPage(BasePage):

    def build(self) -> None:
        self.add_heading("All users")

        self.users = self.app.store.read_users()
        lines = []
        for user in self.users:
            lines.append(user.describe())
        self.box = self.add_list(lines)

        self.add_message()
        self.add_button("Delete the selected user", self.delete_clicked)
        self.add_button("Back to the menu", self.app.show_menu, main=True)

    def delete_clicked(self) -> None:
        row = self.chosen_row(self.box)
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

        # NOTICE: lesson 14. The answer from the store is checked now.
        # The database refuses to delete a user who still has bookings.
        if not self.app.store.delete_user(user.username):
            self.show_problem(user.username + " has bookings, and cannot be deleted.")
            return

        self.app.show_page(UsersPage)
        self.app.set_status(user.username + " was deleted.")
