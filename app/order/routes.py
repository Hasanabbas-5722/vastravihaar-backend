from . import order
from flask import request, jsonify
from app.db.order import Order
from utils.logger import get_logger
from utils.helper import ResponseHelper

logger = get_logger(__name__)

@order.route('/getOrders', methods=['POST'])
def get_orders():
    try:
        data = request.get_json()
        logger.info(f"Received getOrders request with data: {data}")
        user_id = data.get('user_id')
        selcted_status = data.get('status')

        if not user_id:
            return ResponseHelper.error_response("User ID is required & status required", 400)

        order_instance = Order()
        response, status_code = order_instance.get_order(user_id, selcted_status)
        logger.info(f"getOrders response: {response}, status_code: {status_code}")
        return ResponseHelper.success_response("Orders received successfully", response , status_code)

    except Exception as e:
        logger.error(f"Error in get_orders: {str(e)}")
        return ResponseHelper.error_response(str(e), 500)
    
    



