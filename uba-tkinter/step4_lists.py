# ============================================================
# STOP 4 of 5 - step4_lists.py - lists, choosing, and saving
# You came from: step3_pages.py      Next stop: main.py
# ============================================================
# Run with: python step4_lists.py     (python3 step4_lists.py on Mac and Linux)
#
# This step builds the whole passenger side: view the destinations, book
# a ride, see my bookings and cancel one. Log in as gerard / pax123.
#
# Three new widgets, and nothing else that is new:
#     Listbox     shows a list of lines, and one can be clicked
#     Combobox    a dropdown to choose one thing from
#     lambda      not a widget: a way to give a button a function
#                 that needs something in its brackets

import tkinter as tk
from tkinter import ttk, messagebox

import storage
from models import Booking

users = storage.load_users()
destinations = storage.load_destinations()
bookings = storage.load_bookings()

window = tk.Tk()
window.title("UBA Taxi Booking")
window.geometry("600x650")


# ---------- small helpers (the first seven are from step 3) ----------

def clear():
    for widget in window.winfo_children():
        widget.destroy()


def heading(text):
    tk.Label(window, text=text, font=("Arial", 18, "bold")).pack(pady=10)


def label(text):
    tk.Label(window, text=text).pack()


def ask_box(prompt, hide=False):
    tk.Label(window, text=prompt).pack()
    box = tk.Entry(window, width=30)
    if hide:
        box.config(show="*")
    box.pack()
    return box


def read(box):
    return box.get().strip().replace("|", "")


def button(text, command):
    tk.Button(window, text=text, width=30, command=command).pack(pady=3)


def message(text):
    messagebox.showinfo("UBA", text)


def list_box(lines):
    # NEW: draws a box with one row for each line of text
    box = tk.Listbox(window, width=70, height=8)
    for line in lines:
        box.insert(tk.END, line)      # tk.END means "add at the bottom"
    box.pack(pady=5)
    return box


def chosen(box):
    # NEW: which row of a list box is clicked: 0 for the first row,
    # or -1 if no row is clicked. The console ask_number() used -1 in the
    # same way, for "not a valid answer".
    selection = box.curselection()
    if len(selection) == 0:
        return -1
    return selection[0]


def choice_box(prompt, options):
    # NEW: draws a question and a dropdown, and gives back the dropdown
    tk.Label(window, text=prompt).pack()
    box = ttk.Combobox(window, values=options, state="readonly", width=30)
    box.pack()
    return box


def find_user(username):
    for user in users:
        if user.username == username:
            return user
    return None


# NOTICE: the classes in models.py have a show() method, but it PRINTS,
# and a print() goes to the terminal, not into a window. So we cannot use
# it here, and have to build the same text again ourselves.
def destination_text(destination):
    return destination.name + " - TT$" + str(destination.fare)


def booking_text(booking):
    return ("#" + str(booking.booking_id) + ": " + booking.pickup + " -> "
            + booking.destination + ", TT$" + str(booking.fare) + ", "
            + booking.status + ", driver: " + booking.driver_username)


# ---------- the pages ----------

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
        if user.role == "pax":
            pax_menu(user)
        else:
            message("Only the passenger side is built in this step.")

    button("Log in", login)
    button("Exit", window.destroy)


def pax_menu(pax):
    clear()
    heading("Passenger menu")
    label("Welcome, " + pax.name + "!")

    # NOTICE: command=start_page works because start_page needs nothing in
    # its brackets. destinations_page needs to be told who the pax is, and
    # we must not write command=destinations_page(pax), because brackets
    # run it straight away. "lambda:" wraps the call up to be run later.
    # Read it as "when clicked, do this".
    button("View destinations and fares", lambda: destinations_page(pax))
    button("Book a ride", lambda: book_ride_page(pax))
    button("My bookings", lambda: my_bookings_page(pax))
    button("Log out", start_page)


def destinations_page(pax):
    clear()
    heading("Destinations")

    # NOTICE: the console looped over the list and printed each one. We
    # loop over the same list and collect the text, then show it all.
    lines = []
    for destination in destinations:
        lines.append(destination_text(destination))
    list_box(lines)

    button("Back", lambda: pax_menu(pax))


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
        # 1. read. .current() is the position of the chosen option,
        #    0 for the first, or -1 when nothing has been chosen.
        pickup_number = pickup_box.current()
        destination_number = destination_box.current()

        # 2. check, and stop with a message if something is wrong
        if pickup_number == -1 or destination_number == -1:
            message("Choose a pickup and a destination.")
            return
        # NOTICE: the dropdown holds the destinations in the same order as
        # the list, so the position in one is the position in the other.
        pickup = destinations[pickup_number]
        destination = destinations[destination_number]
        if pickup.name == destination.name:
            message("Pickup and destination cannot be the same.")
            return

        # 3. change the list, and 4. save it
        # NOTICE: these four lines are the same as in the console version
        booking_id = len(bookings) + 1
        booking = Booking(booking_id, pax.username, pickup.name, destination.name,
                          destination.fare, "pending", "none")
        bookings.append(booking)
        storage.save_all(storage.BOOKINGS_FILE, bookings)

        # 5. draw a page again so that it shows the change, then tell the user
        my_bookings_page(pax)
        message("Booked! Waiting for a driver to accept.")

    button("Book", book)
    button("Back", lambda: pax_menu(pax))


def my_bookings_page(pax):
    clear()
    heading("My bookings")

    # NOTICE: two lists are filled side by side. "lines" is the text to
    # show, and "mine" is the Booking objects in the same order. When row
    # 2 is clicked, mine[2] is the booking that row belongs to.
    mine = []
    lines = []
    for booking in bookings:
        if booking.pax_username == pax.username:
            mine.append(booking)
            lines.append(booking_text(booking))
    box = list_box(lines)

    def cancel():
        # NOTICE: the console asked for a booking number and then had to
        # check that the booking existed and belonged to this pax. Clicking
        # a row cannot go wrong in those ways, so those checks are gone.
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
    button("Back", lambda: pax_menu(pax))


start_page()
window.mainloop()

# TRY: book a ride, then open data/bookings.txt. Which line of this file
#      wrote it there? Is that line any different from the console version?
# TRY: in pax_menu, change one button to command=book_ride_page(pax),
#      without the lambda, and log in. Which page appears, and why?
# TRY: in cancel(), delete the line my_bookings_page(pax) and cancel a
#      pending booking. The file is right. What is wrong with the screen?
