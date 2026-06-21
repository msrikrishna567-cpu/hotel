from app.models.hotel_model import (
    create_hotel,
    get_hotels,
    search_hotels,
    get_hotel_by_id,
    update_hotel,
    delete_hotel
)


def add_hotel(hotel):

    success = create_hotel(
        hotel.name,
        hotel.location,
        hotel.description
    )

    if not success:
        return {
            "success": False,
            "message": "Failed to add hotel"
        }

    return {
        "success": True,
        "message": "Hotel added successfully"
    }


def fetch_hotels(
    page,
    limit
):

    hotels = get_hotels(
        page,
        limit
    )

    return {
        "success": True,
        "data": hotels
    }


def search_hotel(
    keyword
):

    hotels = search_hotels(
        keyword
    )

    return {
        "success": True,
        "data": hotels
    }


def fetch_hotel(
    hotel_id
):

    hotel = get_hotel_by_id(
        hotel_id
    )

    if not hotel:
        return {
            "success": False,
            "message": "Hotel not found"
        }

    return {
        "success": True,
        "data": hotel
    }


def edit_hotel(
    hotel_id,
    hotel
):

    success = update_hotel(
        hotel_id,
        hotel.name,
        hotel.location,
        hotel.description
    )

    if not success:
        return {
            "success": False,
            "message": "Failed to update hotel"
        }

    return {
        "success": True,
        "message": "Hotel updated successfully"
    }


def remove_hotel(
    hotel_id
):

    success = delete_hotel(
        hotel_id
    )

    if not success:
        return {
            "success": False,
            "message": "Failed to delete hotel"
        }

    return {
        "success": True,
        "message": "Hotel deleted successfully"
    }