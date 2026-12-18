from flask import Flask, request, jsonify
import time, random

app = Flask(__name__)

# 50,000 Records
students = []
for i in range(50000):
    students.append({
        "student_id": i+1,
        "course": random.choice(['Python', 'Data Science', 'Web Dev', 'AI']),
        "attendance_percent": random.randint(30, 100)
    })

@app.route('/students', methods=['GET'])
def get_students():
    start = time.time()
    course = request.args.get('course')
    result = [s for s in students if s['course'] == course] if course else students[:100]
    return jsonify({
        "count": len(result),
        "data": result[:100],
        "processing_time_seconds": round(time.time()-start, 3)
    })

@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()
    # Error Handling - Raw Payload Check
    if not data or 'attendance_percent' not in data:
        return jsonify({"error": "attendance_percent is required"}), 400
    if data['attendance_percent'] < 0 or data['attendance_percent'] > 100:
        return jsonify({"error": "Attendance must be 0-100"}), 400
    
    new_student = {
        "student_id": len(students) + 1,
        "course": data.get('course', 'Python'),
        "attendance_percent": data['attendance_percent']
    }
    students.append(new_student)
    return jsonify(new_student), 201

@app.route('/summary', methods=['GET'])
def summary():
    start = time.time()
    eligible = [s for s in students if s['attendance_percent'] >= 75]
    return jsonify({
        "total_records": len(students),
        "eligible_students": len(eligible),
        "not_eligible_students": len(students) - len(eligible),
        "processing_time_seconds": round(time.time()-start, 3)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
