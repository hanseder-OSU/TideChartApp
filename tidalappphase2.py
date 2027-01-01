import requests
import pandas as pd
import plotly.graph_objects as go

from datetime import datetime, timedelta

station = "9435380" #Station in South Beach, OR
#station = "GHCND:USW00094728"  # Example station ID for New York Central Park
#end_date = datetime.now()
#start_date = end_date - timedelta(days=30)  # Last 30 days

url = "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter"

#Instead of supplying start and end dates, we can use datetime to automatically pick today and tomorrow
today = datetime.now()
tomorrow = today + timedelta(days=1)

parameters = {
    "begin_date": today.strftime("%Y%m%d"),
    "end_date": tomorrow.strftime("%Y%m%d"),
    "station": station,
    "product": "predictions",
    "datum": "MLLW",
    "units": "english",
    "time_zone": "lst_ldt",
    "format": "json",
    "interval": "6"
}

#Unlike previous version, actually going to try and make the formatting look good
#First different sections

# --------------------------------------------------
# REQUEST NOAA DATA
# --------------------------------------------------

response = requests.get(
    url,
    params=parameters,
    timeout=20
)

response.raise_for_status()

data = response.json()

if "error" in data:
    raise ValueError(data["error"]["message"])

# --------------------------------------------------
# PROCESS DATA
# --------------------------------------------------

df = pd.DataFrame(data["predictions"])

df["t"] = pd.to_datetime(df["t"])
df["v"] = pd.to_numeric(df["v"])

#Next, doing something with them
#Interactive graph using plotly

#--------------------------------------------------
# PLOT DATA
#--------------------------------------------------
fig= go.Figure()

fig.add_trace(
    go.Scatter(
        x=df["t"], 
        y=df["v"], 
        mode='lines+markers', 
        name='Predicted Tides',
        line=dict(color='royalblue', width=3),
        fill ='tozeroy',
        fillcolor = "rgba(0, 119, 182, 0.12)",
        hovertemplate = (
            "Time: %{x|%I: %M %p}<br>"
            "Water Level: %{y:.2f} ft<br>"
        )
    )
)

# Zero water level reference
fig.add_hline(
    y=0,
    line_dash="dash",
    line_color="gray",
    annotation_text="MLLW (0 ft)"
)

# Current time indicator
current_time = datetime.now()

if df["t"].min() <= current_time <= df["t"].max():
    fig.add_vline(
        x=current_time.timestamp() * 1000,
        line_dash="dash",
        line_color="red"
    )

fig.update_layout(
    title="NOAAPredicted Ocean Tides",
    xaxis_title="Time",
    yaxis_title="Water Level (ft)",

    template = "plotly_white",

    hovermode = "x unified",

    height=500,

    xaxis=dict(
        tickformat="%I:%M %p",
        showgrid=True,
    ),

    yaxis=dict(
        showgrid=True,
        zeroline=True,
    ),

    margin=dict(
        l=50, 
        r=50, 
        t=50, 
        b=50
    )
)

#--------------------------------------------------
# SHOW PLOT
#--------------------------------------------------
fig.show()