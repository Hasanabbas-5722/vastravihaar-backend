from flask import logging, request, jsonify
from . import payment
from app.db.payment import PaymentDB
from utils.logger import get_logger
from utils.helper import ResponseHelper

logger = get_logger(__name__)


@payment.route('/create-order', methods=['POST'])
def create_order():
    try:
        data = request.get_json()
        logger.info(f"Received create order request with data: {data}")
        # Implement logic to create an order here
        create_order = PaymentDB().create_order(data)
        logger.info(f"Create order response: {create_order}")
        if create_order[1] != 201:
            return jsonify({
                "success": False,
                "message": create_order[0].get("error")
            }), create_order[1]

        return jsonify({
            "success": True,
            "message": "Order created successfully",
            "order": create_order[0]["order"]
        }), 201

    except Exception as e:
        logger.error(f"Error occurred while creating order: {e}")
        return jsonify({"message": "Error occurred while creating order"}), 500
    # For demonstration, we'll return a dummy response


@payment.route('/payment-verify', methods=['POST'])
def payment_verify():
    try:
        data = request.get_json()
        logger.info(f"Received payment verification request with data: {data}")
        # Implement logic to verify payment here
        payment_verify = PaymentDB().verify_payment(data)
        logger.info(f"Payment verification response: {payment_verify}")
        
        if payment_verify[1] != 200:
            return jsonify({
                "success": False,
                "message": payment_verify[0].get("message")
            }), payment_verify[1]
            
        return jsonify({
            "success": True,
            "message": payment_verify[0].get("message"),
            "payment_id": data.get("payment_id"),
            "order_id": data.get("order_id")
        }), 200
    except Exception as e:
        logger.error(f"Error occurred while verifying payment: {e}")
        return jsonify({"message": "Error occurred while verifying payment"}), 500
    # For demonstration, we'll return a dummy response