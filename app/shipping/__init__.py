from flask import Blueprint

shipping = Blueprint('shipping', __name__, url_prefix='/v1/shipping')

from . import routes