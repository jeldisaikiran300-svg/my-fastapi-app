from fastapi import FastAPI,Request,HTTPException,status
from std_exceptions import password_validator_check,confi_password_validator_check
from std_repo import inserting,getting_datas
from std_schema import std_data
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(password_validator_check)
def password_error(
    request : Request , exc : password_validator_check
):
    return JSONResponse(
        status_code = 400,
        content = {"message" : f"{exc.message}"}
    )

@app.exception_handler(confi_password_validator_check)
def conf_password_error(
    request : Request , exc : confi_password_validator_check
):
    return JSONResponse(
        status_code = 400,
        content = {"message" : f"{exc.message}"}
    )

@app.post("/register")
def student_data(student : std_data):
    if student.password != student.conf_pw:
        raise HTTPException(
            status = 404 ,
            detail = "password and confirm password do not match"
        )
    inserting(student.id,student.name,student.phone_no,student.email,student.password,student.conf_pw)    
    return {"message" : "Student registered successfully"} 

@app.get("/students")
def get_std_data():
    return getting_datas()