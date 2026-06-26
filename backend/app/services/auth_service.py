from app.core.database import db
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)
from app.models.user import User


async def register_user(
    username: str,
    email: str,
    password: str
):
    existing_user = await db.users.find_one(
        {"email": email}
    )

    if existing_user:
        return None

    hashed = hash_password(password)

    user = User(
        username=username,
        email=email,
        hashed_password=hashed
    )

    await db.users.insert_one(
        user.model_dump()
    )

    return user


"""async def login_user(
    email: str,
    password: str
):
    user = await db.users.find_one(
        {"email": email}
    )

    if not user:
        return None

    valid = verify_password(
        password,
        user["hashed_password"]
    )

    if not valid:
        return None

    token = create_access_token(
        {
            "sub": user["email"]
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    } """

async def login_user(
    email: str,
    password: str
):
    print("STEP 1")

    user = await db.users.find_one(
        {"email": email}
    )

    print("STEP 2")

    if not user:
        print("USER NOT FOUND")
        return None

    print("STEP 3")

    valid = verify_password(
        password,
        user["hashed_password"]
    )

    print("STEP 4")

    if not valid:
        print("INVALID PASSWORD")
        return None

    print("STEP 5")

    token = create_access_token(
        {
            "sub": user["email"]
        }
    )

    print("STEP 6")

    return {
        "access_token": token,
        "token_type": "bearer"
    }

