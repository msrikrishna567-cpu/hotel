from fastapi import (
    APIRouter,
    Depends
)

from app.schemas.payment_schema import (
    PaymentCreate
)

from app.services.payment_service import (
    add_payment,
    fetch_payments,
    fetch_payment,
    complete_payment,
    remove_payment
)

from app.middleware.role_middleware import (
    admin_required
)

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


@router.post("/")
def create_payment_route(
    payment: PaymentCreate
):
    return add_payment(payment)


@router.get("/")
def get_payments(
    _: dict = Depends(admin_required)
):
    return fetch_payments()


@router.get("/{payment_id}")
def get_payment(
    payment_id: int,
    _: dict = Depends(admin_required)
):
    return fetch_payment(
        payment_id
    )


@router.put("/{payment_id}")
def complete_payment_route(
    payment_id: int,
    _: dict = Depends(admin_required)
):
    return complete_payment(
        payment_id
    )


@router.delete("/{payment_id}")
def delete_payment_route(
    payment_id: int,
    _: dict = Depends(admin_required)
):
    return remove_payment(
        payment_id
    )