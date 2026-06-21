from app.models.payment_model import (
    create_payment,
    get_all_payments,
    get_payment_by_id,
    update_payment_status,
    delete_payment,
    booking_exists,
    payment_already_completed
)


def add_payment(payment):

    if payment.amount <= 0:
        return {
            "success": False,
            "message": "Invalid amount"
        }

    valid_methods = [
        "UPI",
        "CARD",
        "NETBANKING",
        "CASH"
    ]

    if payment.payment_method not in valid_methods:
        return {
            "success": False,
            "message": "Invalid payment method"
        }

    booking = booking_exists(
        payment.booking_id
    )

    if not booking:
        return {
            "success": False,
            "message": "Booking not found"
        }

    existing_payment = (
        payment_already_completed(
            payment.booking_id
        )
    )

    if existing_payment:
        return {
            "success": False,
            "message": "Payment already completed"
        }

    success = create_payment(
        payment.booking_id,
        payment.amount,
        payment.payment_method
    )

    if not success:
        return {
            "success": False,
            "message": "Payment failed"
        }

    return {
        "success": True,
        "message": "Payment created successfully"
    }


def fetch_payments():

    payments = get_all_payments()

    return {
        "success": True,
        "data": payments
    }


def fetch_payment(payment_id):

    payment = get_payment_by_id(
        payment_id
    )

    if not payment:
        return {
            "success": False,
            "message": "Payment not found"
        }

    return {
        "success": True,
        "data": payment
    }


def complete_payment(payment_id):

    payment = get_payment_by_id(
        payment_id
    )

    if not payment:
        return {
            "success": False,
            "message": "Payment not found"
        }

    if payment["payment_status"] == "completed":
        return {
            "success": False,
            "message": "Payment already completed"
        }

    success = update_payment_status(
        payment_id,
        "completed"
    )

    if not success:
        return {
            "success": False,
            "message": "Payment update failed"
        }

    return {
        "success": True,
        "message": "Payment completed"
    }


def remove_payment(payment_id):

    success = delete_payment(
        payment_id
    )

    if not success:
        return {
            "success": False,
            "message": "Delete failed"
        }

    return {
        "success": True,
        "message": "Payment deleted"
    }