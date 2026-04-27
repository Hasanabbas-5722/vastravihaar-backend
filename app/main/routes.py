from flask import render_template
from . import main

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/about')
def about():
    return render_template('about.html')


@main.route('/health', methods=['GET'])
def health():
    return {"status": "healthy"}, 200

