# 🚌 Terminal de Buses - Sistema de Control

Un sistema profesional de gestión y control de buses para terminales, desarrollado con **Django** y **Docker**. Interfaz moderna y responsive con Bootstrap 5.

![Django](https://img.shields.io/badge/Django-4.2-green?style=flat-square&logo=django)
![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)
![Docker](https://img.shields.io/badge/Docker-Ready-blue?style=flat-square&logo=docker)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=flat-square&logo=bootstrap)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

## ✨ Características Principales

### 🚌 Gestión de Buses
- Registro completo de buses con información técnica
- Estados: Disponible, Ocupado, Mantenimiento, Fuera de Servicio
- Asignación de conductores
- Seguimiento de kilometraje
- Historial de viajes

### 🛣️ Gestión de Rutas
- Crear y administrar rutas entre terminales
- Información de distancia y duración
- Precios base configurables
- Estados de operación (activa, inactiva, mantenimiento)

### 🧑‍✈️ Gestión de Conductores
- Base de datos de conductores con documentación
- Seguimiento de licencias y vencimientos
- Fotos de identificación
- Historial de viajes asignados

### 📍 Gestión de Terminales
- Registro de terminales por ciudad
- Información de contacto y ubicación
- Capacidad de operación
- Control de activos/inactivos

### 🎫 Control de Viajes
- Programación de viajes
- Estados: Programado, En Curso, Completado, Cancelado
- Registro de pasajeros
- Generación de reportes

### 🔧 Mantenimiento
- Registro de mantenimiento preventivo y correctivo
- Seguimiento de costos
- Historial completo por bus

### 📊 Dashboard
- Estadísticas en tiempo real
- Visualización de estados de buses
- Indicadores clave de operación
- Acciones rápidas

## 🚀 Quick Start

### Prerrequisitos
- Docker y Docker Compose
- Git (opcional)

### Instalación con Docker

```bash
# Clonar el repositorio
git clone https://github.com/tu-usuario/bus-terminal.git
cd bus-terminal

# Crear archivo .env
cp .env.example .env

# Construir e iniciar con Docker Compose
docker-compose up --build

# Crear superusuario (en otra terminal)
docker-compose exec web python manage.py createsuperuser

# Cargar datos de ejemplo (opcional)
docker-compose exec web python manage.py shell < seed.py
```

La aplicación estará disponible en:
- **Dashboard**: http://localhost:8000
- **Admin**: http://localhost:8000/admin

### Instalación Local (sin Docker)

```bash
# Clonar el repositorio
git clone https://github.com/tu-usuario/bus-terminal.git
cd bus-terminal

# Crear ambiente virtual
python -m venv venv

# Activar ambiente virtual
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variable de entorno
cp .env.example .env

# Crear base de datos
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Iniciar servidor
python manage.py runserver
```

## 📁 Estructura del Proyecto

```
bus_terminal/
├── bus_system/              # Configuración principal
│   ├── settings.py         # Configuración de Django
│   ├── urls.py            # Rutas principales
│   └── wsgi.py            # WSGI para producción
│
├── buses/                  # Aplicación principal
│   ├── models.py          # Modelos de datos
│   ├── views.py           # Vistas
│   ├── urls.py            # Rutas de la app
│   ├── forms.py           # Formularios
│   ├── admin.py           # Configuración admin
│   │
│   ├── templates/buses/   # Templates HTML
│   │   ├── base.html
│   │   ├── index.html     # Dashboard
│   │   ├── bus_list.html
│   │   ├── bus_detail.html
│   │   ├── ruta_list.html
│   │   ├── viaje_list.html
│   │   ├── conductor_list.html
│   │   └── terminal_list.html
│   │
│   └── static/            # Archivos estáticos
│       ├── css/
│       │   └── style.css
│       ├── js/
│       │   └── main.js
│       └── img/
│
├── docker-compose.yml     # Composición de servicios
├── Dockerfile            # Configuración Docker
├── requirements.txt      # Dependencias Python
├── manage.py            # Script de gestión Django
└── README.md            # Este archivo
```

## 🛠️ Modelos de Datos

### Terminal
```python
- nombre (CharField)
- ciudad (CharField)
- dirección (TextField)
- teléfono (CharField)
- email (EmailField)
- capacidad (IntegerField)
- activo (BooleanField)
```

### Bus
```python
- placa (CharField, único)
- tipo (CharField: microbic, bus, buseta, minivín)
- capacidad_pasajeros (IntegerField)
- marca, modelo (CharField)
- año_fabricación (IntegerField)
- estado (CharField: disponible, ocupado, mantenimiento, fuera_servicio)
- conductor_asignado (ForeignKey)
- ruta (ForeignKey)
- km_actual (FloatField)
- fecha_último_mantenimiento (DateField)
```

### Ruta
```python
- nombre (CharField, único)
- origen, destino (ForeignKey Terminal)
- distancia_km (FloatField)
- duración_horas (FloatField)
- precio_base (DecimalField)
- estado (CharField: activa, inactiva, mantenimiento)
```

### Conductor
```python
- número_cédula (CharField, único)
- nombres, apellidos (CharField)
- número_licencia (CharField, único)
- fecha_vencimiento_licencia (DateField)
- teléfono, email (CharField/EmailField)
- estado (CharField)
- foto (ImageField)
- fecha_ingreso (DateField)
```

### Viaje
```python
- bus, ruta, conductor (ForeignKey)
- fecha_salida, fecha_llegada_estimada (DateTimeField)
- fecha_llegada_real (DateTimeField, nullable)
- pasajeros_confirmados (IntegerField)
- estado (CharField: programado, activo, completado, cancelado)
- precio_final (DecimalField)
- observaciones (TextField)
```

### Pasajero
```python
- tipo_documento (CharField: cc, ce, pasaporte)
- número_documento (CharField, único)
- nombres, apellidos (CharField)
- teléfono, email (CharField/EmailField)
- viaje (ForeignKey)
- asiento (IntegerField)
```

### Mantenimiento
```python
- bus (ForeignKey)
- tipo (CharField: preventivo, correctivo, inspección)
- descripción (TextField)
- fecha_inicio, fecha_fin (DateTimeField)
- costo (DecimalField)
- observaciones (TextField)
```

## 🎨 Interfaz de Usuario

La aplicación cuenta con una interfaz moderna basada en **Bootstrap 5** con:

- **Dashboard interactivo** con estadísticas en tiempo real
- **Tarjetas de estadísticas** con gradientes y animaciones
- **Tablas responsivas** con búsqueda y filtrado
- **Tarjetas de información** para detalles
- **Navegación intuitiva** con iconos Font Awesome
- **Diseño mobile-first** completamente responsivo
- **Tema oscuro/claro** opcional

## 🔑 Credenciales de Prueba

Por defecto con Docker Compose:
- **Usuario BD**: admin
- **Contraseña BD**: admin123
- **Puerto BD**: 5432

Después de crear el superusuario:
- Accede al admin en `/admin/`

## 📝 Uso

### Acceder al Admin
```
http://localhost:8000/admin/
```

### Rutas Principales
- `/` - Dashboard
- `/buses/` - Lista de buses
- `/buses/<id>/` - Detalle de bus
- `/rutas/` - Lista de rutas
- `/viajes/` - Lista de viajes
- `/conductores/` - Lista de conductores
- `/terminales/` - Lista de terminales
- `/admin/` - Panel de administración

## 🐳 Comandos Docker Useful

```bash
# Iniciar servicios
docker-compose up

# Iniciar en background
docker-compose up -d

# Ver logs
docker-compose logs -f web

# Ejecutar comandos Django
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
docker-compose exec web python manage.py shell

# Parar servicios
docker-compose down

# Eliminar volúmenes (CUIDADO - elimina datos)
docker-compose down -v

# Reconstruir imágenes
docker-compose build --no-cache
```

## 📦 Dependencias Principales

- **Django 4.2.8** - Framework web
- **Django REST Framework 3.14.0** - API REST
- **Django CORS Headers** - CORS support
- **Pillow** - Procesamiento de imágenes
- **PostgreSQL** - Base de datos
- **Gunicorn** - Servidor WSGI
- **WhiteNoise** - Manejo de archivos estáticos
- **Bootstrap 5.3** - Framework CSS
- **Font Awesome 6.4** - Iconos

## 🚀 Despliegue en Producción

### Preparar para producción:

```bash
# 1. Cambiar DEBUG a False en .env
DEBUG=False

# 2. Generar nueva SECRET_KEY
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'

# 3. Actualizar ALLOWED_HOSTS en .env
ALLOWED_HOSTS=tu-dominio.com,www.tu-dominio.com

# 4. Usar base de datos de producción (PostgreSQL recomendado)

# 5. Recolectar archivos estáticos
python manage.py collectstatic --no-input

# 6. Usar Gunicorn con configuración de producción
gunicorn --bind 0.0.0.0:8000 --workers 4 bus_system.wsgi:application
```

### Opciones de hosting:
- **Heroku** - Deployment simple
- **PythonAnywhere** - Hosting Python
- **DigitalOcean** - Droplets con Docker
- **AWS EC2** - Infraestructura escalable
- **Google Cloud Run** - Serverless

## 📚 Documentación Adicional

- [Documentación Django](https://docs.djangoproject.com/)
- [Docker Documentation](https://docs.docker.com/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)
- [Font Awesome Icons](https://fontawesome.com/icons)

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Para cambios importantes:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Ver archivo `LICENSE` para más detalles.

## 📧 Contacto

- **Email**: tu-email@example.com
- **GitHub**: [@tu-usuario](https://github.com/tu-usuario)
- **LinkedIn**: [Tu Perfil](https://linkedin.com/in/tu-perfil)

## 🎯 Roadmap

- [ ] API REST completa
- [ ] Reportes avanzados en PDF/Excel
- [ ] Sistema de notificaciones
- [ ] Seguimiento GPS en tiempo real
- [ ] App móvil (React Native)
- [ ] Integración con pasarela de pagos
- [ ] Sistema de reservas en línea
- [ ] Dashboard de analytics avanzado
- [ ] Soporte multiidioma

---

**Hecho con ❤️ para la gestión eficiente de terminales de buses**
