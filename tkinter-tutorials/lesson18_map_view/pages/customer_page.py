# pages/customer_page.py - everything a customer can do
#
# Three pages: the menu, the booking form, and the list of my bookings.
#
# Lesson 18: the booking form has a map beside it.

from datetime import date
from tkinter import messagebox

import validation
from models import Booking
from pages.account_page import AccountPage
from pages.base_page import BasePage
from pages.route_map import RouteMap
from places import PLACES, TIMES, distance_km, fare_to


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
        # the same way we bound the Enter key. BOTH dropdowns now call the
        # same method, because either one changes the trip.
        self.pickup_box.bind("<<ComboboxSelected>>", self.trip_changed)
        self.destination_box.bind("<<ComboboxSelected>>", self.trip_changed)

        self.add_message()
        self.add_button("Book this ride", self.book_clicked, main=True)
        self.add_button("Back to the menu", self.app.show_menu)

        # NOTICE: the map goes in a THIRD column of the card's grid, to
        # the right of the form, and rowspan stretches it down past every
        # row the form used. self.row is how many rows that is. sticky="n"
        # holds it against the top (north) of its cell.
        self.map = RouteMap(self.card)
        self.map.grid(row=0, column=2, rowspan=self.row, sticky="n", padx=(25, 0))

    def trip_changed(self, event) -> None:
        pickup = self.pickup_box.get()
        destination = self.destination_box.get()

        # show the fare BEFORE the customer commits to anything
        text = "Choose a destination to see the fare."
        if destination != "":
            text = "The fare is TT$" + str(fare_to(destination)) + "."
        if pickup != "" and destination != "" and pickup != destination:
            # round(..., 1) keeps one figure after the decimal point
            text = text + " About " + str(round(distance_km(pickup, destination), 1)) + " km."
        self.fare_label.config(text=text)

        # NOTICE: one line. The page does not know how a map is drawn. It
        # tells the map which trip to show, and the map does the rest.
        self.map.show_trip(pickup, destination)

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

        # NOTICE: lesson 16. The store answers 0 when the customer already
        # has a live booking at that date and time.
        if number == 0:
            self.show_problem("You already have a ride booked for that date and time.")
            return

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

        booking = self.bookings[row]

        sure = messagebox.askyesno("Cancel booking", "Cancel this booking?\n\n" + booking.describe())
        if not sure:
            return

        # ----- 2. CHECK, and 3. CHANGE and SAVE, in one call -----
        # NOTICE: compare this with lesson 15. The page used to read the
        # booking again, test its status, change it, and save it: four
        # steps, with gaps between them. Now it ASKS for the cancellation
        # and is told "" or the reason why not. The rule is not written
        # in this file any more.
        problem = self.app.store.cancel_booking(booking.booking_id, self.app.user.username)
        if problem != "":
            self.show_problem(problem)
            return

        # ----- 4. DRAW THE PAGE AGAIN -----
        self.app.show_page(MyBookingsPage)
        self.app.set_status("Booking #" + str(booking.booking_id) + " was cancelled.")
