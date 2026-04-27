from . import connections
from bson import ObjectId
from utils.logger import get_logger


logger = get_logger(__name__)

class Order:
    def __init__(self):
        self.db = connections.init_db()

    from bson import ObjectId

    def get_order(self, id, selected_status):
        try:
            # ✅ Fix status logic
            if selected_status == "Active":
                status = "Paid"
            elif selected_status == "Failed":
                status = "Failed"
            else:
                status = "Failed"

            # ✅ Get orders properly
            orders_cursor = self.db.orders.find({
                "user_id": id,
                "status": status
            })

            orders = list(orders_cursor)
            
            logger.info(f"Queried orders for user_id {id} with status {status}: {orders}")

            if not orders:
                return {
                "message": "Order not found",
                "data": []
            }, 200

            # ✅ Get all product_ids
            product_ids = [ObjectId(str(o["product_id"])) for o in orders]

            # ✅ Fetch all products in one query
            products_cursor = self.db.products.find({
                "_id": {"$in": product_ids}
            })

            products = list(products_cursor)

            # Convert products to dict for fast lookup
            product_map = {str(p["_id"]): p for p in products}

            order_data = []

            for ord in orders:
                prod = product_map.get(str(ord["product_id"]))

                if prod:
                    order_data.append({
                        "product": {
                            "productImage": prod.get("productImage"),
                            "productPrice": prod.get("productPrice"),
                            "productName": prod.get("productName"),
                            "productSize": prod.get("productSize")
                        },
                        "quantity": ord.get("quantity", 1),
                        "status": ord.get("status")
                    })

            # logger.info(f"Final order data for user_id {id}: {order_data}")

            return {
                "message": "Order received successfully",
                "data": order_data
            }, 200

        except Exception as e:
            logger.error(f"Error in get_order: {str(e)}")
            return {"error": str(e)}, 400