import os
from flask import Flask
from config import config
from flask_jwt_extended import JWTManager  
from app.db import connections 
from flask_restx import Api

from .main import main as main_blueprint
from .auth import auth as auth_blueprint
from .product import product as product_blueprint
from .shipping import shipping as shipping_blueprint
from .payment import payment as payment_blueprint
from .order import order as order_blueprint
from .favorite import favorite as favorite_blueprint

def create_app(config_name='development'):
    app = Flask(__name__, template_folder='../templates')
    app.config.from_object(config[config_name])
    app.config['JWT_SECRET_KEY'] = os.getenv('SECRET_KEY', 'my_ultra_secure_secret_key_1234567890_!@#')
    
    
    api = Api(
        title="My API",
        version="1.0",
        description="Flask Swagger API",
        doc="/docs"  # Swagger UI URL
    )
    
    jwt = JWTManager(app)
    
    connections.init_db()
    api.init_app(app)
    
    # Register blueprint
    app.register_blueprint(main_blueprint)
    app.register_blueprint(auth_blueprint)
    app.register_blueprint(product_blueprint)  # Register the product blueprint
    app.register_blueprint(shipping_blueprint)  # Register the shipping blueprint
    app.register_blueprint(payment_blueprint)  # Register the payment blueprint
    app.register_blueprint(order_blueprint)  # Register the order blueprint
    app.register_blueprint(favorite_blueprint)  # Register the favorite blueprint
    
    # Simple error handler
    @app.errorhandler(404)
    def not_found(e):
        return 'Page not found', 404
    
    return app

