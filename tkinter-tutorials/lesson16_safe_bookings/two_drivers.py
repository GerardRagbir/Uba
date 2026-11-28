# two_drivers.py - two drivers reach for the same ride at the same moment
#
#     python two_drivers.py            Windows
#     python3 two_drivers.py           Mac and Linux
#
# An experiment, not part of the app. It uses a database of its own,
# data/demo.db, made fresh on every run, so your real data is not touched.
#
# It plays out the same collision twice: once the way lessons 12 to 15
# did it, and once the way this lesson does it.

import os

from database import Database
from models import Booking, make_user
from paths import data_path

# start from an empty demo database every time
if os.path.exists(data_path("demo.db")):
    os.remove(data_path("demo.db"))
database = Database("demo.db")


def show(title: str, number: int) -> None:
    print("    " + title + ": " + database.find_booking(number).describe())


def told(answer: str, if_it_worked: str) -> str:
    # the store answers "" when the thing was done, and the reason when
    # it was not. This turns either into words to print.
    if answer == "":
        return if_it_worked
    return answer


# gerard books one ride. It is pending.
number = database.add_booking(
    Booking(0, "gerard", "Arima", "Chaguanas", "2030-01-01", 80, pickup_time="10:00"))

print()
print("=== THE OLD WAY: look, then write ===")
show("to begin with", number)

# Both drivers have the Rides waiting page open. Each page LOOKS.
kwame_sees = database.find_booking(number)
shiva_sees = database.find_booking(number)
print("    kwame's page looks and sees: " + kwame_sees.status)
print("    shiva's page looks and sees: " + shiva_sees.status)

# Each page checks what it saw, finds "pending", and WRITES.
# (This is the update_booking of lesson 15, written out.)
if kwame_sees.status == "pending":
    database.run("UPDATE bookings SET status = 'accepted', driver = ? WHERE booking_id = ?",
                 ("kwame", number))
    print("    kwame is told: You accepted booking #" + str(number))
if shiva_sees.status == "pending":
    database.run("UPDATE bookings SET status = 'accepted', driver = ? WHERE booking_id = ?",
                 ("shiva", number))
    print("    shiva is told: You accepted booking #" + str(number))

show("in the database", number)
print("    Both were told yes. One of them is driving to Arima for nothing.")

# put the booking back to pending for the second attempt
database.run("UPDATE bookings SET status = 'pending', driver = NULL WHERE booking_id = ?", (number,))

print()
print("=== THE NEW WAY: one sentence that checks AND writes ===")
show("to begin with", number)

# NOTICE: neither driver looks first. Each one simply tries.
answer = database.accept_booking(number, "kwame")
print("    kwame tries, and is told: " + told(answer, "You accepted booking #" + str(number)))
answer = database.accept_booking(number, "shiva")
print("    shiva tries, and is told: " + told(answer, "You accepted booking #" + str(number)))

show("in the database", number)
print("    One yes, one no, and the database agrees with what each was told.")

print()
print("=== A driver cannot be in two places at once ===")
# a second customer wants a ride at the very same date and time
database.add_user(make_user("customer", "ria", "secret1", "Ria Ali", "868-555-0177"))
second = database.add_booking(
    Booking(0, "ria", "Chaguanas", "San Fernando", "2030-01-01", 120, pickup_time="10:00"))
show("ria's booking", second)
answer = database.accept_booking(second, "kwame")
print("    kwame tries, and is told: " + told(answer, "You accepted booking #" + str(second)))
answer = database.accept_booking(second, "shiva")
print("    shiva tries, and is told: " + told(answer, "You accepted booking #" + str(second)))

print()
print("=== A customer cannot book the same moment twice ===")
again = database.add_booking(
    Booking(0, "gerard", "Arima", "Piarco Airport", "2030-01-01", 100, pickup_time="10:00"))
print("    gerard books 10:00 again, and the store answers: " + str(again) + "   (0 means refused)")

print()
print("=== Cancelling, and what it sets free ===")
answer = database.cancel_booking(number, "ria")
print("    ria tries to cancel GERARD's booking, and is told: " + told(answer, "Cancelled."))
answer = database.cancel_booking(number, "gerard")
print("    gerard cancels his own booking, and is told: " + told(answer, "Cancelled."))
show("gerard's booking", number)

# kwame's 10:00 ride was the one gerard cancelled, so kwame is free at
# 10:00 again. shiva gives ria's ride back, and kwame can now take it.
answer = database.release_booking(second, "shiva")
print("    shiva gives ria's ride back, and is told: " + told(answer, "It is waiting again."))
answer = database.accept_booking(second, "kwame")
print("    kwame tries ria's ride again, and is told: "
      + told(answer, "You accepted booking #" + str(second)))

# TRY: read the output with the code beside it, one section at a time.
# TRY: in THE OLD WAY, the two drivers looked one after the other, with
#      nothing in between. In the real app, how long could the gap
#      between looking and writing be?
