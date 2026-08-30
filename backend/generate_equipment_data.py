import sqlite3
import random
from datetime import datetime, timedelta

def get_connection():
    return sqlite3.connect("station_data.db")

def generate_equipment_data():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM equipment_sensors")

    equipment_ids = ["Generator-1", "Generator-2", "Turbine-A", "Turbine-B"]

    now = datetime.now()
    start_time = now - timedelta(days=30)  # 30 days of history, one reading per hour
    total_hours = 30 * 24

    for equipment in equipment_ids:
        current_time = start_time
        hour_index = 0

        # Normal baseline ranges for healthy equipment
        normal_vibration_range = (0.5, 1.5)   # arbitrary unit, e.g. mm/s
        normal_temperature_range = (60, 75)   # degrees C

        while current_time <= now:
            vibration = random.uniform(*normal_vibration_range)
            temperature = random.uniform(*normal_temperature_range)

            # Inject a slow-developing fault ONLY into Generator-2,
            # starting in the last 5 days, gradually worsening (realistic early-warning scenario)
            if equipment == "Generator-2" and hour_index > (total_hours - 5 * 24):
                progress = (hour_index - (total_hours - 5 * 24)) / (5 * 24)  # 0 to 1 over the 5 days
                vibration += progress * 3.0       # vibration climbs up to +3.0 above normal
                temperature += progress * 15.0    # temperature climbs up to +15 above normal

            cursor.execute(
                "INSERT INTO equipment_sensors (timestamp, equipment_id, vibration, temperature) VALUES (?, ?, ?, ?)",
                (current_time.isoformat(), equipment, round(vibration, 2), round(temperature, 2))
            )

            current_time += timedelta(hours=1)
            hour_index += 1

    conn.commit()
    conn.close()
    print("Equipment sensor data generated (with injected fault in Generator-2).")

if __name__ == "__main__":
    generate_equipment_data()