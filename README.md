# EduRisk Analytics Backend API

This is the Lab 08 FastAPI backend for EduRisk Analytics.

## Description

This backend provides basic API endpoints for student records and dashboard summaries.

## Tools

- Python
- FastAPI
- Uvicorn
- Swagger UI

## Setup

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1      # Windows PowerShell
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
```

## How to Run

```bash
uvicorn main:app --reload
```

## Local API URL

```text
http://127.0.0.1:8000
```

## Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API home information |
| GET | `/students` | Get all students |
| GET | `/summary` | Get dashboard summary |
| GET | `/students/{student_id}` | Get one student by ID |
| GET | `/courses/{course_name}` | Get students by course |
| GET | `/filter-students` | Filter students using query parameters |

## Example Query URLs

```text
/filter-students?course=Python
/filter-students?risk_level=High%20Risk
/filter-students?course=Web%20App&risk_level=High%20Risk
```

## Screenshots

See the `screenshots/` folder:

- `home_endpoint.png` — `GET /`
- `students_endpoint.png` — `GET /students`
- `student_detail_endpoint.png` — `GET /students/S001`
- `filter_endpoint.png` — `GET /filter-students?course=Web%20App&risk_level=High%20Risk`
- `swagger_docs.png` — `/docs`

## Course Note

This lab focuses on GET endpoints, routing, JSON responses, path parameters, query parameters, and Swagger UI.

Pydantic schemas, POST requests, database integration, authentication, testing, and ML model serving will be covered in later labs.
