# app.py - the App class: the window, and what happens when it is clicked
#
# Lesson 6: the repeated widget code is gathered into methods, and every
# method says what it takes and what it gives back.

import tkinter as tk

from style import Style

# the fare for one person to each place, in TT dollars.
# a dictionary: the key is the place (str), the value is the fare (int).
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

        # NOTICE: compare this with lesson 5. Each widget is now ONE short
        # line, and the line says what the widget is for, not how it is
        # built. The "how" has moved into the methods below.
        self.add_heading("UBA Taxi Booking")
        self.add_label("How much is the fare?", Style.MUTED)

        # NOTICE: add_label gives the label back, and we keep it, because
        # say() changes it later.
        self.message = self.add_label("Choose a trip below.")

        # NOTICE: lambda. show_fare needs to be told a place, and a button
        # can only be given a function WITHOUT brackets. "lambda:" wraps
        # the call up so that it runs later, when clicked. Read it as
        # "when clicked, do this".
        self.add_button("Arima, 1 person", lambda: self.show_fare("Arima"))
        self.add_button("Arima, 3 people", lambda: self.show_fare("Arima", 3))
        self.add_button("Piarco Airport, 2 people",
                        lambda: self.show_fare(passengers=2, place="Piarco Airport"))
        self.add_button("Point Fortin, 1 person", lambda: self.show_fare("Point Fortin"))

        # no lambda needed here: self.destroy takes nothing
        self.add_button("Exit", self.destroy)

    # ---------- methods that make widgets ----------

    # NOTICE: how to read a "def" line.
    #     def add_label(self, text: str, colour: str = Style.TEXT) -> tk.Label:
    #         self            this app. Python fills it in. You never pass it.
    #         text: str       you must give this, and it should be text
    #         colour: str = Style.TEXT
    #                         you MAY give this. Leave it out and it is Style.TEXT
    #         -> tk.Label     what the method gives back
    def add_heading(self, text: str) -> tk.Label:
        label = tk.Label(self, text=text, font=Style.FONT_HEADING,
                         bg=Style.BACKGROUND, fg=Style.TEXT)
        label.pack(pady=Style.PAD * 2)
        return label

    def add_label(self, text: str, colour: str = Style.TEXT) -> tk.Label:
        label = tk.Label(self, text=text, font=Style.FONT,
                         bg=Style.BACKGROUND, fg=colour)
        label.pack(pady=Style.PAD)
        return label

    # NOTICE: command has no type written. It is a function to call later.
    # The proper name for that type is Callable, from Python's typing
    # module. Look it up when you are curious. We keep the line short.
    def add_button(self, text: str, command, main: bool = False) -> tk.Button:
        button = tk.Button(self, text=text, font=Style.FONT, width=Style.BUTTON_WIDTH,
                           command=command)
        if main:
            # the one important button on a screen is yellow and bold
            button.config(bg=Style.YELLOW, fg=Style.TEXT, font=Style.FONT_BOLD)
        button.pack(pady=5)
        return button

    # ---------- methods that do the work ----------

    # NOTICE: this method touches no widget. It takes values, works
    # something out, and RETURNS the answer. It does not print it and it
    # does not put it on the screen. That keeps it useful to any screen.
    def fare_for(self, place: str, passengers: int = 1) -> int:
        if place not in FARES:
            return 0
        return FARES[place] * passengers

    # NOTICE: "-> None" means the method gives nothing back. It is called
    # for what it DOES (changing the screen), not for an answer.
    def say(self, text: str, colour: str = Style.TEXT) -> None:
        self.message.config(text=text, fg=colour)

    # NOTICE: one method calling two others, through self. This is why
    # every method takes self: it is how they find each other, and how
    # they find self.message.
    def show_fare(self, place: str, passengers: int = 1) -> None:
        fare = self.fare_for(place, passengers)
        if fare == 0:
            self.say("We do not go to " + place + " yet.", Style.ERROR)
            return
        self.say(place + " for " + str(passengers) + ": TT$" + str(fare), Style.SUCCESS)

# TRY: add a button for San Fernando for 4 people. One line.
# TRY: call self.add_button("Broken") in __init__, with no command. Read
#      the last line of the error. Python is counting your arguments.
# TRY: change a lambda to lambda: self.show_fare("Arima", "3") with the 3
#      in quotes. Run it and click. What does the message say? Python did
#      not stop you. The ": int" is a note for people, not a guard.
# TRY: take "self." off the front of self.fare_for(...) inside show_fare
#      and click a button. Read the error in the terminal.
# TRY: give add_button's "main" parameter a use: make the first button
#      the main one with self.add_button(..., ..., main=True).
