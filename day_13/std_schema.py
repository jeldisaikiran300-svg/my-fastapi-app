from pydantic import BaseModel,Field,EmailStr,field_validator,model_validator
from typing import Annotated
from std_exceptions import password_validator_check,confi_password_validator_check
import string

class std_data(BaseModel):
    id : Annotated[int,Field(gt = 0)]
    name : Annotated[str,Field(min_length = 5 ,max_length = 15)]
    phone_no : int
    email : EmailStr
    password : str
    conf_pw : str

    @field_validator("password")
    @classmethod
    def password_validator(cls,password:str):
        if len(password) < 8:
            raise password_validator_check(
                "password must be at least 8 characters long"
            )
        if not any(char.isupper() for char in password):
            raise password_validator_check(
                "password must be at least one uppercase character"
            )
        if not any(char.islower() for char in password):
            raise password_validator_check(
                "password must be at least one lowercase character"
            )
        if not any(char.isdigit() for char in password):
            raise password_validator_check(
                "password must be at least one digit character"
            )
        if not any(char in string.punctuation for char in password):
            raise password_validator_check(
                "password must be at least one symbol character"
            )
        return password

    @model_validator(mode = "after")
    def confi_password_validator(self):
        if self.conf_pw != self.password:
            raise confi_password_validator_check(
                "miss match password"
            )
        return self    

class std_update(BaseModel):
    name: str
    phone_no: int
    email: EmailStr
    password: str
    conf_pw: str        