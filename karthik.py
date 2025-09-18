from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {"id":1, "name": "Karthik" , "age": 22},
    {"id":2, "name": "Chandu" , "age": 21},
    {"id":3, "name": "Kumar" , "age": 23},
]

@app.route("/")
def home():
    return "Welcome to the Student API"

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

@app.route("/students", methods=["POST"])
def add_student():
    new_student = {
        "id":len(students) + 1,
        "name": request.json.get("name"),
        "age": request.json.get("age")
    }
    students.append(new_student)
    return jsonify(new_student), 201

@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    student = next((s for s in students if s["id"] == id), None)
    if not student:
        return jsonify({"error": "Student not found"}), 404
    data = request.json
    if "name" not in data or "age" not in data:
        return jsonify({"error": "PUT requires both 'name' and 'age'"}), 400

    student["name"] = data["name"]
    student["age"] = data["age"]
    return jsonify(student), 200

@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    global students
    student = next((s for s in students if s["id"] == id), None)
    if not student:
        return jsonify({"error": "Student not found"}), 404
    students.remove(student)
    return jsonify({"message": "This Student was deleted"}), 200

@app.route("/students/<int:id>", methods=["PATCH"])
def get_student(id):
    student = next((s for s in students if s["id"] == id), None)
    student.update(request.json)
    return jsonify(student), 200

if __name__ == "__main__":      
    app.run(debug=True,port=5500)