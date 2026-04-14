import pandas as pd
import os

def setup_data():
    csv_path = "data/raw/taxi_data.csv"
    if not os.path.exists(csv_path):
        print("Baixando dados...")
        url = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet"
        df_parquet = pd.read_parquet(url)
        df_parquet.head(1000000).to_csv(csv_path, index=False)
        print("Arquivo CSV criado para o desafio!")

def extract_data():
    print("Lendo o arquivo CSV...")
    df = pd.read_csv("data/raw/taxi_data.csv")
    print(f"Sucesso! O arquivo tem {len(df)} linhas.")
    return df

if __name__ == "__main__":
    setup_data()
    extract_data()