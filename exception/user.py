class UserInfoException(Exception):
    ...

class UserNotFound(UserInfoException):
    def __init__(self):
        self.status_code = 404
        self.message = "User not found. "

class UserAlreadyExist(UserInfoException):
    def __init__(self):
        self.status_code =  409
        self.message = "User is already exist"

class UserEmailUsed(UserInfoException):
    def __init__(self):
        self.status_code = 400
        self.message = "Email is already used"