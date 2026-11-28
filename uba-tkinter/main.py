# ============================================================
# STOP 5 of 5 - main.py - the finished tkinter app
# You came from: step4_lists.py      This is the last stop.
# ============================================================
# Run with: python main.py     (python3 main.py on Mac and Linux)
#
# There is nothing new in this file. It is step 4 with the register page,
# the driver pages and the admin pages added, and every one of them is
# made from the same pieces you have already seen.
#
# Read it beside uba-basic/main.py. The two files are in the same order,
# under the same headings, and most functions have a partner in the other.
#
# NOTICE: every function that changes something has the same five steps:
#     1. read the boxes        2. check, and stop with a message
#     3. change the list       4. save it to the file
#     5. draw the page again, then tell the user

import tkinter as tk
from tkinter import ttk, messagebox

import storage
from models import Pax, Driver, Vehicle, Destination, Booking

# everything is loaded from the text files once, when the app starts.
# These four lines are the same as in the console version.
users = storage.load_users()
vehicles = storage.load_vehicles()
destinations = storage.load_destinations()
bookings = storage.load_bookings()

# the one window that every page draws itself in
window = tk.Tk()
window.title("UBA Taxi Booking")
window.geometry("600x650")


# ---------- small helpers: drawing ----------
# Each of these makes one kind of widget and puts it in the window.

def clear():
    # removes everything from the window, ready for the next page
    for widget in window.winfo_children():
        widget.destroy()


def heading(text):
    tk.Label(window, text=text, font=("Arial", 18, "bold")).pack(pady=10)


def label(text):
    tk.Label(window, text=text).pack()


def ask_box(prompt, hide=False):
    # a question and a text box. Gives back the box, to be read later.
    tk.Label(window, text=prompt).pack()
    box = tk.Entry(window, width=30)
    if hide:
        box.config(show="*")
    box.pack()
    return box


def choice_box(prompt, options):
    # a question and a dropdown. Gives back the dropdown.
    tk.Label(window, text=prompt).pack()
    box = ttk.Combobox(window, values=options, state="readonly", width=30)
    box.pack()
    return box


def list_box(lines):
    # a box with one row for each line of text. A row can be clicked.
    box = tk.Listbox(window, width=70, height=8)
    for line in lines:
        box.insert(tk.END, line)
    box.pack(pady=5)
    return box


def button(text, command):
    tk.Button(window, text=text, width=30, command=command).pack(pady=3)


def message(text):
    messagebox.showinfo("UBA", text)


# ---------- small helpers: reading ----------

def read(box):
    # the text in a box. This is the console ask() without the input().
    return box.get().strip().replace("|", "")  # | is our file separator


def read_number(box):
    # the console ask_number(): a whole number, or -1 if it is not one
    answer = read(box)
    if answer.isdigit():
        return int(answer)
    return -1


def chosen(box):
    # which row of a list box is clicked, counting from 0, or -1 for none
    selection = box.curselection()
    if len(selection) == 0:
        return -1
    return selection[0]


# ---------- small helpers: finding ----------
# Copied from the console version without changing a character.

def find_user(username):
    for user in users:
        if user.username == username:
            return user
    return None


def find_vehicle_for_driver(username):
    for vehicle in vehicles:
        if vehicle.driver_username == username:
            return vehicle
    return None

# NOTICE: the console version also had find_booking(booking_id), because
# the user typed a booking number. Here the user clicks a row instead, so
# nobody ever has to search for a booking by its number.


# ---------- small helpers: text ----------
# NOTICE: show() in models.py prints, and a print() goes to the terminal,
# not into a window. So the text is built again here. See README section 10.

def user_text(user):
    return user.role.upper() + " - " + user.name + " (" + user.username + ")"


def vehicle_text(vehicle):
    return (vehicle.plate + " - " + vehicle.make + " " + vehicle.model + ", "
            + str(vehicle.seats) + " seats, driver: " + vehicle.driver_username)


def destination_text(destination):
    return destination.name + " - TT$" + str(destination.fare)


def booking_text(booking):
    return ("#" + str(booking.booking_id) + ": " + booking.pickup + " -> "
            + booking.destination + ", TT$" + str(booking.fare) + ", "
            + booking.status + ", pax: " + booking.pax_username
            + ", driver: " + booking.driver_username)


# ---------- login and register ----------

def start_page():
    clear()
    heading("UBA Taxi Booking")
    username_box = ask_box("Username")
    password_box = ask_box("Password", hide=True)

    def login():
        user = find_user(read(username_box))
        if user is None or not user.check_password(read(password_box)):
            message("Wrong username or password.")
            return
        open_menu(user)

    button("Log in", login)
    button("Register as a passenger", register_page)
    button("Exit", window.destroy)


def open_menu(user):
    # the user's role decides which menu they get. The same if as the
    # console run(). Every Back button comes through here too.
    if user.role == "pax":
        pax_menu(user)
    elif user.role == "driver":
        driver_menu(user)
    elif user.role == "admin":
        admin_menu(user)


