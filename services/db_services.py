from database.database import SessionLocal
from database.models import ImageRecord

def save_to_db(data: dict):

    db = SessionLocal()

    record = ImageRecord(
        classification=data["classification"],
        confidence=data["confidence"],
        image_name=data["image_name"],
        image_url=data["image_url"]
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    db.close()

    return record