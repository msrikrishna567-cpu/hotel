from fastapi import (
    APIRouter,
    Depends
)

from app.services.admin_service import (
    fetch_admin_stats,
    fetch_revenue,
    fetch_all_users,
    make_admin,
    make_housekeeping
)

from app.middleware.role_middleware import (
    admin_required,
    super_admin_required
)

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


@router.get("/stats")
def admin_stats(
    _: dict = Depends(admin_required)
):
    return fetch_admin_stats()


@router.get("/revenue")
def revenue_report(
    _: dict = Depends(admin_required)
):
    return fetch_revenue()


@router.get("/users")
def get_users(
    _: dict = Depends(
        super_admin_required
    )
):
    return fetch_all_users()


@router.put(
    "/make-admin/{user_id}"
)
def promote_admin(
    user_id: int,
    _: dict = Depends(
        super_admin_required
    )
):
    return make_admin(
        user_id
    )


@router.put(
    "/make-housekeeping/{user_id}"
)
def promote_housekeeping(
    user_id: int,
    _: dict = Depends(
        super_admin_required
    )
):
    return make_housekeeping(
        user_id
    )