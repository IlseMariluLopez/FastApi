from fastapi import FastAPI
from app.database import Base, engine
from app.models import orderModel, userModels
from app.routers import ordersRouter


orderModel.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(ordersRouter.router)

@app.get("/")
def root():
    return {"message": "API funcionando"}
