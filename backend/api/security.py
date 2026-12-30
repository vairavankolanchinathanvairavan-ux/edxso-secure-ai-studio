import hmac
import os

from fastapi import Depends, Header, HTTPException
from sqlalchemy.orm import Session

from backend.database.dependencies import get_db
from backend.models.tables import User


def get_current_user(
    x_api_key: str = Header(default=""),
    db: Session = Depends(get_db),
):
    expected_key = os.getenv("API_KEY", "")

    if not expected_key:
        raise HTTPException(
            status_code=503,
            detail="API authentication is not configured",
        )

    if not hmac.compare_digest(x_api_key, expected_key):
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key",
        )

    user = db.query(User).filter(
        User.username == "demo_user"
    ).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user
