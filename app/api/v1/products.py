from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List,Optional
from app.database import get_db_session
from app.domain.models import DBProduct
from app.domain.schemas import ProductProfile

product_router = APIRouter(prefix="/products", tags=["Inventory Subsystem Engine"])

@product_router.get("", response_model=List[ProductProfile])
def query_catalog(
    search: Optional[str] = Query(None),
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db_session)
):
    query_chain = db.query(DBProduct).filter(DBProduct.is_published == True)
    if search:
        query_chain = query_chain.filter(DBProduct.name.ilike(f"%{search}%") | DBProduct.description.ilike(f"%{search}%"))
    return query_chain.offset(offset).limit(limit).all()
