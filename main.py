# EduRisk Analytics API - Lab 08
# A simple FastAPI backend with GET routes, JSON responses,
# path parameters, and query parameters.
# Run with: uvicorn main:app --reload
# Swagger UI: http://127.0.0.1:8000/docs

from fastapi import FastAPI

# Create the FastAPI app object.
# title/description/version are shown in the Swagger UI page (/docs).
app = FastAPI(
    title="EduRisk Analytics API",
    description="A beginner FastAPI backend for EduRisk Analytics.",
    version="1.0.0"
)

# Sample student data stored in memory (a list of dictionaries).
# This data resets every time the server restarts.
# A database will replace it in later labs.
students = [
    {
        "student_id": "S001",
        "student_name": "Sok Dara",
        "course": "Web App",
        "score": 85,
        "attendance": 90,
        "study_hours": 12,
        "risk_level": "Low Risk"
    },
    {
        "student_id": "S002",
        "student_name": "Chan Sophea",
        "course": "Python",
        "score": 68,
        "attendance": 75,
        "study_hours": 8,
        "risk_level": "Medium Risk"
    },
    {
        "student_id": "S003",
        "student_name": "Vuthy",
        "course": "Statistics",
        "score": 45,
        "attendance": 55,
        "study_hours": 4,
        "risk_level": "High Risk"
    },
    {
        "student_id": "S004",
        "student_name": "Malis",
        "course": "Python",
        "score": 92,
        "attendance": 95,
        "study_hours": 15,
        "risk_level": "Low Risk"
    },
    {
        "student_id": "S005",
        "student_name": "Rithy",
        "course": "Web App",
        "score": 52,
        "attendance": 58,
        "study_hours": 5,
        "risk_level": "High Risk"
    }
]


# GET /
# Home endpoint: confirms the API is running and lists available endpoints.
@app.get("/")
def home():
    # FastAPI automatically converts the returned dict into a JSON response.
    return {
        "message": "EduRisk Analytics API is running",
        "version": "Lab 08",
        "status": "success",
        "available_endpoints": [
            "/students",
            "/summary",
            "/students/{student_id}",
            "/courses/{course_name}",
            "/filter-students",
            "/docs"
        ]
    }


# GET /students
# Returns all student records and how many there are.
@app.get("/students")
def get_students():
    return {
        "status": "success",
        "count": len(students),
        "students": students
    }


# GET /summary
# Returns dashboard-ready summary metrics calculated from the student list.
@app.get("/summary")
def get_summary():
    total_students = len(students)

    # Average = sum of values / number of students
    average_score = sum(s["score"] for s in students) / total_students
    average_attendance = sum(s["attendance"] for s in students) / total_students

    # Count how many students are labelled "High Risk"
    high_risk_count = sum(
        1 for s in students if s["risk_level"] == "High Risk"
    )

    return {
        "status": "success",
        "total_students": total_students,
        "average_score": round(average_score, 2),          # round to 2 decimals
        "average_attendance": round(average_attendance, 2),
        "high_risk_students": high_risk_count
    }


# GET /students/{student_id}
# Path parameter example: /students/S001
# The value in the URL (S001) is passed into the student_id argument.
@app.get("/students/{student_id}")
def get_student_by_id(student_id: str):
    # Loop through students and return the first one with a matching ID
    for student in students:
        if student["student_id"] == student_id:
            return {
                "status": "success",
                "student": student
            }

    # No match found: return an error message
    return {
        "status": "error",
        "message": "Student not found"
    }


# GET /courses/{course_name}
# Path parameter example: /courses/Python
# Returns all students in the given course.
@app.get("/courses/{course_name}")
def get_students_by_course(course_name: str):
    # .lower() makes the match case-insensitive (python == Python)
    results = [
        student for student in students
        if student["course"].lower() == course_name.lower()
    ]

    return {
        "status": "success",
        "course": course_name,
        "count": len(results),
        "students": results
    }


# GET /filter-students
# Query parameter examples:
#   /filter-students?course=Python
#   /filter-students?risk_level=High%20Risk      (%20 = space)
#   /filter-students?course=Web%20App&risk_level=High%20Risk
# Both parameters are optional (default None), so they can be used
# alone, together, or not at all.
@app.get("/filter-students")
def filter_students(
    course: str | None = None,
    risk_level: str | None = None
):
    # Start with all students, then narrow down with each filter given
    results = students

    # Apply course filter only if it was provided
    if course:
        results = [
            student for student in results
            if student["course"].lower() == course.lower()
        ]

    # Apply risk level filter only if it was provided
    if risk_level:
        results = [
            student for student in results
            if student["risk_level"].lower() == risk_level.lower()
        ]

    return {
        "status": "success",
        "filters": {          # echo back the filters that were used
            "course": course,
            "risk_level": risk_level
        },
        "count": len(results),
        "students": results
    }
