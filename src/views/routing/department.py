from fastapi import HTTPException, status, Depends, APIRouter
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.database import get_session
from src.models.schemas.user import User
from src.models.schemas.clinic import Clinic
from src.models.schemas.department import Department
from src.core.auth import get_current_user
from src.models.dto.department import CreateDepartment, UpdateDepartment, ResponseDepartment
department_router = APIRouter(
    prefix='/departments',
    tags=['Departments']
)

@department_router.get('', response_model=list[ResponseDepartment])
async def get_list_clinic(
    skip: int = 0,
    limit: int = 10,
    session: AsyncSession = Depends(get_session)
):
    query = select(Department)
    query = query.offset(skip).limit(limit)
    res = (await session.execute(query)).scalars().all()
    return res

@department_router.post('', response_model=ResponseDepartment)
async def create_clinic(
    payload: CreateDepartment,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):
    _object = Department(**payload.model_dump())
    query = select(Clinic).where(Clinic.id == _object.clinic_id)
    res_clinic = (await session.execute(query)).scalar_one_or_none()
    if not res_clinic:
        raise HTTPException(
            detail='Not found',
            status_code=status.HTTP_404_NOT_FOUND
        )
    _object.user_id = user.id 

    session.add(_object)
    await session.flush()
    await session.refresh(_object)
    return _object

@department_router.get('/{id}', response_model=ResponseDepartment)
async def get_list_clinic(
    id: int,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):
    query = select(Department).where(Department.id == id)
    res = (await session.execute(query)).scalar_one_or_none()
    return res

@department_router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
async def get_list_clinic(
    id: int,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):
    query = select(Department).where(Department.id == id)
    res = (await session.execute(query)).scalar_one_or_none()
    if not res:
        raise HTTPException(
            detail='Not found',
            status_code=status.HTTP_404_NOT_FOUND
        )
    await session.delete(res)
    await session.flush()

@department_router.patch('/{id}', response_model=ResponseDepartment)
async def get_list_clinic(
    id: int,
    payload: UpdateDepartment,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):
    query = select(Department).where(Department.id == id)
    res = (await session.execute(query)).scalar_one_or_none()
    if not res.user_id == user.id:
        raise HTTPException(
            detail='You cant delete this clinic',
            status_code=status.HTTP_401_UNAUTHORIZED
        )
    _object = payload.model_dump()
    for field, value in _object.items():
        setattr(res, field, value)

    await session.flush()
    await session.refresh(res)
    return res