from pymongo import MongoClient

# Connect to MongoDB (local)
client = MongoClient("mongodb://localhost:27017/")

# Create database
db = client["chatbot_db"]

# Create collection
chat_collection = db["messages"]