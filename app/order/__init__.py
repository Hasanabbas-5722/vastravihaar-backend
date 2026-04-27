from flask import Blueprint

order = Blueprint('order', __name__, url_prefix='/v1/order')

from . import routes