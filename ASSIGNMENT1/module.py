# Transit Fare Reduced by Distance — utilities (NO if-statements)

import math  # using math.pi, math.sin, math.cos, math.atan2, math.exp

# --- Conversions ---
def dms_to_decimal(deg, minutes, seconds):
    # DD = deg + minutes/60 + seconds/3600
    return deg + (minutes / 60.0) + (seconds / 3600.0)

def degrees_to_radians(deg):
    # radians = deg * pi / 180
    return deg * math.pi / 180.0

# --- Haversine distance (angles in radians, result in km) ---
def haversine_km(lat1_rad, lon1_rad, lat2_rad, lon2_rad, earth_radius_km):
    dphi = lat2_rad - lat1_rad           # Δφ
    dlam = lon2_rad - lon1_rad           # Δλ
    a = (math.sin(dphi / 2.0) ** 2
         + math.cos(lat1_rad) * math.cos(lat2_rad) * (math.sin(dlam / 2.0) ** 2))
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return earth_radius_km * c

# --- Fare (no if; just compute per formula) ---
def fare_reduction(distance_km):
    # reduction = 1 / (0.4 + e^(3 - distance_km))
    return 1.0 / (0.4 + math.exp(3.0 - distance_km))

def reduced_fare(full_fare, distance_km):
    # No clamping or conditionals; just formula
    return full_fare - fare_reduction(distance_km)

# --- Rounding helpers ---
def round_km_tenth(value_km):
    # nearest tenth of a km
    return round(value_km, 1)

def round_to_dime(value):
    # nearest dime = one decimal place
    return round(value * 10.0) / 10.0

# --- Output formatting (no conditions; fixed N/W as per assignment context) ---
def format_lat_dms(deg, minutes, seconds):
    # Example: 51° 2' 40.445" North
    return f'{int(deg)}° {int(minutes)}\' {seconds:.3f}" North'

def format_lon_dms(deg, minutes, seconds):
    # Example: 114° 2' 39.106" West
    return f'{int(deg)}° {int(minutes)}\' {seconds:.3f}" West'
