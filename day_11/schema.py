from pydantic import BaseModel,Field,field_validator
from typing import Annotated
from Exceptions import password_validator_check
import string

class user_data(BaseModel):
    name : Annotated[str,Field(min_length=5 , max_length=15)]
    Password : str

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