from typing import Generic, TypeVar, Type, Optional, List
from uuid import UUID

from sqlalchemy.orm import Session

from app.database import Base

T = TypeVar("T", bound=Base)


class IdentityInfrastructureRepository(Generic[T]):

    def __init__(self, schema_model: Type[T], db_session: Session):
        self.schema_model = schema_model
        self.db_session = db_session

    def fetch_by_id(self, entity_id: UUID) -> Optional[T]:
        return (
            self.db_session.query(self.schema_model)
            .filter(self.schema_model.id == entity_id)
            .first()
        )

    def fetch_all(self, offset: int = 0, limit: int = 100) -> List[T]:
        return (
            self.db_session.query(self.schema_model)
            .offset(offset)
            .limit(limit)
            .all()
        )

    def persist(self, entity_instance: T) -> T:
        self.db_session.add(entity_instance)
        self.db_session.commit()
        self.db_session.refresh(entity_instance)
        return entity_instance

    def update(self) -> None:
        self.db_session.commit()

    def drop(self, entity_instance: T) -> None:
        self.db_session.delete(entity_instance)
        self.db_session.commit()