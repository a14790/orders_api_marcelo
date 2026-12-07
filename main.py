from fastapi import FastAPI
from passlib.context import CryptContext
from dotenv import load_dotenv
import os 
from main import CryptContext
load_dotenv()
app = FastAPI()
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))



CryptContext = CryptContext(schemes=["bcrypt"],deprecated="auto")

from auth_routes import auth_router
from orders_routes import orders_router

# rotas
app.include_router(auth_router) #127.0.0.1:8000/auth
app.include_router(orders_router) #127.0.0.1:8000/orders