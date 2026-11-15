from sqlalchemy import Column, Integer, String

from app.backend.database import Base

class Formula1Drivers(Base):
    __tablename__ = "Driver_Data"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    age = Column(Integer)
    team = Column(String)
    country = Column(String)
    image_url = Column(String)