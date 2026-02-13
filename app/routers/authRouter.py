from fastapi import APIRouter, HTTPException
from app.services.authService import crear_token

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login")
def login(username: str, password: str):

    # login fake solo laboratorio
    if username != "admin" or password != "1234":
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    token = crear_token({"sub": username})

    return {"access_token": token, "token_type": "bearer"}
