from app.config.database import get_connection
from app.utils.password_hash import hash_password, verify_password
from app.utils.jwt_handler import create_access_token


def register_user(user):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email = %s",
            (user.email,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            return {
                "success": False,
                "message": "Email already registered"
            }

        hashed_password = hash_password(user.password)

        query = """
        INSERT INTO users (name, email, password, role)
        VALUES (%s, %s, %s, %s)
        """

        values = (
            user.name,
            user.email,
            hashed_password,
            "customer"
        )

        cursor.execute(query, values)
        conn.commit()

        return {
            "success": True,
            "message": "User registered successfully"
        }

    except Exception as e:
        return {
            "success": False,
            "message": str(e)
        }

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def login_user(user):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE email = %s",
            (user.email,)
        )

        db_user = cursor.fetchone()

        if not db_user:
            return {
                "success": False,
                "message": "Invalid email"
            }

        if not verify_password(
            user.password,
            db_user["password"]
        ):
            return {
                "success": False,
                "message": "Invalid password"
            }

        token = create_access_token(
            {
                "user_id": db_user["id"],
                "email": db_user["email"],
                "role": db_user["role"]
            }
        )

        return {
            "success": True,
            "access_token": token
        }

    except Exception as e:
        return {
            "success": False,
            "message": str(e)
        }

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()