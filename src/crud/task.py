"""
CRUD para Task (src/crud/task.py)
Operaciones de base de datos específicas para tareas
"""

from sqlalchemy.orm import Session
from typing import Optional, List
from src.models import Task
from src.schemas.task import TaskCreate, TaskUpdate
from src.crud.base import CRUDBase


class CRUDTask(CRUDBase[Task, TaskCreate, TaskUpdate]):
    """
    Operaciones CRUD específicas para Task.
    
    Ejemplos:
        ```python
        task_crud = CRUDTask(Task)
        
        # Crear tarea
        new_task = task_crud.create(
            db,
            obj_in=TaskCreate(agent_id=1, title="Procesar datos")
        )
        
        # Obtener tareas de un agente
        agent_tasks = task_crud.get_by_agent(db, agent_id=1)
        
        # Obtener tareas pendientes
        pending = task_crud.get_by_status(db, status="pending")
        ```
    """
    
    def get_by_agent(
        self, db: Session, agent_id: int, skip: int = 0, limit: int = 100
    ) -> List[Task]:
        """
        Obtener tareas de un agente.
        
        Args:
            db: Sesión de base de datos
            agent_id: ID del agente
            skip: Registros a saltar
            limit: Número máximo de registros
        
        Returns:
            Lista de tareas del agente
        """
        return (
            db.query(self.model)
            .filter(self.model.agent_id == agent_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_by_status(
        self, db: Session, status: str, skip: int = 0, limit: int = 100
    ) -> List[Task]:
        """
        Obtener tareas por estado.
        
        Args:
            db: Sesión de base de datos
            status: Estado (pending, running, completed, failed)
            skip: Registros a saltar
            limit: Número máximo de registros
        
        Returns:
            Lista de tareas con ese estado
        """
        return (
            db.query(self.model)
            .filter(self.model.status == status)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_by_agent_and_status(
        self,
        db: Session,
        agent_id: int,
        status: str,
        skip: int = 0,
        limit: int = 100,
    ) -> List[Task]:
        """
        Obtener tareas de un agente con estado específico.
        
        Args:
            db: Sesión de base de datos
            agent_id: ID del agente
            status: Estado de la tarea
            skip: Registros a saltar
            limit: Número máximo de registros
        
        Returns:
            Lista de tareas filtradas
        """
        return (
            db.query(self.model)
            .filter(self.model.agent_id == agent_id, self.model.status == status)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def get_by_priority(
        self, db: Session, priority: int, skip: int = 0, limit: int = 100
    ) -> List[Task]:
        """
        Obtener tareas por prioridad.
        
        Args:
            db: Sesión de base de datos
            priority: Nivel de prioridad
            skip: Registros a saltar
            limit: Número máximo de registros
        
        Returns:
            Lista de tareas con esa prioridad
        """
        return (
            db.query(self.model)
            .filter(self.model.priority == priority)
            .order_by(self.model.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )


# Instancia global
task_crud = CRUDTask(Task)
