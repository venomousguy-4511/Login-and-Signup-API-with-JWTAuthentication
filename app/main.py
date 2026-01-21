from fastapi import FastAPI
from app.db import engine, Base
from app import models  
from app.routers import Users,auth
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/checkdb")
def check_connection():
    try:
        with engine.connect() as connection:
            return "Database connected successfully"
    except Exception as e:
        return f"Not Connected: {str(e)}"

app.include_router(Users.router)
app.include_router(auth.router)
