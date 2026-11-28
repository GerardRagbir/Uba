# places.py - where UBA goes, what it costs, and when it runs
#
# NOTICE: no class here. This is information, not a thing that does
# anything, so a dictionary and one function are enough. Not everything
# needs to be a class.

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
