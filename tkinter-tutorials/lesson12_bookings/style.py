# style.py - how the app looks: every colour, font and size, in one place
#
# No other file types a colour or a font. They all ask this one.
# NOTICE: this file imports nothing and runs nothing. It only defines a
# class. A file like this is safe for any other file to import.


class Style:
    # colours are text: a # and six characters, two each for red, green
    # and blue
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
