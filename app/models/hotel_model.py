from app.config.database import get_connection


def create_hotel(
    name,
    location,
    description
):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO hotels
        (
            name,
            location,
            description
        )
        VALUES
        (%s,%s,%s)
        """

        cursor.execute(
            query,
            (
                name,
                location,
                description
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


def get_hotels(
    page=1,
    limit=10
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
        FROM hotels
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

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def search_hotels(
    keyword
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
        FROM hotels
        WHERE
            name LIKE %s
            OR location LIKE %s
        """

        search = f"%{keyword}%"

        cursor.execute(
            query,
            (
                search,
                search
            )
        )

        return cursor.fetchall()

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def get_hotel_by_id(
    hotel_id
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
        FROM hotels
        WHERE id=%s
        """

        cursor.execute(
            query,
            (hotel_id,)
        )

        return cursor.fetchone()

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def update_hotel(
    hotel_id,
    name,
    location,
    description
):
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor()

        query = """
        UPDATE hotels
        SET
            name=%s,
            location=%s,
            description=%s
        WHERE id=%s
        """

        cursor.execute(
            query,
            (
                name,
                location,
                description,
                hotel_id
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


def delete_hotel(
    hotel_id
):
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor()

        query = """
        DELETE FROM hotels
        WHERE id=%s
        """

        cursor.execute(
            query,
            (hotel_id,)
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