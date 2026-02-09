#!/usr/bin/env python
# coding: utf-8
import click
import pandas as pd
from sqlalchemy import create_engine
from tqdm.auto import tqdm

dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]


@click.command()
@click.option("--year", default=2021, type=int, help="Year of the taxi data.")
@click.option("--month", default=1, type=int, help="Month of the taxi data (1-12).")
@click.option("--chunk-size", default=100000, type=int, help="Number of rows per chunk for ingestion.")
@click.option("--target-table", default="yellow_taxi_data", type=str, help="PostgreSQL table name.")
@click.option("--pg-user", default="root", type=str, help="PostgreSQL user.")
@click.option("--pg-password", default="root", type=str, help="PostgreSQL password.")
@click.option("--pg-host", default="localhost", type=str, help="PostgreSQL host.")
@click.option("--pg-port", default=5432, type=int, help="PostgreSQL port.")
@click.option("--pg-database", default="ny_taxi", type=str, help="PostgreSQL database name.")
def ingest_data(year, month, chunk_size, target_table, pg_user, pg_password, pg_host, pg_port, pg_database):
    """Ingest NYC yellow taxi data into PostgreSQL."""
    print(f"Ingesting data for {year}-{month:02d}\ninto {target_table} table\n")

    enginer = create_engine(f'postgresql+psycopg://{pg_user}:{pg_password}@{pg_host}:{pg_port}/{pg_database}')
    print(f"Engine created successfully\n")
    prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/'
    url = f'{prefix}yellow_tripdata_{year}-{month:02d}.csv.gz'
    print(f"URL: {url}\n")    

    df = pd.read_csv(
        url,
        dtype=dtype,
        parse_dates=parse_dates
    )
    
    print(f"Data read successfully\n")

    df_iter = pd.read_csv(
        url,
        dtype=dtype,
        parse_dates=parse_dates,
        iterator=True,
        chunksize=chunk_size,
    )
    print(f"Data iterator created successfully\n")

    first = True

    for df_chunk in tqdm(df_iter):
        if first:
            print(f"Creating table {target_table} with schema\n")
            df.head(0).to_sql(
                name=target_table, 
                con=enginer, 
                if_exists='replace'
            )
            first = False
        print(f"Inserting chunk into {target_table} table\n")
        df_chunk.to_sql(
            name=target_table, 
            con=enginer, 
            if_exists='append'
        )
        print(f"Chunk inserted successfully\n")
    print(f"Data ingested successfully\n")

if __name__ == '__main__':
    ingest_data()