import sqlite3
from datetime import datetime, timedelta

MAX_CAPACITY_KWH = 20.0

def get_connection():
    return sqlite3.connect("station_data.db")

def generate_battery_data():
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("DELETE FROM battery")

    cursor.execute("""
        SELECT r.timestamp, r.solar_kw, r.wind_kw,
               (SELECT SUM(c.power_kw) FROM consumption c WHERE c.timestamp = r.timestamp) as demand_kw
        FROM renewables r
        ORDER BY r.timestamp ASC
    """)
    rows = cursor.fetchall()

    charge_kwh = MAX_CAPACITY_KWH / 2

    for row in rows:
        renewable_kw = row["solar_kw"] + row["wind_kw"]
        demand_kw = row["demand_kw"] or 0
        surplus = renewable_kw - demand_kw

        if surplus > 0:
            charge_kwh = min(MAX_CAPACITY_KWH, charge_kwh + surplus)
        else:
            charge_kwh = max(0, charge_kwh + surplus)

        cursor.execute(
            "INSERT INTO battery (timestamp, charge_kwh) VALUES (?, ?)",
            (row["timestamp"], round(charge_kwh, 2))
        )

    conn.commit()
    conn.close()
    print("Battery simulation data generated.")

if __name__ == "__main__":
    generate_battery_data()