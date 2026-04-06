from pymongo import MongoClient
import json


def main():
    client = None
    try:
        # 🔹 Connect to MongoDB
        client = MongoClient("mongodb://127.0.0.1:27017/")
        db = client["neetDB"]
        collection = db["questions"]

        print("✅ Connected to MongoDB")

        # 🔹 OPTIONAL: Clear old data (uncomment if needed)
        # collection.delete_many({})
        # print("🧹 Old data cleared")

        # =========================
        # 📂 INSERT 2024 QUESTIONS
        # =========================
        with open("neet_2024_master_db.json", "r", encoding="utf-8") as file:
            data_2024 = json.load(file)

        questions_2024 = list(data_2024.values()) if isinstance(data_2024, dict) else data_2024

        for q in questions_2024:
            q["code"] = "2024_T4"

        result_2024 = collection.insert_many(questions_2024, ordered=False)
        print(f"✅ 2024: Inserted {len(result_2024.inserted_ids)} questions")

        # =========================
        # 📂 INSERT 2025 QUESTIONS
        # =========================
        with open("neet_2025_master_db.json", "r", encoding="utf-8") as file:
            data_2025 = json.load(file)

        questions_2025 = list(data_2025.values()) if isinstance(data_2025, dict) else data_2025

        for q in questions_2025:
            q["code"] = "2025_T4"

        result_2025 = collection.insert_many(questions_2025, ordered=False)
        print(f"✅ 2025: Inserted {len(result_2025.inserted_ids)} questions")

        # =========================
        # ⚡ CREATE INDEXES
        # =========================
        collection.create_index([("number", 1), ("code", 1)], unique=True)
        collection.create_index("topic")
        collection.create_index("chapter")
        collection.create_index("year")
        collection.create_index("code")

        print("⚡ Indexes created")

        # =========================
        # 📊 VERIFY COUNT
        # =========================
        total = collection.count_documents({})
        count_2024 = collection.count_documents({"code": "2024_T4"})
        count_2025 = collection.count_documents({"code": "2025_T4"})

        print("\n📊 Summary:")
        print(f"Total Questions: {total}")
        print(f"2024 Questions: {count_2024}")
        print(f"2025 Questions: {count_2025}")

    except Exception as e:
        print("❌ Error:", e)

    finally:
        if client:
            client.close()
            print("🔌 Connection closed")


# ▶ Run
if __name__ == "__main__":
    main()