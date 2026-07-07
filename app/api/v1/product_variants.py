from uuid import UUID
from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db_session

from app.domain.schemas import (
    ProductVariantCreate,
    ProductVariantUpdate,
    ProductVariantProfile
)

from app.repositories.product_repository import ProductRepository
from app.repositories.product_variant_repository import ProductVariantRepository
from app.services.product_variant_service import ProductVariantService


variant_router = APIRouter(
    prefix="/product-variants",
    tags=["Product Variant Management"]
)


@variant_router.get("", response_model=List[ProductVariantProfile])
def get_variants(
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db_session)
):

    variant_repository = ProductVariantRepository(db)
    product_repository = ProductRepository(db)

    service = ProductVariantService(
        variant_repository,
        product_repository
    )

    return service.get_all(offset, limit)

@variant_router.get("/{variant_id}", response_model=ProductVariantProfile)
def get_variant(
    variant_id: UUID,
    db: Session = Depends(get_db_session)
):

    variant_repository = ProductVariantRepository(db)
    product_repository = ProductRepository(db)

    service = ProductVariantService(
        variant_repository,
        product_repository
    )

    variant = service.get_by_id(variant_id)

    if not variant:
        raise HTTPException(
            status_code=404,
            detail="Variant not found"
        )

    return variant

@variant_router.post("", response_model=ProductVariantProfile)
def create_variant(
    payload: ProductVariantCreate,
    db: Session = Depends(get_db_session)
):

    variant_repository = ProductVariantRepository(db)
    product_repository = ProductRepository(db)

    service = ProductVariantService(
        variant_repository,
        product_repository
    )

    try:
        return service.create(payload)

    except ValueError as ex:
        raise HTTPException(
            status_code=409,
            detail=str(ex)
        )
    
@variant_router.put("/{variant_id}", response_model=ProductVariantProfile)
def update_variant(
    variant_id: UUID,
    payload: ProductVariantUpdate,
    db: Session = Depends(get_db_session)
):

    variant_repository = ProductVariantRepository(db)
    product_repository = ProductRepository(db)

    service = ProductVariantService(
        variant_repository,
        product_repository
    )

    variant = service.get_by_id(variant_id)

    if not variant:
        raise HTTPException(
            status_code=404,
            detail="Variant not found"
        )

    return service.update(variant, payload)

@variant_router.delete("/{variant_id}")
def delete_variant(
    variant_id: UUID,
    db: Session = Depends(get_db_session)
):

    variant_repository = ProductVariantRepository(db)
    product_repository = ProductRepository(db)

    service = ProductVariantService(
        variant_repository,
        product_repository
    )

    variant = service.get_by_id(variant_id)

    if not variant:
        raise HTTPException(
            status_code=404,
            detail="Variant not found"
        )

    service.delete(variant)

    return {
        "message": "Variant deleted successfully"
    }




