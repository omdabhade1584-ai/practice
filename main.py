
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
