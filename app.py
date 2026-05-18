from fastapi import FastAPI
from routes.predict_routes import router

app = FastAPI(title="ID Card AI System")

app.include_router(router)

@app.get("/")
def home():
    return {"message": "ID Card API Running"}