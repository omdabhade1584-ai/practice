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

