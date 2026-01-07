from datetime import datetime, timedelta
from jose import jwt 
from dotenv import load_dotenv
import os

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM='HS256'

ACCESS_TOKEN_EXPIRE_MINUTES=30

def create_access_token(data: dict):

    to_encode = data.copy()

    expire = datetime.utcnow()+ timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return token 


