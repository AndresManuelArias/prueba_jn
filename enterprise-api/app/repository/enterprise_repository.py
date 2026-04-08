from sqlalchemy.orm import Session
from app.models.enterprise import Enterprise, Code
from app.schemas.enterprise import EnterpriseCreate, EnterpriseUpdate, CodeCreate, CodeUpdate

class EnterpriseRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all_enterprises(self):
        return self.db.query(Enterprise).all()

    def get_enterprise_by_id(self, enterprise_id: int):
        return self.db.query(Enterprise).filter(Enterprise.id == enterprise_id).first()

    def get_enterprise_by_nit(self, nit: int):
        return self.db.query(Enterprise).filter(Enterprise.nit == nit).first()

    def create_enterprise(self, enterprise: EnterpriseCreate):
        db_enterprise = Enterprise(**enterprise.dict())
        self.db.add(db_enterprise)
        self.db.commit()
        self.db.refresh(db_enterprise)
        return db_enterprise

    def update_enterprise(self, enterprise_id: int, enterprise_update: EnterpriseUpdate):
        db_enterprise = self.get_enterprise_by_id(enterprise_id)
        if db_enterprise:
            for key, value in enterprise_update.dict(exclude_unset=True).items():
                setattr(db_enterprise, key, value)
            self.db.commit()
            self.db.refresh(db_enterprise)
        return db_enterprise

    def get_enterprise_by_nit(self, nit: int):
        return self.db.query(Enterprise).filter(Enterprise.nit == nit).first()

    def get_enterprise_by_code_id(self, code_id: int):
        code = self.db.query(Code).filter(Code.id == code_id).first()
        if code:
            return self.get_enterprise_by_id(code.owner_id)
        return None

    def delete_enterprise(self, enterprise_id: int):
        db_enterprise = self.get_enterprise_by_id(enterprise_id)
        if db_enterprise:
            self.db.delete(db_enterprise)
            self.db.commit()
        return db_enterprise

class CodeRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all_codes(self):
        return self.db.query(Code).all()

    def get_code_by_id(self, code_id: int):
        return self.db.query(Code).filter(Code.id == code_id).first()

    def get_codes_by_enterprise(self, enterprise_id: int):
        return self.db.query(Code).filter(Code.owner_id == enterprise_id).all()

    def create_code(self, code: CodeCreate):
        db_code = Code(**code.dict())
        self.db.add(db_code)
        self.db.commit()
        self.db.refresh(db_code)
        return db_code

    def update_code(self, code_id: int, code_update: CodeUpdate):
        db_code = self.get_code_by_id(code_id)
        if db_code:
            for key, value in code_update.dict(exclude_unset=True).items():
                setattr(db_code, key, value)
            self.db.commit()
            self.db.refresh(db_code)
        return db_code

    def delete_code(self, code_id: int):
        db_code = self.get_code_by_id(code_id)
        if db_code:
            self.db.delete(db_code)
            self.db.commit()
        return db_code