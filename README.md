# Proyecto Django REST API - CRUD Completo con JWT

API REST con Django REST Framework + **Autenticación JWT** para probar en **Postman**. Incluye 7 entidades con CRUD completo.

## 📋 Entidades

1. **Cliente** - Gestión de clientes
2. **Categoría** - Categorías de productos
3. **Producto** - Catálogo con precios y stock
4. **Pedido** - Órdenes de compra con estados
5. **DetallePedido** - Items de cada pedido
6. **Proveedor** - Proveedores con productos
7. **Empleado** - Personal vinculado a usuarios

## 🚀 Instalación Rápida

```powershell
# 1. Crear entorno virtual
python -m venv venv
.\venv\Scripts\Activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Crear base de datos
python manage.py migrate

# 4. (Opcional) Crear superusuario para admin
python manage.py createsuperuser

# 5. Ejecutar servidor
python manage.py runserver
```

**API disponible en:** `http://127.0.0.1:8000/api/`

## 📡 Endpoints de la API

### Base URL
```
http://127.0.0.1:8000/api/
```

### 🔐 Autenticación JWT

#### Registro de Usuario
```
POST /api/auth/register/
Body: {
    "username": "usuario",
    "email": "usuario@example.com",
    "password": "contraseña123",
    "password2": "contraseña123",
    "first_name": "Nombre",
    "last_name": "Apellido"
}
Response: {
    "user": {...},
    "tokens": {
        "refresh": "refresh_token",
        "access": "access_token"
    }
}
```

#### Login
```
POST /api/auth/login/
Body: {
    "username": "usuario",
    "password": "contraseña123"
}
Response: {
    "user": {...},
    "tokens": {
        "refresh": "refresh_token",
        "access": "access_token"
    }
}
```

#### Refrescar Token
```
POST /api/auth/token/refresh/
Body: {
    "refresh": "refresh_token"
}
Response: {
    "access": "new_access_token"
}
```

#### Logout
```
POST /api/auth/logout/
Headers: Authorization: Bearer {access_token}
Body: {
    "refresh": "refresh_token"
}
```

#### Ver Perfil
```
GET /api/auth/profile/
Headers: Authorization: Bearer {access_token}
```

#### Cambiar Contraseña
```
PUT /api/auth/change-password/
Headers: Authorization: Bearer {access_token}
Body: {
    "old_password": "contraseña_antigua",
    "new_password": "contraseña_nueva",
    "new_password2": "contraseña_nueva"
}
```

---

**⚠️ IMPORTANTE**: Todos los endpoints siguientes requieren autenticación. Incluye en los headers:
```
Authorization: Bearer {access_token}
```

### 🧑 Clientes
- `GET /api/clientes/` - Lista todos los clientes
- `POST /api/clientes/` - Crea un nuevo cliente
- `GET /api/clientes/{id}/` - Detalle de un cliente
- `PUT /api/clientes/{id}/` - Actualiza un cliente completo
- `PATCH /api/clientes/{id}/` - Actualiza parcialmente un cliente
- `DELETE /api/clientes/{id}/` - Elimina un cliente
- `GET /api/clientes/activos/` - Lista solo clientes activos

### 🏷️ Categorías
- `GET /api/categorias/` - Lista todas las categorías
- `POST /api/categorias/` - Crea una nueva categoría
- `GET /api/categorias/{id}/` - Detalle de una categoría
- `PUT /api/categorias/{id}/` - Actualiza una categoría
- `PATCH /api/categorias/{id}/` - Actualiza parcialmente
- `DELETE /api/categorias/{id}/` - Elimina una categoría

### 📦 Productos
- `GET /api/productos/` - Lista todos los productos
- `POST /api/productos/` - Crea un nuevo producto
- `GET /api/productos/{id}/` - Detalle de un producto
- `PUT /api/productos/{id}/` - Actualiza un producto
- `PATCH /api/productos/{id}/` - Actualiza parcialmente
- `DELETE /api/productos/{id}/` - Elimina un producto
- `GET /api/productos/disponibles/` - Lista productos con stock
- `GET /api/productos/sin_stock/` - Lista productos sin stock

### 🛒 Pedidos
- `GET /api/pedidos/` - Lista todos los pedidos
- `POST /api/pedidos/` - Crea un nuevo pedido con items
- `GET /api/pedidos/{id}/` - Detalle de un pedido
- `PUT /api/pedidos/{id}/` - Actualiza un pedido
- `PATCH /api/pedidos/{id}/` - Actualiza parcialmente
- `DELETE /api/pedidos/{id}/` - Elimina un pedido
- `GET /api/pedidos/por_estado/?estado=pendiente` - Filtra por estado
- `POST /api/pedidos/{id}/cambiar_estado/` - Cambia el estado del pedido

### 📋 Detalles de Pedido
- `GET /api/detalles-pedido/` - Lista todos los detalles
- `POST /api/detalles-pedido/` - Crea un nuevo detalle
- `GET /api/detalles-pedido/{id}/` - Detalle específico
- `PUT /api/detalles-pedido/{id}/` - Actualiza un detalle
- `PATCH /api/detalles-pedido/{id}/` - Actualiza parcialmente
- `DELETE /api/detalles-pedido/{id}/` - Elimina un detalle

### 🚚 Proveedores
- `GET /api/proveedores/` - Lista todos los proveedores
- `POST /api/proveedores/` - Crea un nuevo proveedor
- `GET /api/proveedores/{id}/` - Detalle de un proveedor
- `PUT /api/proveedores/{id}/` - Actualiza un proveedor
- `PATCH /api/proveedores/{id}/` - Actualiza parcialmente
- `DELETE /api/proveedores/{id}/` - Elimina un proveedor

