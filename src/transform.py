import pandas as pd
import numpy as np
from validate import apply_validation

def apply_transformations():
    df = apply_validation()

    df['trip_duration_min'] = (df['tpep_dropoff_datetime'] - df['tpep_pickup_datetime']).dt.total_seconds() / 60

    df['trip_distance'] = df['trip_distance'].replace(0, np.nan)
    df['trip_duration_min'] = df['trip_duration_min'].replace(0, np.nan)

    df['revenue_per_mile'] = df['total_amount'] / df['trip_distance']
    df['revenue_per_minute'] = df['total_amount'] / df['trip_duration_min']

    df['revenue_per_mile'] = df['revenue_per_mile'].fillna(0)
    df['revenue_per_minute'] = df['revenue_per_minute'].fillna(0)
    df['trip_distance'] = df['trip_distance'].fillna(0)
    df['trip_duration_min'] = df['trip_duration_min'].fillna(0)

    df['distance_category'] = pd.cut(
        df['trip_distance'],
        bins=[0, 2, 5, float('inf')],
        labels=['Curta', 'Média', 'Longa']
    )

    df['duration_category'] = pd.cut(
        df['trip_duration_min'],
        bins=[0, 5, 20, float('inf')],
        labels=['Muito Curta', 'Normal', 'Longa']
    )

    df['hour'] = df['tpep_pickup_datetime'].dt.hour
    df['day_shift'] = pd.cut(
        df['hour'],
        bins=[0, 6, 12, 18, 24],
        labels=['Madrugada', 'Manhã', 'Tarde', 'Noite'],
        right=False
    )

    df['is_weekend'] = df['tpep_pickup_datetime'].dt.weekday >= 5

    speed_mph = df['trip_distance'] / (df['trip_duration_min'] / 60)
    df['is_suspicious'] = (speed_mph > 80) | (df['total_amount'] < 2.5)

    df['tpep_pickup_datetime'] = df['tpep_pickup_datetime'].astype(str)
    df['tpep_dropoff_datetime'] = df['tpep_dropoff_datetime'].astype(str)

    cols_to_drop = ['store_and_fwd_flag', 'hour']
    df = df.drop(columns=cols_to_drop)

    print(df.head())
    
    return df

if __name__ == "__main__":
    apply_transformations()