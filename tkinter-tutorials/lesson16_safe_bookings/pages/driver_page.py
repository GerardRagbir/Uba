# pages/driver_page.py - everything a driver can do
#
# Three pages: the menu, the rides waiting for a driver, and my trips.
#
# Lesson 16: every action here is now ONE call to the store, which answers
# "" or the reason why not. The rules about who may do what, and when,
# have moved out of this file and into database.py.

from pages.account_page import AccountPage
from pages.base_page import BasePage


class DriverMenu(BasePage):

    def build(self) -> None:
        driver = self.app.user

        self.add_heading("Driver menu")
        self.add_text("Welcome, " + driver.name + ". You are driving " + driver.plate + ".")

        self.add_button("Rides waiting for a driver", lambda: self.app.show_page(WaitingPage),
                        main=True)
        self.add_button("My trips", lambda: self.app.show_page(MyTripsPage))
        self.add_button("My account", lambda: self.app.show_page(AccountPage))
        self.add_button("Log out", self.app.log_out)


class WaitingPage(BasePage):

    def build(self) -> None:
        self.add_heading("Rides waiting")

        self.bookings = []
        lines = []
        for booking in self.app.store.read_bookings():
            if booking.status == "pending":
                self.bookings.append(booking)
                lines.append(booking.describe() + "  for " + booking.customer)
        self.box = self.add_list(lines)

        if len(self.bookings) == 0:
            self.add_text("Nobody is waiting for a ride.")

        self.add_message()
        self.add_button("Accept the selected ride", self.accept_clicked, main=True)

        # NOTICE: this list is a photograph, taken when the page was
        # drawn. Other drivers are accepting rides while we look at it.
        # This button takes a new photograph.
        self.add_button("Look again", lambda: self.app.show_page(WaitingPage))
        self.add_button("Back to the menu", self.app.show_menu)

    def accept_clicked(self) -> None:
        row = self.chosen_row(self.box)
        if row == -1:
            self.show_problem("Click a ride in the list first.")
            return
        booking = self.bookings[row]

        # NOTICE: the page no longer asks "is it still pending?" before
        # accepting. Asking and then acting leaves a gap. It simply tries,
        # and the store says whether we got it.
        problem = self.app.store.accept_booking(booking.booking_id, self.app.user.username)
        if problem != "":
            self.show_problem(problem)
            return

        self.app.show_page(MyTripsPage)
        self.app.set_status("You accepted booking #" + str(booking.booking_id) + ".")


class MyTripsPage(BasePage):

    def build(self) -> None:
        self.add_heading("My trips")

        self.bookings = []
        lines = []
        for booking in self.app.store.read_bookings():
            if booking.driver == self.app.user.username:
                self.bookings.append(booking)
                lines.append(booking.describe() + "  for " + booking.customer)
        self.box = self.add_list(lines)

        if len(self.bookings) == 0:
            self.add_text("You have not accepted any rides yet.")

        self.add_message()
        self.add_button("The selected trip is completed", self.complete_clicked, main=True)
        self.add_button("Give the selected trip back", self.release_clicked)
        self.add_button("Who is the customer?", self.customer_clicked)
        self.add_button("Back to the menu", self.app.show_menu)

    def complete_clicked(self) -> None:
        row = self.chosen_row(self.box)
        if row == -1:
            self.show_problem("Click a trip in the list first.")
            return
        booking = self.bookings[row]

        problem = self.app.store.complete_booking(booking.booking_id, self.app.user.username)
        if problem != "":
            self.show_problem(problem)
            return

        self.app.show_page(MyTripsPage)
        self.app.set_status("Booking #" + str(booking.booking_id) + " is completed.")

    def release_clicked(self) -> None:
        row = self.chosen_row(self.box)
        if row == -1:
            self.show_problem("Click a trip in the list first.")
            return
        booking = self.bookings[row]

        problem = self.app.store.release_booking(booking.booking_id, self.app.user.username)
        if problem != "":
            self.show_problem(problem)
            return

        self.app.show_page(MyTripsPage)
        self.app.set_status("Booking #" + str(booking.booking_id) + " is waiting for a driver again.")

    def customer_clicked(self) -> None:
        row = self.chosen_row(self.box)
        if row == -1:
            self.show_problem("Click a trip in the list first.")
            return

        customer = self.app.store.find_user(self.bookings[row].customer)
        if customer is None:
            self.show_problem("That customer no longer has an account.")
            return
        self.show_done(customer.describe())
