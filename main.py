from fastapi import FastAPI
import uvicorn
import endpoints.register
import endpoints.login

app = FastAPI()

app.include_router(endpoints.register.register)
app.include_router(endpoints.login.signin)


@app.get('/')
def root_api():
    return {"message": "Welcome to Maizea"}