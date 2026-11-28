# Lesson 18 - a map on the booking form

The last lesson is a reward. The booking form gets a map: choose a pickup
and a destination, and two pins and a line appear on a real map of
Trinidad.

It is also the first time in eighteen lessons that the app needs something
that does not come with Python. That is the real subject here: **how to
bring somebody else's code into your program without letting it take the
program over.**

## Set up and run

The app runs without the map. Try that first:

```
python main.py            Windows
python3 main.py           Mac and Linux
```

Log in as `gerard` (`pax123`) and open **Book a ride**. Where the map
should be, there is a note saying it is switched off. Everything else
works. Book a ride to prove it.

Now install the map library. This project has a `requirements.txt`, so it
is one command. Use a virtual environment if you know how (section 1 of
`uba-tkinter/README.md` explains them, and the folder to check when things
go wrong):

```
python -m venv .venv                                Windows
.venv\Scripts\activate
python -m pip install -r requirements.txt

python3 -m venv .venv                               Mac and Linux
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Run the app again, with the internet on. Open **Book a ride** and choose
two places.

## What changed from lesson 16

| File | What happened |
|---|---|
| `requirements.txt` | **New.** One line: `tkintermapview`. |
| `pages/route_map.py` | **New.** The `RouteMap` class. The only file that touches the map library. |
| `places.py` | The position of each place, and `distance_km`. |
| `pages/customer_page.py` | The booking form puts a `RouteMap` beside itself and tells it the trip. |
| `app.py` | A wider window. |
| `two_drivers.py` | Removed. It was an experiment for lesson 16. |
| everything else | Not changed. |

## 1. A library from outside

Until now every `import` was one of two kinds:

| Kind | Examples | How you get it |
|---|---|---|
| Comes with Python | `tkinter`, `sqlite3`, `os`, `datetime`, `math` | already there |
| Our own files | `style`, `models`, `database` | they are in the folder |

`tkintermapview` is a third kind. Somebody else wrote it, it lives on the
internet, and it must be installed with `pip` before `import` can find it.

Installing it brings other libraries along: Pillow for pictures, requests
for fetching things from the web, and several more. Type
`python -m pip list` afterward and count. You asked for one. This is normal
and worth knowing: **every library you add is really a small crowd**, each
with its own authors, versions and faults. Add them deliberately.

## 2. An import that is allowed to fail

```python
try:
    import tkintermapview
except ImportError:
    tkintermapview = None
```

Without the `try`, a missing library stops the app on the first line, with
`ModuleNotFoundError`, before the window opens. A customer could not book a
ride because of a picture.

So the import is tried, and if it fails we remember that as `None`. Later:

```python
if tkintermapview is None:
    # show a note where the map would be
    return
