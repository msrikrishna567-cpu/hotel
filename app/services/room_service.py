from app.models.room_model import (
    create_room,
    get_all_rooms,
    get_rooms_paginated,
    search_rooms,
    get_room_by_id,
    update_room,
    delete_room,
    update_room_status
)


def add_room(room):

    success = create_room(
        room.hotel_id,
        room.room_number,
        room.room_type,
        room.price
    )

    if not success:
        return {
            "success": False,
            "message": "Failed to add room"
        }

    return {
        "success": True,
        "message": "Room added successfully"
    }


def fetch_rooms():

    rooms = get_all_rooms()

    return {
        "success": True,
        "data": rooms
    }


def fetch_rooms_paginated(
    page,
    limit
):

    rooms = get_rooms_paginated(
        page,
        limit
    )

    return {
        "success": True,
        "data": rooms
    }


def search_room(keyword):

    rooms = search_rooms(
        keyword
    )

    return {
        "success": True,
        "data": rooms
    }


def fetch_room(room_id):

    room = get_room_by_id(room_id)

    if not room:
        return {
            "success": False,
            "message": "Room not found"
        }

    return {
        "success": True,
        "data": room
    }


def edit_room(room_id, room):

    success = update_room(
        room_id,
        room.hotel_id,
        room.room_number,
        room.room_type,
        room.price
    )

    if not success:
        return {
            "success": False,
            "message": "Failed to update room"
        }

    return {
        "success": True,
        "message": "Room updated successfully"
    }


def remove_room(room_id):

    success = delete_room(room_id)

    if not success:
        return {
            "success": False,
            "message": "Failed to delete room"
        }

    return {
        "success": True,
        "message": "Room deleted successfully"
    }


def mark_room_cleaning(
    room_id
):

    room = get_room_by_id(
        room_id
    )

    if not room:
        return {
            "success": False,
            "message": "Room not found"
        }

    update_room_status(
        room_id,
        "cleaning"
    )

    return {
        "success": True,
        "message": "Room moved to cleaning"
    }


def mark_room_available(
    room_id
):

    room = get_room_by_id(
        room_id
    )

    if not room:
        return {
            "success": False,
            "message": "Room not found"
        }

    update_room_status(
        room_id,
        "available"
    )

    return {
        "success": True,
        "message": "Room ready for booking"
    }