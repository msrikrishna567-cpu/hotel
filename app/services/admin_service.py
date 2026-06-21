from app.models.admin_model import (
    get_admin_stats,
    get_total_revenue,
    get_all_users,
    update_user_role
)


def fetch_admin_stats():

    stats = get_admin_stats()

    if not stats:
        return {
            "success": False,
            "message": "Unable to fetch stats"
        }

    return {
        "success": True,
        "data": stats
    }


def fetch_revenue():

    revenue = get_total_revenue()

    if not revenue:
        return {
            "success": False,
            "message": "Unable to fetch revenue"
        }

    return {
        "success": True,
        "data": revenue
    }


def fetch_all_users():

    users = get_all_users()

    return {
        "success": True,
        "data": users
    }


def make_admin(user_id):

    success = update_user_role(
        user_id,
        "admin"
    )

    if not success:
        return {
            "success": False,
            "message": "Failed to promote user"
        }

    return {
        "success": True,
        "message": "User promoted to admin"
    }


def make_housekeeping(user_id):

    success = update_user_role(
        user_id,
        "housekeeping"
    )

    if not success:
        return {
            "success": False,
            "message": "Failed to promote user"
        }

    return {
        "success": True,
        "message": "User promoted to housekeeping"
    }