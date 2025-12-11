# 🚀 INICIO RÁPIDO - Terminal de Buses

## ¡Bienvenido! Aquí está todo lo que necesitas

### ⏱️ 5 Minutos para que funcione

## Opción 1️⃣: Con Docker (MÁS FÁCIL) ✅ RECOMENDADO

```bash
# 1. Asegúrate de estar en la carpeta bus_terminal
cd bus_terminal

# 2. Inicia con Docker
docker-compose up --build

# En otra terminal/PowerShell:
# 3. Crea el superusuario
docker-compose exec web python manage.py createsuperuser

# 4. Abre en tu navegador
# Dashboard: http://localhost:8000
# Admin: http://localhost:8000/admin
```

**¡Listo! Tu app está corriendo** 🎉

---

## Opción 2️⃣: Windows (Sin Docker)

```bash
# 1. Abre PowerShell y ve a la carpeta
cd bus_terminal

# 2. Ejecuta el script de instalación
.\init.bat

# Esto hace automáticamente:
# ✅ Crea ambiente virtual
# ✅ Instala dependencias
# ✅ Configura base de datos
# ✅ Te pide crear superusuario

# 3. Inicia el servidor
python manage.py runserver

# 4. Abre en tu navegador
# http://localhost:8000
```

---

## Opción 3️⃣: Mac/Linux (Sin Docker)

```bash
# 1. Ve a la carpeta
cd bus_terminal

# 2. Ejecuta el script de instalación
bash init.sh

# Esto hace automáticamente:
# ✅ Crea ambiente virtual
# ✅ Instala dependencias
# ✅ Configura base de datos
# ✅ Te pide crear superusuario

# 3. Inicia el servidor
python manage.py runserver

# 4. Abre en tu navegador
# http://localhost:8000
```

---

## ✅ Verificar que todo funciona

1. **Dashboard**: http://localhost:8000 ✨
2. **Panel Admin**: http://localhost:8000/admin 🔐
3. **Buses**: http://localhost:8000/buses/
4. **Rutas**: http://localhost:8000/buses/rutas/
5. **Viajes**: http://localhost:8000/buses/viajes/
6. **Conductores**: http://localhost:8000/buses/conductores/

---

## 📊 Cargar datos de ejemplo (opcional)

```bash
# Con Docker
docker-compose exec web python manage.py shell < seed.py

# Sin Docker
python manage.py shell < seed.py
```

Esto crea automáticamente:
- 4 Terminales
- 4 Rutas
- 3 Conductores
- 4 Buses

---

## 🔧 Comandos Útiles

```bash
# Ver logs
docker-compose logs -f web

# Ejecutar migraciones
docker-compose exec web python manage.py migrate

# Recolectar archivos estáticos
docker-compose exec web python manage.py collectstatic

# Parar servicios
docker-compose down

# Pausar sin eliminar
docker-compose pause

# Resumir
docker-compose unpause
```

---

## 🐛 Si algo no funciona

### Error: "Port 8000 is already in use"
```bash
# Usa otro puerto
python manage.py runserver 8001
```

### Error: "No module named 'django'"
```bash
# Activar ambiente virtual
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

### Error: "database locked"
```bash
# Reinicia el servidor
# (SQLite a veces tiene este problema)
```

### Docker no funciona
```bash
# Asegúrate de que Docker Desktop esté abierto
# Reinicia Docker
docker restart
```

---

## 📚 Documentación Importante

| Archivo | Para qué |
|---------|----------|
| [README.md](README.md) | Guía completa del proyecto |
| [INSTALL.md](INSTALL.md) | Detalles de instalación |
| [DEPLOY.md](DEPLOY.md) | Desplegar a producción |
| [GITHUB.md](GITHUB.md) | Instrucciones para GitHub |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Contribuir al proyecto |

---

## 🎯 Tu checklist de tareas

- [ ] Probar que la app funciona localmente
- [ ] Crear datos de prueba (seed.py)
- [ ] Explorar el Panel Admin
- [ ] Personalizar los datos de tu terminal
- [ ] Inicializar Git: `git init`
- [ ] Hacer primer commit: `git add . && git commit -m "Initial commit"`
- [ ] Crear repo en GitHub
- [ ] Hacer push: `git push -u origin main`
- [ ] Agregar descripción en GitHub
- [ ] ¡Compartir enlace de tu repo! 🎉

---

## 🚀 Subir a GitHub en 3 pasos

```bash
# 1. Inicializar Git
git init

# 2. Agregar y hacer commit
git add .
git commit -m "Initial commit: Bus Terminal Management System"

# 3. Conectar con GitHub y hacer push
git remote add origin https://github.com/TU-USUARIO/bus-terminal.git
git branch -M main
git push -u origin main
```

---

## 💡 Tips importantes

1. **Nunca commits el archivo .env** ← Confidencial ⚠️
2. **El .gitignore está configurado** ✅
3. **Usa `.env.example` como plantilla** 📋
4. **PostgreSQL en producción, SQLite en desarrollo** 💾
5. **Lee el README antes de empezar** 📖

---

## 📞 ¿Preguntas?

- Lee el README.md
- Consulta INSTALL.md para instalación
- Ver DEPLOY.md para despliegue
- Revisar la documentación oficial de Django

---

## 🎉 ¡Éxito!

Tu aplicación está lista para:
- ✅ Hacer la tarea
- ✅ Aprender Django
- ✅ Subir a GitHub
- ✅ Impresionar con un proyecto profesional

**¡Que disfrutes desarrollando! 🚀**

---

**Próximo paso → [Lee el README.md](README.md)**
