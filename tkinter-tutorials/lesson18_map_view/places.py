# places.py - where UBA goes, what it costs, when it runs, and where it all is
#
# NOTICE: no class here. This is information, not a thing that does
# anything, so a dictionary and one function are enough. Not everything
# needs to be a class.

import math

# the fare to each destination, in TT dollars, wherever you start from
FARES = {
    "Port of Spain": 60,
    "San Fernando": 120,
    "Chaguanas": 80,
    "Arima": 90,
    "Piarco Airport": 100,
}

# the names alone, as a list, for the dropdowns
PLACES = list(FARES.keys())

# where each place is on the Earth: (latitude, longitude), in degrees.
# Latitude is how far north of the equator. Longitude is how far east of
# Greenwich, in London, so Trinidad, which is to the west, has a minus.
# NOTICE: each value is a tuple of two floats. To find a place of your
# own, right-click it on https://www.openstreetmap.org and choose
# "Show address". The two numbers are in the web address.
POSITIONS = {
    "Port of Spain": (10.6549, -61.5019),
    "San Fernando": (10.2796, -61.4589),
    "Chaguanas": (10.5167, -61.4111),
    "Arima": (10.6372, -61.2823),
    "Piarco Airport": (10.5954, -61.3372),
}


# the times a ride can be booked for: every hour from 06:00 to 22:00.
# NOTICE: zfill(2) pads a number with a zero in front, so 6 becomes "06".
# Times written this way sort correctly as text, the same as our dates.
TIMES = []
for hour in range(6, 23):
    TIMES.append(str(hour).zfill(2) + ":00")


def fare_to(destination: str) -> int:
    # the fare to a place, or 0 if we do not go there
    if destination not in FARES:
        return 0
    return FARES[destination]


def position_of(place: str) -> tuple | None:
    # the (latitude, longitude) of a place, or None if we do not know it
    if place not in POSITIONS:
        return None
    return POSITIONS[place]


def distance_km(first: str, second: str) -> float:
    # the distance between two places in a straight line, in kilometres,
    # or 0.0 if either place is unknown.
    #
    # NOTICE: you do not need to follow the arithmetic. It is the
    # "haversine" formula for the distance between two points on a ball,
    # and it is in every textbook. What matters is the shape: two names
    # go in, one float comes out, and nothing is shown. Like fare_to, it
    # can be used by any page, and tested without a window.
    start = position_of(first)
    end = position_of(second)
    if start is None or end is None:
        return 0.0

    # math works in radians, not degrees
    latitude_1 = math.radians(start[0])
    latitude_2 = math.radians(end[0])
    latitude_gap = math.radians(end[0] - start[0])
    longitude_gap = math.radians(end[1] - start[1])

    a = (math.sin(latitude_gap / 2) ** 2
         + math.cos(latitude_1) * math.cos(latitude_2) * math.sin(longitude_gap / 2) ** 2)
    earth_radius_km = 6371
    return earth_radius_km * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
