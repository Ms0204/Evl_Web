# Instrucciones para trabajar con Git y GitHub

## 📝 Preparar para GitHub

### 1. Inicializar Git (si no está inicializado)
```bash
git init
```

### 2. Agregar archivos
```bash
git add .
```

### 3. Hacer commit inicial
```bash
git commit -m "Initial commit: Bus Terminal Management System"
```

### 4. Crear repositorio en GitHub
- Ve a https://github.com/new
- Nombre: `bus-terminal`
- Descripción: `Sistema de gestión y control de buses para terminales`
- Visibilidad: Pública (para tarea)
- NO inicialices con README (ya tenemos uno)

### 5. Agregar remote y hacer push
```bash
git remote add origin https://github.com/tu-usuario/bus-terminal.git
git branch -M main
git push -u origin main
```

## 🔑 Configurar Git (primera vez)
```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu-email@example.com"
```

## 📋 Commits Posteriores
```bash
# Ver estado
git status

# Agregar cambios
git add .

# Commit
git commit -m "descriptivo del cambio"

# Push
git push origin main
```

## 🌳 Estructura de ramas recomendada
```
main (rama principal - producción)
├── develop (rama de desarrollo)
    ├── feature/agregar-reportes
    ├── feature/api-rest
    └── bugfix/error-en-viajes
```

## 📦 Tags para releases
```bash
# Crear tag
git tag -a v1.0.0 -m "Versión 1.0.0 - Release inicial"

# Hacer push de tags
git push origin --tags
```

## 🔒 Archivos sensibles (NO comitear)
- `.env` (usar `.env.example`)
- Archivos en `__pycache__/`
- Base de datos (`db.sqlite3`)
- Archivos temporales

✅ El archivo `.gitignore` ya está configurado

## 📚 Recursos útiles
- [Git Handbook](https://guides.github.com/introduction/git-handbook/)
- [GitHub Flow](https://guides.github.com/introduction/flow/)
- [Conventional Commits](https://www.conventionalcommits.org/)
