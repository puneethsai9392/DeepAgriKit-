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

print("Current users in database:")
for user in users.find():
    print(f"  - {user.get('email', 'N/A')} (name: {user.get('name', 'N/A')})")

email_to_remove = input("\nEnter email to remove (or press Enter to skip): ").strip().lower()
if email_to_remove:
    result = users.delete_one({"email": email_to_remove})
    if result.deleted_count > 0:
        print(f"Successfully removed {email_to_remove}")
    else:
        print(f"Email {email_to_remove} not found")

client.close()
