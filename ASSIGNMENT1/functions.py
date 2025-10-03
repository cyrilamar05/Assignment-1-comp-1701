# Transit Fare Reduced by Distance — main (NO if-statements)

from module import (
    dms_to_decimal, degrees_to_radians, haversine_km,
    reduced_fare, round_km_tenth, round_to_dime,
    format_lat_dms, format_lon_dms
)

def main():
    # Prompts exactly like your example
    print("For your starting location:")
    lat_deg = float(input("What is the latitude’s degrees? "))
    lat_min = float(input("What is the latitude’s minutes? "))
    lat_sec = float(input("What is the latitude’s seconds (precise to 3 decimal places)? "))
    lon_deg = float(input("What is the longitude’s degrees? "))
    lon_min = float(input("What is the longitude’s minutes? "))
    lon_sec = float(input("What is the longitude’s seconds (precise to 3 decimal places)? "))

    # Destination: enter decimal degrees from your handout (keeps this slides-only)
    dest_lat_dd = float(input("Enter Homage statue latitude (decimal degrees): "))
    dest_lon_dd = float(input("Enter Homage statue longitude (decimal degrees): "))

    # Constants entered by user (no defaults, no conditionals)
    earth_r_km = float(input("Enter Earth mean radius in km (e.g., 6371.0): "))
    full_fare   = float(input("Enter current full one-way fare (e.g., 3.70): $"))

    # Convert origin DMS → DD
    start_lat_dd = dms_to_decimal(lat_deg, lat_min, lat_sec)
    start_lon_dd = dms_to_decimal(lon_deg, lon_min, lon_sec)

    # Convert DD → radians
    start_lat_rad = degrees_to_radians(start_lat_dd)
    start_lon_rad = degrees_to_radians(start_lon_dd)
    dest_lat_rad  = degrees_to_radians(dest_lat_dd)
    dest_lon_rad  = degrees_to_radians(dest_lon_dd)

    # Distance (km): compute, then a display-rounded copy
    distance_km = haversine_km(start_lat_rad, start_lon_rad, dest_lat_rad, dest_lon_rad, earth_r_km)
    distance_km_display = round_km_tenth(distance_km)

    # Fare: compute on the unrounded distance, then round to dime for display
    fare_raw = reduced_fare(full_fare, distance_km)
    fare_display = round_to_dime(fare_raw)

    # Build exact output style
    start_lat_str = format_lat_dms(lat_deg, lat_min, lat_sec)
    start_lon_str = format_lon_dms(lon_deg, lon_min, lon_sec)

    print(f"Travelling from user's starting location (at {start_lat_str}, {start_lon_str}) to the Homage statue on MRU campus,")
    print(f"the distance is approximately {distance_km_display:.1f} km.")
    print(f"Their fare would be reduced to ${fare_display:.2f}")

if __name__ == "__main__":
    main()
