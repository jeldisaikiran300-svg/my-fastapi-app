from fastapi import FastAPI,Request,HTTPException,status
from std_exceptions import password_validator_check,confi_password_validator_check
from std_repo import inserting,getting_datas,getting_data_one,updating,deleting
from std_schema import std_data,std_update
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

@app.get("/students/{std_id}")
def get_std_data_one(std_id : int):
    stud =  getting_data_one(std_id)

    if not stud:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND ,
            detail = f"student with {std_id} not found "
        )
    return stud  


@app.put("/students/{std_id}")
def updating_data(std_id : int , std : std_update):
    if std.password != std.conf_pw:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = f"Password and Confirm Password do not match!"
        )

    updated = updating(
        std_id = std_id,
        name = std.name,
        phone_no = std.phone_no,
        email = std.email,
        password = std.password
    )

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {std_id} not found",
        )

    return {"message": "Student updated successfully!"}


@app.delete("/students/{std_id}")
def deleting_data(std_id : int):
    deleted = deleting(std_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {std_id} not found",
        )

    return {
        "status": "success",
        "message": f"Student with ID {std_id} has been deleted.",
    }    

    