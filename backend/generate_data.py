import sqlite3
import random
from datetime import datetime, timedelta, timezone
from astral import LocationInfo, sun

def get_connection():
    conn = sqlite3.connect("station_data.db")
    return conn

bharati = LocationInfo(
    name="Bharati", region="Antarctica", timezone="UTC",
    latitude=-69.4, longitude=76.2
)

def get_daylight_window(check_date):
    try:
        s = sun.sun(bharati.observer, date=check_date, tzinfo=bharati.timezone)
        return (s["sunrise"].hour, s["sunset"].hour)
    except ValueError:
        noon = datetime(check_date.year, check_date.month, check_date.day, 12, 0, tzinfo=timezone.utc)
        elevation = sun.elevation(bharati.observer, noon)
        return ("polar_day", None) if elevation > 0 else ("polar_night", None)


def generate_consumption_data():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM consumption")

    zones = {
        "Heating": (4.0, 7.0),
        "Labs": (2.0, 4.5),
        "Kitchen": (1.0, 3.0),
        "Dorms": (1.5, 3.5)
    }

    now = datetime.now()
    start_time = now - timedelta(days=7)
    current_time = start_time

    while current_time <= now:
        for zone, (min_kw, max_kw) in zones.items():
            hour = current_time.hour
            is_night = hour < 6 or hour > 20
            base_power = random.uniform(min_kw, max_kw)
            if zone == "Heating" and is_night:
                base_power *= 1.3
            cursor.execute(
                "INSERT INTO consumption (timestamp, zone, power_kw) VALUES (?, ?, ?)",
                (current_time.isoformat(), zone, round(base_power, 2))
            )
        current_time += timedelta(hours=1)

    conn.commit()
    conn.close()
    print("Consumption data generated.")


def generate_fuel_data():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM fuel")

    starting_fuel = 15000.0
    days_of_history = 90
    now = datetime.now()
    start_time = now - timedelta(days=days_of_history)
    current_time = start_time
    remaining = starting_fuel

    while current_time <= now:
        daily_usage = random.uniform(100, 160)
        remaining -= daily_usage
        if remaining < 0:
            remaining = 0

        cursor.execute(
            "INSERT INTO fuel (timestamp, diesel_liters_remaining, diesel_consumed_today) VALUES (?, ?, ?)",
            (current_time.isoformat(), round(remaining, 1), round(daily_usage, 1))
        )
        current_time += timedelta(days=1)

    conn.commit()
    conn.close()
    print("Fuel data generated.")


def generate_renewable_data():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM renewables")

    now = datetime.now()
    start_time = now - timedelta(days=7)
    current_time = start_time

    while current_time <= now:
        hour = current_time.hour
        window = get_daylight_window(current_time.date())

        if window[0] == "polar_day":
            is_daylight = True
        elif window[0] == "polar_night":
            is_daylight = False
        else:
            sunrise_hour, sunset_hour = window
            is_daylight = sunrise_hour <= hour <= sunset_hour

        solar_kw = random.uniform(1.0, 4.0) if is_daylight else 0.0
        wind_kw = random.uniform(0.5, 3.5)

        cursor.execute(
            "INSERT INTO renewables (timestamp, solar_kw, wind_kw) VALUES (?, ?, ?)",
            (current_time.isoformat(), round(solar_kw, 2), round(wind_kw, 2))
        )
        current_time += timedelta(hours=1)

    conn.commit()
    conn.close()
    print("Renewable data generated (polar-night-aware).")


if __name__ == "__main__":
    generate_consumption_data()
    generate_fuel_data()
    generate_renewable_data()