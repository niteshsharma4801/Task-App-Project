# from flask import Flask,jsonify,request

# app=Flask(__name__)

# @app.route("/")
# def home():
#     return "Welcome to Task Manager"

# tasks=[]

# #POST API - Add a new task
# @app.route("/tasks",methods=["POST"])
# def add_task():
#     data=request.get_json(silent=True)

#     if data is None:
#         return jsonify({"error":"Invalid JSON data"}),400

#     if not data:
#         return jsonify({"error":"Request body is required"}),400

#     title=data.get("title")

#     if title is None:
#         return jsonify({"error":"Title is required"}),400

#     if not isinstance(data["title"],str):
#             return jsonify({"error":"Title must be a string"}),400
        

#     if not title.strip():
#         return jsonify({"error":"Title cannot be empty"}),400

    

#     new_task={
#         "id":len(tasks)+1,
#         "title":title.strip(),
#         "completed":False
#     }

#     tasks.append(new_task)

#     return jsonify(new_task),201

# #GET API - Retrieve all tasks
# @app.route("/tasks/<int:task_id>",methods=["GET"])
# def get_tasks(task_id):
#    for task in tasks:
#      if task["id"]==task_id:
#         return jsonify(task)
    
#    return jsonify({"error":"Task not found"}),404

# #UPDATE - PUT
# @app.route("/tasks/<int:task_id>",methods=["PUT"])
# def update_task(task_id):
#     data=request.get_json()

#     for task in tasks:
#         if task["id"]==task_id:

#             task["title"]=data.get("title",task["title"])
#             task["completed"]=data.get("completed",task["completed"])

#             return jsonify(task),200

#     return jsonify({"error":"Task not found"}), 404

# #DELETE - DELETE
# @app.route("/tasks/<int:task_id>",methods=["DELETE"])
# def delete_task(task_id):
#     for task in tasks:
#         if task["id"]==task_id:
#             tasks.remove(task)

#             return jsonify({
#                 "message":"Task deleted successfullt"
#             }),200

#     return jsonify({"error":"Task not found"}),404

# if __name__=="__main__":
#     app.run(debug=True)











from flask import Flask,render_template,redirect,session
from routes import task_bp
from database import get_db_connection,create_table
from auth import auth_bp
from dotenv import load_dotenv
import os

load_dotenv()

app=Flask(__name__)
app.secret_key=os.getenv('APP_SECRET_KEY')
#Register Blueprint

app.register_blueprint(task_bp)
app.register_blueprint(auth_bp)

create_table()

@app.route("/")
def home():

    if "user_id" not in session:
        return redirect("/login")
    
    return render_template("index.html")

@app.route("/register", methods=["GET"])
def register_page():
    return render_template("register.html")

@app.route("/login", methods=["GET"])
def login_page():
    return render_template("login.html")

if __name__=="__main__":
    app.run(debug=True)