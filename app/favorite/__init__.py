from flask import Blueprint

favorite = Blueprint('favorite', __name__, url_prefix='/v1/favorite')

from . import routes