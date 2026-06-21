from app.config.database import get_connection


def get_admin_stats():
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor(
            dictionary=True
        )

        stats = {}

        cursor.execute(
            "SELECT COUNT(*) AS total_users FROM users"
        )
        stats["total_users"] = cursor.fetchone()["total_users"]

        cursor.execute(
            "SELECT COUNT(*) AS total_hotels FROM hotels"
        )
        stats["total_hotels"] = cursor.fetchone()["total_hotels"]

        cursor.execute(
            "SELECT COUNT(*) AS total_rooms FROM rooms"
        )
        stats["total_rooms"] = cursor.fetchone()["total_rooms"]

        cursor.execute(
            "SELECT COUNT(*) AS total_bookings FROM bookings"
        )
        stats["total_bookings"] = cursor.fetchone()["total_bookings"]

        cursor.execute(
            "SELECT COUNT(*) AS total_payments FROM payments"
        )
        stats["total_payments"] = cursor.fetchone()["total_payments"]

        return stats

    except Exception as e:
        print(e)
        return None

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def get_total_revenue():
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor(
            dictionary=True
        )

        query = """
        SELECT
            IFNULL(
                SUM(amount),
                0
            ) AS total_revenue
        FROM payments
        WHERE payment_status='completed'
        """

        cursor.execute(query)

        return cursor.fetchone()

    except Exception as e:
        print(e)
        return None

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def get_all_users():
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor(
            dictionary=True
        )

        query = """
        SELECT
            id,
            name,
            email,
            role,
            created_at
        FROM users
        """

        cursor.execute(query)

        return cursor.fetchall()

    except Exception as e:
        print(e)
        return []

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def update_user_role(
    user_id,
    role
):
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor()

        query = """
        UPDATE users
        SET role=%s
        WHERE id=%s
        """

        cursor.execute(
            query,
            (
                role,
                user_id
            )
        )

        conn.commit()

        return True

    except Exception as e:
        print(e)
        return False

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()