from . import favorite
from flask import request
from app.db.favorite import Favorite
from utils.logger import get_logger
from utils.helper import ResponseHelper

logger = get_logger(__name__)
@favorite.route('/addfavorite', methods=['POST'])
def add_favorite():
    try:
        favorite_data = request.get_json()
        user_id = favorite_data.get('userId')
        product_id = favorite_data.get('productId')
        
        favorite_instance = Favorite().addFavorite(user_id, product_id)
        logger.info(f"Favorite instance created for user_id {user_id} and product_id {product_id}: {favorite_instance}")
        # Logic to add a product to the user's favorites
        return ResponseHelper.success_response(favorite_instance["message"], favorite_instance, 201)
    except Exception as e:
        print('An exception occurred in add_favorite route:', str(e))
        return ResponseHelper.error_response("An error occurred while adding to favorites", 500)
    
    
@favorite.route('/getfavorites/<user_id>', methods=['GET'])
def get_favorites(user_id):
    try:
        # Logic to retrieve the user's favorite products
        get_favorites = Favorite().getFavorites(user_id)
        logger.info(f"Retrieved favorites for user_id {user_id}: {get_favorites}")
        return ResponseHelper.success_response("Favorites retrieved successfully", get_favorites, 200)
    except Exception as e:
        print('An exception occurred in get_favorites route:', str(e))
        return ResponseHelper.error_response("An error occurred while retrieving favorites", 500)
    
@favorite.route('/removefavorite', methods=['POST'])
def remove_favorite():
    try:
        favorite_data = request.get_json()
        user_id = favorite_data.get('userId')
        favorite_id = favorite_data.get('favoriteId')
        
        logger.info(f"Attempting to remove favorite with id {favorite_id} for user_id {user_id}")
        
        favorite_instance = Favorite().removeFavorite(user_id, favorite_id)
        
        # Logic to remove a product from the user's favorites
        return ResponseHelper.success_response("Product removed from favorites successfully", favorite_instance, 200)
    except Exception as e:
        print('An exception occurred in remove_favorite route:', str(e))
        return ResponseHelper.error_response("An error occurred while removing from favorites", 500)