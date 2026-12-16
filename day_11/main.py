from fastapi import FastAPI,Request,HTTPException,status
from schema import user_data,user_data_update
from std_data import read_csv,write_csv
from uuid import uuid4,UUID
from Exceptions import password_validator_check,confirm_password_validator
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

@app.exception_handler(confirm_password_validator)
def confirm_password_error(
    request : Request , exc : confirm_password_validator
):
    return JSONResponse(
        status_code = 400,
        content = {"message" : f"{exc.message}"}
    )

@app.get("/user")
def get_users():
    records = read_csv()
    respons = []
    for r in records:
        respons.append({
            "std_id" : r["Student_ID"],
            "name" : r["Name"],
            "age" : r["Age"],
            "email" : r["Email"],
            "alt_email" : r["Alternative Email"],
            "password" : r["Password"],
            "Confirm password" : r["Confirm password"],
            "course" : r["Course"],
            "fees" : r["Fees"]
        })
    return respons

@app.get("/user/{user_id}")
def get_users_id(user_id : str):
    records = read_csv()
    respons = []
    for r in records:
        if r["Student_ID"].strip() == user_id.strip():
            respons.append({
                "name" : r["Name"],
                "age" : r["Age"],
                "email" : r["Email"],
                "alt_email" : r["Alternative Email"],
                "password" : r["Password"],
                "Confirm password" : r["Confirm password"],
                "course" : r["Course"],
                "fees" : r["Fees"]
            })
            return respons
    raise HTTPException(
        status_code = 404 ,
        detail = f"student with ID {user_id} not found"
    ) 


@app.post("/user")
def user_f(data : user_data):
    records = read_csv()
    new_records = {
        "Student_ID" : data.std_id,
        "Name" : data.name ,
        "Age" : data.age,
        "Email" : data.email,
        "Alternative Email" : data.alt_email,
        "Password" : data.Password,
        "Confirm password" : data.confirm_password,
        "Course" : data.course,
        "Fees" : data.fees
    }
    records.append(new_records)
    write_csv(records)
    return {
        "message" : "user data saved",
        "name" : data.name
    }

@app.put("/user/{user_id}")
def update_put(user_id : str , update_data : user_data_update):
    records = read_csv()
    user_found = False
    for r in records:
        if r["Student_ID"].strip() == user_id.strip():
            r["Name"] = update_data.name 
            r["Age"] = update_data.age 
            r["Email"] = update_data.email
            r["Alternative Email"] = update_data.alt_email
            r["Course"] = update_data.course
            r["Fees"] = update_data.fees
        
            user_found = True
            break

    if not user_found:
        raise HTTPException(
            status_code = 404 ,
            detail = f"student with id '{user_id} not found'"
        )

    write_csv(records)    
    return {
        "message" : "student update successfuly",
        "student_id" : user_id,
        "updated_data" : update_data
    }

@app.delete("/user/{user_id}")
def remove_user(user_id : str):
    records = read_csv()
    user_found = False
    for index,r in enumerate(records):
        if r["Student_ID"].strip() == user_id.strip():
            records.pop(index)
            user_found = True
            break
    if not user_found:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = f"user with id {user_id} does not exist"
        )
    write_csv(records)

    return {
        "message" : "user data deleted successfully",
        "deleted user id " : user_id
    }        