import pandas as pd
from extract import extract_data

def apply_validation():
    df = extract_data()

    df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
    df['tpep_dropoff_datetime'] = pd.to_datetime(df['tpep_dropoff_datetime'])

    mask_date_range = (df['tpep_pickup_datetime'].dt.year == 2024) & (df['tpep_pickup_datetime'].dt.month == 1)

    mask_duplicates = df.duplicated(subset=['tpep_pickup_datetime', 'VendorID', 'trip_distance', 'total_amount'])

    expected_total = (
        df['fare_amount'] + 
        df['extra'] + 
        df['mta_tax'] + 
        df['tip_amount'] + 
        df['tolls_amount'] + 
        df['improvement_surcharge']
    )
    mask_finance = (df['total_amount'] - expected_total).abs() > 0.01

    mask_vendor = ~df['VendorID'].isin([1, 2])
    mask_payment = ~df['payment_type'].isin([1, 2, 3, 4, 5, 6])

    duration_min = (df['tpep_dropoff_datetime'] - df['tpep_pickup_datetime']).dt.total_seconds() / 60
    mask_duration = (duration_min <= 0) | (duration_min > 180)

    mask_nulls = df[['passenger_count', 'trip_distance', 'fare_amount']].isnull().any(axis=1)
    mask_passengers = df['passenger_count'] <= 0
    mask_distance = (df['trip_distance'] <= 0) | (df['trip_distance'] > 100)

    invalid_mask = (
        (~mask_date_range) | 
        mask_duplicates | 
        mask_finance | 
        mask_vendor | 
        mask_payment | 
        mask_duration | 
        mask_nulls | 
        mask_passengers | 
        mask_distance
    )

    df_clean = df[~invalid_mask].copy()

    quality_score = (1 - (invalid_mask.sum() / len(df))) * 100
    
    print(f"Qualidade: {quality_score:.2f}/100")
    print(f"Válidos: {len(df_clean)}")

    return df_clean

if __name__ == "__main__":
    apply_validation()