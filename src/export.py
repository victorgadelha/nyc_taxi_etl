import pandas as pd
import os
from transform import apply_transformations
from aggregate import create_aggregations

def export_data():
    os.makedirs('data', exist_ok=True)

    df_clean = apply_transformations()
    
    resumo_turno, percentis = create_aggregations()

    print("\n⏳ Salvando arquivos em Parquet com PyArrow...")
    
    df_clean.to_parquet('data/taxis_processados.parquet', engine='pyarrow', index=False)
    
    resumo_turno.to_parquet('data/resumo_turno.parquet', engine='pyarrow', index=False)
    
    percentis = percentis.reset_index(names='percentil')
    percentis.to_parquet('data/percentis.parquet', engine='pyarrow', index=False)
    
    print("✅ Sucesso! O Pipeline ETL exportou os arquivos para a pasta 'data/'.")

if __name__ == "__main__":
    export_data()