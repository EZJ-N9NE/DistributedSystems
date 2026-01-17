from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas, auth

router = APIRouter(prefix="/users", tags=["Users"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.UserResponse)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    if db.query(models.User).filter_by(email=user.email).first():
        raise HTTPException(400, "Email already registered")

    new_user = models.User(
        name=user.name,
        email=user.email,
        password_hash=auth.hash_password(user.password),
        address=user.address
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        **new_user.__dict__,
        "links": [
            {"rel": "self", "href": f"/users/{new_user.id}", "method": "GET"},
            {"rel": "update", "href": f"/users/{new_user.id}", "method": "PUT"},
            {"rel": "add_game", "href": f"/users/{new_user.id}/games", "method": "POST"}
        ]
    }