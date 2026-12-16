from pydantic import BaseModel,Field,field_validator,model_validator,EmailStr
from typing import Annotated,Optional
from uuid import uuid4,UUID
from Exceptions import password_validator_check,confirm_password_validator
import string

class user_data(BaseModel):
    std_id : Annotated[UUID,Field(default_factory = uuid4)]
    name : Annotated[str,Field(min_length=5 , max_length=15)]
    age : Annotated[int,Field(ge = 18 , le = 60)]
    email : EmailStr
    alt_email : Optional[str] = None
    Password : str
    confirm_password : str
    course : str
    fees : Annotated[int,Field(gt = 0)]

    @field_validator("Password")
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
    def check_passwords_match(self):
        if self.confirm_password != self.Password:
            raise confirm_password_validator(
                "miss match password"
            )
        return self


class user_data_update(BaseModel):
    name : Optional[str] = None
    age : Optional[int] = None
    email : Optional[EmailStr] = None
    alt_email : Optional[EmailStr] = None
    course : Optional[str] = None
    fees : Annotated[int,Field(gt = 0)] = None