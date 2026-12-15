from fastapi import FastAPI,Request
from schema import user_data
from std_data import read_csv,write_csv
from Exceptions import password_validator_check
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

@app.post("/user")
def user_f(data : user_data):
    records = read_csv()
    new_records = {
        "Name" : data.name ,
        "Password" : data.Password
    }
    records.append(new_records)
    write_csv(records)
    return {
        "message" : "user data saved",
        "name" : data.name
    }