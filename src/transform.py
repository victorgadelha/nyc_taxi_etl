import pandas as pd
import numpy as np
from validate import apply_validation

def apply_transformations():
    df = apply_validation()

    df['trip_duration_min'] = (df['tpep_dropoff_datetime'] - df['tpep_pickup_datetime']).dt.total_seconds() / 60

    df['trip_distance'] = df['trip_distance'].replace(0, np.nan)
    df['revenue_per_mile'] = df['total_amount'] / df['trip_distance']
    df['revenue_per_mile'] = df['revenue_per_mile'].fillna(0)
    df['trip_distance'] = df['trip_distance'].fillna(0)

    df['distance_category'] = pd.cut(
        df['trip_distance'],
        bins=[0, 2, 5, float('inf')],
        labels=['Curta', 'Média', 'Longa']
    )

    df['hour'] = df['tpep_pickup_datetime'].dt.hour
    df['day_shift'] = pd.cut(
        df['hour'],
        bins=[0, 6, 12, 18, 24],
        labels=['Madrugada', 'Manhã', 'Tarde', 'Noite'],
        right=False
    )

    df['is_weekend'] = df['tpep_pickup_datetime'].dt.weekday >= 5

    df['tpep_pickup_datetime'] = df['tpep_pickup_datetime'].astype(str)
    df['tpep_dropoff_datetime'] = df['tpep_dropoff_datetime'].astype(str)

    print(df.columns)
    
    return df

if __name__ == "__main__":
    apply_transformations()