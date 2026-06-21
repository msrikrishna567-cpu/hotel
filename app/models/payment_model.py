from app.config.database import get_connection


def booking_exists(booking_id):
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


def payment_already_completed(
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
        FROM payments
        WHERE booking_id=%s
        AND payment_status='completed'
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


def create_payment(
    booking_id,
    amount,
    payment_method
):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO payments
        (
            booking_id,
            amount,
            payment_method
        )
        VALUES
        (%s, %s, %s)
        """

        cursor.execute(
            query,
            (
                booking_id,
                amount,
                payment_method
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


def get_all_payments():
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor(
            dictionary=True
        )

        cursor.execute(
            "SELECT * FROM payments"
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


def get_payment_by_id(payment_id):
    conn = None
    cursor = None

    try:
        conn = get_connection()

        cursor = conn.cursor(
            dictionary=True
        )

        query = """
        SELECT *
        FROM payments
        WHERE id=%s
        """

        cursor.execute(
            query,
            (payment_id,)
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


def update_payment_status(
    payment_id,
    status
):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        UPDATE payments
        SET payment_status=%s
        WHERE id=%s
        """

        cursor.execute(
            query,
            (
                status,
                payment_id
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


def delete_payment(payment_id):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        DELETE FROM payments
        WHERE id=%s
        """

        cursor.execute(
            query,
            (payment_id,)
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