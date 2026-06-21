from fastapi import FastAPI

from app.routes.auth_routes import router as auth_router
from app.routes.hotel_routes import router as hotel_router
from app.routes.room_routes import router as room_router
from app.routes.booking_routes import (router as booking_router)
from app.routes.payment_routes import (router as payment_router)
from app.routes.admin_routes import (router as admin_router)

app = FastAPI()

app.include_router(admin_router)
app.include_router(payment_router)
app.include_router(booking_router)
app.include_router(room_router)
app.include_router(auth_router)
app.include_router(hotel_router)


@app.get("/")
def home():
    return {
        "message": "Hotel Management Backend Running Successfully"
    }