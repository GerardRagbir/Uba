# file_store.py - keeps the users in a text file
#
# One line of data/users.txt is one user:
#     customer|gerard|pax123|Gerard Ragbir|868-555-0142
#     role|username|password|name|extra
# The extra is a phone for a customer, a plate for a driver, and empty for
# an admin. The first piece, the role, says which kind of user to make.
#
# This class is the ONLY part of the app that opens the file. The pages
# never do. They ask the store, with one of four kinds of request, which
# together are called CRUD:
#
#     Create    add_user        add a new line
#     Read      read_users      get all the users
#               find_user       get one user
#     Update    update_user     change a line that is there
#     Delete    delete_user     remove a line
#
# NOTICE: keep the names of these methods in mind. In lesson 14 the text
# file is replaced by a database, and a new class is written with exactly
# the same method names. The pages will not notice the difference.

import os

from models import Admin, User, make_user
from paths import DATA_FOLDER, data_path


class FileStore:

    def __init__(self):
        self.users_file = data_path("users.txt")

        # make the data folder and the file if they are not there yet, so
        # that the app can start on a computer that has never run it
        if not os.path.exists(DATA_FOLDER):
            os.mkdir(DATA_FOLDER)
        if not os.path.exists(self.users_file):
            self.write_users([Admin("admin", "admin123", "Site Admin")])

    # ---------- READ ----------

    def read_users(self) -> list:
        users = []

        # NOTICE: "with open(...) as file:" opens the file and CLOSES it
        # again when the indented lines are finished, even if one of them
        # fails. It replaces file = open(...) and file.close().
        # "r" means read. encoding="utf-8" makes names with accents in
        # them come out the same on every computer.
        with open(self.users_file, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue                    # skip empty lines

                parts = line.split("|")

                # a line that is not five pieces is skipped with a warning
                if len(parts) != 5:
                    print("Skipped a bad line in users.txt: " + line)
                    continue

                # NOTICE: the only lines that changed in this class. The
                # store does not decide which kind of user to make.
                # make_user in models.py does, from the role.
                user = make_user(parts[0], parts[1], parts[2], parts[3], parts[4])
                if user is None:
                    print("Skipped a line with an unknown role: " + line)
                    continue
                users.append(user)
        return users

    # NOTICE: "User | None". It gives back the user, or None when nobody
    # has that username. Whoever calls it must check for None.
    def find_user(self, username: str) -> User | None:
        for user in self.read_users():
            if user.username == username:
                return user
        return None

    # ---------- the one method that writes ----------

    def write_users(self, users: list) -> None:
        # "w" means write: the file is emptied and written again from the
        # start. Every change to the file goes through this method.
        with open(self.users_file, "w", encoding="utf-8") as file:
            for user in users:
                file.write(user.to_line() + "\n")

    # ---------- CREATE ----------

    # NOTICE: add, update and delete all return a bool: True if it was
    # done, False if it could not be. The page uses that to choose its
    # message. The store never shows a message itself.
    def add_user(self, user: User) -> bool:
        if self.find_user(user.username) is not None:
            return False                        # that username is taken

        # NOTICE: "a" means append: add to the end and leave the rest
        # alone. Creating is the only one of the four that can do this.
        with open(self.users_file, "a", encoding="utf-8") as file:
            file.write(user.to_line() + "\n")
        return True

    # ---------- UPDATE ----------

    def update_user(self, changed: User) -> bool:
        # NOTICE: a text file cannot change one line in the middle. So:
        # read every user, swap the one that changed, write them all back.
        users = self.read_users()
        found = False
        for position in range(len(users)):
            if users[position].username == changed.username:
                users[position] = changed
                found = True
        if found:
            self.write_users(users)
        return found

    # ---------- DELETE ----------

    def delete_user(self, username: str) -> bool:
        # the same idea: read them all, keep all but one, write them back
        users = self.read_users()
        kept = []
        for user in users:
            if user.username != username:
                kept.append(user)

        if len(kept) == len(users):
            return False                        # nobody had that username
        self.write_users(kept)
        return True

# NOTICE: add_user, update_user and delete_user did not change at all in
# this lesson. They call user.to_line() and each kind of user writes its
# own line. The store never asks "is this a driver?".
