# pages/customer_page.py - everything a customer can do
#
# Three pages: the menu, the booking form, and the list of my bookings.

from datetime import date

import validation
from models import Booking
from pages.account_page import AccountPage
from pages.base_page import BasePage
from places import PLACES, TIMES, fare_to


class CustomerMenu(BasePage):

    def build(self) -> None:
        customer = self.app.user

        self.add_heading("Customer menu")
        self.add_text("Welcome, " + customer.name + ". We will call you on " + customer.phone + ".")

        self.add_button("Book a ride", lambda: self.app.show_page(BookRidePage), main=True)
        self.add_button("My bookings", lambda: self.app.show_page(MyBookingsPage))
        self.add_button("My account", lambda: self.app.show_page(AccountPage))
        self.add_button("Log out", self.app.log_out)


class BookRidePage(BasePage):

    def build(self) -> None:
        self.add_heading("Book a ride")

        self.pickup_box = self.add_dropdown("Pickup", PLACES)
        self.destination_box = self.add_dropdown("Destination", PLACES)

        self.date_box = self.add_field("Date")
        # start the box off with today's date, in the shape we expect.
        # str() of a date gives year-month-day.
        self.date_box.insert(0, str(date.today()))
        self.add_text("Write the date as year-month-day, like 2026-12-25.")

        # NOTICE: lesson 15. One line for the new box.
        self.time_box = self.add_dropdown("Time", TIMES)

        self.fare_label = self.add_text("Choose a destination to see the fare.")

        # NOTICE: a dropdown has no command. It announces a choice with an
        # event called <<ComboboxSelected>>, and we bind a method to it
        # the same way we bound the Enter key.
        self.destination_box.bind("<<ComboboxSelected>>", self.destination_chosen)

        self.add_message()
        self.add_button("Book this ride", self.book_clicked, main=True)
        self.add_button("Back to the menu", self.app.show_menu)

    def destination_chosen(self, event) -> None:
        # show the fare BEFORE the customer commits to anything
        fare = fare_to(self.destination_box.get())
        self.fare_label.config(text="The fare is TT$" + str(fare) + ".")

    def book_clicked(self) -> None:
        # ----- 1. READ -----
        pickup = self.pickup_box.get()
        destination = self.destination_box.get()
        pickup_date = self.date_box.get().strip()
        pickup_time = self.time_box.get()

        # ----- 2. CHECK -----
        problem = validation.check_trip(pickup, destination)
        if problem != "":
            self.show_problem(problem)
            return

        problem = validation.check_date(pickup_date)
        if problem != "":
            self.show_problem(problem, self.date_box)
            return

        problem = validation.check_time(pickup_time)
        if problem != "":
            self.show_problem(problem)
            return

        # ----- 3. CHANGE and SAVE -----
        # NOTICE: the fare is looked up here, by the program. It is never
        # read from the screen. Anything the user could alter must not be
        # trusted for money.
        # NOTICE: the number is 0. The store gives the booking its real
        # number, and status and driver take their defaults: "pending"
        # and nobody.
        # NOTICE: pickup_time is passed BY NAME. It is the last parameter,
        # after status and driver, and by naming it we can skip those two
        # and leave them at their defaults.
        booking = Booking(0, self.app.user.username, pickup, destination,
                          pickup_date, fare_to(destination), pickup_time=pickup_time)
        number = self.app.store.add_booking(booking)

        # ----- 4. SHOW the result -----
        self.app.show_page(MyBookingsPage)
        self.app.set_status("Booking #" + str(number) + " was made. Waiting for a driver.")


class MyBookingsPage(BasePage):

    def build(self) -> None:
        self.add_heading("My bookings")

        # NOTICE: the store hands over EVERY booking, and the page keeps
        # the ones that belong to this customer. The same loop as the
        # console app, collecting where it used to print.
        self.bookings = []
        lines = []
        for booking in self.app.store.read_bookings():
            if booking.customer == self.app.user.username:
                self.bookings.append(booking)
                lines.append(booking.describe())
        self.box = self.add_list(lines)

        if len(self.bookings) == 0:
            self.add_text("You have no bookings yet.")

        self.add_message()
        self.add_button("Cancel the selected booking", self.cancel_clicked)
        self.add_button("Back to the menu", self.app.show_menu, main=True)

    def cancel_clicked(self) -> None:
        # ----- 1. READ: which row? -----
        row = self.chosen_row(self.box)
        if row == -1:
            self.show_problem("Click a booking in the list first.")
            return

        # ----- 2. CHECK -----
        # NOTICE: we ask the store for the booking AGAIN, by its number.
        # The one in self.bookings was read when the page was drawn, and a
        # driver may have accepted it since.
        booking = self.app.store.find_booking(self.bookings[row].booking_id)
        if booking is None:
            self.show_problem("That booking could not be found.")
            return
        if booking.status != "pending":
            self.show_problem("Only a pending booking can be cancelled. This one is "
                              + booking.status + ".")
            return

        # ----- 3. CHANGE and SAVE -----
        booking.status = "cancelled"
        self.app.store.update_booking(booking)

        # ----- 4. DRAW THE PAGE AGAIN -----
        self.app.show_page(MyBookingsPage)
        self.app.set_status("Booking #" + str(booking.booking_id) + " was cancelled.")
