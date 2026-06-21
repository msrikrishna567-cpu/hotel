from fastapi import (
    APIRouter,
    Depends
)

from app.schemas.booking_schema import (
    BookingCreate
)

from app.services.booking_service import (
    add_booking,
    fetch_bookings,
    fetch_booking,
    fetch_my_bookings,
    remove_booking
)

from app.middleware.auth_middleware import (
    auth_required
)

from app.middleware.role_middleware import (
    admin_required
)

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)


@router.post("/")
def create_booking_route(
    booking: BookingCreate,
    user=Depends(auth_required)
):
    return add_booking(
        booking,
        user["user_id"]
    )


@router.get("/")
def get_bookings(
    _=Depends(admin_required)
):
    return fetch_bookings()


@router.get("/{booking_id}")
def get_booking(
    booking_id: int
):
    return fetch_booking(
        booking_id
    )


@router.get("/my/bookings")
def my_bookings(
    user=Depends(auth_required)
):
    return fetch_my_bookings(
        user["user_id"]
    )


@router.put("/cancel/{booking_id}")
def cancel_booking_route(
    booking_id: int,
    user: dict = Depends(auth_required)
):
    return remove_booking(
        booking_id
    )