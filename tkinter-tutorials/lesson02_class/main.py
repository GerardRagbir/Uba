# ============================================================
# STOP 2 of 18 - the scaffold becomes a class
# You came from: lesson01_scaffold      Next stop: lesson03_labels_buttons
# ============================================================
# Run with: python main.py     (python3 main.py on Mac and Linux)
#
# The window on the screen is exactly the same as in lesson 1. Only the
# shape of the code has changed. Keep lesson01_scaffold/main.py open beside
# this file and match the lines up.

import tkinter as tk


# NOTICE: the brackets after the name. In uba-basic you wrote
# "class Pax(User):" to say "a Pax IS a User, with extras". This line says
# "an App IS a tkinter window, with extras". Everything a tk.Tk window can
# do, an App can do, because it inherits all of it.
class App(tk.Tk):

    def __init__(self):
        # NOTICE: this line must come first. It lets tk.Tk do its own
        # setting up, which is what actually makes the window. It is the
        # same super().__init__(...) you used in Pax, Driver and Admin.
        super().__init__()

        # NOTICE: in lesson 1 these lines said window.title(...). There is
        # no variable called window any more. Inside the class, the window
        # is called self, because the App object IS the window.
        self.title("UBA Taxi Booking")
        self.geometry("520x680")


# NOTICE: the class above is only the pattern. Nothing has been made yet.
# This line makes one App object from the pattern, which runs __init__.
app = App()

# show it, and wait. Still the last line.
app.mainloop()

# TRY: delete the line super().__init__() and run it. Read the LAST line
#      of the error. It is a strange one, and the README explains it.
# TRY: under app = App(), add print(type(app)) and print(isinstance(app, tk.Tk)).
#      What do the two lines tell you?
# TRY: give __init__ a second parameter: def __init__(self, title):
#      Use it in self.title(title), then make the app with App("My taxis").
