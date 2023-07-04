class UserProfileInfoException(Exception):
    ...

class UserProfileNotFound(UserProfileInfoException):
    def __init__(self):
        self.status_code = 404
        self.message = "User profile not found. "