from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db_session

from app.domain.schemas import (
    BrandCreate,
    BrandUpdate,
    BrandProfile
)

from app.repositories.brand_repository import BrandRepository
from app.services.brand_service import BrandService

brand_router = APIRouter(
    prefix="/brands",
    tags=["Brand Management"]
)

@brand_router.get("", response_model=list[BrandProfile])
def get_brands(
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db_session),
):

    repository = BrandRepository(db)
    service = BrandService(repository)

    return service.get_all(offset, limit)

@brand_router.get("/{brand_id}", response_model=BrandProfile)
def get_brand(
    brand_id: UUID,
    db: Session = Depends(get_db_session),
):

    repository = BrandRepository(db)
    service = BrandService(repository)

    brand = service.get_by_id(brand_id)

    if not brand:
        raise HTTPException(
            status_code=404,
            detail="Brand not found"
        )

    return brand

@brand_router.post("", response_model=BrandProfile)
def create_brand(
    payload: BrandCreate,
    db: Session = Depends(get_db_session),
):

    repository = BrandRepository(db)
    service = BrandService(repository)

    try:
        return service.create(payload)

    except ValueError as ex:
        raise HTTPException(
            status_code=400,
            detail=str(ex)
        )
    
@brand_router.put("/{brand_id}", response_model=BrandProfile)
def update_brand(
    brand_id: UUID,
    payload: BrandUpdate,
    db: Session = Depends(get_db_session),
):

    repository = BrandRepository(db)
    service = BrandService(repository)

    brand = service.get_by_id(brand_id)

    if not brand:
        raise HTTPException(
            status_code=404,
            detail="Brand not found"
        )

    return service.update(brand, payload)

@brand_router.delete("/{brand_id}")
def delete_brand(
    brand_id: UUID,
    db: Session = Depends(get_db_session),
):

    repository = BrandRepository(db)
    service = BrandService(repository)

    brand = service.get_by_id(brand_id)

    if not brand:
        raise HTTPException(
            status_code=404,
            detail="Brand not found"
        )

    service.delete(brand)

    return {
        "message": "Brand deleted successfully"
    }