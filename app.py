from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, Base, SessionLocal

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Students & Courses CRUD App")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/students/", response_model=schemas.Student)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db=db, student=student)

@app.get("/students/", response_model=list[schemas.Student])
def read_students(db: Session = Depends(get_db)):
    return crud.get_students(db)

@app.post("/students/{student_id}/courses/", response_model=schemas.Course)
def create_course_for_student(student_id: int, course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return crud.create_course(db=db, course=course, student_id=student_id)

@app.get("/courses/", response_model=list[schemas.Course])
def read_courses(db: Session = Depends(get_db)):
    return crud.get_courses(db)
