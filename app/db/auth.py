from . import connections
from flask import jsonify
from bson import ObjectId

class Auth:
    def __init__(self):
        self.db = connections.init_db()

    def get_user(self, id):
        try:
            user = self.db.users.find_one({"_id": ObjectId(str(id))})
            
            print(f"get user by id: {id}, user: {user}")

            if not user:
                return {"message": "User not found"}, 404

            # Convert ObjectId to string
            user["_id"] = str(user["_id"])

            return dict(user), 200

        except Exception as e:
            return {"error": str(e)}, 400
    
    def verify_user(self, email):
        # Implement user verification logic here
        response = self.db.users.find_one({"email": email})
        print(f"verify user by email: {email}, response: {response}")
        if not response:
            return {response: "No user found"}, 404
        
        return response, 200
    
    def create_user(self, new_user: dict):
        # Implement user creation logic here
        result = self.db.users.insert_one(new_user)
        if not result.inserted_id:
            return {"message": "User creation failed"}, 500
        return {"message": "User created successfully", "user_id": str(result.inserted_id)}, 201

    def update_user(self, id, updated_data):
        # Implement user update logic here
        try:
            result = self.db.users.update_one({"_id": ObjectId(str(id))}, {"$set": updated_data})
            if result.matched_count == 0:
                return {"message": "User not found"}, 404
            return {"message": "User updated successfully"}, 200
        except Exception as e:
            return {"error": str(e)}, 400
        
    def delete_user(self, id):
        # Implement user deletion logic here
        try:
            result = self.db.users.delete_one({"_id": ObjectId(str(id))})
            if result.deleted_count == 0:
                return {"message": "User not found"}, 404
            return {"message": "User deleted successfully"}, 200
        except Exception as e:
            return {"error": str(e)}, 400
        
    def check_user_exists(self, email):
        # Implement logic to check if user exists by email
        user = self.db.users.find_one({"email": email})
        return user is not None