from pymongo.mongo_client import MongoClient
import pandas as pd
import json
from pathlib import Path


# url
uri="mongodb+srv://prashantkumarpuri1_db_user:UHIwClTSmq1EwWv3@cluster0.yuxvjby.mongodb.net"

# create a new client and connect to server
client=MongoClient(uri)

# create database name and collection name
DATABASE_NAME='pwskills'
COLLECTION_NAME='waferfault'

data_path = Path(__file__).resolve().parent / "notebooks" / "wafer_23012020_041211.csv"
df = pd.read_csv(data_path)

df=df.drop('Unnamed: 0',axis=1)


json_record = list(json.loads(df.T.to_json()).values())

uri = "mongodb+srv://prashantkumarpuri1_db_user:UHIwClTSmq1EwWv3@cluster0.yuxvjby.mongodb.net"

import certifi
from pymongo import MongoClient

client = MongoClient(
    uri,
    tlsCAFile=certifi.where(),
    serverSelectionTimeoutMS=15000
)

client[DATABASE_NAME][COLLECTION_NAME].insert_many(json_record)
