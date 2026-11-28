# pages/admin_page.py - everything an admin can do
#
# Three pages: the menu, the list of all bookings, and the list of users.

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

        self.bookings = self.app.store.read_bookings()
        lines = []
        total = 0
        for booking in self.bookings:
            lines.append(booking.describe() + "  for " + booking.customer)
            if booking.status == "completed":
                total = total + booking.fare
        self.box = self.add_list(lines, height=12)

        self.add_text("Fares from completed trips: TT$" + str(total))
        self.add_message()
        self.add_button("Cancel the selected booking", self.cancel_clicked)
        self.add_button("Back to the menu", self.app.show_menu, main=True)

    def cancel_clicked(self) -> None:
        row = self.chosen_row(self.box)
        if row == -1:
            self.show_problem("Click a booking in the list first.")
            return
        booking = self.bookings[row]

        sure = messagebox.askyesno("Cancel booking", "Cancel this booking?\n\n" + booking.describe())
        if not sure:
            return

        # the admin's own method: it does not ask whose booking it is
        problem = self.app.store.cancel_any_booking(booking.booking_id)
        if problem != "":
            self.show_problem(problem)
            return

        self.app.show_page(AllBookingsPage)
        self.app.set_status("Booking #" + str(booking.booking_id) + " was cancelled.")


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
