from google.cloud import bigquery
import json

with open("../config/gcp_config.json") as f:
    gcp_info = json.load(f)

client = bigquery.Client(project=gcp_info["project_id"])
dataset_ref = client.dataset(gcp_info["dataset_id"])

job_config = bigquery.LoadJobConfig(
    source_format=bigquery.SourceFormat.CSV,
    autodetect=True
)

uri = f"gs://{gcp_info['bucket_name']}/my_table.csv"
load_job = client.load_table_from_uri(uri, dataset_ref.table("my_table"), job_config=job_config)
load_job.result()
print("Loaded data into BigQuery")
