from pymongo import MongoClient
import os

client = None
db = None

class connections:
    def __init__(self):
        pass
        
    
    def init_db():
        global client, db

        if client is not None:
            print("⚡ Mongo already connected")
            return db

        print("🔌 Initializing MongoDB Connection...")
        print("🔍 Checking existing connection...")
        mongo_uri = os.getenv("MONGO_URI", "mongodb+srv://hasanabbasc:Donsaale5722@vastravihaar.nwdqr.mongodb.net/?appName=vastravihaar")
            
        client = MongoClient(
            mongo_uri,
            maxPoolSize=50,   # optional tuning
            minPoolSize=5,
            serverSelectionTimeoutMS=5000
        )

        # Check connection
        try:
            client.admin.command('ping')
            print("✅ MongoDB Connected")
        except Exception as e:
            print("❌ MongoDB Connection Error:", e)
            raise e

        db = client["vastravihaar"]
        return db
                
                