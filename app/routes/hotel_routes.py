from fastapi import (
    APIRouter,
    Depends,
    Query
)

from app.schemas.hotel_schema import (
    HotelCreate
)

from app.services.hotel_service import (
    add_hotel,
    fetch_hotels,
    search_hotel,
    fetch_hotel,
    edit_hotel,
    remove_hotel
)

from app.middleware.role_middleware import (
    admin_required
)

router = APIRouter(
    prefix="/hotels",
    tags=["Hotels"]
)


@router.post("/")
def create_hotel_route(
    hotel: HotelCreate,
    _: dict = Depends(admin_required)
):
    return add_hotel(hotel)


@router.get("/")
def get_hotels_route(
    page: int = Query(1),
    limit: int = Query(10)
):
    return fetch_hotels(
        page,
        limit
    )


@router.get("/search")
def search_hotels_route(
    keyword: str
):
    return search_hotel(
        keyword
    )


@router.get("/{hotel_id}")
def get_hotel_route(
    hotel_id: int
):
    return fetch_hotel(
        hotel_id
    )


@router.put("/{hotel_id}")
def update_hotel_route(
    hotel_id: int,
    hotel: HotelCreate,
    _: dict = Depends(admin_required)
):
    return edit_hotel(
        hotel_id,
        hotel
    )


@router.delete("/{hotel_id}")
def delete_hotel_route(
    hotel_id: int,
    _: dict = Depends(admin_required)
):
    return remove_hotel(
        hotel_id
    )