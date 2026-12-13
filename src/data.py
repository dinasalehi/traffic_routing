import pandas as pd
from pathlib import Path

PROJECT_ROOT=Path(__file__).resolve().parents[1]
DATA_DIR=PROJECT_ROOT/"data"


def load_speed_data():
    """Speed (mph) per sensor. Index: datetime (every 5 min), 
    columns: sensor ids (str).
    A value of 0 means a missing reading."""

    speed_df=pd.read_csv(DATA_DIR / "METR-LA.csv",index_col=0,parse_dates=True)
    speed_df.index.name="time"
    speed_df.columns=speed_df.columns.astype(str)

    return speed_df


def load_location_data():
    """Sensor coordinates. Columns: sensor_id (str), latitude, longitude."""

    locations_df=pd.read_csv(DATA_DIR/"graph_sensor_locations.csv")
    locations_df=locations_df.drop(columns="index",errors="ignore")
    locations_df["sensor_id"]=locations_df["sensor_id"].astype("str")

    return locations_df

def load_distance_data(sensor_ids=None):
    """Road distances (meters) between sensors. Columns: from, to, cost.
    Removes self-loops; optionally keeps only edges between the given sensors."""

    distances_df=pd.read_csv(DATA_DIR/"distances_la.csv")
    distances_df["from"]=distances_df["from"].astype("str")
    distances_df["to"]=distances_df["to"].astype("str")
    distances_df=distances_df[distances_df["from"]!=distances_df["to"]]

    if sensor_ids is not None:
        ids=set(sensor_ids)
        distances_df=distances_df[distances_df["from"].isin(ids)& distances_df["to"].isin(ids)]
    return distances_df.reset_index(drop=True)

    


    

