import requests

API_KEY = "def170ff2ceeefcf8dc003e413dd12b1"

# -------------------------------
# Get latitude & longitude
# -------------------------------
def get_lat_lon(city):
    url = f"https://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={API_KEY}"
    d = requests.get(url).json()[0]
    return d["lat"], d["lon"]

# -------------------------------
# Weather
# -------------------------------
def get_weather(city):
    lat, lon = get_lat_lon(city)
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    d = requests.get(url).json()

    return {
        "temperature": d["main"]["temp"],
        "humidity": d["main"]["humidity"],
        "wind_speed": d["wind"]["speed"],
        "precipitation": d.get("rain", {}).get("1h", 0)
    }

# -------------------------------
# Air Quality
# -------------------------------
def get_air_quality(city):
    lat, lon = get_lat_lon(city)
    url = f"https://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={API_KEY}"
    d = requests.get(url).json()["list"][0]

    pm25 = d["components"]["pm2_5"]
    pm10 = d["components"]["pm10"]

    aqi = int(pm25 * 1.2)

    return {
        "AQI": aqi,
        "PM2.5": pm25,
        "PM10": pm10,
        "NO2": d["components"]["no2"],
        "SO2": d["components"]["so2"],
        "CO": d["components"]["co"],
        "O3": d["components"]["o3"]
    }

# -------------------------------
# Full city data for ML
# -------------------------------
def get_city_data(city):
    air = get_air_quality(city)
    weather = get_weather(city)

    # These are assumed constants per city (you can refine later)
    return {
        **air,
        **weather,
        "mobility_index": 50,
        "industrial_activity": 50,
        "vehicle_count": 500000,
        "construction_activity": 40,
        "population_density": 3000,
        "green_cover_percentage": 25
    }
