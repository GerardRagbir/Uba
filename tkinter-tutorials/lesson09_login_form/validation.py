# validation.py - checks on what the user typed
#
# Every function here works the same way:
#     it takes the text that was typed
#     it returns ""  (empty text) when the text is fine
#     it returns a message for the user when it is not
#
# NOTICE: there is no tkinter in this file. These functions do not know
# that a window exists. They take text and return text. That means they
# can be tried out from a plain Python prompt, and used by any form.


def check_username(username: str) -> str:
    # NOTICE: the order of the checks. The first one that fails ends the
    # function, so the user sees ONE message at a time, the most basic
    # problem first. "Please type your username" before "no spaces".
    if username == "":
        return "Please type your username."
    if " " in username:
        return "A username has no spaces in it."
    # .isalnum() is True when every character is a letter or a number
    if not username.isalnum():
        return "A username has only letters and numbers."
    return ""


def check_password(password: str) -> str:
    if password == "":
        return "Please type your password."
    return ""


# TRY: open a Python prompt in this folder (type python, or python3 on Mac
#      and Linux) and try the functions without any window:
#          >>> import validation
#          >>> validation.check_username("ger ard")
#          >>> validation.check_username("gerard")
#          >>> exit()
