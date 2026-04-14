import pandas as pd
from extract import extract_data

def apply_validation():
    df = extract_data()

    df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
    df['tpep_dropoff_datetime'] = pd.to_datetime(df['tpep_dropoff_datetime'])

    mask_nulls = df[['passenger_count', 'trip_distance', 'fare_amount']].isnull().any(axis=1)
    mask_passengers = df['passenger_count'] <= 0
    mask_distance = df['trip_distance'] <= 0
    mask_fare = df['fare_amount'] <= 0

    invalid_mask = mask_nulls | mask_passengers | mask_distance | mask_fare

    df_clean = df[~invalid_mask].copy()

    print(len(df_clean))
    return df_clean

if __name__ == "__main__":
    apply_validation()