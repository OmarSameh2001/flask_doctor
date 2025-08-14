from flask import Blueprint, request, jsonify, current_app
from services.user_service import create_user, authenticate_user

auth_bp = Blueprint("auth", __name__)

@auth_bp.post("/signup")
def signup():
    data = request.get_json(force=True)
    username = data.get("username")
    password = data.get("password")
    role = data.get("role", "patient")  # 'patient' or 'doctor' or 'admin'
    first_name = data.get("first_name")
    last_name = data.get("last_name")
    phone_number = data.get("phone_number")
    country_code = data.get("country_code")

    if not username or not password:
        return jsonify({"error": "username and password required"}), 400

    user, err = create_user(username=username, password=password, role=role,
                            first_name=first_name, last_name=last_name,
                            phone_number=phone_number, country_code=country_code)
    if err:
        return jsonify({"error": err}), 409

    return jsonify({"message": "success sign-up", "user_id": user.id}), 201

@auth_bp.post("/login")
def login():
    data = request.get_json(force=True)
    username = data.get("username")
    password = data.get("password")
    if not username or not password:
        return jsonify({"error": "username and password required"}), 400
    user = authenticate_user(username, password)
    if not user:
        return jsonify({"error": "invalid credentials"}), 401
    token = 'mock_token_for_' + user.username
    return jsonify({"token": token, "role": user.role, "user_id": user.id}), 200
