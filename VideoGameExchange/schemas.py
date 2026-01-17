from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict

class Link(BaseModel):
    rel: str
    href: str
    method: str

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    address: str

class UserUpdate(BaseModel):
    name: Optional[str]
    address: Optional[str]

class UserResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    address: str
    links: List[Link]

class GameCreate(BaseModel):
    name: str
    publisher: str
    year: int
    system: str
    condition: str
    previous_owners: Optional[int] = None

class GameResponse(BaseModel):
    id: str
    name: str
    publisher: str
    year: int
    system: str
    condition: str
    previous_owners: Optional[int]
    owner_id: str
    links: List[Link]