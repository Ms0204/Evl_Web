# Guía de Despliegue en Producción

## 🚀 Preparar para Producción

### 1. Variables de Entorno (.env)

```bash
# DEBUG DEBE SER FALSE
DEBUG=False

# Generar nueva SECRET_KEY
# Python: from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())
SECRET_KEY=tu-secret-key-muy-largo-y-aleatorio

# Dominios permitidos
ALLOWED_HOSTS=tu-dominio.com,www.tu-dominio.com

# Base de datos (usar PostgreSQL en producción)
DB_ENGINE=django.db.backends.postgresql
DB_NAME=bus_terminal_prod
DB_USER=tu_usuario_db
DB_PASSWORD=tu_password_seguro
DB_HOST=tu-servidor-db.com
DB_PORT=5432
```

### 2. Instalar Dependencias de Producción

```bash
pip install gunicorn==21.2.0
pip install whitenoise==6.6.0
pip install psycopg2-binary==2.9.9
```

### 3. Recolectar Archivos Estáticos

```bash
python manage.py collectstatic --noinput
```

### 4. Ejecutar Migraciones

```bash
python manage.py migrate --noinput
```

---

## 🐳 Opción 1: Docker en Producción

### Dockerfile optimizado para producción

```dockerfile
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "4", "bus_system.wsgi:application"]
```

### docker-compose.yml para producción

```yaml
version: '3.8'

services:
  db:
    image: postgres:15-alpine
    container_name: bus_terminal_db_prod
    environment:
      POSTGRES_DB: bus_terminal_prod
      POSTGRES_USER: produser
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data_prod:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    restart: always
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U produser"]
      interval: 10s
      timeout: 5s
      retries: 5

  web:
    build: .
    container_name: bus_terminal_web_prod
    environment:
      DEBUG: "False"
      DB_ENGINE: django.db.backends.postgresql
      DB_NAME: bus_terminal_prod
      DB_USER: produser
      DB_PASSWORD: ${DB_PASSWORD}
      DB_HOST: db
      DB_PORT: 5432
    volumes:
      - static_volume:/app/staticfiles
      - media_volume:/app/media
    ports:
      - "8000:8000"
    depends_on:
      db:
        condition: service_healthy
    restart: always
    command: gunicorn --bind 0.0.0.0:8000 --workers 4 bus_system.wsgi:application

volumes:
  postgres_data_prod:
  static_volume:
  media_volume:
```

### Iniciar en Producción

```bash
docker-compose -f docker-compose.yml up -d
```

---

## ☁️ Opción 2: Heroku

### 1. Crear aplicación Heroku

```bash
heroku login
heroku create bus-terminal-app
```

### 2. Agregar PostgreSQL

```bash
heroku addons:create heroku-postgresql:standard-0
```

### 3. Crear Procfile

```
web: gunicorn bus_system.wsgi
release: python manage.py migrate
```

### 4. Agregar variables de entorno

```bash
heroku config:set DEBUG=False
heroku config:set SECRET_KEY=tu-secret-key
heroku config:set ALLOWED_HOSTS=tu-app.herokuapp.com
```

### 5. Deploy

```bash
git push heroku main
```

### 6. Crear superusuario

```bash
heroku run python manage.py createsuperuser
```

---

## 🌐 Opción 3: DigitalOcean

### 1. Crear Droplet

- Image: Ubuntu 22.04
- Size: $6/mes (básico)
- Region: Más cercana
- SSH Key: Agregar tu clave

### 2. Conectar y actualizar

```bash
ssh root@tu-ip-droplet

apt update && apt upgrade -y
apt install -y python3-pip python3-venv postgresql nginx git
```

### 3. Clonar proyecto

```bash
cd /var/www
git clone https://github.com/tu-usuario/bus-terminal.git
cd bus-terminal
```

### 4. Configurar Python

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

### 5. Crear base de datos PostgreSQL

```bash
sudo -u postgres psql

postgres=# CREATE DATABASE bus_terminal_prod;
postgres=# CREATE USER produser WITH PASSWORD 'contraseña_fuerte';
postgres=# GRANT ALL PRIVILEGES ON DATABASE bus_terminal_prod TO produser;
postgres=# \q
```

### 6. Configurar Django

```bash
cp .env.example .env
# Editar .env con valores de producción

python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

### 7. Configurar Gunicorn

Crear `/var/www/bus-terminal/gunicorn.service`:

```ini
[Unit]
Description=gunicorn daemon for bus-terminal
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/bus-terminal
ExecStart=/var/www/bus-terminal/venv/bin/gunicorn \
    --workers 3 \
    --bind unix:/var/www/bus-terminal/gunicorn.sock \
    bus_system.wsgi:application

[Install]
WantedBy=multi-user.target
```

Instalar servicio:

```bash
sudo cp gunicorn.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl start gunicorn
sudo systemctl enable gunicorn
```

### 8. Configurar Nginx

Crear `/etc/nginx/sites-available/bus-terminal`:

```nginx
server {
    listen 80;
    server_name tu-dominio.com www.tu-dominio.com;

    location /static/ {
        alias /var/www/bus-terminal/staticfiles/;
    }

    location /media/ {
        alias /var/www/bus-terminal/media/;
    }

    location / {
        proxy_pass http://unix:/var/www/bus-terminal/gunicorn.sock;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

Activar sitio:

```bash
sudo ln -s /etc/nginx/sites-available/bus-terminal /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl start nginx
sudo systemctl enable nginx
```

### 9. SSL con Let's Encrypt

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d tu-dominio.com
```

---

## ✅ Checklist pre-lanzamiento

- [ ] DEBUG=False en .env
- [ ] SECRET_KEY es segura y aleatoria
- [ ] ALLOWED_HOSTS configurado
- [ ] Base de datos PostgreSQL
- [ ] Archivos estáticos recolectados
- [ ] Migraciones ejecutadas
- [ ] Superusuario creado
- [ ] Backups configurados
- [ ] Logs configurados
- [ ] HTTPS habilitado
- [ ] Firewall configurado
- [ ] Emails funcionando (si aplica)
- [ ] Monitoreo configurado

---

## 🔍 Monitoreo

### Logs de aplicación

```bash
# Docker
docker-compose logs -f web

# Servidor
tail -f /var/www/bus-terminal/logs/django.log
```

### Health check

```bash
curl http://tu-dominio.com/
```

### Estadísticas de servidor

```bash
# Uso de CPU/Memoria
top

# Espacio en disco
df -h

# Conexiones PostgreSQL
sudo -u postgres psql -c "SELECT datname, count(*) FROM pg_stat_activity GROUP BY datname;"
```

---

## 🔒 Seguridad

### 1. Actualizar dependencias regularmente

```bash
pip list --outdated
pip install --upgrade package-name
```

### 2. Cambiar contraseñas por defecto

- Usuario PostgreSQL
- Superusuario Django
- Credenciales de servidor

### 3. Habilitar HTTPS

```bash
# Let's Encrypt (recomendado)
sudo certbot certonly --standalone -d tu-dominio.com
```

### 4. Firewall

```bash
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
```

---

## 📞 Soporte

- Documentación Django: https://docs.djangoproject.com/
- Gunicorn: http://gunicorn.org/
- Nginx: http://nginx.org/
- PostgreSQL: https://www.postgresql.org/docs/
- DigitalOcean Docs: https://docs.digitalocean.com/

---

¡Tu aplicación está lista para producción! 🚀
