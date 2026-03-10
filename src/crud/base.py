"""
CRUD genérico base (src/crud/base.py)
Clase base para operaciones CRUD estándar
"""

from typing import Generic, TypeVar, Optional, List, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from sqlalchemy.ext.declarative import DeclarativeMeta

# Tipos genéricos
ModelType = TypeVar("ModelType", bound=DeclarativeMeta)
CreateSchemaType = TypeVar("CreateSchemaType")
UpdateSchemaType = TypeVar("UpdateSchemaType")


class CRUDBase(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    """
    Clase base genérica para operaciones CRUD.
    
    Proporciona métodos estándar para:
    - Crear (create)
    - Leer (get, get_multi)
    - Actualizar (update)
    - Eliminar (delete)
    
    Args:
        model: Modelo SQLAlchemy para las operaciones
    
    Ejemplo:
        ```python
        class AgentCRUD(CRUDBase[Agent, AgentCreate, AgentUpdate]):
            pass
        
        agent_crud = AgentCRUD(Agent)
        new_agent = agent_crud.create(db, obj_in=AgentCreate(...))
        agent = agent_crud.get(db, id=1)
        ```
    """
    
    def __init__(self, model: type[ModelType]):
        """
        Inicializar CRUD con un modelo SQLAlchemy.
        
        Args:
            model: Clase del modelo SQLAlchemy
        """
        self.model = model
    
    def create(self, db: Session, *, obj_in: CreateSchemaType) -> ModelType:
        """
        Crear una instancia del modelo.
        
        Args:
            db: Sesión de base de datos
            obj_in: Schema con datos para crear
        
        Returns:
            Instancia del modelo creada
        """
        # Convertir schema Pydantic a dict
        db_obj = self.model(**obj_in.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def get(self, db: Session, id: int) -> Optional[ModelType]:
        """
        Obtener una instancia por ID.
        
        Args:
            db: Sesión de base de datos
            id: ID del registro
        
        Returns:
            Instancia encontrada o None
        """
        return db.query(self.model).filter(self.model.id == id).first()
    
    def get_multi(
        self, db: Session, *, skip: int = 0, limit: int = 100
    ) -> List[ModelType]:
        """
        Obtener múltiples instancias con paginación.
        
        Args:
            db: Sesión de base de datos
            skip: Registros a saltar
            limit: Número máximo de registros a retornar
        
        Returns:
            Lista de instancias
        """
        return db.query(self.model).offset(skip).limit(limit).all()
    
    def update(
        self,
        db: Session,
        *,
        db_obj: ModelType,
        obj_in: UpdateSchemaType | Dict[str, Any],
    ) -> ModelType:
        """
        Actualizar una instancia existente.
        
        Args:
            db: Sesión de base de datos
            db_obj: Instancia actual en base de datos
            obj_in: Schema o dict con datos para actualizar
        
        Returns:
            Instancia actualizada
        """
        # Convertir a dict si es Pydantic schema
        if hasattr(obj_in, "model_dump"):
            update_data = obj_in.model_dump(exclude_unset=True)
        else:
            update_data = obj_in
        
        # Actualizar atributos del objeto
        for field, value in update_data.items():
            if value is not None:
                setattr(db_obj, field, value)
        
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def delete(self, db: Session, *, id: int) -> Optional[ModelType]:
        """
        Eliminar una instancia por ID.
        
        Args:
            db: Sesión de base de datos
            id: ID del registro a eliminar
        
        Returns:
            Instancia eliminada o None si no existe
        """
        obj = db.query(self.model).filter(self.model.id == id).first()
        if obj:
            db.delete(obj)
            db.commit()
        return obj
