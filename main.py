from fastapi import FastAPI, Request, status
from models import *
from database import *
from routers import auth
from fastapi.responses import RedirectResponse

app = FastAPI()

Base.metadata.create_all(bind=engine)



app.include_router(auth.router)

