from fastapi import FastAPI
import mysql.connector

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "We will be creating Something new here!"
    }



from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI(
    title="VAC Task 1 API",
    description="Practice",
    version="1.0.0"
)

# Input model
class Input(BaseModel):
    name: str
    email: EmailStr
    course: str


# Database connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        port=3307,
        user="root",
        password="1234",
        database="college_db"
    )
@app.get("/students")
def get_student():

    connection = get_connection()

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return students

@app.post("/students")
def create_student(student: dict):

    connection = get_connection()

    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)",
        (student["name"], student["email"], student["course"])
    )
    connection.commit()

    cursor.close()
    connection.close()

    return {"message": "Student created successfully!"}
@app.delete("/students/{student_id}")
def delete_student(student_id: int):    
    connection = get_connection()

    cursor = connection.cursor(dictionary=True)

    cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
    connection.commit()

    cursor.close()
    connection.close()

    return {"message": "Student deleted successfully!"}

@app.put("/students/{student_id}")
def update_student(student_id: int, student: dict):   
    connection = get_connection()

    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "UPDATE students SET name = %s, email = %s, course = %s WHERE id = %s",
        (student["name"], student["email"], student["course"], student_id)
    )
    connection.commit()

    cursor.close()
    connection.close()

    return {"message": "Student updated successfully!"}


@app.get("/health/")
def health_check():
    return {
        "result": "Everything is Fine",
        "status": "healthy"
    }


@app.post("/insert")
def insert(data: Input):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
        INSERT INTO students (name, email, course)
        VALUES (%s, %s, %s)
        """

        values = (data.name, data.email, data.course)

        cursor.execute(query, values)
        connection.commit()

        return {
            "message": "Student inserted successfully",
            "id": cursor.lastrowid,
            "name": data.name,
            "email": data.email,
            "course": data.course
        }

    except mysql.connector.IntegrityError as e:
        connection.rollback()
        return {"error": str(e)}

    finally:
        cursor.close()
        connection.close()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="VAC Task 1 API",
    description="practice",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
class calcinput(BaseModel):
    num1: float
    num2: float
@app.get("/") 
def home():
         return {       
                 
         "message": " Everything is Fine " }
@app.post("/add")
def add_numbers(input_data: calcinput):
    result = input_data.num1 + input_data.num2
    return {"result": result}   
@app.post("/subtract")
def subtract_numbers(input_data: calcinput):
    result = input_data.num1 - input_data.num2
    return {"result": result}   
@app.post("/multiply")
def multiply_numbers(input_data: calcinput):     
    result = input_data.num1 * input_data.num2
    return {"result": result}       
@app.post("/divide")
def divide_numbers(input_data: calcinput):
    if input_data.num2 == 0:
        raise HTTPException(
            status_code=400,
            detail="Division by zero is not allowed."
        )
    result = input_data.num1 / input_data.num2
    return {"result": result}       


