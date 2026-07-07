from uuid import UUID
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db_session

from app.domain.schemas import (
    ProductCreate,
    ProductUpdate,
    ProductProfile
)

from app.repositories.product_repository import ProductRepository
from app.services.product_service import ProductService

product_router = APIRouter(
    prefix="/products",
    tags=["Product Management"]
)

@product_router.get("", response_model=List[ProductProfile])
def get_products(
    search: Optional[str] = Query(None),
    brand_id: Optional[UUID] = Query(None),
    category_id: Optional[UUID] = Query(None),
    sort_by: Optional[str] = Query(None),
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db_session),
):

    repository = ProductRepository(db)
    service = ProductService(repository)

    if search:
        return repository.search_products(search)

    if brand_id or category_id:
        return repository.filter_products(
            brand_id,
            category_id,
        )
    if sort_by:
        return repository.sort_products(sort_by)

    return service.get_all(offset, limit)


@product_router.get("/{product_id}", response_model=ProductProfile)
def get_product(
    product_id: UUID,
    db: Session = Depends(get_db_session),
):

    repository = ProductRepository(db)
    service = ProductService(repository)

    product = service.get_by_id(product_id)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product

@product_router.post("", response_model=ProductProfile)
def create_product(
    payload: ProductCreate,
    db: Session = Depends(get_db_session),
):

    repository = ProductRepository(db)
    service = ProductService(repository)

    try:
        return service.create(payload)

    except ValueError as ex:
        raise HTTPException(
            status_code=409,
            detail=str(ex)
        )

@product_router.put("/{product_id}", response_model=ProductProfile)
def update_product(
    product_id: UUID,
    payload: ProductUpdate,
    db: Session = Depends(get_db_session),
):

    repository = ProductRepository(db)
    service = ProductService(repository)

    product = service.get_by_id(product_id)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return service.update(product, payload)

@product_router.delete("/{product_id}")
def delete_product(
    product_id: UUID,
    db: Session = Depends(get_db_session),
):

    repository = ProductRepository(db)
    service = ProductService(repository)

    product = service.get_by_id(product_id)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    service.delete(product)

    return {
        "message": "Product deleted successfully"
    }



