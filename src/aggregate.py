import pandas as pd
import numpy as np
from transform import apply_transformations

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

def create_aggregations():
    df = apply_transformations()
    
    df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
    df['data'] = df['tpep_pickup_datetime'].dt.date

    df['velocidade_mph'] = df['trip_distance'] / (df['trip_duration_min'] / 60)
    df['tip_pct'] = (df['tip_amount'] / df['fare_amount']) * 100
    df['tip_pct'] = df['tip_pct'].replace([np.inf, -np.inf], 0).fillna(0)

    resumo_turno = df.groupby('day_shift', observed=True).agg(
        total_trips=('total_amount', 'count'),
        total_revenue=('total_amount', 'sum'),
        avg_distance=('trip_distance', 'mean'),
        avg_tip_pct=('tip_pct', 'mean')
    ).reset_index()

    percentis = df[['trip_duration_min', 'trip_distance', 'total_amount']].quantile([0.5, 0.9, 0.95])

    print("\n--- RESUMO POR TURNO ---")
    print(resumo_turno)

    print("\n--- PERCENTIS (DISTRIBUIÇÃO REAL) ---")
    print(percentis)

    return resumo_turno, percentis

if __name__ == "__main__":
    create_aggregations()