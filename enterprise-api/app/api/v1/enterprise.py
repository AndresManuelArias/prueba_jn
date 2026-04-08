from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.services.enterprise_service import EnterpriseService
from app.schemas.enterprise import (
    Enterprise, EnterpriseCreate, EnterpriseUpdate,
    Code, CodeCreate, CodeUpdate
)

router = APIRouter()

@router.get("/enterprises/", response_model=list[Enterprise], tags=["enterprises"])
def read_enterprises(db: Session = Depends(get_db)):
    """
    Obtener todas las empresas.

    Devuelve una lista con todas las empresas y sus códigos asociados.
    """
    service = EnterpriseService(db)
    return service.get_all_enterprises()

@router.get("/enterprises/{enterprise_id}", response_model=Enterprise, tags=["enterprises"])
def read_enterprise(enterprise_id: int, db: Session = Depends(get_db)):
    """
    Obtener una empresa por ID.

    - **enterprise_id**: ID de la empresa a obtener.
    """
    service = EnterpriseService(db)
    enterprise = service.get_enterprise_by_id(enterprise_id)
    if not enterprise:
        raise HTTPException(status_code=404, detail="Enterprise not found")
    return enterprise

@router.post("/enterprises/", response_model=Enterprise, tags=["enterprises"])
def create_enterprise(enterprise: EnterpriseCreate, db: Session = Depends(get_db)):
    """
    Crear una nueva empresa.

    - **enterprise**: Datos de la empresa a crear.
    """
    service = EnterpriseService(db)
    return service.create_enterprise(enterprise)

@router.put("/enterprises/{enterprise_id}", response_model=Enterprise, tags=["enterprises"])
def update_enterprise(enterprise_id: int, enterprise_update: EnterpriseUpdate, db: Session = Depends(get_db)):
    """
    Actualizar una empresa existente.

    - **enterprise_id**: ID de la empresa a actualizar.
    - **enterprise_update**: Datos actualizados de la empresa.
    """
    service = EnterpriseService(db)
    enterprise = service.update_enterprise(enterprise_id, enterprise_update)
    if not enterprise:
        raise HTTPException(status_code=404, detail="Enterprise not found")
    return enterprise

@router.delete("/enterprises/{enterprise_id}", tags=["enterprises"])
def delete_enterprise(enterprise_id: int, db: Session = Depends(get_db)):
    """
    Eliminar una empresa.

    - **enterprise_id**: ID de la empresa a eliminar.
    """
    service = EnterpriseService(db)
    enterprise = service.delete_enterprise(enterprise_id)
    if not enterprise:
        raise HTTPException(status_code=404, detail="Enterprise not found")
    return {"message": "Enterprise deleted"}

@router.get("/codes/", response_model=list[Code], tags=["codes"])
def read_codes(db: Session = Depends(get_db)):
    """
    Obtener todos los códigos.

    Devuelve una lista con todos los códigos.
    """
    service = EnterpriseService(db)
    return service.get_all_codes()

@router.get("/codes/{code_id}", response_model=Code, tags=["codes"])
def read_code(code_id: int, db: Session = Depends(get_db)):
    """
    Obtener un código por ID.

    - **code_id**: ID del código a obtener.
    """
    service = EnterpriseService(db)
    code = service.get_code_by_id(code_id)
    if not code:
        raise HTTPException(status_code=404, detail="Code not found")
    return code

@router.get("/enterprises/{enterprise_id}/codes", response_model=list[Code], tags=["codes"])
def read_codes_by_enterprise(enterprise_id: int, db: Session = Depends(get_db)):
    """
    Obtener todos los códigos de una empresa específica.

    - **enterprise_id**: ID de la empresa.
    """
    service = EnterpriseService(db)
    return service.get_codes_by_enterprise(enterprise_id)

@router.post("/codes/", response_model=Code, tags=["codes"])
def create_code(code: CodeCreate, db: Session = Depends(get_db)):
    """
    Crear un nuevo código.

    - **code**: Datos del código a crear. Debe incluir un owner_id válido.
    """
    service = EnterpriseService(db)
    try:
        return service.create_code(code)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/codes/{code_id}", response_model=Code, tags=["codes"])
def update_code(code_id: int, code_update: CodeUpdate, db: Session = Depends(get_db)):
    """
    Actualizar un código existente.

    - **code_id**: ID del código a actualizar.
    - **code_update**: Datos actualizados del código.
    """
    service = EnterpriseService(db)
    code = service.update_code(code_id, code_update)
    if not code:
        raise HTTPException(status_code=404, detail="Code not found")
    return code

@router.get("/enterprises/nit/{nit}", response_model=Enterprise, tags=["enterprises"])
def read_enterprise_by_nit(nit: int, db: Session = Depends(get_db)):
    """
    Obtener una empresa por su NIT (Número de Identificación Tributaria) y sus códigos asociados.

    - **nit**: NIT de la empresa a obtener.
    """
    service = EnterpriseService(db)
    enterprise = service.get_enterprise_by_nit(nit)
    if not enterprise:
        raise HTTPException(status_code=404, detail="Enterprise not found")
    return enterprise

@router.get("/codes/{code_id}/enterprise", response_model=Enterprise, tags=["codes"])
def read_enterprise_by_code_id(code_id: int, db: Session = Depends(get_db)):
    """
    Obtener la empresa propietaria de un código específico por ID del código.

    - **code_id**: ID del código cuya empresa propietaria se busca.
    """
    service = EnterpriseService(db)
    enterprise = service.get_enterprise_by_code_id(code_id)
    if not enterprise:
        raise HTTPException(status_code=404, detail="Code or enterprise not found")
    return enterprise

@router.delete("/codes/{code_id}", tags=["codes"])
def delete_code(code_id: int, db: Session = Depends(get_db)):
    """
    Eliminar un código.

    - **code_id**: ID del código a eliminar.
    """
    service = EnterpriseService(db)
    code = service.delete_code(code_id)
    if not code:
        raise HTTPException(status_code=404, detail="Code not found")
    return {"message": "Code deleted"}