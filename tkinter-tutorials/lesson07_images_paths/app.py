# app.py - the App class: the window, and what happens when it is clicked
#
# Lesson 7: the app shows a picture. See add_image, about halfway down.

import os
import tkinter as tk

from paths import asset_path
from style import Style

# the fare for one person to each place, in TT dollars
FARES = {
    "Port of Spain": 60,
    "San Fernando": 120,
    "Chaguanas": 80,
    "Arima": 90,
    "Piarco Airport": 100,
}


class App(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("UBA Taxi Booking")
        self.geometry("520x680")
        self.config(bg=Style.BACKGROUND)

        # NOTICE: the picture is loaded ONCE and kept in self. It is then
        # used twice: as the little icon of the window, and on the page.
        self.logo = self.load_image("logo.png")
        if self.logo is not None:
            self.iconphoto(True, self.logo)

        self.add_image(self.logo, "UBA")
        self.add_heading("UBA Taxi Booking")
        self.add_label("How much is the fare?", Style.MUTED)
        self.message = self.add_label("Choose a trip below.")

        self.add_button("Arima, 1 person", lambda: self.show_fare("Arima"), main=True)
        self.add_button("Arima, 3 people", lambda: self.show_fare("Arima", 3))
        self.add_button("Piarco Airport, 2 people",
                        lambda: self.show_fare(passengers=2, place="Piarco Airport"))
        self.add_button("Exit", self.destroy)

    # ---------- images ----------

    # NOTICE: the return type has two possibilities. "tk.PhotoImage | None"
    # reads as "a picture, or nothing". Whoever calls this must check.
    def load_image(self, filename: str) -> tk.PhotoImage | None:
        path = asset_path(filename)

        # NOTICE: check before opening. A missing picture should cost us
        # the picture, not the whole app. Without this check, a missing
        # file stops the program before the window even appears.
        if not os.path.exists(path):
            print("Picture not found: " + path)
            return None

        # tk.PhotoImage reads PNG and GIF files. It cannot read JPG.
        return tk.PhotoImage(file=path)

    def add_image(self, image: tk.PhotoImage | None, text_if_missing: str) -> tk.Label:
        if image is None:
            # no picture, so show some words in its place
            label = tk.Label(self, text=text_if_missing, font=Style.FONT_HEADING,
                             bg=Style.YELLOW, fg=Style.TEXT, padx=Style.PAD, pady=Style.PAD)
        else:
            # NOTICE: image= in place of text=. A label can show either.
            label = tk.Label(self, image=image, bg=Style.BACKGROUND)
        label.pack(pady=Style.PAD * 2)
        return label

    # ---------- methods that make widgets ----------

    def add_heading(self, text: str) -> tk.Label:
        label = tk.Label(self, text=text, font=Style.FONT_HEADING,
                         bg=Style.BACKGROUND, fg=Style.TEXT)
        label.pack(pady=Style.PAD)
        return label

    def add_label(self, text: str, colour: str = Style.TEXT) -> tk.Label:
        label = tk.Label(self, text=text, font=Style.FONT,
                         bg=Style.BACKGROUND, fg=colour)
        label.pack(pady=Style.PAD)
        return label

    def add_button(self, text: str, command, main: bool = False) -> tk.Button:
        button = tk.Button(self, text=text, font=Style.FONT, width=Style.BUTTON_WIDTH,
                           command=command)
        if main:
            button.config(bg=Style.YELLOW, fg=Style.TEXT, font=Style.FONT_BOLD)
        button.pack(pady=5)
        return button

    # ---------- methods that do the work ----------

    def fare_for(self, place: str, passengers: int = 1) -> int:
        if place not in FARES:
            return 0
        return FARES[place] * passengers

    def say(self, text: str, colour: str = Style.TEXT) -> None:
        self.message.config(text=text, fg=colour)

    def show_fare(self, place: str, passengers: int = 1) -> None:
        fare = self.fare_for(place, passengers)
        if fare == 0:
            self.say("We do not go to " + place + " yet.", Style.ERROR)
            return
        self.say(place + " for " + str(passengers) + ": TT$" + str(fare), Style.SUCCESS)

# TRY: in __init__, change self.logo = ... to plain logo = ... and use
#      logo on the next three lines. Run it. No error, and no picture.
#      This is the most famous trap in tkinter. The README explains it.
# TRY: rename assets/logo.png to assets/logo2.png and run the app. What
#      appears in the window, and what in the terminal? Rename it back.
# TRY: make the picture twice the size with self.logo = self.logo.zoom(2)
#      on the line after it is loaded. Then try .subsample(2).
# TRY: put a PNG of your own in assets and show it under the logo.
