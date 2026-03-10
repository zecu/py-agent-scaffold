"""
Modelos ORM de SQLAlchemy (src/models.py)
Definen la estructura de la base de datos
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, ForeignKey
from sqlalchemy.sql import func
from src.core.database import Base


class BaseModel(Base):
    """
    Modelo base abstracto con campos comunes a todas las tablas.
    
    Campos automáticos:
    - id: Clave primaria
    - created_at: Timestamp de creación
    - updated_at: Timestamp de última actualización
    """
    __abstract__ = True
    
    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )


class Agent(BaseModel):
    """
    Modelo para un agente IA.
    
    Ejemplo de uso:
        agent = Agent(
            name="Mi Agente",
            description="Un agente que hace X",
            status="active",
            is_active=True
        )
        db.add(agent)
        db.commit()
    """
    __tablename__ = "agents"
    
    name = Column(String(255), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    status = Column(String(50), default="inactive", nullable=False)  # active, inactive, error
    config = Column(Text, nullable=True)  # JSON stringificado con configuración
    is_active = Column(Boolean, default=False, nullable=False)
    
    def __repr__(self):
        return f"<Agent(id={self.id}, name='{self.name}', status='{self.status}')>"


class AgentLog(BaseModel):
    """
    Modelo para registrar eventos/logs de los agentes.
    
    Ejemplo de uso:
        log = AgentLog(
            agent_id=1,
            event_type="execution",
            message="Agent executed successfully",
            level="INFO"
        )
        db.add(log)
        db.commit()
    """
    __tablename__ = "agent_logs"
    
    agent_id = Column(Integer, nullable=False, index=True)
    event_type = Column(String(100), nullable=False)  # execution, error, warning, etc.
    message = Column(Text, nullable=True)
    level = Column(String(20), default="INFO", nullable=False)  # DEBUG, INFO, WARNING, ERROR
    metadata = Column(Text, nullable=True)  # JSON stringificado con datos adicionales
    
    def __repr__(self):
        return f"<AgentLog(id={self.id}, agent_id={self.agent_id}, type='{self.event_type}')>"


class Task(BaseModel):
    """
    Modelo para tareas/trabajos de agentes.
    """
    __tablename__ = "tasks"
    
    agent_id = Column(Integer, nullable=False, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String(50), default="pending", nullable=False)  # pending, running, completed, failed
    priority = Column(Integer, default=0, nullable=False)  # 0-10
    result = Column(Text, nullable=True)  # Resultado en JSON
    
    def __repr__(self):
        return f"<Task(id={self.id}, title='{self.title}', status='{self.status}')>"

