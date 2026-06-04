#importing required libraries
import requests  #lets python make web requests to download the NASA CSV from internet
import pandas as pd #lets us read and manipulate the csv data
from google.cloud import bigquery
from datetime import datetime #lets us print timestamps in our log messages 

#adding the configuration variables
GCP_PROJECT_ID = "pyroguard-analytics"
BQ_DATASET = "wildfire_analytics"
BQ_TABLE = "raw_active_fires"

NASA_FIRMS_URL = "https://firms.modaps.eosdis.nasa.gov/data/active_fire/suomi-npp-viirs-c2/csv/SUOMI_VIIRS_C2_USA_contiguous_and_Hawaii_7d.csv"

def fetch_fire_data(url):
    """Download the latest 7-day VIIRS active fire data from NASA."""
    print(f"{datetime.now()} Fetching fire data from NASA FIRMS...")

    response = requests.get(url)
    response.raise_for_status()  # Raise an error if the request failed

    from io import StringIO 
    df = pd.read_csv(StringIO(response.text))

    print(f" Downloaded {len(df)} fire observations.")
    return df 


def upload_to_bigquery(df, project,dataset,table):
    """Overwrite the BigQuery raw table with fresh data"""
    print(f"{datetime.now()} Uploading data to BigQuery...")

    client = bigquery.Client(project = project)
    table_ref = f"{project}.{dataset}.{table}"

    job_config = bigquery.LoadJobConfig(
        write_disposition = "WRITE_TRUNCATE",
        autodetect = True
    )

    job = client.load_table_from_dataframe(df, table_ref,job_config = job_config)
    job.result()

    table_obj = client.get_table(table_ref)
    print(f" Loaded {table_obj.num_rows} rows into {table_ref}.")


if __name__ == "__main__":
    fire_df = fetch_fire_data(NASA_FIRMS_URL)
    upload_to_bigquery(fire_df, GCP_PROJECT_ID, BQ_DATASET, BQ_TABLE)
    print("Ingest Complete")