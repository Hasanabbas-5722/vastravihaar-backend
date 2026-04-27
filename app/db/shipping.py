from app.db import connections
from utils.helper import ResponseHelper
from utils.logger import get_logger

Logger = get_logger(__name__)
class ShippingDB:
    def __init__(self):
        self.db = connections.init_db()
        
    def add_address(self, address_data):
        # Implement logic to add a new shipping address to the database
        result = self.db.shipping_addresses.insert_one(address_data)
        if not result.inserted_id:
            return {"message": "Failed to add shipping address"}, 500
        return {"message": "Shipping address added successfully", "address_id": str(result.inserted_id)}, 201

    def get_address(self, userId):
        # Implement logic to retrieve a shipping address from the database
        result_cursor = self.db.shipping_addresses.find({"userId": userId})
        result = list(result_cursor)
        Logger.info(f"Querying shipping address for userId {str(userId)}: {list(result)}")
        for item in result:
            item["_id"] = str(item["_id"])
        if not result:
            return {"message": "Shipping address not found"}, 404
        return {"message": "Shipping address retrieved successfully", "address": list(result)}, 200