import uuid
from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    address = Column(String, nullable=False)

    games = relationship("Game", back_populates="owner", cascade="all, delete")

class Game(Base):
    __tablename__ = "games"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    publisher = Column(String, nullable=False)
    year = Column(Integer, nullable=False)
    system = Column(String, nullable=False)
    condition = Column(String, nullable=False)
    previous_owners = Column(Integer, nullable=True)

    owner_id = Column(String, ForeignKey("users.id"))
    owner = relationship("User", back_populates="games")