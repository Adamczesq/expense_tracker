from fastapi import FastAPI
from . import models, database
from .routers import expenses

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Expense Tracker Professional")

app.include_router(expenses.router)

@app.get("/")
def root():
    return {"message": "Hello World! API działa."}