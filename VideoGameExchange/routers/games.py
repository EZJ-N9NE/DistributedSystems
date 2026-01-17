from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas

router = APIRouter(prefix="/games", tags=["Games"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/users/{user_id}", response_model=schemas.GameResponse)
def add_game(user_id: str, game: schemas.GameCreate, db: Session = Depends(get_db)):
    owner = db.query(models.User).get(user_id)
    if not owner:
        raise HTTPException(404, "User not found")

    new_game = models.Game(**game.dict(), owner_id=user_id)
    db.add(new_game)
    db.commit()
    db.refresh(new_game)

    return {
        **new_game.__dict__,
        "links": [
            {"rel": "self", "href": f"/games/{new_game.id}", "method": "GET"},
            {"rel": "update", "href": f"/games/{new_game.id}", "method": "PUT"},
            {"rel": "delete", "href": f"/games/{new_game.id}", "method": "DELETE"},
            {"rel": "owner", "href": f"/users/{user_id}", "method": "GET"}
        ]
    }

@router.get("/search")
def search_games(name: str, db: Session = Depends(get_db)):
    games = db.query(models.Game).filter(models.Game.name.contains(name)).all()
    return games