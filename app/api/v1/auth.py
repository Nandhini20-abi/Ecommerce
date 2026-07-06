from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from app.database import get_db_session
from app.domain.models import DBUser
from app.domain.schemas import UserEnrollmentRequest, UserProfilePayload, TokenPackage
from app.core.security import calculate_password_hash, verify_password_hash, issue_access_token, parse_access_token
from app.core.exceptions import AuthenticationFailureException
from datetime import timedelta


auth_router = APIRouter(prefix="/auth", tags=["Core Authentication Engine"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/auth/token")

@auth_router.post("/register", response_model=UserProfilePayload, status_code=status.HTTP_201_CREATED)
def enroll_user(payload: UserEnrollmentRequest, db: Session = Depends(get_db_session)):
    existing = db.query(DBUser).filter(DBUser.email == payload.email).first()
    if existing:
        raise AuthenticationFailureException("An account is already linked to this email address.")
    
    new_user = DBUser(
        email=payload.email,
        password_hash=calculate_password_hash(payload.password),
        first_name=payload.first_name,
        last_name=payload.last_name,
        is_active=True
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@auth_router.post("/token", response_model=TokenPackage)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db_session)):
    user = db.query(DBUser).filter(DBUser.email == form_data.username).first()
    if not user or not verify_password_hash(form_data.password, user.password_hash):
        raise AuthenticationFailureException("Invalid account username or password combination.")
    
    identity_context = {"sub": str(user.id), "email": user.email}
    return TokenPackage(
        access_token=issue_access_token(identity_context),
        refresh_token=issue_access_token(identity_context, lifetime=timedelta(days=7)),
        token_type="Bearer"
    )

def extract_authenticated_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db_session)) -> DBUser:
    token_claims = parse_access_token(token)
    user_id = token_claims.get("sub")
    user = db.query(DBUser).filter(DBUser.id == user_id).first()
    if not user:
        raise AuthenticationFailureException("Token context targets an invalid system identity.")
    return user