def register_page():
    clear()
    heading("Register as a passenger")
    username_box = ask_box("Choose a username")
    password_box = ask_box("Choose a password")
    name_box = ask_box("Full name")
    phone_box = ask_box("Phone number")

    def register():
        # 1. read
        username = read(username_box)
        # 2. check
        if username == "" or find_user(username) is not None:
            message("That username is blank or already taken.")
            return
        # 3. change, and 4. save. The same two lines as the console.
        users.append(Pax(username, read(password_box), read(name_box), read(phone_box)))
        storage.save_all(storage.USERS_FILE, users)
        # 5. draw a page, then tell the user
        start_page()
        message("Account created. You can now log in.")

    button("Create account", register)
    button("Back", start_page)


# ---------- pax pages ----------

def pax_menu(pax):
    clear()
    heading("Passenger menu")
    label("Welcome, " + pax.name + "!")
    button("View destinations and fares", lambda: destinations_page(pax))
    button("Book a ride", lambda: book_ride_page(pax))
    button("My bookings", lambda: my_bookings_page(pax))
    button("Log out", start_page)


def book_ride_page(pax):
    clear()
    heading("Book a ride")

    names = []
    names_and_fares = []
    for destination in destinations:
        names.append(destination.name)
        names_and_fares.append(destination_text(destination))
    pickup_box = choice_box("Pickup", names)
    destination_box = choice_box("Destination", names_and_fares)

    def book():
        pickup_number = pickup_box.current()        # -1 when nothing is chosen
        destination_number = destination_box.current()
        if pickup_number == -1 or destination_number == -1:
            message("Choose a pickup and a destination.")
            return
        pickup = destinations[pickup_number]
        destination = destinations[destination_number]
        if pickup.name == destination.name:
            message("Pickup and destination cannot be the same.")
            return

        booking_id = len(bookings) + 1
        booking = Booking(booking_id, pax.username, pickup.name, destination.name,
                          destination.fare, "pending", "none")
        bookings.append(booking)
        storage.save_all(storage.BOOKINGS_FILE, bookings)
        my_bookings_page(pax)
        message("Booked! Waiting for a driver to accept.")

    button("Book", book)
    button("Back", lambda: open_menu(pax))


def my_bookings_page(pax):
    clear()
    heading("My bookings")

    # "lines" is the text to show, and "mine" is the bookings themselves,
    # in the same order, so row 2 on the screen is mine[2]
    mine = []
    lines = []
    for booking in bookings:
        if booking.pax_username == pax.username:
            mine.append(booking)
            lines.append(booking_text(booking))
    box = list_box(lines)

    def cancel():
        row = chosen(box)
        if row == -1:
            message("Click a booking first.")
            return
        booking = mine[row]
        if booking.status != "pending":
            message("Only pending bookings can be cancelled.")
            return
        booking.status = "cancelled"
        storage.save_all(storage.BOOKINGS_FILE, bookings)
        my_bookings_page(pax)
        message("Booking cancelled.")

    button("Cancel the selected booking", cancel)
    button("Back", lambda: open_menu(pax))


# ---------- driver pages ----------

def driver_menu(driver):
    clear()
    heading("Driver menu")
    label("Welcome, " + driver.name + "!")

    # NOTICE: "1. My vehicle" was a menu option in the console. A window
    # has room to simply show it, so it became a label on the menu.
    vehicle = find_vehicle_for_driver(driver.username)
    if vehicle is None:
        label("No vehicle assigned yet. Ask an admin.")
    else:
        label("Your vehicle: " + vehicle_text(vehicle))

    button("Pending bookings", lambda: pending_page(driver))
    button("My trips", lambda: trips_page(driver))
    button("Log out", start_page)


def pending_page(driver):
    clear()
    heading("Pending bookings")

    pending = []
    lines = []
    for booking in bookings:
        if booking.status == "pending":
            pending.append(booking)
            lines.append(booking_text(booking))
    box = list_box(lines)

    def accept():
        if find_vehicle_for_driver(driver.username) is None:
            message("You need a vehicle before you can accept bookings.")
            return
        row = chosen(box)
        if row == -1:
            message("Click a booking first.")
            return
        booking = pending[row]
        booking.status = "accepted"
        booking.driver_username = driver.username
        storage.save_all(storage.BOOKINGS_FILE, bookings)
        pending_page(driver)
        message("Booking accepted.")

    button("Accept the selected booking", accept)
    button("Back", lambda: open_menu(driver))


