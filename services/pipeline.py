from services.storage import upload_to_minio
from services.prediction_service import predict_image
from services.db_services import save_to_db

def process_request(file):

    # 1. Upload image
    image_name, image_url = upload_to_minio(file)

    file.file.seek(0)

    # 2. Prediction
    result = predict_image(file)

    # 3. Save DB
    record = save_to_db({
        "classification": result["class"],
        "confidence": result["confidence"],
        "image_name": image_name,
        "image_url": image_url
    })

    # 4. Response
    return {
        "id": record.id,
        "classification": record.classification,
        "confidence": record.confidence,
        "image_name": record.image_name,
        "image_url": record.image_url,
        "created_at": str(record.created_at),
       "deleted": record.deleted
    }