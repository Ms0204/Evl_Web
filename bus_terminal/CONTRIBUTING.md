# CONTRIBUTING.md

## 📋 Guía de Contribución

¡Gracias por tu interés en contribuir a Terminal de Buses! Este documento proporciona pautas y directrices para contribuir al proyecto.

## 🚀 Cómo Empezar

### 1. Fork y Clonar
```bash
# Fork el repositorio en GitHub
# Clonar tu fork
git clone https://github.com/tu-usuario/bus-terminal.git
cd bus-terminal

# Agregar upstream
git remote add upstream https://github.com/original/bus-terminal.git
```

### 2. Configurar tu Entorno
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Crear una Rama
```bash
git checkout -b feature/tu-feature-name
# o
git checkout -b bugfix/tu-bug-fix
```

## 📝 Proceso de Contribución

### Antes de empezar
- Revisa los [issues abiertos](../../issues)
- Si tu cambio es grande, abre un issue primero para discutir

### Hacer cambios
1. **Código limpio**: Sigue las convenciones de código del proyecto
2. **Comentarios**: Añade docstrings en funciones complejas
3. **Tests**: Incluye tests para nuevas funcionalidades
4. **Migrations**: Crea migrations para cambios en modelos

### Estilo de código

#### Python (PEP 8)
```python
# Nombre de funciones y variables: snake_case
def get_bus_list():
    pass

# Nombre de clases: PascalCase
class BusManager:
    pass

# Constantes: UPPER_SNAKE_CASE
MAX_BUSES = 100
```

#### HTML/CSS
```html
<!-- Usa clases con guiones -->
<div class="stat-card stat-blue">
</div>
```

```css
/* Organiza propiedades alfabéticamente dentro de las reglas */
.card {
    background: white;
    border: 1px solid #ccc;
    border-radius: 8px;
}
```

#### JavaScript
```javascript
// Usa camelCase para variables y funciones
const getBusInfo = () => {
    const busData = {};
    return busData;
};
```

## 🧪 Testing

### Ejecutar tests
```bash
python manage.py test
```

### Crear tests
```python
from django.test import TestCase
from .models import Bus

class BusModelTest(TestCase):
    def setUp(self):
        Bus.objects.create(placa='ABC123', tipo='bus', capacidad_pasajeros=50)
    
    def test_bus_creation(self):
        bus = Bus.objects.get(placa='ABC123')
        self.assertEqual(bus.capacidad_pasajeros, 50)
```

## 📋 Checklist antes de hacer Push

- [ ] Código sigue las convenciones del proyecto
- [ ] Todos los tests pasan
- [ ] No hay print() o console.log() de debug
- [ ] Documentación está actualizada
- [ ] Mensaje de commit es claro y descriptivo
- [ ] No hay archivos no relacionados en el commit

## 💾 Git Workflow

### Commit messages
```bash
# Formato: <tipo>: <descripción>
# Tipos: feat, fix, docs, style, refactor, test, chore

git commit -m "feat: agregar búsqueda de buses por placa"
git commit -m "fix: corregir error en cálculo de tarifa"
git commit -m "docs: actualizar README con instrucciones de deploy"
```

### Antes de hacer Push
```bash
# Actualizar con cambios upstream
git fetch upstream
git rebase upstream/main

# Hacer push
git push origin feature/tu-feature-name
```

## 📤 Pull Request

### Template
```markdown
## Descripción
Breve descripción de los cambios

## Tipo de Cambio
- [ ] Bug fix
- [ ] Nueva feature
- [ ] Breaking change
- [ ] Actualización de documentación

## Cambios Principales
- Cambio 1
- Cambio 2
- Cambio 3

## Testing
Describe cómo testeaste tus cambios

## Screenshots
Incluir si es aplicable

## Checklist
- [ ] Mi código sigue el estilo del proyecto
- [ ] He actualizado la documentación
- [ ] He agregado tests para mis cambios
- [ ] Todos los tests pasan
- [ ] No hay warnings nuevos
```

## 🐛 Reportar Bugs

### Información necesaria
1. Descripción clara del bug
2. Pasos para reproducir
3. Comportamiento esperado vs actual
4. Screenshots/videos si es relevante
5. Tu entorno (OS, Python version, Django version)

### Ejemplo
```markdown
**Bug Description**
Los buses no se cargan en el dashboard

**Steps to Reproduce**
1. Ir a http://localhost:8000
2. Ver que no aparecen los buses

**Expected**
Debería mostrar todos los buses registrados

**Actual**
Se ve una pantalla en blanco

**Environment**
- OS: Windows 10
- Python: 3.11
- Django: 4.2
```

## 🎯 Guía de Revisión

### Lo que evaluaremos
- ✅ Código limpio y mantenible
- ✅ Sigue convenciones del proyecto
- ✅ Tests adecuados
- ✅ Documentación clara
- ✅ No introduce breaking changes

### Feedback constructivo
Todos somos aprendices. Los comentarios son para mejorar, no para criticar.

## 📚 Recursos

- [Django Documentation](https://docs.djangoproject.com/)
- [PEP 8 Style Guide](https://www.python.org/dev/peps/pep-0008/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)
- [Git Workflow Guide](https://guides.github.com/)

## 🙏 Código de Conducta

Por favor lee nuestro [Código de Conducta](CODE_OF_CONDUCT.md).

---

¡Gracias por contribuir a hacer Terminal de Buses mejor! 🚌
