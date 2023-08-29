from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn
import app.routers.register as register
import app.routers.login as login
import app.routers.token as token
import app.routers.user_profile as profile
import app.routers.user_upload_photo as upload_photo
import app.routers.user_banking as bank
import app.routers.bank_master_router as bank_master
import app.routers.meat_assesment_router as meat
import app.routers.meat_storage_router as storage

app = FastAPI()

app.mount("/uploads/image/photo",
          StaticFiles(directory="uploads/image/photo"), name='photos')

app.include_router(register.register)
app.include_router(login.signin)
app.include_router(token.token)
app.include_router(profile.router)
app.include_router(upload_photo.photo)
app.include_router(bank.bank)
app.include_router(bank_master.router)
app.include_router(meat.meat_assesment)
app.include_router(storage.router)


@app.get('/')
def root_api():
    return {"message": "Welcome to Medico"}
