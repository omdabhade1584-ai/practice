import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="1234",
    database="college_db"
)   

print("Database connection established successfully.")

cursor = connection.cursor()

query = """
INSERT INTO students (name, email, course)
VALUES (%s, %s, %s)
"""

values = ("Om", "om@gmail.com", "MCA")

cursor.execute(query, values)

connection.commit()

print("Student inserted successfully")