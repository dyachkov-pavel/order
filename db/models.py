import enum

from sqlalchemy import Column, String, JSON, DateTime, Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class OrderStatus(enum.Enum):
    PENDING = "PENDING"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"
    CANCELLED = "CANCELLED"


class Order(Base):
    __tablename__ = "orders"

    id = Column(String, primary_key=True)
    user_id = Column(String, nullable=False)
    restaurant_id = Column(String, nullable=False)
    status_id: Mapped[int] = mapped_column(ForeignKey("status.id"))
    items = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class Status(Base):
    __tablename__ = "status"

    id = Column(String, primary_key=True)
    name = Column(Enum(OrderStatus), unique=True)


class OrderOutbox(Base):
    id = Column(String, primary_key=True)
    