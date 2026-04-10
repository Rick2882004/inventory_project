from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["inventory_db"]

products = db["products"]

# Indexes (teacher mentioned in notes)
products.create_index("name")
products.create_index([("name",1),("manufacturer",1)])
products.create_index([("description","text")])