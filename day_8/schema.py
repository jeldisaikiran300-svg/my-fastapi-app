from pydantic import BaseModel,Field,EmailStr,field_validator
from typing import Optional,Annotated
from uuid import uuid4,UUID
import string
from exception import ValidPasswordError

class create_user_detail(BaseModel):
    user_name : Annotated[str,Field(min_length = 5)]
    user_id : Annotated[UUID,Field(default_factory = uuid4)]
    age : Annotated[int,Field(ge = 18 , lt = 60)]
    email : EmailStr
    alt_email : Optional[str] = None
    password : str
    confirm_password : str

    @field_validator("password")
    @classmethod
    def validate_password(cls,password:str):
        if len(password) < 8:
            raise ValidPasswordError(
                "password must be at least 8 characters long"
            )
        if not any(char.isupper() for char in password):
            raise ValidPasswordError(
                "password must be at least one uppercase character "
            )
        if not any(char.islower() for char in password):
            raise ValidPasswordError(
                "password must be at least one lowercase character"
            )
        if not any(char.isdigit() for char in password):
            raise ValidPasswordError(
                "password must be at least one digit character"
            )
        if not any(char in string.punctuation for char in password):
            raise ValidPasswordError(
                "password must be at least one symbol character"
            )  
        return password  
