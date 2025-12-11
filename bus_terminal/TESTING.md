# 🧪 Guía de Testing - Terminal de Buses

## Ejecutar Tests

### Tests básicos
```bash
# Ejecutar todos los tests
python manage.py test

# Ejecutar tests de la app buses
python manage.py test buses

# Ejecutar un test específico
python manage.py test buses.tests.TerminalModelTest

# Ejecutar con verbosidad
python manage.py test buses -v 2

# Ejecutar con failfast (parar en primer error)
python manage.py test buses --failfast
```

---

## Tests Incluidos

### 1. TerminalModelTest
```python
# Pruebas para el modelo Terminal
- test_terminal_creation() ✅
- test_terminal_str() ✅
```

### 2. BusModelTest
```python
# Pruebas para el modelo Bus
- test_bus_creation() ✅
- test_bus_str() ✅
- test_bus_placa_unique() ✅
```

### 3. RutaModelTest
```python
# Pruebas para el modelo Ruta
- test_ruta_creation() ✅
- test_ruta_str() ✅
```

### 4. ConductorModelTest
```python
# Pruebas para el modelo Conductor
- test_conductor_creation() ✅
- test_conductor_nombre_completo() ✅
- test_conductor_str() ✅
```

### 5. ViajeModelTest
```python
# Pruebas para el modelo Viaje
- test_viaje_creation() ✅
- test_viaje_str() ✅
```

---

## Tests de Cobertura

### Instalar coverage
```bash
pip install coverage
```

### Ejecutar con cobertura
```bash
coverage run --source='buses' manage.py test buses
coverage report
coverage html  # Genera reporte HTML en htmlcov/
```

---

## Crear Nuevos Tests

### Estructura básica
```python
from django.test import TestCase
from buses.models import YourModel

class YourModelTest(TestCase):
    def setUp(self):
        # Preparar datos de prueba
        self.object = YourModel.objects.create(field='value')
    
    def test_creation(self):
        # Prueba básica de creación
        self.assertEqual(self.object.field, 'value')
    
    def test_string_representation(self):
        # Prueba del __str__
        self.assertEqual(str(self.object), 'expected string')
```

---

## Tests de Vistas

```python
from django.test import Client, TestCase
from django.urls import reverse
from buses.models import Bus

class BusViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.bus = Bus.objects.create(
            placa='TEST001',
            tipo='bus',
            capacidad_pasajeros=50,
            marca='Test',
            modelo='Model',
            anio_fabricacion=2020
        )
    
    def test_bus_list_view(self):
        response = self.client.get(reverse('buses:bus_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'TEST001')
```

---

## Tests de Formularios

```python
from django.test import TestCase
from buses.forms import BusForm

class BusFormTest(TestCase):
    def test_valid_form(self):
        form_data = {
            'placa': 'FORM001',
            'tipo': 'bus',
            'capacidad_pasajeros': 50,
            'marca': 'Test',
            'modelo': 'Model',
            'anio_fabricacion': 2020,
            'estado': 'disponible',
        }
        form = BusForm(data=form_data)
        self.assertTrue(form.is_valid())
```

---

## Tests de Base de Datos

```python
from django.test import TestCase
from buses.models import Bus

class BusDatabaseTest(TestCase):
    def test_placa_unique(self):
        # Primera creación debe funcionar
        Bus.objects.create(
            placa='UNIQUE001',
            tipo='bus',
            capacidad_pasajeros=50,
            marca='Test',
            modelo='Model',
            anio_fabricacion=2020
        )
        
        # Segunda creación con misma placa debe fallar
        with self.assertRaises(Exception):
            Bus.objects.create(
                placa='UNIQUE001',
                tipo='bus',
                capacidad_pasajeros=50,
                marca='Test',
                modelo='Model',
                anio_fabricacion=2020
            )
```

---

## Mejores Prácticas

### 1. Usa setUp() para datos comunes
```python
def setUp(self):
    self.terminal = Terminal.objects.create(...)
    self.bus = Bus.objects.create(...)
```

### 2. Prueba una cosa por test
```python
# ✅ BIEN
def test_bus_creation(self):
    self.assertEqual(self.bus.placa, 'BOG001')

# ❌ MAL
def test_everything(self):
    self.assertEqual(self.bus.placa, 'BOG001')
    self.assertEqual(self.bus.tipo, 'bus')
    # ... muchas pruebas en uno
```

### 3. Usa nombres descriptivos
```python
# ✅ BIEN
def test_bus_placa_must_be_unique(self):
    pass

# ❌ MAL
def test_bus(self):
    pass
```

### 4. Prueba casos edge
```python
def test_zero_capacity(self):
    with self.assertRaises(ValidationError):
        Bus.objects.create(..., capacidad_pasajeros=0)
```

---

## Troubleshooting

### Error: "No such table"
```bash
# Ejecutar migraciones
python manage.py migrate
```

### Error: "Database is locked"
```bash
# Reiniciar el servidor Django
# (Es un problema común con SQLite en tests)
```

### Error: Import Error
```bash
# Verificar que estés en la carpeta correcta
cd bus_terminal

# Verificar que el ambiente virtual esté activado
```

---

## Comandos Útiles

```bash
# Tests detallados
python manage.py test buses -v 2

# Parar en primer fallo
python manage.py test buses --failfast

# Tests en paralelo (más rápido)
python manage.py test buses --parallel

# Solo reportes
python manage.py test buses --no-header

# Con timestamps
python manage.py test buses --debug-mode
```

---

## Integración Continua (Opcional)

### GitHub Actions
Crear `.github/workflows/tests.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.11
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        python manage.py test
```

---

## Cobertura de Tests

Objetivo: > 80% de cobertura

```bash
coverage run --source='buses' manage.py test buses
coverage report --fail-under=80
```

---

## Conclusión

**✅ Con estos tests aseguras:**
- Que tu código funciona
- Que cambios futuros no rompan nada
- Que el código es de calidad
- Confianza al refactorizar

**¡Mantén tus tests actualizados! 🧪**
