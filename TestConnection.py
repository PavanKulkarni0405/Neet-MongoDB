from pymongo import MongoClient

try:
    client = MongoClient("mongodb://127.0.0.1:27017/")
    
    # Test connection
    client.admin.command('ping')
    
    print("✅ MongoDB connected successfully!")

except Exception as e:
    print("❌ Connection failed:", e)