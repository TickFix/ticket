from sqlalchemy import Column, Integer, String, Text, DateTime, func, ForeignKey
from app.db import Base

class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True, index=True)
    user_email = Column(String(255), nullable=False, index=True)
    category = Column(String(120), nullable=False)
    subcategory = Column(String(120), nullable=False)
    description = Column(Text, nullable=True)
    attachment_key = Column(String(512), nullable=True)
    created_at = Column(DateTime, server_default=func.now())
