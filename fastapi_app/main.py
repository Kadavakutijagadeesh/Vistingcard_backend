from fastapi import FastAPI
from fastapi_app.api.v1.card import router as card_router

app = FastAPI(
    title="Digital Visiting Card API",
    version="1.0.0"
)

app.include_router(card_router)

@app.get("/")
def root():
    return {"status": "API running"}