### 👥 Empleados
- `GET /api/empleados/` - Lista todos los empleados
- `POST /api/empleados/` - Crea un nuevo empleado
- `GET /api/empleados/{id}/` - Detalle de un empleado
- `PUT /api/empleados/{id}/` - Actualiza un empleado
- `PATCH /api/empleados/{id}/` - Actualiza parcialmente
- `DELETE /api/empleados/{id}/` - Elimina un empleado
- `GET /api/empleados/por_cargo/?cargo=vendedor` - Filtra por cargo

## 🧪 Ejemplos de Uso con Postman

### 1. Registrar Usuario
```json
POST http://127.0.0.1:8000/api/auth/register/

{
    "username": "admin",
    "email": "admin@example.com",
    "password": "Admin123!",
    "password2": "Admin123!",
    "first_name": "Admin",
    "last_name": "User"
}
```

### 2. Login
```json
POST http://127.0.0.1:8000/api/auth/login/

{
    "username": "admin",
    "password": "Admin123!"
}
```
**Guarda el `access_token` de la respuesta**

### 3. Crear un Cliente (con token)
```json
POST http://127.0.0.1:8000/api/clientes/
Headers: Authorization: Bearer {tu_access_token}

{
    "nombre": "Juan",
    "apellido": "Pérez",
    "email": "juan@example.com",
    "telefono": "555-1234",
    "direccion": "Calle Principal 123",
    "ciudad": "Ciudad de México",
    "pais": "México",
    "activo": true
}
```

### Crear una Categoría (POST)
```json
POST http://127.0.0.1:8000/api/categorias/
Headers: Authorization: Bearer {tu_access_token}

{
    "nombre": "Electrónica",
    "descripcion": "Productos electrónicos",
    "activo": true
}
```

### Crear un Producto (POST)
```json
POST http://127.0.0.1:8000/api/productos/
Headers: Authorization: Bearer {tu_access_token}

{
    "nombre": "Laptop HP",
    "descripcion": "Laptop HP 15 pulgadas",
    "categoria": 1,
    "precio": "15999.99",
    "stock": 50,
    "codigo_sku": "LAP-HP-001",
    "activo": true
}
```

### Crear un Pedido con Items (POST)
```json
POST http://127.0.0.1:8000/api/pedidos/
Headers: Authorization: Bearer {tu_access_token}

{
    "cliente": 1,
    "estado": "pendiente",
    "direccion_envio": "Calle Principal 123, Ciudad de México",
    "notas": "Entrega en horario laboral",
    "items": [
        {
            "producto": 1,
            "cantidad": 2,
            "precio_unitario": "15999.99"
        }
    ]
}
```

### Actualizar Estado de Pedido (POST)
```json
POST http://127.0.0.1:8000/api/pedidos/1/cambiar_estado/
Headers: Authorization: Bearer {tu_access_token}

{
    "estado": "enviado"
}
```

### Crear un Proveedor (POST)
```json
POST http://127.0.0.1:8000/api/proveedores/
Headers: Authorization: Bearer {tu_access_token}

{
    "nombre": "Carlos González",
    "empresa": "Tech Supply SA",
    "email": "contacto@techsupply.com",
    "telefono": "555-5678",
    "direccion": "Av. Industrial 456",
    "ciudad": "Guadalajara",
    "pais": "México",
    "activo": true,
    "productos": [1, 2]
}
```

## 🔍 Filtros y Búsquedas

**⚠️ Recuerda incluir el token en todos los requests:**
```
Headers: Authorization: Bearer {tu_access_token}
```

### Filtrar productos por categoría
```
GET /api/productos/?categoria=1
```

### Buscar clientes por nombre
```
GET /api/clientes/?search=Juan
```

### Ordenar productos por precio
```
GET /api/productos/?ordering=precio
```

### Filtrar pedidos por estado
```
GET /api/pedidos/?estado=pendiente
```

### Paginación
```
GET /api/productos/?page=2
```

## 📁 Estructura

```
prueba/
├── apps/core/
│   ├── models.py          # 7 Modelos
│   ├── serializers.py     # Serializers REST
│   ├── views.py           # ViewSets CRUD
│   ├── urls.py            # Rutas API
│   └── admin.py           # Panel admin
├── config/
│   ├── settings.py        # Configuración
│   └── urls.py            # URLs principales
├── manage.py
└── requirements.txt
```

## 🛠️ Tecnologías

- Django 5.0
- Django REST Framework 3.14
- Simple JWT 5.3.1 (Autenticación)
- SQLite
- Django CORS Headers
- Pillow

## 📦 Comandos Útiles

```powershell
# Crear migraciones
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Ejecutar servidor
python manage.py runserver

# Abrir shell de Django
python manage.py shell
```

## 🔐 Configuración de API

- **Paginación**: 10 items por página
- **Permisos**: AllowAny (cambiar en producción)
- **CORS**: Habilitado para todos los orígenes (cambiar en producción)
- **Formatos**: JSON y Browsable API

## 🌐 Browsable API

Accede desde el navegador a `http://127.0.0.1:8000/api/` para explorar la API con la interfaz de Django REST Framework.

**Para endpoints protegidos**: Primero haz login en `/api/auth/login/` desde Postman, copia el `access_token`, y luego podrás usar el navegador.

## 🔐 Configuración de Seguridad

- **Tokens de acceso**: Expiran en 1 hora
- **Tokens de refresh**: Expiran en 7 días
- **Autenticación requerida**: Todos los endpoints de CRUD requieren token
- **Endpoints públicos**: Solo registro y login

---

**¡API REST con JWT lista para probar en Postman!** 🚀

