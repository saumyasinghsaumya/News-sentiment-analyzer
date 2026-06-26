from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

from app.core.security import decode_access_token
from app.core.database import db


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


async def get_current_user(
    token: str = Depends(oauth2_scheme)
):
    payload = decode_access_token(token)

    if not payload:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    email = payload.get("sub")

    user = await db.users.find_one(
        {"email": email}
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user

"""async def get_current_user(
    token: str = Depends(oauth2_scheme)
):
    print("TOKEN:", token)

    payload = decode_access_token(token)
    print("PAYLOAD:", payload)

    email = payload.get("sub")
    print("EMAIL:", email)

    user = await db.users.find_one(
        {"email": email}
    )
    print("USER:", user)

    return user"""