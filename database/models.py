from database.database import Base
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
import datetime

class ImageRecord(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True)
    classification = Column(String)
    confidence = Column(Float)
    image_name = Column(String)
    image_url = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    deleted = Column(Boolean, default=False)