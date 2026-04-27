from . import connections
from flask import jsonify, request
from bson import ObjectId
import razorpay
import uuid
from utils.logger import get_logger
from datetime import datetime

logger = get_logger(__name__)


client = razorpay.Client(auth=("rzp_test_SgoYND4t9N74KD", "EkZF47Y0mGsAKO74z38AZiR0"))

class PaymentDB:
    def __init__(self):
        self.db = connections.init_db()
        
    def create_order(self, order_data):
        # Implement logic to create an order in the database
        try:
            data = request.json
            amount = data.get("amount")  # in rupees
            currency = "INR"
            
            #random generate recipt id 
            receipt_id = f"rcpt_{uuid.uuid4().hex[:10]}"
            print(receipt_id)           

            order_data = {
                "amount": int(amount * 100),  # convert to paise
                "currency": currency,
                "receipt": receipt_id,
                "payment_capture": 1
            }

            order = client.order.create(order_data)

            return {
                "success": True,
                "order": order
            }, 201

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }, 500
            
            
    def verify_payment(self, payment_data):
        # Implement logic to verify payment and update order status in the database
        try:
            razorpay_payment_id = payment_data.get("payment_id")
            razorpay_order_id = payment_data.get("order_id")
            razorpay_signature = payment_data.get("signature")

            params_dict = {
                "razorpay_order_id": razorpay_order_id,
                "razorpay_payment_id": razorpay_payment_id,
                "razorpay_signature": razorpay_signature
            }

            # Verify the payment signature
            payment_verify = client.utility.verify_payment_signature(params_dict)
            logger.info(f"Payment verification result: {payment_verify}")
            # Update order status in the database (e.g., mark as paid)
            
            if not payment_verify:
                self.db.orders.insert_one({
                    "order_id": razorpay_order_id,
                    "shipping_address": payment_data.get("shipping"),
                    "email": payment_data.get("email"),
                    "amount": payment_data["order"][0]["productPrice"],
                    "product_id": payment_data["order"][0]["id"],
                    "amount_paid": payment_data["order"][0]["productPrice"],
                    "currency": "INR",
                    "offer_id": "",
                    "status": "Failed",
                    "user_id": payment_data["shipping"]["userId"],
                    "payment_id": razorpay_payment_id,
                    "created_at": datetime.utcnow()
                })

                return {"message": "Payment verification failed"}, 400
            
            if len(payment_data.get("order", [])) > 1:
                for order in payment_data.get("order", []):
                    self.db.orders.insert_one({
                        "order_id": razorpay_order_id,
                        "shipping_address": payment_data.get("shipping"),
                        "email": payment_data.get("email"),
                        "amount": order["productPrice"],
                        "product_id": order["id"],
                        "amount_paid": order["productPrice"],
                        "currency": "INR",
                        "offer_id": "",
                        "status": "Paid",
                        "user_id": payment_data["shipping"]["userId"],
                        "payment_id": razorpay_payment_id,
                        "created_at": datetime.utcnow()
                    })

            self.db.orders.insert_one({
                "order_id": razorpay_order_id,
                "shipping_address": payment_data.get("shipping"),
                "email": payment_data.get("email"),
                "amount": payment_data["order"][0]["productPrice"],
                "product_id": payment_data["order"][0]["id"],
                "amount_paid": payment_data["order"][0]["productPrice"],
                "currency": "INR",
                "offer_id": "",
                "status": "Paid",
                "user_id": payment_data["shipping"]["userId"],
                "payment_id": razorpay_payment_id,
                "created_at": datetime.utcnow()
            })

            return {"message": "Payment verified successfully"}, 200
        except Exception as e:
            return {"message": f"Payment verification failed: {str(e)}"}, 400