from fastapi import FastAPI

# imports de routers
from app.routers import ordersRouter
from app.routers import authRouter

app = FastAPI()

# aquí van los routers
app.include_router(authRouter.router)
app.include_router(ordersRouter.router)


@app.get("/")
def root():
    return {"message": "API funcionando"}
