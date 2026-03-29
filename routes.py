from flask import Blueprint, request, jsonify, session
import bcrypt
from models import mysql


auth = Blueprint('auth', __name__)


#REGISTER
@auth.route("/register", methods=['POST'])
def register():


    data = request.get_json()


    username = data["username"]
    email = data["email"]
    password = data['password']

    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())


    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO users (username, email, password) VALUES (%s, %s, %s)", (username, email, hashed_password))
    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "User Registered Successfully"})


#LOGIN
@auth.route("/login", methods=["POST"])
def login():

    data = request.get_json()


    email = data["email"]
    password = data["password"]



    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users WHERE email = %s", (email,))
    user = cur.fetchone()
    cur.close()


    if user:
        stored_password = user[3]

        if bcrypt.checkpw(password.encode('utf-8'), stored_password.encode('utf-8')):
            session['user_id'] = user[0]
            return jsonify({'message': 'Login Successful'})

    return jsonify({'message': 'Invalid credentials'}), 401

#LOGOUT
@auth.route("/logout", methods = ["GET"])
def logout():
    session.pop('user_id', None)
    return jsonify({"message": "Logout Successfully"})

# GET CURRENT USER
@auth.route("/me", methods = ["GET"])
def get_user():
    if 'user_id' not in session:
        return jsonify({'message': 'Unauthorized'}), 401

    user_id = session['user_id']

    cur = mysql.connection.cursor()
    cur.execute("SELECT id, username, email FROM users WHERE id = %s", (user_id,))
    user = cur.fetchone
    cur.close()

    return jsonify({
        "id" : user[0],
        "username" : user[1],
        "email" : user[2]
    })

