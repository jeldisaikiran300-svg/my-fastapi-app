from pydantic import BaseModel,Field,field_validator,model_validator
from typing import Annotated,Optional
from Excepation import validate_password_Error,validate_confirm_password_error
import string

class student_create_details(BaseModel):
    name: str
    age: int
    email: str
    alt_email: str
    password: str
    confirm_password: str
    course: str
    fees: float

    @field_validator("password")
    @classmethod
    def validate_password(cls,password:str):
        if len(password) < 8:
            raise validate_password_Error(
                "password must be at least 8 characters long"
            )
        if not any(char.isupper() for char in password):
            raise validate_password_Error(
                "password must be at least one uppercase character"
            )
        if not any(char.islower() for char in password):
            raise validate_password_Error(
                "password must be at least one lowercase character"
            )
        if not any(char.isdigit() for char in password):
            raise validate_password_Error(
                "password must be at least one digit character"
            )
        if not any(char in string.punctuation for char in password):
            raise validate_password_Error(
                "password must be at least one symbols character"
            )
        return password


    @model_validator(mode = "after")
    def confirm_password_check(self):
        if self.confirm_password != self.password:
            raise validate_confirm_password_error(
                "Password miss match"
            )
        return self   


class Student_Response(BaseModel):
    student_id: str
    name: str
    age: int
    email: str
    alt_email: str
    course: str
    fees: float
