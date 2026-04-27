
from app.db import connections

class ProductDB:
    def __init__(self):
        self.db = connections.init_db()
        
    def get_banner(self):
        # Implement logic to retrieve banner data from the database
        banner_data = self.db.banners.find()
        return list(banner_data)
    
    def get_products(self):
        # Implement logic to retrieve product data from the database
        product_data = self.db.products.find()
        return list(product_data)
        
    
    