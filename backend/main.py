from fastapi import FastAPI
from categories.URL.router import router as url_router

app = FastAPI()

@app.get("/", tags=["Home"])
def home():
    return {"message": "Welcome to WebToolsKit"}


app.include_router(url_router)