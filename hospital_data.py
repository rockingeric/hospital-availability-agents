from agents import function_tool

# All data here is fictional.

star_central = """STAR Hospitals Central - a large hospital.
Has an ICU, cardiology and a cath lab, and neurology.
Good for serious cases like heart attacks. Often quite busy."""

star_south = """STAR Hospitals South - a small hospital.
General beds and an emergency room only.
No ICU, no cath lab, no specialists."""

star_north = """STAR Hospitals North - a medium hospital.
Has some ICU beds, pediatrics and orthopedics.
Good for children and bone injuries."""


waiting_times = {
    "STAR Hospitals Central": "about 2 hours",
    "STAR Hospitals South": "about 30 minutes",
    "STAR Hospitals North": "about 1 hour",
}


# Travel time in minutes, symmetric.
travel_times = {
    "STAR Hospitals Central": {
        "STAR Hospitals South": 25,
        "STAR Hospitals North": 40,
    },
    "STAR Hospitals South": {
        "STAR Hospitals Central": 25,
        "STAR Hospitals North": 30,
    },
    "STAR Hospitals North": {
        "STAR Hospitals Central": 40,
        "STAR Hospitals South": 30,
    },
}


@function_tool
def get_travel_time(from_site: str, to_site: str) -> str:
    """Return the travel time in minutes between two hospitals."""
    minutes = travel_times.get(from_site, {}).get(to_site)
    if minutes is None:
        return "Travel time unknown."
    return f"{minutes} minutes"


@function_tool
def get_waiting_time(hospital: str) -> str:
    """Return the current waiting time at a hospital."""
    return waiting_times.get(hospital, "Waiting time unknown.")
