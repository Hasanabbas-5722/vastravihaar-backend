from flask import Blueprint

main = Blueprint('main', __name__,url_prefix="/v1", template_folder='../../templates/main')

from . import routes

