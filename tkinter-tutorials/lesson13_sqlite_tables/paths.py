# paths.py - where the app's files are
#
# No other file builds a path by hand. They ask this one. So if a folder is
# ever renamed or moved, this is the only file that changes.

import os

# the folder this file sits in, which is the app's folder (see lesson 7)
APP_FOLDER = os.path.dirname(os.path.abspath(__file__))

# pictures the app shows. They never change while the app runs.
ASSETS_FOLDER = os.path.join(APP_FOLDER, "assets")

# what the app remembers. This changes every time somebody registers.
DATA_FOLDER = os.path.join(APP_FOLDER, "data")


def asset_path(filename: str) -> str:
    # the full path of a file in the assets folder
    return os.path.join(ASSETS_FOLDER, filename)


def data_path(filename: str) -> str:
    # the full path of a file in the data folder
    return os.path.join(DATA_FOLDER, filename)
