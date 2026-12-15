class password_validator_check(Exception):
    def __init__(self,message):
        self.message = message
        