from sqlalchemy.orm import Session
from app.repository.enterprise_repository import EnterpriseRepository, CodeRepository
from app.schemas.enterprise import EnterpriseCreate, EnterpriseUpdate, CodeCreate, CodeUpdate

class EnterpriseService:
    def __init__(self, db: Session):
        self.db = db
        self.enterprise_repo = EnterpriseRepository(db)
        self.code_repo = CodeRepository(db)

    def get_all_enterprises(self):
        return self.enterprise_repo.get_all_enterprises()

    def get_enterprise_by_id(self, enterprise_id: int):
        return self.enterprise_repo.get_enterprise_by_id(enterprise_id)

    def create_enterprise(self, enterprise: EnterpriseCreate):
        return self.enterprise_repo.create_enterprise(enterprise)

    def update_enterprise(self, enterprise_id: int, enterprise_update: EnterpriseUpdate):
        return self.enterprise_repo.update_enterprise(enterprise_id, enterprise_update)

    def delete_enterprise(self, enterprise_id: int):
        return self.enterprise_repo.delete_enterprise(enterprise_id)

    def get_all_codes(self):
        return self.code_repo.get_all_codes()

    def get_code_by_id(self, code_id: int):
        return self.code_repo.get_code_by_id(code_id)

    def get_codes_by_enterprise(self, enterprise_id: int):
        return self.code_repo.get_codes_by_enterprise(enterprise_id)

    def create_code(self, code: CodeCreate):
        enterprise = self.get_enterprise_by_id(code.owner_id)
        if not enterprise:
            raise ValueError("Enterprise not found")
        return self.code_repo.create_code(code)

    def update_code(self, code_id: int, code_update: CodeUpdate):
        return self.code_repo.update_code(code_id, code_update)

    def delete_code(self, code_id: int):
        return self.code_repo.delete_code(code_id)

    def get_enterprise_by_nit(self, nit: int):
        return self.enterprise_repo.get_enterprise_by_nit(nit)

    def get_enterprise_by_code_id(self, code_id: int):
        return self.enterprise_repo.get_enterprise_by_code_id(code_id)