import datetime
import math

# Average distance from Earth to Europa in kilometers (approximate)
# Average distance from Earth to Pluto in kilometers (approximate)
# This is a highly simplified average, actual distance varies significantly between 4.28 billion km and 7.5 billion km
AVERAGE_EARTH_PLUTO_DISTANCE_KM = 5200000000 # Approximately 5.2 billion km

# Average speed of a spacecraft traveling to the outer solar system in km/h
# This is a general estimate, actual speeds vary based on mission and trajectory
AVERAGE_SPACECRAFT_SPEED_KMH = 40000  # Approximately 40,000 km/h

# Convert speed to km per day
AVERAGE_SPACECRAFT_SPEED_KMD = AVERAGE_SPACECRAFT_SPEED_KMH * 24

def calculate_travel_time_to_pluto():
    """
    Calculates the estimated travel time from Earth to Pluto based on
    average distance and average spacecraft speed.

    Returns:
        float: The estimated travel time in Earth days.
    """
    travel_time_days = AVERAGE_EARTH_PLUTO_DISTANCE_KM / AVERAGE_SPACECRAFT_SPEED_KMD
    return travel_time_days

if __name__ == "__main__":
    current_datetime = datetime.datetime.now()
    estimated_travel_time = calculate_travel_time_to_pluto()

    print(f"Current Date and Time: {current_datetime}")
    print(f"Estimated Average Distance to Pluto: {AVERAGE_EARTH_PLUTO_DISTANCE_KM:,.0f} km")
    print(f"Estimated Average Spacecraft Speed: {AVERAGE_SPACECRAFT_SPEED_KMH:,.0f} km/h")
    print(f"Estimated Travel Time to Pluto: {estimated_travel_time:.2f} Earth days")