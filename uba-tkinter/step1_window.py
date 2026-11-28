# ============================================================
# STOP 1 of 5 - step1_window.py - a window, a label and a button
# Read README.md first.          Next stop: step2_login.py
# ============================================================
# Run with: python step1_window.py     (python3 step1_window.py on Mac and Linux)
#
# There is no taxi app in this file. It is the smallest tkinter program
# worth writing, so that the new ideas are met on their own first.

# tkinter comes with Python. "as tk" lets us write tk. instead of tkinter.
import tkinter as tk

# 1. make the window
window = tk.Tk()
window.title("My first window")
window.geometry("300x150")      # width x height, in pixels

# 2. make a label and put it in the window
# NOTICE: two separate jobs. tk.Label(...) MAKES the label, and .pack()
# PUTS it in the window, under whatever was packed before it. A widget
# that is never packed is never seen.
greeting = tk.Label(window, text="Hello")
greeting.pack()


# 3. a function for the button to call
def say_welcome():
    # .config changes a widget that is already on the screen
    greeting.config(text="Welcome to UBA!")


# 4. make a button and tell it which function to call when clicked
# NOTICE: command=say_welcome has no brackets. It means "call this later,
# when somebody clicks". With brackets it would run now, before the window
# has even appeared, and the button would do nothing.
tk.Button(window, text="Click me", command=say_welcome).pack()

# 5. show the window and wait
# NOTICE: this line replaces the "while True" loop of the console app.
# The program stops here and waits for clicks until the window is closed.
# It is always the last line.
window.mainloop()

# TRY: put brackets on command=say_welcome() and run it. What does the label
#      say before you click anything? What happens when you click?
# TRY: delete the line greeting.pack() and run it. Where did the label go?
# TRY: add a second button that changes the label back to "Hello".
