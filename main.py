from fastapi import FastAPI
import mysql.connector

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "We will be creating Something new here!"
    }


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
