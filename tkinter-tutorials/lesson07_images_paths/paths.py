# paths.py - where the app's files are
#
# No other file builds a path by hand. They ask this one. So if a folder is
# ever renamed or moved, this is the only file that changes.

import os

# NOTICE: read this line from the inside out.
#     __file__                       the path of THIS file, paths.py
#     os.path.abspath(...)           made absolute: from the top of the disk
#     os.path.dirname(...)           with the file name taken off the end
# What is left is the folder paths.py sits in, which is the app's folder.
# It is right on your computer, on mine, and wherever the terminal is.
APP_FOLDER = os.path.dirname(os.path.abspath(__file__))

# NOTICE: os.path.join puts the right separator between the pieces: \ on
# Windows and / on Mac and Linux. We never type either one ourselves.
ASSETS_FOLDER = os.path.join(APP_FOLDER, "assets")


def asset_path(filename: str) -> str:
    # the full path of a file in the assets folder
    return os.path.join(ASSETS_FOLDER, filename)


# TRY: add print(APP_FOLDER) and print(asset_path("logo.png")) at the
#      bottom, and run this file by itself: python paths.py
#      Is the separator \ or / on your computer?
