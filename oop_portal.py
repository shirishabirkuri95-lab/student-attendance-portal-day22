import time, json, random
from pathlib import Path

class Student:
    def __init__(self, student_id, course, attendance_percent):
        # Input Checks
        if attendance_percent < 0 or attendance_percent > 100:
            raise ValueError("Attendance must be 0-100")
        self.student_id = student_id
        self.course = course
        self.attendance_percent = attendance_percent

    def is_eligible(self):
        return self.attendance_percent >= 75

class AttendancePortal:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def get_summary(self):
        eligible = [s for s in self.students if s.is_eligible()]
        return {
            "total_records": len(self.students),
            "eligible_students": len(eligible),
            "not_eligible_students": len(self.students) - len(eligible),
            "eligible_percentage": round(len(eligible)/len(self.students)*100, 2) if self.students else 0
        }

def main():
    start = time.time()
    portal = AttendancePortal()
    courses = ['Python', 'Data Science', 'Web Dev', 'AI']
    
    for i in range(50000):
        try:
            portal.add_student(Student(i+1, random.choice(courses), random.randint(30, 100)))
        except ValueError as e:
            print(f"Error: {e}")

    summary = portal.get_summary()
    summary["processing_time_seconds"] = round(time.time() - start, 2)
    
    Path("output").mkdir(exist_ok=True)
    with open("output/oop_summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(summary)

if __name__ == "__main__":
    main()
