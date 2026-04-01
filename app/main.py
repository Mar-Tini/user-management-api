from fastapi import FastAPI
from app.db.session import Base, engine
from app.routers import user

app = FastAPI()

# create tables
Base.metadata.create_all(bind=engine)

# include routes
app.include_router(user.router)