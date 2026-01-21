from google.cloud import storage
import json

with open("../config/gcp_config.json") as f:
    gcp_info = json.load(f)

client = storage.Client(project=gcp_info["project_id"])
bucket = client.bucket(gcp_info["bucket_name"])
blob = bucket.blob("my_table.csv")
blob.upload_from_filename("my_table.csv")
