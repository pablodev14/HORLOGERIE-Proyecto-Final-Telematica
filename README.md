# ⌚ HORLOGERIE — Catálogo de Relojes de Alta Complicación

<div align="center">

![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python_3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-009639?style=for-the-badge&logo=nginx&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions&logoColor=white)

**Servicio telemático de producción · Docker · API REST · Despliegue continuo**

</div>

---

## 📋 Descripción

**HORLOGERIE** es un catálogo web de relojes de lujo (Audemars Piguet, Rolex, Patek Philippe, Vacheron Constantin, Richard Mille, A. Lange & Söhne) implementado como servicio telemático de nivel productivo.

El proyecto demuestra una arquitectura moderna de microservicios con **Frontend servido por Nginx** y **Backend API REST en Python/Flask**, todo orquestado mediante contenedores Docker y con pipeline de CI/CD automático.

---

## 🏗️ Arquitectura

```
Internet
    │
    ▼ :80
┌──────────────────────────────────────┐
│           Docker Network             │
│                                      │
│  ┌─────────────────────────────┐    │
│  │         Nginx :80           │    │
│  │  ┌──────────┬────────────┐  │    │
│  │  │ /        │  /api/     │  │    │
│  │  │ Frontend │  Proxy     │  │    │
│  │  │ (HTML)   │  inverso   │  │    │
│  │  └──────────┴─────┬──────┘  │    │
│  └────────────────────┼────────┘    │
│                        │             │
│  ┌─────────────────────▼──────┐    │
│  │    Flask + Gunicorn :5000   │    │
│  │         (Backend API)       │    │
│  └────────────────────────────┘    │
└──────────────────────────────────────┘
```

**Flujo de peticiones:**
- `GET /` → Nginx sirve `frontend/index.html` directamente
- `GET /api/*` → Nginx hace proxy hacia Flask en `:5000`

---

## 📁 Estructura del Proyecto

```
luxury-watches/
│
├── 🐍 backend/                  ← Lógica de negocio
│   ├── app.py                   # API REST Flask completa
│   └── requirements.txt         # Dependencias Python
│
├── 🌐 frontend/                 ← Interfaz de usuario
│   └── index.html               # SPA con diseño luxury dark
│
├── ⚙️  nginx/                   ← Servidor web / proxy
│   └── nginx.conf               # Configuración Nginx
│
├── 🔄 .github/
│   └── workflows/
│       └── deploy.yml           # Pipeline CI/CD
│
├── 🐳 Dockerfile                # Imagen Docker del backend
├── 🐳 docker-compose.yml        # Orquestación de servicios
└── 📖 README.md                 # Este archivo
```

---

## 🚀 Despliegue Rápido (Linux Mint)

### Prerequisitos

```bash
# 1. Instalar Docker
sudo apt update && sudo apt install -y curl ca-certificates gnupg
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
sudo chmod a+r /etc/apt/keyrings/docker.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$UBUNTU_CODENAME") stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt update && sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# 2. Agregar usuario al grupo docker
sudo usermod -aG docker $USER && newgrp docker
```

### Clonar y levantar

```bash
# Clonar el repositorio
git clone https://github.com/TU-USUARIO/luxury-watches.git
cd luxury-watches

# Construir y levantar todos los servicios
docker compose up -d --build

# Verificar que los contenedores estén corriendo
docker compose ps
```

### ✅ Verificar que funciona

```bash
# Health check del backend
curl http://localhost/api/health

# Ver catálogo completo
curl http://localhost/api/watches
```

Abre **http://localhost** en el navegador — debes ver el catálogo de relojes.

---

## 🔌 API Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/api/health` | Estado del servicio |
| `GET` | `/api/info` | Información general |
| `GET` | `/api/watches` | Catálogo completo |
| `GET` | `/api/watches?brand=Rolex` | Filtrar por marca |
| `GET` | `/api/watches?in_stock=true` | Solo disponibles |
| `GET` | `/api/watches?limited=true` | Ediciones limitadas |
| `GET` | `/api/watches/:id` | Detalle de un reloj |
| `POST` | `/api/watches` | Agregar reloj |
| `PUT` | `/api/watches/:id` | Actualizar reloj |
| `DELETE` | `/api/watches/:id` | Eliminar reloj |
| `GET` | `/api/brands` | Lista de marcas |

### Ejemplo — Crear un reloj

```bash
curl -X POST http://localhost/api/watches \
  -H "Content-Type: application/json" \
  -d '{
    "brand": "Omega",
    "model": "Speedmaster Professional",
    "reference": "310.30.42.50.01.001",
    "price": 6300,
    "movement": "Calibre 3861",
    "case_material": "Acero inoxidable",
    "dial_color": "Negro",
    "limited": false,
    "in_stock": true
  }'
```

---

## 🐳 Comandos Docker Útiles

```bash
# Levantar servicios en segundo plano
docker compose up -d --build

# Ver estado de contenedores
docker compose ps

# Ver logs en tiempo real
docker compose logs -f

# Ver logs solo del backend
docker compose logs -f app

# Reiniciar un servicio sin reconstruir
docker compose restart app

# Detener todo
docker compose down

# Detener y eliminar volúmenes
docker compose down --volumes

# Reconstruir sin caché (si algo falla)
docker compose build --no-cache
docker compose up -d
```

---

## ⚙️ Variables de Entorno

| Variable | Default | Descripción |
|----------|---------|-------------|
| `PORT` | `5000` | Puerto del servidor Flask |
| `ENVIRONMENT` | `production` | Entorno de ejecución |

---

## 🔄 CI/CD con GitHub Actions

El pipeline en `.github/workflows/deploy.yml` se activa automáticamente con cada `push` a `main`:

```
Push a main
    ↓
[Job 1] Build & Test
    ├── Construye imagen Docker
    ├── Levanta docker compose
    └── Verifica /api/health
    ↓
[Job 2] Deploy (si Job 1 pasó)
    ├── SSH al servidor
    ├── git pull
    └── docker compose up --build
```

### Secrets necesarios en GitHub

| Secret | Descripción |
|--------|-------------|
| `EC2_HOST` | IP del servidor de producción |
| `EC2_SSH_KEY` | Clave privada SSH (.pem) |

---

## 🏆 Marcas del Catálogo

| Marca | País | Fundada |
|-------|------|---------|
| Audemars Piguet | Suiza | 1875 |
| Rolex | Suiza | 1905 |
| Patek Philippe | Suiza | 1839 |
| Vacheron Constantin | Suiza | 1755 |
| Richard Mille | Suiza | 2001 |
| A. Lange & Söhne | Alemania | 1845 |

---

## 👨‍💻 Autor

Proyecto académico — Servicios Telemáticos  
Despliegue con contenedores Docker sobre arquitectura Frontend/Backend separados.

---

<div align="center">
<sub>⌚ El tiempo es el único lujo verdadero</sub>
</div>
