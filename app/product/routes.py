import requests

from . import product
from flask import request , jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import check_password_hash
from app.db.product import ProductDB
from werkzeug.security import generate_password_hash
from utils.logger import get_logger
from utils.helper import ResponseHelper
from utils.serialize_data import serialize_data


log = get_logger(__name__)

@product.route('/getbanner', methods=['GET'])
def get_banner():
    try:
        banners_data = ProductDB().get_banner()
        banners_data = serialize_data(banners_data)  # Ensure it's a list even if no data is found
        # log.info("Banners data retrieved: %s", banners_data)  # Debugging log
        return ResponseHelper.success_response("Banners retrieved successfully", banners_data, 200)
    
    except Exception as e:  
        log.error(f"Error retrieving banners: {str(e)}", exc_info=True)
        return ResponseHelper.error_response("Internal server error", 500)
    
    
@product.route('/getwomenwatches', methods=['GET'])
def get_women_watches():
    
    try:
        url = "https://dummyjson.com/products/category/womens-watches"
        response = requests.get(url)

        data = response.json()
        product_data = data.get("products", [])

        # Map data (same as Node.js)
        products = []
        for item in product_data:
            products.append({
                "id": item.get("id"),
                "productName": item.get("title"),
                "productPrice": item.get("price"),
                "productDescription": item.get("description"),
                "productImage": item.get("thumbnail"),
                "productImages": item.get("images"),
                "productCategory": item.get("category"),
                "productRating": item.get("rating"),
                "productStatus": item.get("availabilityStatus"),
                "productSize": item.get("dimensions", {}).get("width"),
                "productCreatedAt": item.get("meta", {}).get("createdAt"),
                "productUpdatedAt": item.get("meta", {}).get("updatedAt"),
            })

        return ResponseHelper.success_response(
            "Product fetched successfully",
            products,
            200
        )

    except Exception as e:
        log.error(f"Error fetching products: {str(e)}", exc_info=True)
        return ResponseHelper.error_response("Internal server error", 500)
    
    
@product.route('/getwomenbags', methods=['GET'])
def get_women_bags():
    try:
        url = "https://dummyjson.com/products/category/womens-bags"
        response = requests.get(url)
        data = response.json()
        # log.info("Raw data retrieved: %s", data)  # Debugging log
        product_data = data.get("products", [])
        
        # Map data (same as Node.js)
        products = []
        for item in product_data:
            products.append({
                "id": item.get("id"),
                "productName": item.get("title"),
                "productPrice": item.get("price"),
                "productDescription": item.get("description"),
                "productImage": item.get("thumbnail"),
                "productImages": item.get("images"),
                "productCategory": item.get("category"),
                "productRating": item.get("rating"),
                "productStatus": item.get("availabilityStatus"),
                "productSize": item.get("dimensions", {}).get("width"),
                "productCreatedAt": item.get("meta", {}).get("createdAt"),
                "productUpdatedAt": item.get("meta", {}).get("updatedAt"),
            })
            
        return ResponseHelper.success_response(
            "Product fetched successfully",
            products,
            200
        )
    except Exception as e:
        log.error(f"Error fetching products: {str(e)}", exc_info=True)
        return ResponseHelper.error_response("Internal server error", 500)
    
@product.route('/getproducts', methods=['GET'])
def get_products():
    try:
        products = ProductDB().get_products()
        
        products = serialize_data(products)  # Ensure it's a list even if no data is found
            
        return ResponseHelper.success_response(
            "Product fetched successfully",
            products,
            200
        )
    except Exception as e:
        log.error(f"Error fetching products: {str(e)}", exc_info=True)
        return ResponseHelper.error_response("Internal server error", 500)