from fastapi import FastAPI
import sqlite3
import pandas as pd
from prophet import Prophet
from load_shedding import decide_load_shedding
from anomaly_detection import detect_anomalies
from shiftable_loads import find_shift_recommendations

app = FastAPI()

def get_connection():
    conn = sqlite3.connect("station_data.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/")
def read_root():
    return {"message": "Polar Station Backend is running"}

@app.get("/consumption")
def get_consumption():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT timestamp, zone, power_kw FROM consumption ORDER BY timestamp DESC LIMIT 50")
    rows = cursor.fetchall()
    conn.close()
    return {"consumption": [dict(row) for row in rows]}

@app.get("/fuel")
def get_fuel():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT timestamp, diesel_liters_remaining, diesel_consumed_today FROM fuel ORDER BY timestamp ASC")
    rows = cursor.fetchall()
    conn.close()
    return {"fuel": [dict(row) for row in rows]}

@app.get("/renewables")
def get_renewables():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT timestamp, solar_kw, wind_kw FROM renewables ORDER BY timestamp DESC LIMIT 50")
    rows = cursor.fetchall()
    conn.close()
    return {"renewables": [dict(row) for row in rows]}

@app.get("/fuel-forecast")
def get_fuel_forecast():
    conn = sqlite3.connect("station_data.db")
    df = pd.read_sql_query(
        "SELECT timestamp, diesel_liters_remaining FROM fuel ORDER BY timestamp ASC",
        conn
    )
    conn.close()

    df = df.rename(columns={"timestamp": "ds", "diesel_liters_remaining": "y"})
    df["ds"] = pd.to_datetime(df["ds"])

    model = Prophet(interval_width=0.90)
    model.fit(df)

    future = model.make_future_dataframe(periods=90)
    forecast = model.predict(future)

    depletion_row = forecast[forecast["yhat"] <= 0].head(1)

    if depletion_row.empty:
        return {"days_remaining": None, "confidence_range": None, "message": "No depletion predicted"}

    depletion_date = depletion_row["ds"].values[0]
    today = pd.Timestamp.now()
    days_remaining = (pd.Timestamp(depletion_date) - today).days

    lower_depletion = forecast[forecast["yhat_upper"] <= 0].head(1)
    upper_depletion = forecast[forecast["yhat_lower"] <= 0].head(1)

    days_lower = (pd.Timestamp(lower_depletion["ds"].values[0]) - today).days if not lower_depletion.empty else days_remaining
    days_upper = (pd.Timestamp(upper_depletion["ds"].values[0]) - today).days if not upper_depletion.empty else days_remaining

    return {
        "days_remaining": days_remaining,
        "confidence_range": {"min_days": min(days_lower, days_upper), "max_days": max(days_lower, days_upper)}
    }

@app.get("/dispatch")
def get_current_dispatch():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT solar_kw, wind_kw FROM renewables ORDER BY timestamp DESC LIMIT 1")
    renewable_row = cursor.fetchone()

    cursor.execute("""
        SELECT SUM(power_kw) as total_demand FROM consumption
        WHERE timestamp = (SELECT MAX(timestamp) FROM consumption)
    """)
    demand_row = cursor.fetchone()

    cursor.execute("SELECT charge_kwh FROM battery ORDER BY timestamp DESC LIMIT 1")
    battery_row = cursor.fetchone()

    conn.close()

    if not renewable_row or not demand_row or not battery_row:
        return {"error": "Not enough data yet"}

    solar_kw = renewable_row["solar_kw"]
    wind_kw = renewable_row["wind_kw"]
    demand_kw = demand_row["total_demand"] or 0
    battery_available_kw = battery_row["charge_kwh"]  # now using real, current battery charge

    renewable_available = solar_kw + wind_kw
    from_renewables = min(demand_kw, renewable_available)
    remaining = demand_kw - from_renewables
    from_battery = min(remaining, battery_available_kw)
    remaining -= from_battery
    from_diesel = remaining

    return {
        "demand_kw": round(demand_kw, 2),
        "from_renewables": round(from_renewables, 2),
        "from_battery": round(from_battery, 2),
        "from_diesel": round(from_diesel, 2),
        "battery_charge_kwh": round(battery_available_kw, 2),
        "renewable_percentage": round((from_renewables / demand_kw) * 100, 1) if demand_kw > 0 else 0
    }

@app.get("/load-shedding-status")
def get_load_shedding_status():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(power_kw) as total_demand FROM consumption
        WHERE timestamp = (SELECT MAX(timestamp) FROM consumption)
    """)
    demand_row = cursor.fetchone()

    cursor.execute("SELECT solar_kw, wind_kw FROM renewables ORDER BY timestamp DESC LIMIT 1")
    renewable_row = cursor.fetchone()

    cursor.execute("SELECT charge_kwh FROM battery ORDER BY timestamp DESC LIMIT 1")
    battery_row = cursor.fetchone()

    conn.close()

    demand_kw = demand_row["total_demand"] or 0
    available_supply_kw = renewable_row["solar_kw"] + renewable_row["wind_kw"] + battery_row["charge_kwh"]

    result = decide_load_shedding(demand_kw, available_supply_kw)
    return result

@app.get("/equipment-health")
def get_equipment_health():
    results = detect_anomalies()
    return {"equipment_health": results}

@app.get("/savings")
def get_savings():
    conn = get_connection()
    cursor = conn.cursor()

    # Get total actual diesel consumed over the fuel data period
    cursor.execute("SELECT SUM(diesel_consumed_today) as total_actual FROM fuel")
    actual_row = cursor.fetchone()
    total_actual_diesel = actual_row["total_actual"] or 0

    # Get how many days of fuel data we have, to calculate a "baseline" comparison
    cursor.execute("SELECT COUNT(*) as day_count FROM fuel")
    count_row = cursor.fetchone()
    day_count = count_row["day_count"] or 1

    conn.close()

    # Baseline assumption: without renewable-first dispatch, station would rely on diesel
    # for a higher percentage of demand - we estimate baseline at 40% more diesel usage
    # (this assumption should be refined with real station data later, flagged clearly in your report)
    baseline_diesel = total_actual_diesel * 1.4
    diesel_saved = baseline_diesel - total_actual_diesel

    # Standard emissions factor: ~2.68 kg CO2 per liter of diesel combusted
    co2_avoided_kg = diesel_saved * 2.68

    return {
        "period_days": day_count,
        "actual_diesel_used_liters": round(total_actual_diesel, 1),
        "estimated_baseline_diesel_liters": round(baseline_diesel, 1),
        "diesel_saved_liters": round(diesel_saved, 1),
        "co2_avoided_kg": round(co2_avoided_kg, 1)
    }

@app.get("/shift-recommendations")
def get_shift_recommendations():
    return find_shift_recommendations()