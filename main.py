from fastapi import FastAPI
import uvicorn
import routers.register
import routers.login
import routers.token

app = FastAPI()

app.include_router(routers.register.register)
app.include_router(routers.login.signin)
app.include_router(routers.token.token)

@app.get('/')
def root_api():
    return {"message": "Welcome to Maizea"}