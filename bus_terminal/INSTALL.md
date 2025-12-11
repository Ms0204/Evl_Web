# Guía de instalación y ejecución

## 🐳 Opción 1: Usar Docker Compose (RECOMENDADO)

### Requisitos
- Docker Desktop instalado
- Git (opcional)

### Pasos

1. **Clonar o descargar el proyecto**
```bash
git clone https://github.com/tu-usuario/bus-terminal.git
cd bus_terminal
```

2. **Configurar variables de entorno**
```bash
cp .env.example .env
```

3. **Iniciar con Docker Compose**
```bash
docker-compose up --build
```

4. **Crear superusuario** (en otra terminal)
```bash
docker-compose exec web python manage.py createsuperuser
```

5. **Cargar datos de ejemplo** (opcional)
```bash
docker-compose exec web python manage.py shell < seed.py
```

6. **Acceder a la aplicación**
- Dashboard: http://localhost:8000
- Admin: http://localhost:8000/admin
- Base de datos: postgresql://admin:admin123@localhost:5432/bus_terminal

---

## 🖥️ Opción 2: Instalación Local en Windows

### Requisitos
- Python 3.11+
- PostgreSQL 15+ (opcional, SQLite funciona para desarrollo)
- Git

### Pasos

1. **Descargar y extraer el proyecto**
   - Descargar ZIP desde GitHub
   - Extraer en tu carpeta deseada

2. **Abrir PowerShell o CMD en la carpeta del proyecto**
```bash
cd bus_terminal
```

3. **Ejecutar script de inicialización**
```bash
.\init.bat
```

Este script:
- ✅ Crea ambiente virtual
- ✅ Instala dependencias
- ✅ Crea archivo .env
- ✅ Ejecuta migraciones
- ✅ Crea superusuario

4. **Iniciar servidor**
```bash
python manage.py runserver
```

5. **Acceder a la aplicación**
- Dashboard: http://localhost:8000
- Admin: http://localhost:8000/admin

---

## 🐧 Opción 3: Instalación Local en Mac/Linux

### Requisitos
- Python 3.11+
- PostgreSQL 15+ (opcional, SQLite funciona para desarrollo)
- Git

### Pasos

1. **Clonar el proyecto**
```bash
git clone https://github.com/tu-usuario/bus-terminal.git
cd bus_terminal
```

2. **Ejecutar script de inicialización**
```bash
bash init.sh
```

Este script:
- ✅ Crea ambiente virtual
- ✅ Instala dependencias
- ✅ Crea archivo .env
- ✅ Ejecuta migraciones
- ✅ Crea superusuario

3. **Iniciar servidor**
```bash
python manage.py runserver
```

4. **Acceder a la aplicación**
- Dashboard: http://localhost:8000
- Admin: http://localhost:8000/admin

---

## 📦 Instalación Manual (Paso a paso)

Si prefieres instalar manualmente sin scripts:

### Windows
```bash
# 1. Crear ambiente virtual
python -m venv venv

# 2. Activar ambiente
venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Crear .env
copy .env.example .env

# 5. Migraciones
python manage.py migrate

# 6. Superusuario
python manage.py createsuperuser

# 7. Recolectar archivos estáticos
python manage.py collectstatic --noinput

# 8. Iniciar servidor
python manage.py runserver
```

### Mac/Linux
```bash
# 1. Crear ambiente virtual
python3 -m venv venv

# 2. Activar ambiente
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Crear .env
cp .env.example .env

# 5. Migraciones
python manage.py migrate

# 6. Superusuario
python manage.py createsuperuser

# 7. Recolectar archivos estáticos
python manage.py collectstatic --noinput

# 8. Iniciar servidor
python manage.py runserver
```

---

## 🗄️ Usar PostgreSQL

Si deseas usar PostgreSQL en lugar de SQLite:

### 1. Instalar PostgreSQL
- Windows: https://www.postgresql.org/download/windows/
- Mac: `brew install postgresql`
- Linux: `sudo apt install postgresql`

### 2. Crear base de datos
```bash
psql -U postgres

postgres=# CREATE DATABASE bus_terminal;
postgres=# CREATE USER admin WITH PASSWORD 'admin123';
postgres=# GRANT ALL PRIVILEGES ON DATABASE bus_terminal TO admin;
postgres=# \q
```

### 3. Actualizar .env
```
DB_ENGINE=django.db.backends.postgresql
DB_NAME=bus_terminal
DB_USER=admin
DB_PASSWORD=admin123
DB_HOST=localhost
DB_PORT=5432
```

### 4. Instalar psycopg2
```bash
pip install psycopg2-binary
```

### 5. Ejecutar migraciones
```bash
python manage.py migrate
```

---

## 🐛 Solución de Problemas

### Error: "ModuleNotFoundError: No module named 'django'"
**Solución:**
```bash
# Asegúrate de estar en el ambiente virtual
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# Reinstala dependencias
pip install -r requirements.txt
```

### Error: "Port 8000 is already in use"
**Solución:**
```bash
# Usa otro puerto
python manage.py runserver 8001
```

### Error: "database locked" (SQLite)
**Solución:**
```bash
# SQLite puede tener conflictos. Usar PostgreSQL es recomendado
# O reinicia el servidor
```

### Las migraciones no funcionan
**Solución:**
```bash
# Elimina migraciones antiguas y comienza de nuevo
python manage.py migrate buses zero
python manage.py migrate
```

### Los archivos estáticos no carga
**Solución:**
```bash
python manage.py collectstatic --clear --noinput
```

---

## 📊 Cargar datos de prueba

Una vez que todo está funcionando:

### Opción 1: Script seed.py
```bash
python manage.py shell < seed.py
```

### Opción 2: Crear manualmente por admin
- Ir a http://localhost:8000/admin
- Crear Terminales
- Crear Rutas
- Crear Conductores
- Crear Buses

---

## 🚀 Siguiente paso: Desplegar

Ver `DEPLOY.md` para instrucciones de despliegue en producción

---

## 💡 Consejos

1. **Guarda tu .env seguro** - Nunca lo commits a Git
2. **Usa PostgreSQL en producción** - SQLite es solo para desarrollo
3. **Crea un superusuario fuerte** - No uses admin/admin123 en producción
4. **Revisa los logs** - `python manage.py runserver` muestra los logs
5. **Usa Django Admin** - Es muy útil para desarrollo

---

## 📞 Necesitas ayuda?

- Lee el README.md
- Revisa la documentación de Django: https://docs.djangoproject.com/
- Abre un issue en GitHub
