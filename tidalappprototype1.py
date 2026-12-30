import requests
import pandas as pd
import matplotlib.pyplot as plt
#import time 

# NOAA tide station
station = "9435380"  # South Beach, Oregon

url = "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter"

parameters = {
    "begin_date": "20261228",
    "end_date": "20261229",
    "station": station,
    "product": "predictions",
    "datum": "MLLW",
    "units": "english",
    "time_zone": "lst_ldt",
    "format": "json"
}

response = requests.get(url, params=parameters, timeout=20)
response.raise_for_status()

data = response.json()

if "error" in data:
    raise ValueError(data["error"]["message"])

# Convert predictions to a DataFrame
df = pd.DataFrame(data["predictions"])

df["t"] = pd.to_datetime(df["t"])
df["v"] = pd.to_numeric(df["v"])

# Plot tide predictions
plt.plot(df["t"], df["v"])

plt.xlabel("Time")
plt.ylabel("Water Level (ft)")
plt.title("Predicted Ocean Tides")

plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.show()