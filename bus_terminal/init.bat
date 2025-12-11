@echo off
REM Script de inicialización para Windows

echo ==========================================
echo Inicializando Terminal de Buses
echo ==========================================

REM Crear ambiente virtual
echo Creando ambiente virtual...
python -m venv venv

REM Activar ambiente virtual
echo Activando ambiente virtual...
call venv\Scripts\activate.bat

REM Instalar dependencias
echo Instalando dependencias...
pip install -r requirements.txt

REM Crear archivo .env si no existe
if not exist .env (
    echo Creando archivo .env...
    copy .env.example .env
    echo ⚠️  Por favor, actualiza las credenciales en .env
)

REM Crear migraciones
echo Creando migraciones...
python manage.py migrate

REM Crear superusuario
echo Creando superusuario...
echo Por favor, introduce los datos del superusuario:
python manage.py createsuperuser

REM Recolectar archivos estáticos
echo Recolectando archivos estáticos...
python manage.py collectstatic --noinput

echo.
echo ==========================================
echo ✅ Inicialización completada!
echo ==========================================
echo.
echo Para iniciar el servidor ejecuta:
echo   python manage.py runserver
echo.
echo Accede a:
echo   Dashboard: http://localhost:8000
echo   Admin: http://localhost:8000/admin
echo.
pause
