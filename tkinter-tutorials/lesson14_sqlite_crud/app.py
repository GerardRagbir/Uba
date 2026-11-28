# app.py - the App class: the window that every page sits inside
#
# After a login, the app chooses the menu that suits the kind of user.
# See MENUS just below, and show_menu further down.
#
# Lesson 14: the store is a Database, not a FileStore. Two lines changed:
# the import, and the line that makes the store.
#
# The app remembers two things for all the pages to share:
#     self.store    where the data is kept
#     self.user     who is logged in (None when nobody is)

import os
import tkinter as tk

from database import Database
from models import User
from pages.admin_page import AdminMenu
from pages.customer_page import CustomerMenu
from pages.driver_page import DriverMenu
from pages.login_page import LoginPage
from paths import asset_path
from style import Style

# NOTICE: a dictionary from a role to a page CLASS. It answers "which menu
# does this kind of user get?" in one place. Adding a fourth kind of user
# means adding one line here.
MENUS = {
    "customer": CustomerMenu,
    "driver": DriverMenu,
    "admin": AdminMenu,
}


class App(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("UBA Taxi Booking")
        self.geometry("680x720")
        self.config(bg=Style.BACKGROUND)

        self.logo = self.load_image("logo.png")
        if self.logo is not None:
            self.iconphoto(True, self.logo)

        # NOTICE: the line that changed in lesson 14. It said FileStore().
        # Every page still reaches it as self.app.store and still calls
        # the same methods. This line and the import above are the only
        # places in the app that know WHICH kind of store it is.
        self.store = Database()

        # who is logged in. None means nobody.
        self.user = None

        # the page on show at the moment. None until the first is drawn.
        self.page = None

        self.build_header()
        self.build_status()
        self.build_body()

        self.show_login()

    # ---------- the three parts of the window ----------

    def build_header(self) -> None:
        header = tk.Frame(self, bg=Style.DARK)
        header.pack(side="top", fill="x")
        if self.logo is not None:
            tk.Label(header, image=self.logo, bg=Style.DARK).pack(
                side="left", padx=Style.PAD, pady=Style.PAD)
        tk.Label(header, text="UBA Taxi Booking", font=Style.FONT_HEADING,
                 bg=Style.DARK, fg=Style.YELLOW).pack(side="left", padx=Style.PAD)

        # the name of whoever is logged in, at the right of the header
        self.who = tk.Label(header, text="", font=Style.FONT_SMALL,
                            bg=Style.DARK, fg=Style.PANEL)
        self.who.pack(side="right", padx=Style.PAD)

    def build_status(self) -> None:
        self.status = tk.Label(self, text="Ready.", font=Style.FONT_SMALL, anchor="w",
                               bg=Style.PANEL, fg=Style.MUTED, padx=Style.PAD, pady=5)
        self.status.pack(side="bottom", fill="x")

    def build_body(self) -> None:
        # the body is an empty frame. show_page puts a page in it.
        self.body = tk.Frame(self, bg=Style.BACKGROUND)
        self.body.pack(side="top", fill="both", expand=True)

    # ---------- changing page ----------

    # NOTICE: page_class is a CLASS, not an object: LoginPage, not
    # LoginPage(). A class is a value like any other. It can be handed to
    # a method and called there, and that is what the last lines do.
    def show_page(self, page_class) -> None:
        # throw away the page that is showing, and everything in it
        if self.page is not None:
            self.page.destroy()

        # make the new one, the same way build_body did in lesson 9
        self.page = page_class(self.body, self)
        self.page.pack(fill="both", expand=True)

        # draw the new page now. (On a Mac, the text boxes of a new page
        # can stay invisible until the window is told to catch up.)
        self.update_idletasks()

    def show_login(self) -> None:
        self.show_page(LoginPage)

    def show_menu(self) -> None:
        # NOTICE: no "if role == ..." chain. The role is looked up in the
        # dictionary, and what comes back is the class to show.
        self.show_page(MENUS[self.user.role])

    # ---------- logging in and out ----------

    def log_in(self, user: User) -> None:
        self.user = user
        self.show_who()
        self.set_status("Logged in as " + user.username + ", " + user.role + ".")
        self.show_menu()

    def log_out(self) -> None:
        self.user = None
        self.show_who()
        self.set_status("Logged out.")
        self.show_login()

    # ---------- things a page may ask the app to do ----------

    def set_status(self, text: str) -> None:
        self.status.config(text=text)

    def show_who(self) -> None:
        # put the name of the logged in user in the header, or nothing
        if self.user is None:
            self.who.config(text="")
        else:
            self.who.config(text=self.user.name)

    # ---------- images ----------

    def load_image(self, filename: str) -> tk.PhotoImage | None:
        path = asset_path(filename)
        if not os.path.exists(path):
            print("Picture not found: " + path)
            return None
        return tk.PhotoImage(file=path)
