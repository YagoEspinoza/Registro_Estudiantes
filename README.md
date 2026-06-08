# Sistema de Registro de Estudiantes

Aplicación web full-stack para gestionar estudiantes (CRUD) con **Angular 18**, **FastAPI** y **Firebase Firestore**.

## Requisitos

- Python 3.10+
- Node.js 18+
- Angular CLI 18 (`npm install -g @angular/cli`)
- Una cuenta de Firebase con Firestore habilitado

## Configuración de Firebase

1. Ve a [Firebase Console](https://console.firebase.google.com) y crea un proyecto.
2. Activa **Firestore Database** en modo de prueba.
3. Ve a **Configuración del proyecto → Cuentas de servicio**.
4. Genera una nueva clave privada y descarga el archivo JSON.
5. Coloca el archivo en `backend/firebase-credentials.json`.

## Ejecución Local

### Backend (FastAPI)

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activar (Windows)
venv\Scripts\activate

# Activar (Mac/Linux)
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Copiar y configurar variables de entorno
cp .env.example .env
# Edita .env y define la ruta a tu archivo de credenciales:
# FIREBASE_CREDENTIALS=firebase-credentials.json

# Iniciar servidor
uvicorn app.main:app --reload
```

La API estará en `http://localhost:8000`. Documentación interactiva en `http://localhost:8000/docs`.

### Frontend (Angular)

```bash
cd frontend

# Instalar dependencias
npm install

# Iniciar servidor de desarrollo
ng serve
```

La aplicación estará en `http://localhost:4200`.

## Despliegue

### Backend en Render

1. Crea un servicio **Web Service** en [Render](https://render.com).
2. Conecta tu repositorio.
3. Configura:
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. Agrega las variables de entorno en Render:
   - `FIREBASE_CREDENTIALS`: No es necesaria si usas Application Default Credentials.
   - O bien, sube el JSON como variable de entorno codificado en base64.

### Backend en Railway

Similar a Render. Usa `railway.json` o configura desde el dashboard.

### Frontend en Firebase Hosting

```bash
cd frontend
ng build --configuration production

# Instalar Firebase CLI
npm install -g firebase-tools

# Iniciar sesión y desplegar
firebase login
firebase init hosting
firebase deploy
```

### Frontend en Vercel

1. Conecta tu repositorio a [Vercel](https://vercel.com).
2. Configura:
   - **Framework:** Angular
   - **Build Command:** `ng build --configuration production`
   - **Output Directory:** `dist/frontend`

## Estructura del Proyecto

```
/
├── backend/
│   ├── app/
│   │   ├── config/          # Configuración
│   │   ├── models/          # Modelos Pydantic
│   │   ├── routes/          # Rutas REST
│   │   ├── services/        # Lógica de negocio
│   │   └── main.py          # Punto de entrada
│   ├── .env.example         # Variables de entorno
│   └── requirements.txt     # Dependencias Python
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── components/  # Componentes Angular
│   │   │   ├── models/      # Interfaces TypeScript
│   │   │   └── services/    # Servicios HTTP
│   │   ├── environments/    # Configuración por entorno
│   │   ├── index.html
│   │   └── main.ts
│   ├── angular.json
│   └── package.json
│
└── README.md
```

## Endpoints de la API

| Método | Ruta                     | Descripción               |
|--------|--------------------------|---------------------------|
| GET    | `/api/students/`         | Listar estudiantes        |
| GET    | `/api/students/{id}`     | Obtener estudiante por ID |
| POST   | `/api/students/`         | Crear estudiante          |
| PUT    | `/api/students/{id}`     | Actualizar estudiante     |
| DELETE | `/api/students/{id}`     | Eliminar estudiante       |

## Tecnologías

- **Frontend:** Angular 18, TypeScript, Reactive Forms
- **Backend:** FastAPI, Python, Pydantic
- **Base de datos:** Firebase Firestore
- **Estilos:** CSS moderno, diseño responsive
