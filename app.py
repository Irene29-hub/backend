from flask import Flask, jsonify
from flask_cors import CORS
from flask import request


app = Flask(__name__)
CORS(app)  # allow backend to be called from frontend

tasks = [
    {"id": 1, "title": "react", "description": "crud", "done": False},
    {"id": 2, "title": "frontend", "description": "javascript", "done": False}, # mock data to displayed on frontend
]
# get
@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify({"tasks": tasks}) # return tasks as json

#post
@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json() # get json data from request
    new_task = {"id": len(tasks) + 1, "title": data["title"], "description": data["description"], "done": False}
    tasks.append(new_task) # append new task to tasks list
    return jsonify({"message": "Task created successfully"}), 201 #create task with status code 201

#put
@app.route("/tasks/<int:task_id>", methods=["PUT"]) #target an id then update
def update_task(task_id):
    data = request.get_json()
    for task in tasks:
        if task["id"] == id:
            task["title"] = data["title"]
            return jsonify({"message": "Task updated successfully"})
    return jsonify({"message": "Task not found"}), 404 # if task not found return 404

#delete
@app.route("/tasks/<int:task_id>", methods=["DELETE"]) #target an id then delete
def delete_task(task_id):
    global tasks # use global tasks list
    tasks = [task for task in tasks if task["id"] != task_id] # filter out the task to be deleted
    return jsonify({"message": "Task deleted successfully"})
if __name__ == "__main__": #hii folder ndio itakua inarun
    app.run(debug=True)

