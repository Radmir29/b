from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship

from src.models.schemas.user import User
from src.models.schemas.clinic import Clinic
from src.core.database import Base

class Department(Base):
    __tablename__='departments'

    id: int = Column(Integer, autoincrement=True, index=True, nullable=False, primary_key=True)
    name: str = Column(String, nullable=False)
    description: str = Column(String, nullable=False)
    balance: int = Column(Integer, nullable=True)
    user_id: int = Column(ForeignKey(User.id, ondelete='SET NULL'))
    clinic_id: int = Column(ForeignKey(Clinic.id, ondelete='SET NULL'))

    user_ref = relationship('User', back_populates='department_ref')
    clinic_ref = relationship('Clinic', back_populates='department_ref')