# pages/route_map.py - a map that shows one trip
#
# The map comes from a library called tkintermapview, which must be
# installed (see requirements.txt). It draws OpenStreetMap, the free map
# of the world that anybody can edit, and it fetches the pictures of the
# map from the internet as you look around.

import tkinter as tk

from places import position_of
from style import Style
from widgets import make_label

# NOTICE: an import that is ALLOWED to fail. If the library is not
# installed, "import tkintermapview" raises ImportError, and without the
# try that would stop the whole app before the window opened. A map is
# nice to have. Booking a ride should work without one. So we catch the
# error and remember, as None, that there is no map library.
try:
    import tkintermapview
except ImportError:
    tkintermapview = None

# the middle of Trinidad, and how far to zoom in to see all of it.
# Zoom 0 is the whole world. Each step up shows half as much, twice as big.
ISLAND_CENTRE = (10.45, -61.30)
ISLAND_ZOOM = 9


# NOTICE: the same move as BasePage and LoginPage. A RouteMap IS a Frame,
# with a map built into it. Whoever uses it places it like any widget and
# calls one method, show_trip. Everything the library needs is in here
# and nowhere else. If we ever change map library, this is the only file
# that changes.
class RouteMap(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg=Style.PANEL)

        # None means "there is no map to draw on"
        self.map = None

        if tkintermapview is None:
            # no library: say so, kindly, where the map would have been
            note = make_label(self, "The map is switched off.\n\n"
                                    "To switch it on, install its library:\n"
                                    "python -m pip install -r requirements.txt",
                              colour=Style.MUTED, font=Style.FONT_SMALL)
            note.pack(padx=30, pady=60)
            return

        # width and height are in pixels
        self.map = tkintermapview.TkinterMapView(self, width=400, height=440, corner_radius=0)
        self.map.pack()

        # NOTICE: OpenStreetMap is free to use on one condition: you say
        # where the map came from, wherever you show it. This line is not
        # decoration. It is the licence.
        make_label(self, "Map data \u00a9 OpenStreetMap contributors",
                   colour=Style.MUTED, font=Style.FONT_SMALL).pack(anchor="e")

        self.show_island()

    def show_island(self) -> None:
        self.map.set_position(ISLAND_CENTRE[0], ISLAND_CENTRE[1])
        self.map.set_zoom(ISLAND_ZOOM)

    def show_trip(self, pickup: str, destination: str) -> None:
        # shows a pin for the pickup, a pin for the destination, and a
        # line between them. Either name may be "" if not chosen yet.
        if self.map is None:
            return                          # no library: nothing to do

        # wipe what was drawn for the last trip, and start again.
        # The same idea as drawing a whole page again.
        self.map.delete_all_marker()
        self.map.delete_all_path()

        start = position_of(pickup)         # (latitude, longitude), or None
        end = position_of(destination)

        if start is not None:
            self.map.set_marker(start[0], start[1], text="Pickup: " + pickup)
        if end is not None:
            self.map.set_marker(end[0], end[1], text="To: " + destination)

        if start is None and end is None:
            self.show_island()
            return

        if start is None or end is None or start == end:
            # only one place to show: put it in the middle
            place = start
            if place is None:
                place = end
            self.map.set_position(place[0], place[1])
            self.map.set_zoom(11)
            return

        # NOTICE: a straight line, as the crow flies. It is NOT the road.
        # Working out the road needs a routing service, which is a much
        # bigger subject. The README says where to look.
        self.map.set_path([start, end])

        # zoom so that both pins fit, with a little room around them.
        # The box is named by its top-left corner (furthest north, furthest
        # west) and its bottom-right corner (furthest south, furthest east).
        room = 0.06
        north = max(start[0], end[0]) + room
        south = min(start[0], end[0]) - room
        west = min(start[1], end[1]) - room
        east = max(start[1], end[1]) + room
        self.map.fit_bounding_box((north, west), (south, east))

# TRY: change ISLAND_ZOOM to 6, then to 12.
# TRY: add Tobago's airport to places.py. It needs a fare and a position.
#      How many files did you have to change for it to appear on the
#      form AND on the map?
# TRY: uninstall the library (python -m pip uninstall tkintermapview) and
#      run the app. Then book a ride. Install it again.
# TRY: switch your wifi off and open the booking form. What still works?
