from flask import Flask,request,jsonify,Blueprint,session
from database import get_db_connection
from auth import login_required

task_bp=Blueprint("tasks", __name__)

#ADD task
@task_bp.route("/tasks",methods=["POST"])
@login_required
def add_task():

    data=request.get_json(silent=True)

    if data is None:
        return jsonify({"error":"Invalid Json data"}),400

    if not data:
        return jsonify({"error":"Request body is required"}),400

    title=data.get("title")

    if title is None:
        return jsonify({"error":"Title is required"}),400

    if not isinstance(title,str):
        return jsonify({"error":"Title should be in string form"}),400

    if not title.strip():
        return jsonify({"error":"Title should not be invalid"})

    user_id=session["user_id"]

    db=get_db_connection()
    cursor=db.cursor()

    query="INSERT INTO tasks (title,user_id) VALUES (%s,%s)"

    cursor.execute(query,(title.strip(),user_id))
    db.commit()

    new_task={
        "id":cursor.lastrowid,
        "title":title.strip(),
        "completed":False
    }

    cursor.close()
    db.close()

    return jsonify(new_task),201

#All Tasks
@task_bp.route("/tasks",methods=["GET"])
@login_required
def get_tasks():
    db=get_db_connection()
    cursor=db.cursor(dictionary=True,buffered=True)

    user_id=session["user_id"]

    query="SELECT * FROM tasks WHERE user_id=%s"

    cursor.execute(query,(user_id,))

    tasks=cursor.fetchall()

    cursor.close()
    db.close()

    return jsonify(tasks),200

#single task
@task_bp.route("/tasks/<int:task_id>",methods=["GET"])
@login_required
def get_single_task(task_id):
    db=get_db_connection()
    cursor=db.cursor(dictionary=True,buffered=True)

    user_id=session["user_id"]

    query="SELECT * FROM tasks WHERE id=%s AND user_id=%s"

    cursor.execute(query,(task_id,user_id))
    task=cursor.fetchone()

    cursor.close()
    db.close()

    if task is None:
            return jsonify({"error":"Task not found"}),404
    
    return jsonify(task),200

#Update_tasks
@task_bp.route("/tasks/<int:task_id>",methods=["PUT"])
@login_required
def update_tasks(task_id):
    data=request.get_json(silent=True)

    if not isinstance(data,dict):
        return jsonify({"error":"Invalid JSON data"}),400

    db=get_db_connection()
    cursor=db.cursor(dictionary=True,buffered=True)

    user_id=session["user_id"]

    #Find The Task
    cursor.execute(
        "SELECT * FROM tasks WHERE id = %s AND user_id=%s",
        (task_id,user_id)
    )

    task=cursor.fetchone()

    if task is None:
        cursor.close()
        db.close()
        return jsonify({"error":"Task not found"}),404

     #Validation Title
    if "title" in data:
        if not isinstance(data["title"],str):
            cursor.close()
            db.close()
            return jsonify({"error":"Title must be in a string"}),400

        if not data["title"].strip():
            cursor.close()
            db.close()
            return jsonify({"error":"Title should not be empty"}),400

        #Validation Completed
    if "completed" in data:
        if not isinstance(data["completed"],bool):
            cursor.close()
            db.close()
            return jsonify({"error":"Completed must be a bool value"}),400

    title=data.get("title",task["title"]).strip()
    completed=data.get("completed",bool(task["completed"]))

    query="""
    UPDATE tasks
    SET title =%s,completed=%s
    WHERE id=%s AND user_id=%s
    """

    cursor.execute(query,(title,completed,task_id,user_id))
    db.commit()

    updated_task={
        "id":task_id,
        "title":title,
        "completed":completed
        }

    cursor.close()
    db.close()

    return jsonify(updated_task),200
    

#Delete Tasks
@task_bp.route("/tasks/<int:task_id>",methods=["DELETE"])
@login_required
def task_delete(task_id):
    db=get_db_connection()
    cursor=db.cursor()

    user_id=session["user_id"]

    query=""" DELETE FROM tasks WHERE id=%s AND user_id=%s"""

    cursor.execute(query,(task_id,user_id))
    db.commit()

    if cursor.rowcount==0:
        cursor.close()
        db.close()
        return jsonify({"error":"Task not found"}),404

    cursor.close()
    db.close()

    return jsonify({"message":"Task successfully deleted"}),200












