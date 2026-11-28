# file_store.py - keeps the users in a text file
#
# One line of data/users.txt is one user:      gerard|pax123|Gerard Ragbir
#                                              username|password|name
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

from models import User
from paths import DATA_FOLDER, data_path


class FileStore:

    def __init__(self):
        self.users_file = data_path("users.txt")

        # make the data folder and the file if they are not there yet, so
        # that the app can start on a computer that has never run it
        if not os.path.exists(DATA_FOLDER):
            os.mkdir(DATA_FOLDER)
        if not os.path.exists(self.users_file):
            self.write_users([User("admin", "admin123", "Site Admin")])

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

                # NOTICE: a line that is not three pieces is skipped with
                # a warning. In uba-basic, one bad line stopped the whole
                # app from starting.
                if len(parts) != 3:
                    print("Skipped a bad line in users.txt: " + line)
                    continue

                users.append(User(parts[0], parts[1], parts[2]))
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

# TRY: with the app closed, add a line that says hello to data/users.txt
#      and run the app. Look at the terminal. Then take the line out.
# TRY: delete data/users.txt altogether and run the app. Look in the data
#      folder afterward. Who can log in?
# TRY: register a user in the app, then open data/users.txt in your
#      editor. Change their name there, save, and log in as them.
