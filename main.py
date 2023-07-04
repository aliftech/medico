from fastapi import FastAPI
import uvicorn
import routers.register
import routers.login
import routers.token
import routers.user_profile

app = FastAPI()

app.include_router(routers.register.register)
app.include_router(routers.login.signin)
app.include_router(routers.token.token)
app.include_router(routers.user_profile.router)

@app.get('/')
def root_api():
    return {"message": "Welcome to Maizea"}