def trips_page(driver):
    clear()
    heading("My trips")

    trips = []
    lines = []
    for booking in bookings:
        if booking.driver_username == driver.username:
            trips.append(booking)
            lines.append(booking_text(booking))
    box = list_box(lines)

    def complete():
        row = chosen(box)
        if row == -1:
            message("Click a trip first.")
            return
        booking = trips[row]
        if booking.status != "accepted":
            message("That trip is not waiting to be completed.")
            return
        booking.status = "completed"
        storage.save_all(storage.BOOKINGS_FILE, bookings)
        trips_page(driver)
        message("Trip completed. Collect TT$" + str(booking.fare) + ".")

    button("Complete the selected trip", complete)
    button("Back", lambda: open_menu(driver))


# ---------- admin pages ----------
# NOTICE: the console had "View users" and "Add a driver" as two menu
# options. Here each admin page shows the list AND the boxes to add to it.

def admin_menu(admin):
    clear()
    heading("Admin menu")
    label("Welcome, " + admin.name + "!")
    button("Users", lambda: users_page(admin))
    button("Vehicles", lambda: vehicles_page(admin))
    button("Destinations", lambda: destinations_page(admin))
    button("All bookings", lambda: all_bookings_page(admin))
    button("Log out", start_page)


def users_page(admin):
    clear()
    heading("Users")
    lines = []
    for user in users:
        lines.append(user_text(user))
    list_box(lines)

    label("Add a driver")
    username_box = ask_box("Username")
    password_box = ask_box("Password")
    name_box = ask_box("Full name")
    permit_box = ask_box("Driver's permit number")

    def add_driver():
        username = read(username_box)
        if username == "" or find_user(username) is not None:
            message("That username is blank or already taken.")
            return
        users.append(Driver(username, read(password_box), read(name_box), read(permit_box)))
        storage.save_all(storage.USERS_FILE, users)
        users_page(admin)
        message("Driver added.")

    button("Add driver", add_driver)
    button("Back", lambda: open_menu(admin))


def vehicles_page(admin):
    clear()
    heading("Vehicles")
    lines = []
    for vehicle in vehicles:
        lines.append(vehicle_text(vehicle))
    list_box(lines)

    label("Add a vehicle")
    plate_box = ask_box("Plate number (e.g. HDK 2210)")
    make_box = ask_box("Make (e.g. Toyota)")
    model_box = ask_box("Model (e.g. Axio)")
    seats_box = ask_box("Number of seats")
    driver_box = ask_box("Driver's username")

    def add_vehicle():
        # 1. read every box
        plate = read(plate_box).upper()
        seats = read_number(seats_box)
        driver_username = read(driver_box)

        # 2. check. These are the checks from the console version.
        for vehicle in vehicles:
            if vehicle.plate == plate:
                message("That plate is already registered.")
                return
        driver = find_user(driver_username)
        if plate == "" or seats < 1:
            message("Plate or seats not valid.")
            return
        if driver is None or driver.role != "driver":
            message("No driver with that username.")
            return
        if find_vehicle_for_driver(driver_username) is not None:
            message("That driver already has a vehicle.")
            return

        # 3. change, 4. save, 5. draw again and tell the user
        vehicles.append(Vehicle(plate, read(make_box), read(model_box), seats, driver_username))
        storage.save_all(storage.VEHICLES_FILE, vehicles)
        vehicles_page(admin)
        message("Vehicle added.")

    button("Add vehicle", add_vehicle)
    button("Back", lambda: open_menu(admin))


def destinations_page(user):
    # NOTICE: passengers and admins both open this page. Everybody gets
    # the list. An if decides whether the boxes to add one are drawn too.
    clear()
    heading("Destinations")
    lines = []
    for destination in destinations:
        lines.append(destination_text(destination))
    list_box(lines)

    if user.role == "admin":
        label("Add a destination")
        name_box = ask_box("Destination name")
        fare_box = ask_box("Fare in TT$")

        def add_destination():
            name = read(name_box)
            fare = read_number(fare_box)
            if name == "" or fare < 1:
                message("Name or fare not valid.")
                return
            for destination in destinations:
                if destination.name.lower() == name.lower():
                    message("That destination already exists.")
                    return
            destinations.append(Destination(name, fare))
            storage.save_all(storage.DESTINATIONS_FILE, destinations)
            destinations_page(user)
            message("Destination added.")

        button("Add destination", add_destination)

    button("Back", lambda: open_menu(user))


def all_bookings_page(admin):
    clear()
    heading("All bookings")
    lines = []
    for booking in bookings:
        lines.append(booking_text(booking))
    list_box(lines)
    button("Back", lambda: open_menu(admin))


# ---------- start of the app ----------

if __name__ == "__main__":
    # draw the first page, then wait for clicks until the window is closed
    start_page()
    window.mainloop()

# TRY: find book_ride() in uba-basic/main.py and book() in this file. Mark
#      the lines that are the same in both. What do the others have in common?
# TRY: add a driver as admin, then open data/users.txt. The line was written
#      by to_line() in models.py, which has never heard of tkinter.
# TRY: use this app to make a booking, close it, then run uba-basic/main.py
#      after copying data/bookings.txt across. Does the console app mind
#      that a window made the booking?
