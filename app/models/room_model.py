from app.config.database import get_connection


def create_room(
    hotel_id,
    room_number,
    room_type,
    price
):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO rooms
        (
            hotel_id,
            room_number,
            room_type,
            price
        )
        VALUES
        (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                hotel_id,
                room_number,
                room_type,
                price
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


def get_all_rooms():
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
            FROM rooms
            """
        )

        return cursor.fetchall()

    except Exception as e:
        print(e)
        return []

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def get_rooms_paginated(
    page,
    limit
):
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor(
            dictionary=True
        )

        offset = (
            (page - 1)
            * limit
        )

        query = """
        SELECT *
        FROM rooms
        LIMIT %s OFFSET %s
        """

        cursor.execute(
            query,
            (
                limit,
                offset
            )
        )

        return cursor.fetchall()

    except Exception as e:
        print(e)
        return []

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def search_rooms(keyword):
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor(
            dictionary=True
        )

        search = f"%{keyword}%"

        query = """
        SELECT *
        FROM rooms
        WHERE
            room_type LIKE %s
            OR room_number LIKE %s
            OR status LIKE %s
        """

        cursor.execute(
            query,
            (
                search,
                search,
                search
            )
        )

        return cursor.fetchall()

    except Exception as e:
        print(e)
        return []

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def get_room_by_id(room_id):
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor(
            dictionary=True
        )

        query = """
        SELECT *
        FROM rooms
        WHERE id = %s
        """

        cursor.execute(
            query,
            (room_id,)
        )

        return cursor.fetchone()

    except Exception as e:
        print(e)
        return None

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def update_room(
    room_id,
    hotel_id,
    room_number,
    room_type,
    price
):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        UPDATE rooms
        SET
            hotel_id=%s,
            room_number=%s,
            room_type=%s,
            price=%s
        WHERE id=%s
        """

        cursor.execute(
            query,
            (
                hotel_id,
                room_number,
                room_type,
                price,
                room_id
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

        return True

    except Exception as e:
        print(e)
        return False

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def delete_room(room_id):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM rooms
            WHERE id=%s
            """,
            (room_id,)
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