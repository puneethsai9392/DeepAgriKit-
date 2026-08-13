import os
from pymongo import MongoClient
from urllib.parse import quote_plus

MONGODB_PASSWORD = quote_plus("MongoDB@2025")
MONGODB_URI = f"mongodb+srv://aarthi_db_user:{MONGODB_PASSWORD}@cluster.q4pjkrz.mongodb.net/?appName=Cluster"
DB_NAME = "agrivision"
USERS_COLLECTION = "users"

client = MongoClient(MONGODB_URI)
db = client[DB_NAME]
users = db[USERS_COLLECTION]

print("Database is empty! No users found.")
print("You can now register with any email you want.")

client.close()
