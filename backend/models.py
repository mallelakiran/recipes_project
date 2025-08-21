from sqlalchemy import Column, Integer, String, Float, Text
from sqlalchemy.dialects.mysql import JSON
from database import Base

class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    cuisine = Column(String(255))
    title = Column(String(255))
    rating = Column(Float, nullable=True)
    prep_time = Column(Integer, nullable=True)
    cook_time = Column(Integer, nullable=True)
    total_time = Column(Integer, nullable=True)
    description = Column(Text)
    nutrients = Column(JSON)   # stored as JSON in MySQL
    serves = Column(String(50))
    calories = Column(Integer, nullable=True)  # extracted from nutrients
