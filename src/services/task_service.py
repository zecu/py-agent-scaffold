"""
Servicios de negocio para Task (src/services/task_service.py)
Lógica de negocio separada de endpoints
"""

from sqlalchemy.orm import Session
from typing import Optional, List
import json

from src.crud import task_crud, agent_crud
from src.models import Task, Agent
from src.schemas.task import TaskCreate, TaskUpdate
from src.core.logging import get_logger

logger = get_logger(__name__)


class TaskService:
    """
    Servicio de negocio para Task.
    Encapsula la lógica de negocio de tareas.
    
    Ejemplos:
        ```python
        service = TaskService()
        
        # Crear tarea
        task = service.create_task(db, task_data)
        
        # Cambiar estado
        service.mark_as_running(db, task_id)
        service.mark_as_completed(db, task_id, result)
        
        # Listar por agente
        tasks = service.get_agent_tasks(db, agent_id)
        ```
    """
    
    def create_task(self, db: Session, task_in: TaskCreate) -> Task:
        """
        Crear una nueva tarea con validaciones.
        
        Args:
            db: Sesión de base de datos
            task_in: Datos de la tarea
        
        Returns:
            Tarea creada
        
        Raises:
            ValueError: Si el agente no existe
        """
        # Validar que el agente existe
        agent = agent_crud.get(db, id=task_in.agent_id)
        if not agent:
            raise ValueError(f"Agent {task_in.agent_id} not found")
        
        logger.info(f"Creating task for agent {task_in.agent_id}: {task_in.title}")
        task = task_crud.create(db, obj_in=task_in)
        logger.info(f"Task created: {task.id}")
        return task
    
    def get_task(self, db: Session, task_id: int) -> Optional[Task]:
        """
        Obtener una tarea.
        
        Args:
            db: Sesión de base de datos
            task_id: ID de la tarea
        
        Returns:
            Tarea o None
        """
        return task_crud.get(db, id=task_id)
    
    def get_agent_tasks(
        self, db: Session, agent_id: int, skip: int = 0, limit: int = 100
    ) -> List[Task]:
        """
        Obtener tareas de un agente.
        
        Args:
            db: Sesión de base de datos
            agent_id: ID del agente
            skip: Registros a saltar
            limit: Límite de registros
        
        Returns:
            Lista de tareas
        """
        return task_crud.get_by_agent(db, agent_id=agent_id, skip=skip, limit=limit)
    
    def get_pending_tasks(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> List[Task]:
        """
        Obtener tareas pendientes.
        
        Args:
            db: Sesión de base de datos
            skip: Registros a saltar
            limit: Límite de registros
        
        Returns:
            Lista de tareas pendientes
        """
        return task_crud.get_by_status(db, status="pending", skip=skip, limit=limit)
    
    def get_running_tasks(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> List[Task]:
        """
        Obtener tareas en ejecución.
        
        Args:
            db: Sesión de base de datos
            skip: Registros a saltar
            limit: Límite de registros
        
        Returns:
            Lista de tareas en ejecución
        """
        return task_crud.get_by_status(db, status="running", skip=skip, limit=limit)
    
    def list_tasks(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> List[Task]:
        """
        Listar tareas con paginación.
        
        Args:
            db: Sesión de base de datos
            skip: Registros a saltar
            limit: Límite de registros
        
        Returns:
            Lista de tareas
        """
        return task_crud.get_multi(db, skip=skip, limit=limit)
    
    def update_task(
        self, db: Session, task_id: int, task_in: TaskUpdate
    ) -> Optional[Task]:
        """
        Actualizar una tarea.
        
        Args:
            db: Sesión de base de datos
            task_id: ID de la tarea
            task_in: Datos a actualizar
        
        Returns:
            Tarea actualizada o None
        """
        task = task_crud.get(db, id=task_id)
        if not task:
            logger.warning(f"Task not found: {task_id}")
            return None
        
        logger.info(f"Updating task: {task_id}")
        task = task_crud.update(db, db_obj=task, obj_in=task_in)
        logger.info(f"Task updated: {task_id}")
        return task
    
    def delete_task(self, db: Session, task_id: int) -> Optional[Task]:
        """
        Eliminar una tarea.
        
        Args:
            db: Sesión de base de datos
            task_id: ID de la tarea
        
        Returns:
            Tarea eliminada o None
        """
        logger.info(f"Deleting task: {task_id}")
        task = task_crud.delete(db, id=task_id)
        if task:
            logger.info(f"Task deleted: {task_id}")
        return task
    
    def mark_as_running(self, db: Session, task_id: int) -> Optional[Task]:
        """
        Marcar una tarea como en ejecución.
        
        Args:
            db: Sesión de base de datos
            task_id: ID de la tarea
        
        Returns:
            Tarea actualizada o None
        """
        task = task_crud.get(db, id=task_id)
        if not task:
            return None
        
        update_data = TaskUpdate(status="running")
        task = task_crud.update(db, db_obj=task, obj_in=update_data)
        logger.info(f"Task marked as running: {task_id}")
        return task
    
    def mark_as_completed(
        self, db: Session, task_id: int, result: Optional[str] = None
    ) -> Optional[Task]:
        """
        Marcar una tarea como completada.
        
        Args:
            db: Sesión de base de datos
            task_id: ID de la tarea
            result: Resultado de la tarea (opcional)
        
        Returns:
            Tarea actualizada o None
        """
        task = task_crud.get(db, id=task_id)
        if not task:
            return None
        
        update_data = TaskUpdate(status="completed", result=result)
        task = task_crud.update(db, db_obj=task, obj_in=update_data)
        logger.info(f"Task marked as completed: {task_id}")
        return task
    
    def mark_as_failed(
        self, db: Session, task_id: int, error: str
    ) -> Optional[Task]:
        """
        Marcar una tarea como fallida.
        
        Args:
            db: Sesión de base de datos
            task_id: ID de la tarea
            error: Mensaje de error
        
        Returns:
            Tarea actualizada o None
        """
        task = task_crud.get(db, id=task_id)
        if not task:
            return None
        
        update_data = TaskUpdate(status="failed", result=error)
        task = task_crud.update(db, db_obj=task, obj_in=update_data)
        logger.error(f"Task marked as failed: {task_id} - {error}")
        return task
    
    def get_high_priority_tasks(
        self, db: Session, min_priority: int = 7
    ) -> List[Task]:
        """
        Obtener tareas de alta prioridad.
        
        Args:
            db: Sesión de base de datos
            min_priority: Prioridad mínima (por defecto 7)
        
        Returns:
            Lista de tareas de alta prioridad
        """
        pending = task_crud.get_by_status(db, status="pending")
        return [t for t in pending if t.priority >= min_priority]


# Instancia global del servicio
task_service = TaskService()
