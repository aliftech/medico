class TokenInfoException(Exception):
    ...

class TokenNotFound(TokenInfoException):
    def __init__(self):
        self.status_code = 404
        self.message = "Token not found. "