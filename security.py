from flask import request, jsonify
from flask_jwt_extended import create_access_token
from hmac import compare_digest
from Rest_API_II.starter_code.models.user import UserModel

def authenticate(username, password):
    user = UserModel.find_by_username(username)
    if user and compare_digest(user.password, password):
        return user
    return None

def login():
    """
    A helper function to be used as a Flask route handler
    for logging in and generating a JWT.
    """
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    user = authenticate(username, password)
    if user:
        access_token = create_access_token(identity=str(user.id))
        return jsonify(access_token=access_token), 200
    return jsonify({"msg": "Invalid credentials"}), 401
