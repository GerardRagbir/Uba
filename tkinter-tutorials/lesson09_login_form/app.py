# app.py - the App class: the window that every page sits inside
#
# Lesson 9: the middle of the window is now a PAGE, a class of its own in
# the pages folder. The App builds the parts that never change (the header
# and the status line) and puts a page between them.
#
#     +--------------------------------+
#     | header   (logo and title)      |   built here
#     +--------------------------------+
#     |                                |
#     | body     (a page)              |   built in pages/
#     |                                |
#     +--------------------------------+
#     | status   (one line of text)    |   built here
#     +--------------------------------+

import os
import tkinter as tk

# NOTICE: "pages.login_page" is a path written with a dot: the file
# login_page.py inside the folder pages.
from pages.login_page import LoginPage
from paths import asset_path
from style import Style


class App(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("UBA Taxi Booking")
        self.geometry("520x680")
        self.config(bg=Style.BACKGROUND)

        self.logo = self.load_image("logo.png")
        if self.logo is not None:
            self.iconphoto(True, self.logo)

        self.build_header()
        self.build_status()
        self.build_body()

    # ---------- the three parts of the window ----------

    def build_header(self) -> None:
        header = tk.Frame(self, bg=Style.DARK)
        header.pack(side="top", fill="x")
        if self.logo is not None:
            tk.Label(header, image=self.logo, bg=Style.DARK).pack(
                side="left", padx=Style.PAD, pady=Style.PAD)
        tk.Label(header, text="UBA Taxi Booking", font=Style.FONT_HEADING,
                 bg=Style.DARK, fg=Style.YELLOW).pack(side="left", padx=Style.PAD)

    def build_status(self) -> None:
        self.status = tk.Label(self, text="Ready.", font=Style.FONT_SMALL, anchor="w",
                               bg=Style.PANEL, fg=Style.MUTED, padx=Style.PAD, pady=5)
        self.status.pack(side="bottom", fill="x")

    def build_body(self) -> None:
        self.body = tk.Frame(self, bg=Style.BACKGROUND)
        self.body.pack(side="top", fill="both", expand=True)

        # NOTICE: two arguments. self.body is the page's parent, the frame
        # it sits inside. self is this App, handed over so that the page
        # can call our methods, such as set_status.
        self.page = LoginPage(self.body, self)
        self.page.pack(fill="both", expand=True)

    # ---------- things a page may ask the app to do ----------

    def set_status(self, text: str) -> None:
        self.status.config(text=text)

    # ---------- images ----------

    def load_image(self, filename: str) -> tk.PhotoImage | None:
        path = asset_path(filename)
        if not os.path.exists(path):
            print("Picture not found: " + path)
            return None
        return tk.PhotoImage(file=path)
