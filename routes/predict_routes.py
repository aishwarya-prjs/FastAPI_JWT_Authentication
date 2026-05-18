from fastapi import APIRouter, UploadFile, File
from services.pipeline import process_request

router = APIRouter()

@router.post("/predict")
async def predict(file: UploadFile = File(...)):
    return process_request(file)