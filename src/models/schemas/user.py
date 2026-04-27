from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship

from src.core.database import Base

class User(Base):
    __tablename__='users'

    id: int = Column(Integer, autoincrement=True, index=True, nullable=False, primary_key=True)
    username: str = Column(String, nullable=False)
    email: str = Column(String, nullable=False)
    password: str = Column(String, nullable=False)

    clinic_ref = relationship('Clinic', back_populates='user_ref')
    department_ref = relationship('Department', back_populates='user_ref')