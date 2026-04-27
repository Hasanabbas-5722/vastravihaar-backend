from flask import request, jsonify
from . import shipping
from app.db.shipping import ShippingDB
from utils.helper import ResponseHelper
from utils.logger import get_logger

Logger = get_logger(__name__)
@shipping.route('/addAddress', methods=['POST'])
def add_shipping_address():
    data = request.get_json()
    Logger.info(f"Received data for adding shipping address: {data}")
    # Implement logic to add shipping address here
    add_shipping_address = ShippingDB().add_address(data)
    if add_shipping_address[1] != 201:
        return ResponseHelper.error_response(add_shipping_address[0].get("message"), add_shipping_address[1])
    # For demonstration, we'll return a dummy response
    return ResponseHelper.success_response("Shipping address added successfully", add_shipping_address[0], 201)


@shipping.route('/getAddress/<user_id>', methods=['GET','POST'])
def get_shipping_address(user_id):
    Logger.info(f"Received request to get shipping address for user_id: {str(user_id)}")
    # Implement logic to get shipping address here
    get_shipping_address = ShippingDB().get_address(user_id)
    # get_shipping_address = list(get_shipping_address)
    Logger.info(f"Retrieved shipping address for user_id {str(user_id)}: {get_shipping_address}")
    if get_shipping_address[1] != 200:
        return ResponseHelper.error_response(get_shipping_address[0].get("message"), get_shipping_address[1])
    # For demonstration, we'll return a dummy response
    return ResponseHelper.success_response("Shipping address retrieved successfully", get_shipping_address[0], 200)