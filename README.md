# Telcox Platform

Una plataforma sencilla pero potente para visualizar datos de clientes, balances y consumo, desarrollada con Angular y Flask.

## 🧰 Stack Tecnológico

### Frontend

- **Angular 19** – Framework moderno para construir interfaces rápidas y escalables.
- **Bootstrap 5** – Framework CSS para diseño responsivo y limpio.
- **TypeScript** – JavaScript con tipos, ideal para mantener el código ordenado.

### Backend

- **Flask (Python)** – Framework ligero para crear APIs de forma rápida.
- **MySQL** – Base de datos relacional para manejar la información de los clientes.
- **PyMySQL** – Conector para enlazar Flask con MySQL.

### DevOps

- **Docker** – Facilita el despliegue sin dolores de cabeza.
- **Entorno virtual (venv)** – Aísla las dependencias de Python.

## ⚙️ Requisitos previos

Antes de correr la app, asegúrate de tener instalado:

- **Python 3.8 o superior**
- **Node.js 18+**
- **MySQL 8.0+**
- **Angular CLI**
- **Docker** _(opcional, si prefieres levantar todo con contenedores)_

## 🚀 Instalación

### 1️⃣ Clonar el repositorio

```bash
git clone <repository-url>
cd telcox-platform
```

### 2️⃣ Configurar el backend

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activarlo
# En Windows:
venv\Scripts\activate
# En macOS/Linux:
# source venv/bin/activate

# Instalar dependencias
pip install flask flask-cors pymysql pytest
```

#### Configurar la base de datos

1. Crea una base llamada **telcox_db** en MySQL.
2. Ejecuta el script `schema.sql` para crear las tablas y datos de ejemplo:
   ```bash
   mysql -u root -p telcox_db < schema.sql
   ```

### 3️⃣ Configurar el frontend

```bash
cd ../frontend/telcox-frontend
npm install
```

### 4️⃣ Ajustar configuración de la base de datos

Edita `backend/app.py` si necesitas cambiar credenciales o el host:

```python
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_USER = os.getenv('DB_USER', 'tu_usuario_mysql')
DB_PASSWORD = os.getenv('DB_PASSWORD', 'tu_contraseña_mysql')
DB_NAME = os.getenv('DB_NAME', 'telcox_db')
```

## ▶️ Ejecución

### Modo desarrollo

1. **Levantar el backend**

   ```bash
   cd backend
   venv\Scripts\activate  # (Windows)
   python app.py
   ```

   La API quedará en `http://localhost:5000`.

2. **Levantar el frontend**
   ```bash
   cd frontend/telcox-frontend
   ng serve
   ```
   App disponible en `http://localhost:4200`.

### Modo producción

```bash
cd frontend/telcox-frontend
ng build --configuration production
```

Luego ejecuta el backend normalmente:

```bash
cd backend
python app.py
```

## 📡 Endpoint principal

### `GET /api/customer/{customer_id}`

Devuelve la información del cliente.

**Ejemplo de respuesta exitosa:**

```json
{
  "success": true,
  "data": {
    "name": "Juan Pérez",
    "balance": 150.5,
    "data_consumption": 25.3,
    "minutes_consumption": 120
  }
}
```

**Ejemplo de error:**

```json
{
  "success": false,
  "message": "Customer not found"
}
```

## 🧪 Tests

### Backend

```bash
cd backend
venv\Scripts\activate
python -m pytest test_app.py -v
```

### Frontend

```bash
cd frontend/telcox-frontend
ng test
```

## 🐳 Usar con Docker (opcional)

Si prefieres levantar todo en contenedores:

```bash
docker-compose up --build
```

## 💡 Características

- **Dashboard de clientes** con balance, consumo de datos y minutos.
- **Actualización en tiempo real** mediante un botón de refresco.
- **Manejo de errores** claro y amigable.
- **Diseño responsive** adaptado para móviles, tablets y escritorio.

## 🤝 Contribuir

1. Haz un fork del repo.
2. Crea una rama nueva:
   ```bash
   git checkout -b feature/tu-feature
   ```
3. Realiza tus cambios y haz commit:
   ```bash
   git commit -am "Agrega nueva funcionalidad"
   ```
4. Sube tu rama y abre un Pull Request.

## 📄 Licencia

Este proyecto usa la licencia **MIT**. Consulta el archivo `LICENSE` para más detalles.

## 💬 Soporte

Si algo no funciona o quieres sugerir una mejora, abre un _issue_ o contacta con el equipo de desarrollo.
