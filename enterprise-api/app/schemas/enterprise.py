from pydantic import BaseModel
from typing import List, Optional

# Code schemas
class CodeBase(BaseModel):
    name: str
    description: Optional[str] = None

class CodeCreate(CodeBase):
    owner_id: int

class CodeUpdate(CodeBase):
    pass

class Code(CodeBase):
    id: int
    owner_id: int

    class Config:
        orm_mode = True

# Enterprise schemas
class EnterpriseBase(BaseModel):
    name: str
    nit: Optional[int] = None
    gln: int

class EnterpriseCreate(EnterpriseBase):
    pass

class EnterpriseUpdate(EnterpriseBase):
    pass

class Enterprise(EnterpriseBase):
    id: int
    codes: List[Code] = []

    class Config:
        orm_mode = True