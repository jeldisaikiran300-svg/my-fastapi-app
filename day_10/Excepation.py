class validate_password_Error(Exception):
    def __init__(self,message:str):
        self.message = message


class validate_confirm_password_error(Exception):
    def __init__(self,message:str):
        self.message = message