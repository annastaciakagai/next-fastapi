from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.session import engine
from app.db.base import Base
from app.routes import user
from app.routes import auth

app = FastAPI()
Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app runs on this port
    allow_methods=["*"],
    allow_headers=["*"],
    )
@app.get("/")
async def root():
    return {"message": "API is running"}

app.include_router(user.router)
app.include_router(auth.router)
