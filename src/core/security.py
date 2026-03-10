"""
Autenticación JWT (src/core/security.py)
Manejo de tokens JWT y autenticación
"""

from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials

from src.core.config import get_settings
from src.core.logging import get_logger

logger = get_logger(__name__)

# Contexto para hash de passwords
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Esquema de seguridad HTTP Bearer
security = HTTPBearer(auto_error=False)

settings = get_settings()


def hash_password(password: str) -> str:
    """
    Hashea una contraseña.
    
    Args:
        password: Contraseña en texto plano
    
    Returns:
        Hash bcrypt de la contraseña
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifica una contraseña contra su hash.
    
    Args:
        plain_password: Contraseña en texto plano
        hashed_password: Hash bcrypt
    
    Returns:
        True si coincide, False si no
    """
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Crea un token JWT de acceso.
    
    Args:
        data: Datos a incluir en el token
        expires_delta: Duración del token (default: JWT_EXPIRATION_HOURS)
    
    Returns:
        Token JWT codificado
    
    Ejemplos:
        token = create_access_token({"sub": "user123"})
        token = create_access_token(
            {"sub": "user123"}, 
            expires_delta=timedelta(hours=12)
        )
    """
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            hours=settings.JWT_EXPIRATION_HOURS
        )
    
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )
    
    return encoded_jwt


def create_refresh_token(data: dict) -> str:
    """
    Crea un token JWT de refresco.
    
    Args:
        data: Datos a incluir en el token
    
    Returns:
        Token JWT de refresco
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(
        days=settings.JWT_REFRESH_EXPIRATION_DAYS
    )
    to_encode.update({"exp": expire, "type": "refresh"})
    
    encoded_jwt = jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )
    
    return encoded_jwt


def verify_token(token: str) -> Optional[dict]:
    """
    Verifica y decodifica un token JWT.
    
    Args:
        token: Token JWT a verificar
    
    Returns:
        Payload del token o None si es inválido
    """
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM],
        )
        return payload
    except JWTError as e:
        logger.warning(f"Token inválido: {str(e)}")
        return None


async def get_current_user(
    credentials: Optional[HTTPAuthCredentials] = Depends(security),
) -> Optional[dict]:
    """
    Dependencia para obtener el usuario actual del token JWT.
    
    Si JWT_ENABLED=False, devuelve None (sin autenticación).
    Si JWT_ENABLED=True, valida el token del header Authorization.
    
    Args:
        credentials: Credenciales HTTP Bearer
    
    Returns:
        Payload del token (incluye "sub" con ID del usuario)
    
    Raises:
        HTTPException: Si el token es inválido o falta
    
    Ejemplos:
        @router.get("/profile")
        async def get_profile(user = Depends(get_current_user)):
            return {"user_id": user["sub"]}
    """
    # Si JWT no está habilitado, pasar sin autenticación
    if not settings.JWT_ENABLED:
        return None
    
    # Si JWT está habilitado, requerir token
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing authorization credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token = credentials.credentials
    payload = verify_token(token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_id: str = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return payload


async def get_current_user_optional(
    credentials: Optional[HTTPAuthCredentials] = Depends(security),
) -> Optional[dict]:
    """
    Dependencia para obtener el usuario actual de forma opcional.
    No falla si falta el token.
    
    Args:
        credentials: Credenciales HTTP Bearer
    
    Returns:
        Payload del token o None
    """
    if credentials is None:
        return None
    
    token = credentials.credentials
    payload = verify_token(token)
    
    return payload


def require_jwt() -> Optional[dict]:
    """
    Dependencia que siempre requiere JWT, sin importar configuración.
    Útil para endpoints que siempre deben estar protegidos.
    
    Returns:
        Payload del token
    
    Raises:
        HTTPException: Si el token es inválido
    """
    async def _require_jwt(
        credentials: Optional[HTTPAuthCredentials] = Depends(security),
    ) -> dict:
        if credentials is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Missing authorization credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        token = credentials.credentials
        payload = verify_token(token)
        
        if payload is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        return payload
    
    return _require_jwt()
