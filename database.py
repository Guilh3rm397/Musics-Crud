from pymongo import MongoClient
import os

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27018")

client = MongoClient(MONGO_URL)

db = client["music_db"]

music_collection = db["musics"]