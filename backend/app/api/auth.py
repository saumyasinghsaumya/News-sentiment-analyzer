from fastapi import APIRouter, HTTPException

from app.schemas.user_schema import (
    UserCreate,
    UserLogin,
    UserResponse
)

from app.services.auth_service import (
    register_user,
    login_user
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse
)
async def register(
    user: UserCreate
):
    new_user = await register_user(
        username=user.username,
        email=user.email,
        password=user.password
    )

    if not new_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    return UserResponse(
        username=new_user.username,
        email=new_user.email
    )


@router.post("/login")
async def login(
    user: UserLogin
):
    token = await login_user(
        email=user.email,
        password=user.password
    )

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    return token