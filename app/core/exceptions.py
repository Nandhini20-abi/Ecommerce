from fastapi import HTTPException, status

class CommerceXCoreException(HTTPException):
    def __init__(self, status_code: int, detail: str):
        super().__init__(status_code=status_code, detail=detail)

class EntityNotFoundException(CommerceXCoreException):
    def __init__(self, entity_name: str, identifier: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Target configuration {entity_name} identified by ({identifier}) could not be resolved."
        )

class AuthenticationFailureException(CommerceXCoreException):
    def __init__(self, custom_message: str = "Authentication validation challenge failed."):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=custom_message
        )
