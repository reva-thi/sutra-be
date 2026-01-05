from sqlalchemy import Column, Integer, String, TIMESTAMP, Enum, func, ForeignKey, Time
from app.models.base import Base

class Batch(Base):
    __tablename__ = 'batches'
    # __table_args__ = {"schema": "agasthyam"}

    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    