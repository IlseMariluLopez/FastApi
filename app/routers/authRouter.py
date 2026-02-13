from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from jose import jwt
from datetime import datetime, timedelta

router = APIRouter(prefix="/auth", tags=["Auth"])

#  laboratorio → usuario fake
USUARIO = {
    "username": "admin",
    "password": "1234"
}

SECRET_KEY = "mi_clave_super_secreta"
ALGORITHM = "HS256"

class LoginRequest(BaseModel):
    username: str
    password: str

@router.post("/login")
def login(data: LoginRequest):

    if data.username != USUARIO["username"] or data.password != USUARIO["password"]:
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")

    token_data = {
        "sub": data.username,
        "exp": datetime.utcnow() + timedelta(hours=1)
    }

    token = jwt.encode(token_data, SECRET_KEY, algorithm=ALGORITHM)

    return {
        "access_token": token,
        "token_type": "bearer"
    }