```

This is the same decision as `load_image` in lesson 7, where a missing logo
cost us the logo and not the app. Sort the features of any program into two
piles:

| Pile | If it fails | In this app |
|---|---|---|
| **Must have** | stop, and say why | the database, the login |
| **Nice to have** | carry on without it, and say so kindly | the logo, the map |

Do this on purpose, for each feature, before it fails in front of somebody.

## 3. Somebody else's code stays in one file

Search the whole lesson for the word `tkintermapview`. It is in
`requirements.txt` and in `pages/route_map.py`. Nowhere else.

The booking form does not know which library draws the map. It knows this
much:

```python
self.map = RouteMap(self.card)
self.map.grid(row=0, column=2, rowspan=self.row, sticky="n", padx=(25, 0))
...
self.map.show_trip(pickup, destination)
```

`RouteMap` is our own class, with one method that matters, `show_trip`,
which takes two place names. Inside it is everything the library needs:
pins, paths, zoom levels, bounding boxes.

You have seen this before. In lesson 14, the pages did not know whether
the store was a file or a database, and swapping one for the other touched
two lines. `RouteMap` is the same wall, around a different thing. If the
library is abandoned next year, or you find a better one, **one file
changes**.

When you bring in outside code, wrap it in a small class of your own and
let the rest of the program talk only to that.

## 4. Where a place is

```python
POSITIONS = {
    "Port of Spain": (10.6549, -61.5019),
    "Arima": (10.6372, -61.2823),
}
```

Every point on the Earth has two numbers:

| | Measures | Trinidad |
|---|---|---|
| **Latitude** | how far north of the equator, in degrees | about 10 |
| **Longitude** | how far east of Greenwich. West is negative. | about -61 |

Each position is a **tuple** of two `float`s. A tuple is right for this:
two values that belong together, in a fixed order, that never change.
Latitude is always first. Swap them and your pin lands in the sea off
Antarctica, which is the most common mistake in all of mapping.

`distance_km` uses those numbers to work out how far apart two places are.
You do not need to follow its arithmetic. Notice its shape instead: two
names in, one `float` out, nothing shown. Like `fare_to` and the checks in
`validation.py`, it can be tried from a Python prompt with no window.

## 5. How the map gets its picture

The map is not one picture. It is a grid of small square pictures called
**tiles**, each 256 pixels across, fetched from the internet as you look
around.

| Zoom | You see |
|---|---|
| 0 | the whole world, in one tile |
| 9 | Trinidad |
| 13 | a town |
| 17 | a street |

Each step up shows half as much, twice as large. That is why the map needs
the internet, and why it fills in piece by piece on a slow connection.
Switch your wifi off and open the form: the pins and the line still appear,
on grey. The app carries on.

The tiles come from **OpenStreetMap**, a map of the world made by
volunteers and free for anybody to use. There are two conditions, and you
should know them before you build anything on it:

- **Say where the map came from.** The line under the map, "Map data ©
  OpenStreetMap contributors", is required by the licence.
- **Do not lean on it heavily.** The tile servers are paid for by
  donations. A class of students looking at a map is fine. An app with
  thousands of users must get its tiles elsewhere. The policy is at
  <https://operations.osmfoundation.org/policies/tiles/>.

## 6. A third column, and `rowspan`

The form is a grid of two columns, built row by row since lesson 11. The
map goes in a third column, and stretches down past every row of the form:

```python
self.map.grid(row=0, column=2, rowspan=self.row, sticky="n", padx=(25, 0))
```

`rowspan` was in the table in lesson 8 and has waited until now. `self.row`
is the page's own count of how many rows it has used, so the map is always
as tall as the form, however many boxes the form gains.

## 7. What the line on the map is not

The line between the pins is straight. It is not the road. The distance is
"as the crow flies", and a taxi is not a crow.

Working out the real route, along real roads, is called **routing**, and it
is done by a service you send two positions to. It is beyond this course,
and now within your reach: it is a web request (`uba` shows how those
work), an answer made of many positions, and a call to `set_path` with all
of them. Look up OSRM or OpenRouteService when you are curious.

## Exercises

1. Do the four TRYs at the bottom of `pages/route_map.py`.
2. Show the same map on the driver's **Rides waiting** page, for the ride
   that is clicked. A `Listbox` announces a click with the event
   `<<ListboxSelect>>`. How much of `RouteMap` did you have to change?
3. The fare depends only on the destination, as it has since `uba-basic`.
   Make it depend on the distance: a flag fall of TT$20 and TT$3 a
   kilometre. Which function changes? Does any page?
4. Add a new place by right-clicking it on <https://www.openstreetmap.org>
   and reading its position. Put the latitude and longitude the wrong way
   round first, on purpose, and find your pin.
5. The library can look up an address: `self.map.set_address("Arima,
   Trinidad")`. Try it. What does it need that `set_position` does not?
6. Write the four-question table from lesson 11 for `RouteMap`. What is
   it, what does it know, what can it do, who does it work with?

## Things this version does not do well

- **The line is straight** and the distance is not the driving distance.
- **No internet, no map.** The library can keep tiles in a file for use
  offline. Its page explains how.
- **The window is a fixed size**, and wider than a small laptop screen
  likes.
- **We depend on a library kept up by volunteers.** If it stops working
  with a future Python, the map is gone until somebody fixes it. That is
  the price of every dependency, and the reason for section 3.
- Everything on the list at the end of lesson 16 is still true.

The library's own page, with every method it has:
<https://github.com/TomSchimansky/TkinterMapView>.

## The end of the trail

Go back and run `lesson01_scaffold`. Seven lines and an empty window.

Everything since has been added to that, one idea at a time: a class, a
label, a style, a second file, a method, a picture, a frame, a form, a
file, three kinds of user, a booking, a database, a column we forgot, a
rule that cannot be broken, and a map. None of the steps was large. That is
how every program you will ever use was built.

Where to go from here in this repo:

| Folder | What it adds |
|---|---|
| `uba-gui` | the same app as web pages, with NiceGUI |
| `uba-advanced` | hashed passwords and a "forgot password" flow, on sqlite3 |
| `uba` | the same app as a real system: a web API, PostgreSQL, Docker and the rest |

You will recognise `User`, `Driver`, `Admin` and `Booking` in all of them,
and `Customer` under its other name, `Pax`.
