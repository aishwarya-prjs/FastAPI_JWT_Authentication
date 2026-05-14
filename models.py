from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
from database import Base
from datetime import datetime


class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)

    classification = Column(String)
    confidence = Column(Float)

    image_name = Column(String)
    image_url = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)

    deleted = Column(Boolean, default=False)