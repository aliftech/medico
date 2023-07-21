from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn
import routers.register
import routers.login
import routers.token
import routers.user_profile
import routers.user_upload_photo
import routers.user_banking
import routers.bank_master_router
import routers.tbc_router

app = FastAPI()

app.mount("/uploads/image/photo", StaticFiles(directory="uploads/image/photo"), name='photos')

app.include_router(routers.register.register)
app.include_router(routers.login.signin)
app.include_router(routers.token.token)
app.include_router(routers.user_profile.router)
app.include_router(routers.user_upload_photo.photo)
app.include_router(routers.user_banking.bank)
app.include_router(routers.bank_master_router.router)
app.include_router(routers.tbc_router.tbc)

@app.get('/')
def root_api():
    return {"message": "Welcome to Medico"}