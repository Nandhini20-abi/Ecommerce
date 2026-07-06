from sqlalchemy.orm import Session

from app.domain.models import DBUser
from app.repositories.base import IdentityInfrastructureRepository


class UserRepository(IdentityInfrastructureRepository[DBUser]):
    def __init__(self, db: Session):
        super().__init__(DBUser, db)

    def fetch_by_email(self, email: str):
        return (
            self.db_session.query(DBUser)
            .filter(DBUser.email == email)
            .first()
        )
    
