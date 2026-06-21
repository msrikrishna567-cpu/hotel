from app.config.database import get_connection


def create_user(name, email, password, role="customer"):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO users (name, email, password, role)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(query, (name, email, password, role))
    conn.commit()

    cursor.close()
    conn.close()


def get_user_by_email(email):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM users WHERE email = %s"

    cursor.execute(query, (email,))
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user