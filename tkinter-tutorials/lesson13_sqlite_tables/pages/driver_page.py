# pages/driver_page.py - everything a driver can do
#
# Three pages: the menu, the rides waiting for a driver, and my trips.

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

        # every pending booking, from any customer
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
        self.add_button("Back to the menu", self.app.show_menu)

    def accept_clicked(self) -> None:
        row = self.chosen_row(self.box)                                 # 1. read
        if row == -1:
            self.show_problem("Click a ride in the list first.")
            return

        # read it again: another driver may have taken it since the
        # page was drawn
        booking = self.app.store.find_booking(self.bookings[row].booking_id)
        if booking is None or booking.status != "pending":              # 2. check
            self.show_problem("That ride is no longer waiting.")
            return

        # NOTICE: one change to the booking is TWO changes to the object.
        # The status moves on, and the driver is filled in. They must
        # always change together.
        booking.status = "accepted"                                     # 3. change
        booking.driver = self.app.user.username
        self.app.store.update_booking(booking)                          #    and save

        self.app.show_page(MyTripsPage)                                 # 4. show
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
        self.add_button("Who is the customer?", self.customer_clicked)
        self.add_button("Back to the menu", self.app.show_menu)

    def complete_clicked(self) -> None:
        row = self.chosen_row(self.box)
        if row == -1:
            self.show_problem("Click a trip in the list first.")
            return

        booking = self.app.store.find_booking(self.bookings[row].booking_id)
        if booking is None or booking.status != "accepted":
            self.show_problem("Only an accepted trip can be completed.")
            return

        booking.status = "completed"
        self.app.store.update_booking(booking)

        self.app.show_page(MyTripsPage)
        self.app.set_status("Booking #" + str(booking.booking_id) + " is completed.")

    def customer_clicked(self) -> None:
        row = self.chosen_row(self.box)
        if row == -1:
            self.show_problem("Click a trip in the list first.")
            return

        # NOTICE: following the username. The booking holds the text
        # "gerard". We hand that to the store and get the whole Customer
        # back, phone and all.
        customer = self.app.store.find_user(self.bookings[row].customer)
        if customer is None:
            self.show_problem("That customer no longer has an account.")
            return
        self.show_done(customer.describe())
