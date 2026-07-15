from database import engine, Base
import hospital_models
from fastapi import FastAPI

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Hello"}