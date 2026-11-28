# models.py - the classes that describe the things the app is ABOUT
#
# The pages are about the screen. This file is about the taxi business.
# For now the business has one kind of thing in it: a user.
#
# NOTICE: there is no tkinter here and no file handling. A User does not
# know how it is shown or where it is kept.


class User:

    def __init__(self, username: str, password: str, name: str):
        self.username = username
        self.password = password
        self.name = name

    def check_password(self, password: str) -> bool:
        return self.password == password

    def to_line(self) -> str:
        # this user as one line of text, ready for the users file.
        # NOTICE: it RETURNS the line. It does not write it anywhere.
        return self.username + "|" + self.password + "|" + self.name
