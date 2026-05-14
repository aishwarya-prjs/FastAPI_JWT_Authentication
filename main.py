from fastapi import FastAPI, UploadFile, File
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from sqlalchemy.orm import Session
from database import engine, SessionLocal
from models import Base, Prediction
from minio_service import upload_to_minio
import numpy as np
import shutil
import os

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Load trained model
model = load_model("id_card_model.h5")

# Class names
class_names = [
    "aadhar_back",
    "aadhar_front",
    "pan",
    "unknown"
]

UPLOAD_FOLDER = "storage"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.get("/")
def home():
    return {"message": "API working"}


@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    # Save file locally first
    file_path = f"{UPLOAD_FOLDER}/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Upload to MinIO
    image_url = upload_to_minio(
        file_path,
        file.filename
    )

    # Load image
    img = image.load_img(file_path, target_size=(224, 224))
    img_array = image.img_to_array(img)

    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Predict
    prediction = model.predict(img_array)

    predicted_class = class_names[np.argmax(prediction)]
    confidence = float(np.max(prediction) * 100)

    # Save to DB
    db: Session = SessionLocal()

    new_prediction = Prediction(
        classification=predicted_class,
        confidence=confidence,
        image_name=file.filename,
        image_url=image_url,
        deleted=False
    )

    db.add(new_prediction)
    db.commit()
    db.refresh(new_prediction)

    return {
        "id": new_prediction.id,
        "classification": predicted_class,
        "confidence": round(confidence, 2),
        "image_name": file.filename,
        "image_url": image_url,
        "created_at": new_prediction.created_at,
        "deleted": new_prediction.deleted
    }