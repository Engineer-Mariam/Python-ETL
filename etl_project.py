import os
import shutil
import pandas as pd
import pyodbc
from datetime import datetime

conn_str = (
    "Driver={ODBC Driver 17 for SQL Server};"
    "Server=localhost;"
    "Database=TelecomDB;"
    "Trusted_Connection=yes;"
)

input_folder = r"C:\Users\dell\Downloads\ETL project\input"
archive_folder = r"C:\Users\dell\Downloads\ETL project\archive"

conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

for file in os.listdir(input_folder):
    if file.endswith(".csv"):
        file_path = os.path.join(input_folder, file)
        df = pd.read_csv(file_path)

        valid_records = []
        rejected_records = []

        for _, row in df.iterrows():
            try:
                ID = row["ID"]
                IMSI = row["IMSI"] if pd.notnull(row["IMSI"]) else None
                IMEI = row["IMEI"] if pd.notnull(row["IMEI"]) else None
                CELL = row["CELL"] if pd.notnull(row["CELL"]) else None
                LAC = row["LAC"] if pd.notnull(row["LAC"]) else None
                EVENT_TYPE = row["EVENT_TYPE"]
                EVENT_TS = row["EVENT_TS"]

                # check mandatory fields
                if IMSI is None or CELL is None or LAC is None or pd.isnull(EVENT_TS):
                    rejected_records.append([row.to_dict(), file, "Mandatory field missing"])
                    continue

                try:
                    EVENT_TS = pd.to_datetime(EVENT_TS, errors="raise")
                except:
                    rejected_records.append([row.to_dict(), file, "Invalid timestamp"])
                    continue

                subscriber_id = -99999
                if IMEI and len(str(IMEI)) >= 14:
                    TAC = str(IMEI)[:8]
                    SNR = str(IMEI)[-6:]
                else:
                    TAC, SNR = -99999, -99999

                valid_records.append([
                    ID, IMSI, subscriber_id, TAC, SNR, IMEI, CELL, LAC, EVENT_TYPE, EVENT_TS
                ])

            except Exception as e:
                rejected_records.append([row.to_dict(), file, f"Error: {e}"])

        for rec in valid_records:
            cursor.execute("""
                INSERT INTO Transactions (Transaction_id, IMSI, subscriber_id, TAC, SNR, IMEI, CELL, LAC, EVENT_TYPE, EVENT_TS)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, rec)

        for rec in rejected_records:
            cursor.execute("""
                INSERT INTO Rejected (Original_record, File_name, Reason)
                VALUES (?, ?, ?)
            """, (str(rec[0]), rec[1], rec[2]))

        conn.commit()
        shutil.move(file_path, os.path.join(archive_folder, file))

cursor.close()
conn.close()