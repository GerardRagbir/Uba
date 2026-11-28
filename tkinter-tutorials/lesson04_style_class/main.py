# ============================================================
# STOP 4 of 18 - a style class
# You came from: lesson03_labels_buttons      Next stop: lesson05_many_files
# ============================================================
# Run with: python main.py     (python3 main.py on Mac and Linux)
#
# The app gets its colours. More important is WHERE the colours are
# written: once, in a class called Style, and nowhere else.

import tkinter as tk


# NOTICE: this class has no __init__ and no self. The names below belong to
# the class itself, not to an object made from it. So we never write
# Style(). We write Style.YELLOW and get the value straight from the class.
# Think of it as a labelled box of settings.
class Style:
    # colours are text: a # and six characters, two each for red, green
    # and blue. Search the web for "colour picker" to find your own.
    BACKGROUND = "#FFF8E1"      # the window: a pale cream
    PANEL = "#FFFFFF"           # boxes that sit on the background
    TEXT = "#212121"            # nearly black
    MUTED = "#616161"           # grey, for less important text
    YELLOW = "#FBC02D"          # taxi yellow, for the main button
    DARK = "#212121"            # the bar across the top
    ERROR = "#C62828"           # red, for messages about mistakes
    SUCCESS = "#2E7D32"         # green, for messages about things that worked

    # a font is a tuple: (name, size) or (name, size, style)
    FONT = ("Arial", 12)
    FONT_BOLD = ("Arial", 12, "bold")
    FONT_HEADING = ("Arial", 20, "bold")
    FONT_SMALL = ("Arial", 10)

    # sizes are whole numbers
    BUTTON_WIDTH = 22           # in characters
    PAD = 10                    # in pixels

# NOTICE: the names are in CAPITALS. Python does not care. It is a promise
# between programmers: "this is a constant, set once, never changed while
# the program runs".


class App(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("UBA Taxi Booking")
        self.geometry("520x680")

        # .config works on the window too. bg is short for background.
        self.config(bg=Style.BACKGROUND)

        self.rides = 0

        # NOTICE: bg and fg. bg is the colour behind the text, fg (short
        # for foreground) is the colour of the text. A label does not take
        # its parent's colour, so every label is told its bg.
        heading = tk.Label(self, text="UBA Taxi Booking", font=Style.FONT_HEADING,
                           bg=Style.BACKGROUND, fg=Style.TEXT)
        heading.pack(pady=Style.PAD * 2)

        self.message = tk.Label(self, text="Where are you going today?", font=Style.FONT,
                                bg=Style.BACKGROUND, fg=Style.MUTED)
        self.message.pack(pady=Style.PAD)

        # the main button of the screen is yellow. The others are plain.
        book_button = tk.Button(self, text="Book a ride", font=Style.FONT_BOLD,
                                width=Style.BUTTON_WIDTH, bg=Style.YELLOW, fg=Style.TEXT,
                                command=self.book_clicked)
        book_button.pack(pady=5)

        tk.Button(self, text="Start again", font=Style.FONT, width=Style.BUTTON_WIDTH,
                  command=self.reset_clicked).pack(pady=5)
        tk.Button(self, text="Exit", font=Style.FONT, width=Style.BUTTON_WIDTH,
                  command=self.destroy).pack(pady=5)

    def book_clicked(self):
        self.rides = self.rides + 1
        # NOTICE: .config can change several things at once
        self.message.config(text="Rides asked for: " + str(self.rides), fg=Style.SUCCESS)

    def reset_clicked(self):
        self.rides = 0
        self.message.config(text="Where are you going today?", fg=Style.MUTED)


app = App()
app.mainloop()

# TRY: change Style.BACKGROUND to "#E3F2FD" and run it. How many lines did
#      you have to change to recolour the whole window?
# TRY: change FONT_HEADING to size 28.
# TRY: add a new colour to Style called LINK, and use it for a new label.
# TRY: write fg=Style.GREEN somewhere and run it. Read the error. Python
#      caught your spelling mistake. Would it have caught fg="#2E7D23"?
