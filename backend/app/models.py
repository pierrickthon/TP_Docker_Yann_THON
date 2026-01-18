from sqlalchemy import Column, Integer, String, DateTime  # Ajout de DateTime
from datetime import datetime
from app.database import Base  # Import absolu (sans le point)

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    status = Column(String, default="todo")
    owner = Column(String, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    due_date = Column(DateTime, nullable=True)
    priority = Column(Integer, default=1)