from fastapi import FastAPI, HTTPException
from app.config import APP_NAME, APP_ENV, APP_VERSION
from app.logic import calculate_discount

app = FastAPI(title=APP_NAME, version=APP_VERSION)

@app.get("/")
def root():
    return {
        "service": APP_NAME,
        "environment": APP_ENV,
        "version": APP_VERSION,
        "message": "API is running smoothly."
    }

@app.get("/health")
def health_check():
    return {"status": "ok", "version": APP_VERSION}

@app.get("/discount")
def get_discounted_price(price: float, percent: float):
    try:
        final_price = calculate_discount(price, percent)
        return {
            "original_price": price,
            "discount_percent": percent,
            "final_price": final_price
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))