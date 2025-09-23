# app/utils/auth.py
from jose import jwt
SECRET_KEY = "your-secret"

def create_token(data: dict):
    return jwt.encode(data, SECRET_KEY, algorithm="HS256")
def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload
    except jwt.JWTError:
        return None
# --- IGNORE ---