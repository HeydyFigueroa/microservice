# Proyecto de Microservicios con Django

Este proyecto está compuesto por dos servicios independientes desarrollados con Django y Django REST Framework:

- **Servicio de Productos**
- **Servicio de Carrito**

Cada servicio se ejecuta por separado en un puerto distinto y cuenta con su propia base de datos local.

---

## Requisitos

Antes de ejecutar los servicios, asegúrate de tener instalado:

- Python 3.10 o superior
- pip
- entorno virtual recomendado

---

## Estructura del proyecto

```text
servicio_productos/
servicio_carrito/
````

Cada carpeta representa un servicio independiente.

---

# Ejecutar el Servicio de Productos

## 1. Entrar al directorio del servicio

```bash
cd servicio_productos
```

## 2. Crear entorno virtual

```bash
python -m venv venv
```

## 3. Activar entorno virtual

### En Linux / macOS

```bash
source venv/bin/activate
```

### En Windows

```bash
venv\Scripts\activate
```

## 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 5. Aplicar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

## 6. Ejecutar el servicio

```bash
python manage.py runserver 8000
```

El servicio quedará disponible en:

```text
http://localhost:8000
```

---

# Ejecutar el Servicio de Carrito

## 1. Entrar al directorio del servicio

```bash
cd servicio_carrito
```

## 2. Crear entorno virtual

```bash
python -m venv venv
```

## 3. Activar entorno virtual

### En Linux / macOS

```bash
source venv/bin/activate
```

### En Windows

```bash
venv\Scripts\activate
```

## 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 5. Aplicar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

## 6. Ejecutar el servicio

```bash
python manage.py runserver 8001
```

El servicio quedará disponible en:

```text
http://localhost:8001
```

---

# Ejecución simultánea

Para que el sistema funcione correctamente, ambos servicios deben estar ejecutándose al mismo tiempo:

* **Servicio de Productos** en el puerto `8000`
* **Servicio de Carrito** en el puerto `8001`

Se recomienda abrir dos terminales distintas y levantar cada servicio por separado.

---

# Orden recomendado de ejecución

1. Iniciar el **Servicio de Productos**
2. Iniciar el **Servicio de Carrito**

Esto es importante porque el servicio de carrito se comunica con el servicio de productos.

---

# Notas importantes

* Cada servicio funciona como un proyecto independiente.
* Cada uno tiene su propia base de datos SQLite local.
* Si es la primera vez que se ejecuta el proyecto, se deben correr las migraciones antes de iniciar el servidor.
* El servicio de carrito depende de que el servicio de productos esté disponible en ejecución.

---

# Puertos usados

* **Servicio de Productos:** `8000`
* **Servicio de Carrito:** `8001`
