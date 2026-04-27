from flask import jsonify

class ResponseHelper:
    

    def success_response(message, data=None, status=200):
        return jsonify({
            "success": True,
            "message": message,
            "data": data
        }), status


    def error_response(message, status=500):
        return jsonify({
            "success": False,
            "message": message,
            "data": None
        }), status