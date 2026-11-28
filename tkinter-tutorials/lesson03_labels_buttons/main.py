# ============================================================
# STOP 3 of 18 - labels and buttons
# You came from: lesson02_class      Next stop: lesson04_style_class
# ============================================================
# Run with: python main.py     (python3 main.py on Mac and Linux)
#
# The window gets its first widgets. A widget is anything you can see in
# a window: a label, a button, a text box. This lesson uses two kinds.
#     Label   shows text. It is the print() of a window.
#     Button  calls a function when it is clicked.

import tkinter as tk


class App(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("UBA Taxi Booking")
        self.geometry("520x680")

        # an ordinary attribute, like self.name in the User class. The app
        # remembers how many rides have been asked for.
        self.rides = 0

        # NOTICE: two separate jobs on two lines. tk.Label(...) MAKES the
        # label. .pack() PUTS it in the window, under whatever was packed
        # before. A widget that is never packed is never seen.
        # NOTICE: the first thing in the brackets is always the PARENT, the
        # thing this widget sits inside. Here that is self, the window.
        heading = tk.Label(self, text="UBA Taxi Booking", font=("Arial", 20, "bold"))
        heading.pack(pady=20)

        # NOTICE: this label is kept as self.message and the heading was
        # not. The heading never changes, so nobody needs to find it again.
        # This one is changed later by book_clicked, a different method, and
        # self is the only way one method can reach what another one made.
        self.message = tk.Label(self, text="Where are you going today?")
        self.message.pack(pady=10)

        # NOTICE: command=self.book_clicked has no brackets. It means "call
        # this later, when somebody clicks". With brackets it would be
        # called right now, once, while the window is still being built.
        book_button = tk.Button(self, text="Book a ride", width=20, command=self.book_clicked)
        book_button.pack(pady=5)

        # when a widget is not needed again, make it and pack it in one line
        tk.Button(self, text="Start again", width=20, command=self.reset_clicked).pack(pady=5)

        # NOTICE: self.destroy came with tk.Tk. It closes the window, which
        # ends mainloop. We inherited a working Exit button.
        tk.Button(self, text="Exit", width=20, command=self.destroy).pack(pady=5)

    # NOTICE: these two are methods, functions that belong to the class.
    # They are written at the same depth as __init__, not inside it.

    def book_clicked(self):
        self.rides = self.rides + 1
        # .config changes a widget that is already on the screen
        self.message.config(text="Rides asked for: " + str(self.rides))

    def reset_clicked(self):
        self.rides = 0
        self.message.config(text="Where are you going today?")


app = App()
app.mainloop()

# TRY: put brackets on command=self.book_clicked() and run it. What does
#      the message say before you click anything? What does clicking do?
# TRY: delete the line self.message.pack(pady=10). Click Book a ride.
#      There is no error. Why not, and where did the label go?
# TRY: change self.message to plain message in __init__ (both lines), run
#      it and click Book a ride. Read the last line of the error in the
#      terminal. Notice that the window stays open.
# TRY: add a label under the buttons that shows the total fare, at TT$60
#      a ride. Which method has to change it?
