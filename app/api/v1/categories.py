from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db_session

from app.domain.schemas import (
    CategoryCreate,
    CategoryUpdate,
    CategoryProfile
)

from app.repositories.category_repository import CategoryRepository
from app.services.category_service import CategoryService

category_router = APIRouter(
    prefix="/categories",
    tags=["Category Management"]
)

@category_router.get("", response_model=list[CategoryProfile])
def get_categories(
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db_session),
):

    repository = CategoryRepository(db)
    service = CategoryService(repository)

    return service.get_all(offset, limit)

@category_router.post("", response_model=CategoryProfile)
def create_category(
    payload: CategoryCreate,
    db: Session = Depends(get_db_session),
):

    repository = CategoryRepository(db)
    service = CategoryService(repository)

    try:
        return service.create(payload)

    except ValueError as ex:
        raise HTTPException(
            status_code=409,
            detail=str(ex)
        )
    
@category_router.put("/{category_id}", response_model=CategoryProfile)
def update_category(
    category_id: UUID,
    payload: CategoryUpdate,
    db: Session = Depends(get_db_session),
):

    repository = CategoryRepository(db)
    service = CategoryService(repository)

    category = service.get_by_id(category_id)

    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    return service.update(category, payload)

@category_router.delete("/{category_id}")
def delete_category(
    category_id: UUID,
    db: Session = Depends(get_db_session),
):

    repository = CategoryRepository(db)
    service = CategoryService(repository)

    category = service.get_by_id(category_id)

    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    service.delete(category)

    return {
        "message": "Category deleted successfully"
    }


