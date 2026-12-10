from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="VAC Task 1 API",
    description="practice",
    version="1.0.0"
)
@app.get("/")
def home():
         return {       
                 
         "message": " Everything is Fine " }
@app.post("/add")
def add_numbers(num1: float, num2: float):
    result = num1 + num2
    return {"result": result}   
@app.post("/subtract")
def subtract_numbers(num1: float, num2: float):
    result = num1 - num2
    return {"result": result}   
@app.post("/multiply")
def multiply_numbers(num1: float, num2: float):     
    result = num1 * num2
    return {"result": result}       
@app.post("/divide")
def divide_numbers(num1: float, num2: float):
    if num2 == 0:
        raise HTTPException(
            status_code=400,
            detail="Division by zero is not allowed."
        )
    result = num1 / num2
    return {"result": result}       

