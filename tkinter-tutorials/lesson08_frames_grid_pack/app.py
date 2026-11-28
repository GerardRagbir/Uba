# app.py - the App class: the window, and what happens when it is clicked
#
# Lesson 8: the window is divided into three frames, and a form is laid
# out in rows and columns.
#
#     +--------------------------------+
#     | header   (logo and title)      |   a Frame, packed at the top
#     +--------------------------------+
#     |                                |
#     | body     (the form)            |   a Frame that takes what is left
#     |                                |
#     +--------------------------------+
#     | status   (one line of text)    |   a Label, packed at the bottom
#     +--------------------------------+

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

        self.logo = self.load_image("logo.png")
        if self.logo is not None:
            self.iconphoto(True, self.logo)

        # NOTICE: __init__ is now a table of contents. Each part of the
        # window is built by its own method.
        # NOTICE: the order. The status bar is packed BEFORE the body, even
        # though it is lower on the screen. When a window is made smaller,
        # pack gives space to widgets in the order they were packed, and
        # the last one is squeezed first. The body is the part that should
        # give way, so it goes last.
        self.build_header()
        self.build_status()
        self.build_body()

    # ---------- the three parts of the window ----------

    def build_header(self) -> None:
        # NOTICE: a Frame is an invisible box that holds other widgets. Its
        # parent is the window. Its children name IT as their parent.
        header = tk.Frame(self, bg=Style.DARK)

        # side="top" is where it goes. fill="x" stretches it across the
        # whole width (x is left to right, y is up and down).
        header.pack(side="top", fill="x")

        # NOTICE: these two have header as their parent, not self. And
        # inside the header we pack to the LEFT, so they sit side by side.
        # Each frame is laid out on its own, as if it were a small window.
        if self.logo is not None:
            tk.Label(header, image=self.logo, bg=Style.DARK).pack(
                side="left", padx=Style.PAD, pady=Style.PAD)
        tk.Label(header, text="UBA Taxi Booking", font=Style.FONT_HEADING,
                 bg=Style.DARK, fg=Style.YELLOW).pack(side="left", padx=Style.PAD)

    def build_status(self) -> None:
        # anchor="w" keeps the text at the left (west) of the label
        self.status = tk.Label(self, text="Ready.", font=Style.FONT_SMALL, anchor="w",
                               bg=Style.PANEL, fg=Style.MUTED, padx=Style.PAD, pady=5)
        self.status.pack(side="bottom", fill="x")

    def build_body(self) -> None:
        # NOTICE: expand=True. "Give me all the space nobody else wanted."
        # fill="both" then stretches the frame to cover that space.
        self.body = tk.Frame(self, bg=Style.BACKGROUND)
        self.body.pack(side="top", fill="both", expand=True)

        # a white "card" in the middle of the body. padx and pady given to
        # the Frame itself are space INSIDE its edge.
        card = tk.Frame(self.body, bg=Style.PANEL, padx=30, pady=25)
        card.pack(pady=40)

        # NOTICE: from here down, the parent is card and the placing is
        # done with grid, not pack. grid puts a widget in a cell of a
        # table: row 0 is the top row, column 0 is the left column.
        #
        #                 column 0          column 1
        #     row 0   [      How much is the fare?      ]   columnspan=2
        #     row 1   [ Destination ]  [ text box       ]
        #     row 2   [ Passengers  ]  [ text box       ]
        #     row 3   [          Work out the fare      ]   columnspan=2
        #     row 4   [          the answer             ]   columnspan=2

        title = self.make_label(card, "How much is the fare?", font=Style.FONT_BOLD)
        # columnspan=2 lets one widget stretch across two columns
        title.grid(row=0, column=0, columnspan=2, pady=(0, 15))

        # sticky says which side of its cell a widget holds on to, by
        # compass point. "e" is east: the label sits against the right of
        # its cell, close to its box.
        self.make_label(card, "Destination").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.destination_box = self.make_entry(card)
        self.destination_box.grid(row=1, column=1, padx=5, pady=5)

        self.make_label(card, "Passengers").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.passengers_box = self.make_entry(card)
        self.passengers_box.grid(row=2, column=1, padx=5, pady=5)

        # sticky="ew" holds on to east AND west, so the button stretches
        # from one side of its cell to the other
        button = self.make_button(card, "Work out the fare", self.fare_clicked, main=True)
        button.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(15, 5))

        self.answer = self.make_label(card, "", colour=Style.MUTED)
        self.answer.grid(row=4, column=0, columnspan=2)

        # NOTICE: card was PACKED into the body, and its children are
        # GRIDDED into card. That is fine. The rule is: inside any ONE
        # parent, use pack or grid, never both.

    # ---------- images ----------

    def load_image(self, filename: str) -> tk.PhotoImage | None:
        path = asset_path(filename)
        if not os.path.exists(path):
            print("Picture not found: " + path)
            return None
        return tk.PhotoImage(file=path)

    # ---------- methods that make widgets ----------
    # NOTICE: two changes since lesson 7. Each method now takes the PARENT,
    # because a widget may go in any frame. And they no longer pack. They
    # MAKE the widget and hand it back, and the caller decides where it
    # goes, with pack or grid. So the names changed from add_ to make_.

    def make_label(self, parent, text: str, colour: str = Style.TEXT,
                   font: tuple = Style.FONT) -> tk.Label:
        # a label takes the background colour of whatever it sits in
        return tk.Label(parent, text=text, font=font, bg=parent.cget("bg"), fg=colour)

    def make_entry(self, parent) -> tk.Entry:
        # NOTICE: Entry is new. It is a box the user types one line into.
        # It is the input() of a window. We read it later with .get().
        return tk.Entry(parent, font=Style.FONT, width=22, bg=Style.PANEL, fg=Style.TEXT,
                        insertbackground=Style.TEXT)

    def make_button(self, parent, text: str, command, main: bool = False) -> tk.Button:
        # highlightbackground only matters on a Mac: the colour around a button
        button = tk.Button(parent, text=text, font=Style.FONT, command=command,
                           highlightbackground=parent.cget("bg"))
        if main:
            button.config(bg=Style.YELLOW, fg=Style.TEXT, font=Style.FONT_BOLD)
        return button

    # ---------- methods that do the work ----------

    def fare_for(self, place: str, passengers: int = 1) -> int:
        if place not in FARES:
            return 0
        return FARES[place] * passengers

    def set_status(self, text: str) -> None:
        self.status.config(text=text)

    def fare_clicked(self) -> None:
        # NOTICE: .get() gives what is in the box NOW, and it is ALWAYS
        # text, the same as input(). The 3 a user types arrives as "3".
        place = self.destination_box.get()
        passengers = int(self.passengers_box.get())

        fare = self.fare_for(place, passengers)
        if fare == 0:
            self.answer.config(text="We do not go to " + place + " yet.", fg=Style.ERROR)
            self.set_status("No fare found.")
            return
        self.answer.config(text="TT$" + str(fare), fg=Style.SUCCESS)
        self.set_status("Fare worked out for " + place + ".")

# TRY: type Arima and 2, and click the button. Then type arima, with a
#      small a. Then type Arima with a space after it. Who is at fault,
#      the user or the program?
# TRY: leave Passengers empty and click. Then type "two". Read the last
#      line of the error in the terminal. The window said nothing at all
#      to the user. Lesson 9 is about exactly this.
# TRY: swap self.build_status() and self.build_body() in __init__. Run
#      it, then drag the window to make it very short. What disappears?
# TRY: change sticky="e" to sticky="w" on the two labels.
# TRY: add a third row to the form, "Pickup", above Destination. Which
#      row numbers have to change?
# TRY: add title.pack() after the grid lines and run it. Read the error.
#      It is tkinter telling you the pack-or-grid rule.
