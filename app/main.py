from fastapi import FastAPI
from app.models.user import User
from app.db.database import Base, engine
import app.routers.user as user


app = FastAPI(
    title="Manager Devconnect"
)

Base.metadata.create_all(bind = engine)
app.include_router(user.router)

@app.get("/")
def get_root():
    return {"message": "Server đang được kết nối!"}