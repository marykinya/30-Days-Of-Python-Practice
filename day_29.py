# Day 29 - Practice Building Your Own API

from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {'id': 1, 'name': 'Mary', 'country': 'Kenya'},
    {'id': 2, 'name': 'John', 'country': 'USA'}
]


# Task: GET endpoint returning a list
@app.route('/api/students', methods=['GET'])
def get_students():
    return jsonify(students)


# Task: GET endpoint returning a single item
@app.route('/api/students/<int:student_id>', methods=['GET'])
def get_student(student_id):
    student = next((s for s in students if s['id'] == student_id), None)
    if student is None:
        return jsonify({'error': 'Student not found'}), 404
    return jsonify(student)


# Task: POST endpoint to create a new item
@app.route('/api/students', methods=['POST'])
def add_student():
    new_student = request.get_json()
    new_student['id'] = len(students) + 1
    students.append(new_student)
    return jsonify(new_student), 201


# Task: PUT endpoint to update an item
@app.route('/api/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    student = next((s for s in students if s['id'] == student_id), None)
    if student is None:
        return jsonify({'error': 'Student not found'}), 404
    student.update(request.get_json())
    return jsonify(student)


# Task: DELETE endpoint to remove an item
@app.route('/api/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    global students
    students = [s for s in students if s['id'] != student_id]
    return jsonify({'message': 'Student deleted'})


# Task: Running the API server
if __name__ == '__main__':
    # Port 5000 is taken by macOS AirPlay Receiver on this machine
    app.run(debug=True, port=5001)
