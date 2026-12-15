from schemas import student_create_details,Student_Response
from fastapi import FastAPI,HTTPException,status,Request
from students_file import read_csv,write_csv
from uuid import uuid4
from Excepation import validate_password_Error
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(validate_password_Error)
def excepation_password(
    request : Request , exc : validate_password_Error
):
    return JSONResponse(
        status_code = 400,
        content = {"message" : f"{exc.message}"}
    )

@app.get("/students")
def get_all_std():
    records = read_csv()
    response = []
    for r in records:
        response.append(
            Student_Response(
                student_id = r["Student ID"],
                name = r["Name"],
                age = r["Age"],
                email = r["Email"],
                alt_email = r["Alternative Email"],
                course = r["Course"],
                fees = r["Fees"]
            )
        )
    return response


@app.get("/students/{std_id}")
def std_id_f(std_id : str ):
    records = read_csv()
    response = []
    for r in records:
        if r["Student ID"] == std_id:
            return Student_Response(
                student_id = r["Student ID"],
                name = r["Name"],
                age = r["Age"],
                email = r["Email"],
                alt_email = r["Alternative Email"],
                course = r["Course"],
                fees = r["Fees"]
                )
    raise HTTPException(
        status_code = 404 ,
        detail = f"student with ID {std_id} not found"
    ) 


@app.post("/students")
def new_std_details(data : student_create_details):
    records = read_csv()
    new_std_id = str(uuid4())
    new_records = {
        "Student ID": new_std_id,
        "Name": data.name,
        "Age": data.age,
        "Email": data.email,
        "Alternative Email": data.alt_email,
        "Password": data.password, 
        "Confirm_password ": data.confirm_password,
        "Course": data.course,
        "Fees": data.fees,
    }
    records.append(new_records)
    write_csv(records)
    return StudentResponse(
        student_id=new_std_id,
        name=student_create_details.name,
        age=student_create_details.age,
        email=student_create_details.email,
        alt_email=student_create_details.alt_email,
        course=student_create_details.course,
        fees=student_create_details.fees,
    )