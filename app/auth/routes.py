from . import auth
from flask import request , jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import check_password_hash
from app.db.auth import Auth
from werkzeug.security import generate_password_hash
from utils.logger import get_logger
from utils.helper import ResponseHelper


log = get_logger(__name__)

@auth.route('/login', methods=['POST'])
def login():
    request_data = request.get_json()
    if not request_data or not request_data.get('email') or not request_data.get('password'):
        return {'message': 'Email and password are required'}, 400
    
    email = request_data['email']
    password = request_data['password']
    
    auth, status = Auth().verify_user(email=email)
    log.info(f"auth response: {auth}")
    
    if status != 200:
        return ResponseHelper.error_response(auth.get("message"), status)
    
    auth["_id"] = str(auth.get("_id"))
    
    #verify password
    stored_password = auth.get("password")
    if not stored_password or not check_password_hash(stored_password, password):
        return ResponseHelper.error_response("Invalid email or password", 401)
    
    print(f"stored password: {stored_password}, provided password: {password}, password match: {check_password_hash(stored_password, password)}")
    # Generate JWT token
    jwt_token = create_access_token(identity=str(auth.get("_id")))
    
    print(f"jwt token generated for user: {auth.get('_id')}, token: {jwt_token}")
    
    auth["jwt_token"] = jwt_token
    auth["message"] = "user login successful"
    
    return ResponseHelper.success_response("User login successful", auth, 200)

@auth.route('/register', methods=['POST'])
def register():
    try:
        request_data = request.get_json()
        if not request_data or not request_data.get('firstName') or not request_data.get('password') or not request_data.get('email'):
            return {'message': 'firstName and password are required'}, 400
        
        firstName = request_data['firstName']
        password = request_data['password']
        email = request_data['email']
        
        #password hashing can be implemented here before saving to db

        hashed_password = generate_password_hash(password)

        print(f"convert original password to hash password ::: {hashed_password}")
        
        new_user = {
            "firstName": firstName,
            "password": hashed_password,
            "email": email,
            "country": "India",
            "isTnCAccepted": False,
            "status": "active",
            "timeZone": "Asia/Kolkata",
            "loginMethod": "email",
            "deviceType": "Android",
            "isAlreadyRegistered": False,
            "isFirstTimeLogin": True,
            "isHasPermissionToLogin": True,
            "verifiedAccount": True,
            "verificationStatus": False,
            "isOldUser": True,
            "isAdmin": True,
            
        }
            
            
        check_user_exist = Auth().check_user_exists(email=email)
        log.info(f"check user exist response: {check_user_exist}")
        
        if check_user_exist == True:
            return {"message": "User already exists"}, 400
        
        new_register, status = Auth().create_user(new_user=new_user)
        
        #now generate JWT token for the user and send it in response
        jwt_token = create_access_token(identity=new_register.get("user_id"))
        
        print(f"jwt token generated for user: {new_register.get('user_id')}, token: {jwt_token}")
        
        # print(f"new registration: {new_register.get("user_id")}, status: {status}")
        
        registered_user, status = Auth().get_user(new_register.get("user_id"))
        
        print(f"registered user: {registered_user} status: {status}")
        
        registered_user = registered_user
        registered_user["jwt_token"] = jwt_token
        
        return ResponseHelper.success_response("User created", registered_user, 201)
    
    except ValueError as e:
        return ResponseHelper.error_response(str(e), 400)

    except Exception as e:  
        log.error(f"Registration error: {str(e)}", exc_info=True)
        return ResponseHelper.error_response("Internal server error", 500)