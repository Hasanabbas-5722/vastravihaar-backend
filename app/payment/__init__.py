from flask import Blueprint

payment = Blueprint('payment', __name__, url_prefix='/v1/payment')

from . import routes