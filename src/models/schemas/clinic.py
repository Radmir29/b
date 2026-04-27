from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship

from src.models.schemas.user import User
from src.core.database import Base

class Clinic(Base):
    __tablename__='clinics'

    id: int = Column(Integer, autoincrement=True, index=True, nullable=False, primary_key=True)
    name: str = Column(String, nullable=False)
    description: str = Column(String, nullable=False)
    user_id: int = Column(ForeignKey(User.id, ondelete='CASCADE'))

    user_ref = relationship('User', back_populates='clinic_ref')
    department_ref = relationship('Department', back_populates='clinic_ref')