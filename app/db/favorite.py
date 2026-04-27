from unicodedata import name
from utils.logger import get_logger
from . import connections
import datetime
from flask import jsonify
from bson import ObjectId

logger = get_logger(__name__)
class Favorite():
    def __init__(self):
      self.db = connections.init_db()
    
    def addFavorite(self, user_id, product_id):
       try:
             # Logic to add a product to the user's favorites
            logger.info(f"Adding product_id {product_id} to favorites for user_id {user_id}")
            
            favorite_data = self.db.favorites.find_one({"user_id": user_id, "productId": product_id})
            logger.info(f"Existing favorite data for user_id {user_id} and product_id {product_id}: {favorite_data}")
            if favorite_data:
                logger.info(f"Product {product_id} is already in favorites for user {user_id}")
                return {
                    "message": "Product is already in favorites",
                    "success": False
                }     
            
            add_favarite = self.db.favorites.insert_one({
                "user_id": user_id,
                "productId": product_id,
                "created_at": datetime.datetime.utcnow(),
                "updated_at": datetime.datetime.utcnow()     
            })
            logger.info(f"Inserted favorite with id {add_favarite.inserted_id} for user_id {user_id} and product_id {product_id}")
            # response = {"message": "Product added to favorites successfully"}
            return {
                "success": True,
                "message": "Product added to favorites successfully"
            }
       except Exception as e:
            print('An exception occurred while adding to favorites:', str(e))
            return {"message": "An error occurred while adding to favorites"}, 500

    def getFavorites(self, user_id):
        try:
            # Logic to retrieve the user's favorite products
            logger.info(f"Retrieving favorites for user_id {user_id}")
            favorites = list(self.db.favorites.find({"user_id": user_id}))
            logger.info(f"Retrieved {len(favorites)} favorites for user_id {user_id}")
            product_ids = [ObjectId(fav["productId"]) for fav in favorites]

            products = list(self.db.products.find({
                "_id": {"$in": product_ids} 
            }))

            product_map = {str(p["_id"]): p for p in products}

            for fav in favorites:
                product = product_map.get(str(fav["productId"]))

                if product:
                    product["_id"] = str(product["_id"])
                    fav["product"] = product
                
            for fav in favorites:
                fav["_id"] = str(fav["_id"])  # Convert ObjectId to string for JSON serialization
            return {
                "success": True,
                "favorites": favorites
            }
        except Exception as e:
            print('An exception occurred while retrieving favorites:', str(e))
            return {"message": "An error occurred while retrieving favorites"}, 500
        
    def removeFavorite(self, user_id, favorite_id):
        try:
            # Logic to remove a product from the user's favorites
            logger.info(f"Removing favorite_id {favorite_id} from favorites for user_id {user_id}")
            result = self.db.favorites.delete_one({"user_id": user_id, "_id": ObjectId(str(favorite_id))})
            logger.info(f"Delete result for favorite_id {favorite_id} and user_id {user_id}: {result} document(s) deleted")
            if result.deleted_count > 0:
                logger.info(f"Product {favorite_id} removed from favorites for user {user_id}")
                return {
                    "success": True,
                    "message": "Product removed from favorites successfully"
                }
            else:
                logger.info(f"Product {favorite_id} not found in favorites for user {user_id}")
                return {
                    "success": False,
                    "message": "Product not found in favorites"
                }
        except Exception as e:
            print('An exception occurred while removing from favorites:', str(e))
            return {"message": "An error occurred while removing from favorites"}, 500