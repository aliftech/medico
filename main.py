from fastapi import FastAPI
import uvicorn
import endpoints.register
import endpoints.login
import endpoints.token

app = FastAPI()

app.include_router(endpoints.register.register)
app.include_router(endpoints.login.signin)
app.include_router(endpoints.token.token)

@app.get('/')
def root_api():
    return {"message": "Welcome to Maizea"}