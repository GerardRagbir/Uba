# where_am_i.py - a small experiment. It is not part of the app.
#
# Run it twice, from two different places, and compare what it prints.
#
#   1. From inside this lesson's folder:
#          python where_am_i.py                           Windows
#          python3 where_am_i.py                          Mac and Linux
#
#   2. From the folder above it:
#          cd ..
#          python lesson07_images_paths\where_am_i.py     Windows
#          python3 lesson07_images_paths/where_am_i.py    Mac and Linux

import os

# the folder your TERMINAL was in when you pressed Enter.
# cwd is short for "current working directory".
print("The terminal is in:    ", os.getcwd())

# __file__ is a variable Python fills in for every file: the path of the
# file this line is written in.
print("This file is:          ", os.path.abspath(__file__))
print("This file's folder is: ", os.path.dirname(os.path.abspath(__file__)))

print()

# a RELATIVE path: no drive letter and no slash at the front.
# The computer starts looking from wherever the terminal is.
relative = os.path.join("assets", "logo.png")
print("Relative path:", relative)
print("   found?", os.path.exists(relative))

# an ABSOLUTE path built from this file's own folder.
# It starts from the top of the disk, so the terminal no longer matters.
here = os.path.dirname(os.path.abspath(__file__))
absolute = os.path.join(here, "assets", "logo.png")
print("Absolute path:", absolute)
print("   found?", os.path.exists(absolute))

# NOTICE: on the second run, the first line and the "Relative path found?"
# line changed. Nothing else did. The file did not move. The place the
# computer STARTED LOOKING FROM moved.
