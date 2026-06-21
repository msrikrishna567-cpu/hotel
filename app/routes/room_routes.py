from fastapi import (
    APIRouter,
    Depends,
    Query
)

from app.schemas.room_schema import RoomCreate

from app.services.room_service import (
    add_room,
    fetch_rooms_paginated,
    search_room,
    fetch_room,
    edit_room,
    remove_room,
    mark_room_cleaning,
    mark_room_available
)

from app.middleware.role_middleware import (
    admin_required,
    housekeeping_required
)

router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)


@router.post("/")
def create_room_route(
    room: RoomCreate,
    _: dict = Depends(admin_required)
):
    return add_room(room)


@router.get("/")
def get_rooms(
    page: int = Query(1),
    limit: int = Query(10)
):
    return fetch_rooms_paginated(
        page,
        limit
    )


@router.get("/search")
def search_room_route(
    keyword: str
):
    return search_room(
        keyword
    )


@router.get("/{room_id}")
def get_room(
    room_id: int
):
    return fetch_room(room_id)


@router.put("/{room_id}")
def update_room_route(
    room_id: int,
    room: RoomCreate,
    _: dict = Depends(admin_required)
):
    return edit_room(
        room_id,
        room
    )


@router.put("/cleaning/{room_id}")
def move_to_cleaning(
    room_id: int,
    _: dict = Depends(
        housekeeping_required
    )
):
    return mark_room_cleaning(
        room_id
    )


@router.put("/ready/{room_id}")
def mark_ready(
    room_id: int,
    _: dict = Depends(
        housekeeping_required
    )
):
    return mark_room_available(
        room_id
    )


@router.delete("/{room_id}")
def delete_room_route(
    room_id: int,
    _: dict = Depends(admin_required)
):
    return remove_room(room_id)