from flask import Flask, jsonify
app = Flask(__name__)
students = [
    {"id": 1, "name": "Rahul", "score": 85},
    {"id": 2, "name": "Priya", "score": 90},
    {"id": 3, "name": "Arun", "score": 75},
    {"id": 4, "name": "Sneha", "score": 80},
    {"id": 5, "name": "Kiran", "score": 95},
]
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to Student API",
        "status": "running",
        "students_url": "http://127.0.0.1:5000/students"
    })
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify({
        "status": "success",
        "total_students": len(students),
        "students": students
    })
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return jsonify(student)
    return jsonify({"error": "Student not found"}), 404
if __name__ == "__main__":
    print("Student API starting...")
    print(app.url_map)
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )
