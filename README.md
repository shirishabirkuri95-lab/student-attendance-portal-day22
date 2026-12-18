# Student Attendance Portal - Day 22

## How to Run - One Command
pip install -r requirements.txt
python oop_portal.py
python app.py

## Task 1 - OOP
- Student & AttendancePortal classes, hierarchy
- Handles 50000 records, input checks, error handling
- Writes output/oop_summary.json

## Task 2 - Flask REST API
- GET /students?course=Python
- POST /students with raw JSON payload
- GET /summary for 50000 records
- Error handling for bad payload

## Trade-offs
- OOP clean code, slight slower than dict
- Flask easy, FastAPI faster for large scale

## Security Check
- No passwords in code, validate all inputs
