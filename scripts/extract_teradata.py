import teradatasql
import json
import csv

with open("../config/teradata_connection.json") as f:
    conn_info = json.load(f)

conn = teradatasql.connect(
    host=conn_info["host"],
    user=conn_info["user"],
    password=conn_info["password"],
    database=conn_info["database"]
)

cursor = conn.cursor()
cursor.execute("SELECT * FROM my_table")
rows = cursor.fetchall()

with open("my_table.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)
