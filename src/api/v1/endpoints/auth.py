"""
Endpoints de Autenticación (src/api/v1/endpoints/auth.py)
Rutas para login y refresh de tokens
"""

from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from src.core.database import get_db
from src.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    verify_token,
)
from src.core.config import get_settings
from src.core.logging import get_logger

logger = get_logger(__name__)
settings = get_settings()

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)


class LoginRequest(BaseModel):
    """Solicitud de login"""
    username: str = Field(..., min_length=1, description="Username")
    password: str = Field(..., min_length=8, description="Contraseña")


class TokenResponse(BaseModel):
    """Respuesta con token"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int = settings.JWT_EXPIRATION_HOURS * 3600


class RefreshTokenRequest(BaseModel):
    """Solicitud de refresh"""
    refresh_token: str


@router.post("/login", response_model=TokenResponse)
async def login(
    request: LoginRequest,
    db: Session = Depends(get_db),
):
    """
    Login y obtener tokens JWT.
    
    En esta versión demo, acepta cualquier username/password.
    En producción, verificar contra base de datos.
    
    Args:
        request: Credenciales (username, password)
        db: Sesión de base de datos
    
    Returns:
        Token de acceso y refresh
    
    Note:
        Si JWT_ENABLED=False en .env, los endpoints no requieren token.
        Si JWT_ENABLED=True, los tokens son necesarios.
    """
    if not settings.JWT_ENABLED:
        logger.warning("JWT login attempted but JWT_ENABLED=False")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Authentication is disabled",
        )
    
    # DEMO: En producción, verificar credenciales en BD
    # Para desarrollo local, aceptar cualquier credencial
    if not request.username or not request.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )
    
    # Crear tokens
    access_token = create_access_token({"sub": request.username})
    refresh_token = create_refresh_token({"sub": request.username})
    
    logger.info(f"User logged in: {request.username}")
    
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
    )


@router.post("/refresh", response_model=TokenResponse)
async def refresh(request: RefreshTokenRequest):
    """
    Refrescar token de acceso usando refresh token.
    
    Args:
        request: Refresh token
    
    Returns:
        Nuevo token de acceso y refresh
    
    Raises:
        HTTPException: Si el refresh token es inválido
    """
    if not settings.JWT_ENABLED:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Authentication is disabled",
        )
    
    payload = verify_token(request.refresh_token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token",
        )
    
    # Crear nuevo access token
    user_id = payload.get("sub")
    access_token = create_access_token({"sub": user_id})
    new_refresh_token = create_refresh_token({"sub": user_id})
    
    logger.info(f"Token refreshed for user: {user_id}")
    
    return TokenResponse(
        access_token=access_token,
        refresh_token=new_refresh_token,
    )


@router.get("/verify")
async def verify():
    """
    Endpoint de prueba para verificar que JWT está funcionando.
    
    Returns:
        Estado de JWT
    """
    return {
        "jwt_enabled": settings.JWT_ENABLED,
        "status": "enabled" if settings.JWT_ENABLED else "disabled",
        "message": "Use /auth/login to get tokens if JWT is enabled",
    }
