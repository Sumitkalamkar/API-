from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")

client = MongoClient(MONGO_URL)

# ✅ MUST MATCH ATLAS EXACTLY
db = client["theater_db"]
movie_collection = db["movies"]
user_collection=db["users"]


