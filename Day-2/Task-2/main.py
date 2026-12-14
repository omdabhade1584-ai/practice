
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

class InputData(BaseModel):
    name: str
    email: EmailStr
    course: str


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        port=3307,
        user="root",
        password="1234",
        database="college_db"
    )


@app.post("/insert")
def insert_data(data: InputData):

    try:
        connection = get_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO students (name, email, course)
        VALUES (%s, %s, %s)
        """

        values = (data.name, str(data.email), data.course)

        cursor.execute(query, values)
        connection.commit()

        student_id = cursor.lastrowid

        return {
            "message": "Student inserted successfully",
            "student_id": student_id,
            "name": data.name,
            "email": str(data.email),
            "course": data.course
        }

    except mysql.connector.Error as error:
        raise HTTPException(status_code=500, detail=str(error))

    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'connection' in locals() and connection.is_connected():
            connection.close()
