from sqlalchemy import Column, Integer, String, BigInteger, ForeignKey
from sqlalchemy.orm import relationship
from app.core.config import Base

class Enterprise(Base):
    __tablename__ = "enterprises"

    id = Column(Integer, primary_key=True, index=True) # Int32
    name = Column(String, nullable=False)             # String (Si)
    nit = Column(BigInteger, nullable=True)           # Int64 (No)
    gln = Column(BigInteger, nullable=False)          # Int64 (Si)

    # Relación: Una empresa tiene muchos códigos
    codes = relationship("Code", back_populates="owner_enterprise", cascade="all, delete-orphan")


class Code(Base):
    __tablename__ = "codes"

    id = Column(Integer, primary_key=True, index=True) # Int32
    name = Column(String, nullable=False)             # String (Si)
    description = Column(String, nullable=True)       # String (No)
    
    # FK que conecta con Enterprise
    owner_id = Column(Integer, ForeignKey("enterprises.id"), nullable=False) # Owner (Si)

    # Relación inversa
    owner_enterprise = relationship("Enterprise", back_populates="codes")