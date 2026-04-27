from fastapi import HTTPException, status, Depends, APIRouter
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.database import get_session
from src.models.schemas.user import User
from src.core.auth import hash_password, verity_password, create_access_token
from src.models.dto.user import CreateUser, AuthorizationUser, ResponseUser

auth_router = APIRouter(
    prefix='/auth',
    tags=['Authorization']
)

@auth_router.post('/register', response_model=ResponseUser)
async def register(
    payload: CreateUser,
    session: AsyncSession = Depends(get_session)
):
    check_username = select(User).where(User.username == payload.username)
    res_username = (await session.execute(check_username)).scalar_one_or_none()
    if res_username:
        raise HTTPException(
            detail='username exits',
            status_code=status.HTTP_400_BAD_REQUEST
        )
    check_email = select(User).where(User.email == payload.email)
    res_email = (await session.execute(check_email)).scalar_one_or_none()
    if res_email:
        raise HTTPException(
            detail='email exits',
            status_code=status.HTTP_400_BAD_REQUEST
        )
    _object = User(**payload.model_dump())
    hashed_password = hash_password(_object.password)
    _object.password = hashed_password

    session.add(_object)
    await session.flush()
    await session.refresh(_object)

    token = create_access_token(_object.id)

    return ResponseUser(
        id=_object.id,
        username=_object.username,
        email=_object.email,
        password=_object.password,
        accessToken=token
    )

@auth_router.post('/login', response_model=ResponseUser)
async def login(
    payload: AuthorizationUser,
    session: AsyncSession = Depends(get_session)
):
    check_username = select(User).where(User.username == payload.username)
    res = (await session.execute(check_username)).scalar_one_or_none()
    if not res:
        raise HTTPException(
            detail='Invalid credentails',
            status_code=status.HTTP_400_BAD_REQUEST
        )
    await session.flush()
    await session.refresh(res)

    token = create_access_token(res.id)

    return ResponseUser(
        id=res.id,
        username=res.username,
        email=res.email,
        password=res.password,
        accessToken=token
    )

