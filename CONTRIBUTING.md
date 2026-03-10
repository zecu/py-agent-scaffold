# 🤝 Guía de Contribuciones

Gracias por tu interés en contribuir a **Python Agent Scaffold**. Esta guía te explica cómo participar.

## 📋 Índice

1. [Código de Conducta](#código-de-conducta)
2. [Cómo Empezar](#cómo-empezar)
3. [Proceso de Contribución](#proceso-de-contribución)
4. [Estándares de Código](#estándares-de-código)
5. [Enviando Pull Requests](#enviando-pull-requests)
6. [Reportando Bugs](#reportando-bugs)
7. [Sugerencias de Features](#sugerencias-de-features)

---

## 📜 Código de Conducta

### Nuestro Compromiso

Nos comprometemos a proporcionar un ambiente abierto, aceptante e inclusivo.

### Comportamiento Esperado

- Usa lenguaje inclusivo y respetuoso
- Sé receptivo a críticas constructivas
- Enfócate en lo que es mejor para la comunidad
- Muestra empatía hacia otros miembros

### Comportamiento Inaceptable

- Lenguaje o imágenes sexuales
- Acoso o insultos personales
- Ataques públicos o privados
- Publicar información privada sin consentimiento

---

## 🚀 Cómo Empezar

### 1. Fork el Repositorio

```bash
# En GitHub, haz click en "Fork"
# Luego clona tu fork
git clone https://github.com/TU_USUARIO/py-agent-scaffold.git
cd py-agent-scaffold
```

### 2. Crea una Rama

```bash
git checkout -b feature/nombre-descriptivo
# o
git checkout -b bugfix/nombre-del-bug
```

### 3. Configura tu Entorno

```bash
bash scripts/setup.sh
# o
make setup
```

### 4. Haz tus Cambios

```bash
# Edita los archivos...
# Asegúrate de que todo funciona
make quality
make test
```

---

## 📝 Proceso de Contribución

### Paso 1: Verifica Problema Existente

- Abre una issue primero antes de hacer cambios grandes
- Discute tu enfoque con los maintainers

### Paso 2: Implementa Cambios

```bash
# Buena estructura de commits
git commit -m "feat: descripción corta (50 chars)"
git commit -m "fix: corregir bug importante"
git commit -m "docs: actualizar README"
git commit -m "test: agregar tests para feature X"
```

### Paso 3: Tests

Todos los cambios deben tener tests:

```bash
# Corre tests localmente
make test

# Con coverage
make test-cov

# Asegúrate que el coverage sea > 80%
```

### Paso 4: Calidad de Código

```bash
# Formatea código
make format

# Valida linting
make lint

# Type checking
make type-check

# O todo junto
make quality
```

### Paso 5: Documentación

- Actualiza el README si hay cambios en features
- Agrega docstrings en funciones nuevas
- Actualiza CHANGELOG.md

---

## 🎨 Estándares de Código

### Python

Seguimos **PEP 8** con énfasis en:

#### Nombres

```python
# ✅ Bien
class UserAgent:
    def get_system_status(self) -> str:
        pass

def calculate_agent_power(name: str) -> int:
    pass

# ❌ Evitar
class useragent:
    def GetSystemStatus(self):
        pass

def calcAgentPower(name):
    pass
```

#### Type Hints

```python
# ✅ Bien
def process_data(items: list[str], timeout: int = 30) -> dict[str, Any]:
    pass

# ❌ Evitar
def process_data(items, timeout=30):
    pass
```

#### Docstrings

```python
# ✅ Bien
def calculate_power(name: str, level: int = 1) -> str:
    """
    Calcula el poder de un agente.
    
    Args:
        name: Nombre del agente
        level: Nivel de poder (1-10)
        
    Returns:
        String con el poder calculado
        
    Raises:
        ValueError: Si level no está entre 1-10
    """
    if not 1 <= level <= 10:
        raise ValueError("Level debe estar entre 1-10")
    return f"{name} - Poder: {level * 10}"

# ❌ Evitar
def calculate_power(name, level=1):
    # calcula power
    return f"{name} - {level * 10}"
```

#### Imports

```python
# ✅ Bien - Orden: stdlib, third-party, local
import os
import json
from datetime import datetime

import fastapi
from sqlalchemy import create_engine

from src.config import get_settings
from src.logger import get_logger

# ❌ Evitar
from src.logger import get_logger
import os
from fastapi import FastAPI
import json
```

#### Longitud de Líneas

```python
# Máximo 100 caracteres
line_length = 100

# ✅ Bien
result = process_long_function_name(
    parameter_one="value",
    parameter_two="another_value",
)

# ❌ Evitar (demasiado larga)
result = process_long_function_name(parameter_one="value", parameter_two="another_value")
```

---

## ✅ Enviando Pull Requests

### Título del PR

```
[TYPE] Descripción breve (50 chars)

Tipos:
- feat:  Nueva feature
- fix:   Corrección de bug
- docs:  Cambios de documentación
- test:  Agregar tests
- refactor: Refactorización
- perf:  Mejora de performance
- chore: Cambios de build, CI, etc.
```

### Descripción del PR

```markdown
## Descripción
Explicación clara de los cambios.

## Tipo de Cambio
- [ ] Nueva feature
- [ ] Bug fix
- [ ] Breaking change
- [ ] Documentation update

## Relacionado a Issues
Cierra #123

## Cómo Testear
1. Paso 1
2. Paso 2
3. Verificar resultado

## Checklist
- [ ] Código sigue estándares
- [ ] Tests agregados/actualizados
- [ ] Documentación actualizada
- [ ] Sin breaking changes
- [ ] Todos los tests pasan
```

### Antes de Enviar

```bash
# 1. Actualiza tu rama desde main
git fetch upstream
git rebase upstream/main

# 2. Corre tests
make test

# 3. Verifica calidad
make quality

# 4. Limpia commits
git log origin/main..HEAD --oneline

# 5. Push
git push origin feature/nombre-descriptivo
```

---

## 🐛 Reportando Bugs

### Template

```markdown
## Descripción del Bug
Descripción clara y concisa.

## Para Reproducir
1. Paso 1...
2. Paso 2...
3. Ver error...

## Comportamiento Esperado
Qué debería suceder.

## Comportamiento Actual
Qué sucede realmente.

## Ambiente
- OS: [Windows, macOS, Linux]
- Python: [versión]
- Docker: [sí/no]

## Logs
```
Pega logs relevantes aquí
```

## Screenshots
[Si aplica]
```

### Cómo Reportar

1. Verifica que no existe issue igual
2. Incluye máximo contexto posible
3. Usa código blocks para logs
4. Describe los pasos claramente

---

## 💡 Sugerencias de Features

### Template

```markdown
## Descripción
Explicación clara de la feature.

## Caso de Uso
Por qué es útil.

## Solución Propuesta
Cómo debería funcionar.

## Alternativas
Otras formas de resolver.

## Contexto Adicional
Screenshots, ejemplos, etc.
```

---

## 📚 Recursos Útiles

### Documentación Local

- `README.md` - Visión general
- `GETTING_STARTED.md` - Setup
- `DEPLOYMENT.md` - Deploy
- `IMPROVEMENTS.md` - Cambios realizados

### Herramientas

```bash
# Formateo
black src/ main.py

# Linting
ruff check src/ main.py --fix

# Tests
pytest tests/ -v --cov

# Type checking
mypy src/ main.py
```

### Branching

- `main` - Producción
- `develop` - Desarrollo
- `feature/*` - Features nuevas
- `bugfix/*` - Correcciones
- `docs/*` - Documentación

---

## 🎯 Prioridades de Contribución

### Alta Prioridad
- [ ] Bugs críticos
- [ ] Documentación faltante
- [ ] Tests para features existentes
- [ ] Mejoras de performance

### Media Prioridad
- [ ] Features pequeñas
- [ ] Refactorización
- [ ] Mejoras de UX

### Baja Prioridad
- [ ] Cambios cosméticos
- [ ] Reorganización de código sin funcionalidad

---

## 🏆 Reconocimiento

Reconocemos todas las contribuciones:

- Mención en CONTRIBUTORS.md
- Mención en releases
- Seguidor en Twitter/GitHub

---

## 📞 Contacto

- **Issues**: Para bugs y features
- **Discussions**: Para preguntas
- **Email**: your.email@example.com

---

## 📜 Licencia

Al contribuir, aceptas que tus contribuciones se licencian bajo la licencia MIT.

---

## ✨ Gracias

¡Gracias por contribuir a Python Agent Scaffold! 🚀

Tu contribución ayuda a construir una herramienta mejor para todos.
