from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.user import User
from sqlalchemy.future import select
from src.schemas.user import UserResponse, UserCreate
from src.database import get_db
from src.utils.auth import get_hashed_password

router = APIRouter(
    prefix="/auth",
    tags=["authentication"],
)

@router.post("/register", response_model=UserResponse)
async def register_user(
    user: UserCreate,
    db: AsyncSession = Depends(get_db)
):
    
    """TODOS
    (1) Check if the user exists
    (2) Check if the email has been registered
    (3) Create a new user
    (4) Send the response
    """
    result = await db.execute(select(User).filter(User.username == user.username))
    db_user_by_username = result.scalar().first()

    if db_user_by_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered"
        )
    

    result = await db.execute(select(User).filter(User.email == user.email))
    db_user_by_email = result.scalar().first()

    if db_user_by_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    

    hashed_password = get_hashed_password(user.password)

    db_user = User(
        email=user.email,
        password = hashed_password,
        username = user.username
    )

    db.add(db_user)

    return db_user