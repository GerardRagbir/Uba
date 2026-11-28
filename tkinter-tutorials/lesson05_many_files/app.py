# app.py - the App class: the window, and what happens when it is clicked
#
# This is the class from lesson 4, cut out of main.py and pasted here.
# Not one line inside the class changed. Only the two imports are new.

import tkinter as tk

# NOTICE: "from FILE import NAME". The file is style.py, written without
# the .py, and the name is the class inside it. After this line, the word
# Style means the same thing here as it does in style.py.
from style import Style


class App(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("UBA Taxi Booking")
        self.geometry("520x680")
        self.config(bg=Style.BACKGROUND)

        self.rides = 0

        heading = tk.Label(self, text="UBA Taxi Booking", font=Style.FONT_HEADING,
                           bg=Style.BACKGROUND, fg=Style.TEXT)
        heading.pack(pady=Style.PAD * 2)

        self.message = tk.Label(self, text="Where are you going today?", font=Style.FONT,
                                bg=Style.BACKGROUND, fg=Style.MUTED)
        self.message.pack(pady=Style.PAD)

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
        self.message.config(text="Rides asked for: " + str(self.rides), fg=Style.SUCCESS)

    def reset_clicked(self):
        self.rides = 0
        self.message.config(text="Where are you going today?", fg=Style.MUTED)

# NOTICE: there is no app = App() down here, and no mainloop. This file
# describes the app. It does not start it. Starting is main.py's job.

# TRY: run this file directly: python app.py. Nothing appears. Why?
