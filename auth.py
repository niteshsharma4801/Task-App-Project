from flask import Blueprint,request,jsonify,session
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db_connection
from functools import wraps

auth_bp=Blueprint("auth", __name__)

def login_required(func):

    @wraps(func)
    def wrapper(*args,**kwargs):

        if "user_id" not in session:
            return jsonify({"error":"Please log in first"}),401

        return func(*args, **kwargs)

    return wrapper

@auth_bp.route("/register",methods=["POST"])
def register():

    data=request.get_json(silent=True)

    if not isinstance(data,dict):
        return jsonify({"error":"Invalid JSON data format"}),400

    username=data.get("username")
    email=data.get("email")
    password=data.get("password")

    if not username or not email or not password:
        return jsonify({"error":"All fields are required"}),400

    #hash password
    hashed_password=generate_password_hash(password)

    db=get_db_connection()
    cursor=db.cursor()

    query="""
    INSERT INTO users (username,email,password)
    VALUES (%s,%s,%s)
    """

    cursor.execute(query,(username,email,hashed_password))
    db.commit()

    cursor.close()
    db.close()

    return jsonify({"message":"User registered successfully"}),201

@auth_bp.route("/login",methods=["POST"])
def login():

    data=request.get_json(silent=True)

    if not isinstance(data,dict):
        return jsonify({"error":"Invalid data JSON format"})

    email=data.get("email")
    password=data.get("password")

    if not email or not password:
        return jsonify({"error":"Email and password are required"})

    db=get_db_connection()
    cursor=db.cursor(dictionary=True,buffered=True)

    query="SELECT * FROM users WHERE email=%s"

    cursor.execute(query,(email,))

    user=cursor.fetchone()

    cursor.close()
    db.close()

    if user is None:
        return jsonify({"error":"Invalid email or password"}),401

    if not check_password_hash(user["password"],password):
        return jsonify({"error":"Invalid email or password"}),401

    session["user_id"]=user["id"]
    session["username"]=user["username"]

    return jsonify({
        "message":"Login Successfully",
        "username":user["username"]
    }),200


@auth_bp.route("/profile",methods=["GET"])
def profile():
    if "user_id" not in session:
        return jsonify({"error":"Please log in first"}),401

    return jsonify({
        "user_id":session["user_id"],
        "username":session["username"]
    }),200

@auth_bp.route("/logout",methods=["POST"])
def logout():

    session.clear()

    return jsonify({
        "message":"Logged out successfully"
    }),200

