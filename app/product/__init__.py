from flask import Blueprint

product = Blueprint('product', __name__, url_prefix='/v1/product')

from . import routes