#!/bin/bash

# Script de inicialización del proyecto
# Ejecutar: bash init.sh

echo "=========================================="
echo "Inicializando Terminal de Buses"
echo "=========================================="

# Crear ambiente virtual
echo "Creando ambiente virtual..."
python -m venv venv

# Activar ambiente virtual
echo "Activando ambiente virtual..."
source venv/bin/activate 2>/dev/null || venv\Scripts\activate

# Instalar dependencias
echo "Instalando dependencias..."
pip install -r requirements.txt

# Crear archivo .env si no existe
if [ ! -f .env ]; then
    echo "Creando archivo .env..."
    cp .env.example .env
    echo "⚠️  Por favor, actualiza las credenciales en .env"
fi

# Crear migraciones
echo "Creando migraciones..."
python manage.py migrate

# Crear superusuario
echo "Creando superusuario..."
echo "Por favor, introduce los datos del superusuario:"
python manage.py createsuperuser

# Recolectar archivos estáticos
echo "Recolectando archivos estáticos..."
python manage.py collectstatic --noinput

echo ""
echo "=========================================="
echo "✅ Inicialización completada!"
echo "=========================================="
echo ""
echo "Para iniciar el servidor ejecuta:"
echo "  python manage.py runserver"
echo ""
echo "Accede a:"
echo "  Dashboard: http://localhost:8000"
echo "  Admin: http://localhost:8000/admin"
echo ""
