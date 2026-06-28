from fastapi import FastAPI

app = FastAPI()

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    }
]

@app.get("/health")
def health():
    return {
        "message": "API is running"
    }

@app.get("/courses")
def get_courses():
    return {
        "message": "Danh sách khóa học",
        "data": courses
    }

@app.get("/courses/{course_id}")
def get_courses_by_id(course_id):
    if not course_id.isdigit() or int(course_id) <= 0:
        return {"error": "course_id phải là số nguyên lớn hơn 0"}
    course_id = int(course_id)
    for course in courses:
        if course['id'] == course_id:
            return course
    
    return {"error": "Không tìm thấy khóa học"}