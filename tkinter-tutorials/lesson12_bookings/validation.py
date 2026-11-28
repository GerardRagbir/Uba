# validation.py - checks on what the user typed
#
# Every function here works the same way:
#     it takes the text that was typed
#     it returns ""  (empty text) when the text is fine
#     it returns a message for the user when it is not
#
# There is no tkinter in this file. These functions take text and return
# text, so they can be used by any form.

from datetime import date, datetime


# ---------- for logging in ----------

def check_username(username: str) -> str:
    if username == "":
        return "Please type your username."
    if " " in username:
        return "A username has no spaces in it."
    if not username.isalnum():
        return "A username has only letters and numbers."
    return ""


def check_password(password: str) -> str:
    if password == "":
        return "Please type your password."
    return ""


# ---------- for registering, and for changing your details ----------
# NOTICE: logging in and registering have different rules. When logging in
# we only ask "did you type something sensible?". When registering we
# decide what a username and a password are ALLOWED to be.

def check_name(name: str) -> str:
    if name == "":
        return "Please type your name."
    if len(name) > 40:
        return "A name can be 40 characters at most."
    # NOTICE: this rule has nothing to do with names. It is here because
    # of HOW WE STORE them: a | in a name would split the line in the
    # wrong place when the file is read back. Remember this rule. It
    # disappears in lesson 14.
    if "|" in name:
        return "A name cannot have the | character in it."
    return ""


def check_new_username(username: str) -> str:
    # NOTICE: a check can use another check. Everything check_username
    # refuses is refused here too, and we wrote it once.
    problem = check_username(username)
    if problem != "":
        return problem
    if len(username) < 3:
        return "A username has at least 3 characters."
    if len(username) > 15:
        return "A username has 15 characters at most."
    return ""


def check_new_password(password: str) -> str:
    if len(password) < 6:
        return "A password has at least 6 characters."
    if "|" in password:
        return "A password cannot have the | character in it."
    return ""


def check_same(password: str, again: str) -> str:
    # asking twice catches a slip of the finger, which stars would hide
    if password != again:
        return "The two passwords are not the same."
    return ""


def check_phone(phone: str) -> str:
    if phone == "":
        return "Please type a phone number."
    # count the digits, and refuse anything that is not a digit, a dash
    # or a space
    digits = 0
    for character in phone:
        if character.isdigit():
            digits = digits + 1
        elif character not in "- ":
            return "A phone number has only digits, dashes and spaces."
    if digits < 7:
        return "A phone number has at least 7 digits."
    return ""


def check_plate(plate: str) -> str:
    if plate == "":
        return "Please type the number plate of your vehicle."
    if len(plate) > 8:
        return "A number plate has 8 characters at most."
    for character in plate:
        if not character.isalnum() and character != " ":
            return "A number plate has only letters, numbers and spaces."
    return ""


# ---------- for booking a ride ----------

def check_trip(pickup: str, destination: str) -> str:
    if pickup == "":
        return "Please choose where to be picked up."
    if destination == "":
        return "Please choose where you are going."
    # NOTICE: a check that looks at TWO answers together. Each one is
    # fine alone. It is the pair that is wrong.
    if pickup == destination:
        return "The pickup and the destination are the same place."
    return ""


def check_date(text: str) -> str:
    if text == "":
        return "Please type the date of the ride."

    # NOTICE: try and except, for the first time. strptime turns text
    # into a real date, and if the text is not a real date it does not
    # return anything: it RAISES an error, which would stop our method.
    # "try" says "attempt these lines". "except ValueError" says "and if
    # that particular error happens, do this instead of stopping".
    # It knows that 2026-02-30 is not a day, which we could never check
    # by counting characters.
    try:
        day = datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        return "Please write the date as year-month-day, like 2026-12-25."

    # dates can be compared with < and >, the same as numbers
    if day < date.today():
        return "That date has already passed."
    return ""
