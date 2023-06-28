from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import endpoints.register

app = FastAPI()

app.include_router(endpoints.register.register)

@app.get('/')
def root_api():
    return {"message": "Welcome to Maizea"}