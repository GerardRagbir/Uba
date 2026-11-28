# places.py - where UBA goes, and what it costs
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


def fare_to(destination: str) -> int:
    # the fare to a place, or 0 if we do not go there
    if destination not in FARES:
        return 0
    return FARES[destination]
