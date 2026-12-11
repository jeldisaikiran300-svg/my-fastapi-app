from fastapi import FastAPI,Request
from schema import create_user_detail
from exception import ValidPasswordError
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(ValidPasswordError)
def exception_handler_password(
    request : Request , exc : ValidPasswordError
):
    return JSONResponse(
        status_code = 400,
        content = {"message" : f"{exc.message}"}
    )

@app.post("/user")
def users(user : create_user_detail):
    return user