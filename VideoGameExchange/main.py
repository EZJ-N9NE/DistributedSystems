from fastapi import FastAPI
from database import Base, engine
from routers import users, games

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Retro Video Game Exchange API")

@app.get("/")
def root():
    return {
        "message": "Retro Video Game Exchange API",
        "links": [
            {"rel": "docs", "href": "/docs", "method": "GET"},
            {"rel": "register", "href": "/users", "method": "POST"},
            {"rel": "search_games", "href": "/games/search", "method": "GET"}
        ]
    }

app.include_router(users.router)
app.include_router(games.router)