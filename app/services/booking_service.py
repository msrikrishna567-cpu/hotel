from datetime import date

from app.models.booking_model import (
    create_booking,
    get_all_bookings,
    get_booking_by_id,
    get_user_bookings,
    cancel_booking,
    is_room_available,
    update_room_status
)


def add_booking(
    booking,
    user_id
):

    if booking.check_out <= booking.check_in:
        return {
            "success": False,
            "message": "Check-out must be after check-in"
        }

    if booking.check_in < date.today():
        return {
            "success": False,
            "message": "Past date booking not allowed"
        }

    if not is_room_available(
        booking.room_id
    ):
        return {
            "success": False,
            "message": "Room not available"
        }

    success = create_booking(
        user_id,
        booking.room_id,
        booking.check_in,
        booking.check_out
    )

    if not success:
        return {
            "success": False,
            "message": "Booking failed"
        }

    update_room_status(
        booking.room_id,
        "booked"
    )

    return {
        "success": True,
        "message": "Room booked successfully"
    }


def fetch_bookings():

    bookings = get_all_bookings()

    return {
        "success": True,
        "data": bookings
    }


def fetch_booking(
    booking_id
):

    booking = get_booking_by_id(
        booking_id
    )

    if not booking:
        return {
            "success": False,
            "message": "Booking not found"
        }

    return {
        "success": True,
        "data": booking
    }


def fetch_my_bookings(
    user_id
):

    bookings = get_user_bookings(
        user_id
    )

    return {
        "success": True,
        "data": bookings
    }


def remove_booking(
    booking_id
):

    booking = get_booking_by_id(
        booking_id
    )

    if not booking:
        return {
            "success": False,
            "message": "Booking not found"
        }

    if booking["status"] == "cancelled":
        return {
            "success": False,
            "message": "Booking already cancelled"
        }

    success = cancel_booking(
        booking_id
    )

    if not success:
        return {
            "success": False,
            "message": "Cancel failed"
        }

    update_room_status(
        booking["room_id"],
        "available"
    )

    return {
        "success": True,
        "message": "Booking cancelled"
    }