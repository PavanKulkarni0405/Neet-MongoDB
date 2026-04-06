from pymongo import MongoClient

client = MongoClient("mongodb://127.0.0.1:27017/")
db = client["neetDB"]
collection = db["questions"]

# Delete all documents
collection.delete_many({})
print("✅ Old test data cleared")

client.close()