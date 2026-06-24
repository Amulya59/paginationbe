from sqlalchemy import Column, Integer, String, Float, DateTime
from database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    product_name = Column(String(255))
    category = Column(String(100))
    price = Column(Float)

    created_at = Column(DateTime)
    updated_at = Column(DateTime)