from app.config.database import get_connection


def is_room_available(room_id):
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor(
            dictionary=True
        )

        query = """
        SELECT status
        FROM rooms
        WHERE id=%s
        """

        cursor.execute(
            query,
            (room_id,)
        )

        room = cursor.fetchone()

        if not room:
            return False

        return room["status"] == "available"

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def update_room_status(
    room_id,
    status
):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        UPDATE rooms
        SET status=%s
        WHERE id=%s
        """

        cursor.execute(
            query,
            (
                status,
                room_id
            )
        )

        conn.commit()

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def create_booking(
    user_id,
    room_id,
    check_in,
    check_out
):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO bookings
        (
            user_id,
            room_id,
            check_in,
            check_out
        )
        VALUES
        (%s,%s,%s,%s)
        """

        cursor.execute(
            query,
            (
                user_id,
                room_id,
                check_in,
                check_out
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


def get_all_bookings():
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor(
            dictionary=True
        )

        cursor.execute(
            """
            SELECT *
            FROM bookings
            """
        )

        return cursor.fetchall()

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def get_booking_by_id(
    booking_id
):
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor(
            dictionary=True
        )

        query = """
        SELECT *
        FROM bookings
        WHERE id=%s
        """

        cursor.execute(
            query,
            (booking_id,)
        )

        return cursor.fetchone()

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def get_user_bookings(
    user_id
):
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor(
            dictionary=True
        )

        query = """
        SELECT *
        FROM bookings
        WHERE user_id=%s
        """

        cursor.execute(
            query,
            (user_id,)
        )

        return cursor.fetchall()

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def cancel_booking(
    booking_id
):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        UPDATE bookings
        SET status='cancelled'
        WHERE id=%s
        """

        cursor.execute(
            query,
            (booking_id,)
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