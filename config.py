# config.py
from pymongo import MongoClient

# Create a MongoDB client
client = MongoClient("mongodb://localhost:27017/")

# Define the database and collection names
DB_NAME = "mlops_db"
COLLECTION_NAME = "customers"

# Access the database and collection
db = client[DB_NAME]
collection = db[COLLECTION_NAME]
