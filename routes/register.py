from passlib.context import CryptContext
from schemas.users import UserSchema
from mdl.user import User
from fastapi import APIRouter, Response, status
from config.database import conn

register = APIRouter()

@register.post("/register/", description="Register new user")
async def registration(usr : UserSchema, response: Response):
    check_email = User.select().filter(User.c.email == usr.email)
    check_email = conn.execute(check_email).fetchone()
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    if check_email is not None:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"status": response.status_code, "message": "email have been used. "}
    
    query = User.insert().values(
        name = usr.name,
        email = usr.email,
        password = pwd_context.hash(usr.password),
        status = usr.status,
        created_at = usr.created_at
    )

    conn.execute(query)
    data = User.select().order_by(User.c.user_id.desc())
    response = {"message": f"Registration success", "data": conn.execute(data).fetchone() }
    return response