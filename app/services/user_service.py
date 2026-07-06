from app.repositories.user_repository import UserRepository
from app.domain.models import DBUser
from app.domain.schemas import UserEnrollmentRequest
from app.core.security import calculate_password_hash
from app.core.exceptions import AuthenticationFailureException


class UserService:

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def register_user(self, payload: UserEnrollmentRequest) -> DBUser:

        existing = self.user_repository.fetch_by_email(payload.email)

        if existing:
            raise AuthenticationFailureException(
                "An account is already linked to this email address."
            )

        user = DBUser(
            email=payload.email,
            password_hash=calculate_password_hash(payload.password),
            first_name=payload.first_name,
            last_name=payload.last_name,
            is_active=True,
        )

        return self.user_repository.persist(user)