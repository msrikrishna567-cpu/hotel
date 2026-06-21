from fastapi import (
    Depends,
    HTTPException
)

from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

from app.utils.jwt_handler import (
    verify_token
)

security = HTTPBearer()


def auth_required(
    credentials:
    HTTPAuthorizationCredentials =
    Depends(security)
):
    try:

        payload = verify_token(
            credentials.credentials
        )

        return payload

    except Exception:

        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )