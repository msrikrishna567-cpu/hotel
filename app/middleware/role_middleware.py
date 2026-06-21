from fastapi import Depends, HTTPException

from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

from app.utils.jwt_handler import verify_token

security = HTTPBearer()


def admin_required(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    try:
        payload = verify_token(
            credentials.credentials
        )

        if payload["role"] not in [
            "admin",
            "super_admin"
        ]:
            raise HTTPException(
                status_code=403,
                detail="Admin access required"
            )

        return payload

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )


def super_admin_required(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    try:
        payload = verify_token(
            credentials.credentials
        )

        if payload["role"] != "super_admin":
            raise HTTPException(
                status_code=403,
                detail="Super Admin access required"
            )

        return payload

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )


def housekeeping_required(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    try:
        payload = verify_token(
            credentials.credentials
        )

        if payload["role"] != "housekeeping":
            raise HTTPException(
                status_code=403,
                detail="Housekeeping access required"
            )

        return payload

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )