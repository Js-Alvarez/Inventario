# 📦 Sistema de Gestión de Inventario

Proyecto desarrollado en Python para administrar un inventario de productos desde la consola.

La aplicación permite agregar, buscar, modificar y eliminar productos, además de consultar el stock disponible. Fue creada como práctica para mejorar mis conocimientos en programación, organización de proyectos y manejo de datos.

## 🚀 Funcionalidades

* Agregar productos al inventario.
* Buscar productos registrados.
* Modificar información existente.
* Eliminar productos.
* Mostrar todos los productos cargados.
* Consultar cantidades disponibles en stock.
* Validar datos ingresados por el usuario para evitar errores.

---

## 🛠️ Tecnologías Utilizadas

* Python 3
* Colorama
* Git
* GitHub

---


## 📂 Estructura del Proyecto

Inventario/
│
│_ .gitignore
│_ README.md
│_ actualizarProducto.py
│_ agregarProductos.py
│_ baseDatos.py
│_ buscarproducto.py
│_ eliminarProducto.py
│_ main.py
│_ menu.py
│_ mostrarProductos.py
│_ reportarCantidad.py
│_ requirements.txt
│_ validaciones.py


### Descripción de los módulos
El proyecto utiliza una base de datos local SQLite (inventario.db) para almacenar la información de los productos de forma persistente, permitiendo conservar los datos entre ejecuciones sin necesidad de instalar servidores o configuraciones adicionales.
---

## ⚙️ Instalación

### Clonar el repositorio

```bash
git clone https://github.com/vllanes/Inventario.git
cd Inventario
```

### Crear un entorno virtual

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
python -m venv venv
venv\Scripts\activate
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

### Ejecutar el programa

```bash
python main.py
```

---

## 📚 Lo que practiqué en este proyecto

* Organización de código en múltiples archivos.
* Uso de funciones para reutilizar lógica.
* Validación de datos ingresados por teclado.
* Manejo básico de errores con `try-except`.
* Persistencia de datos entre ejecuciones.
* Uso de Git para control de versiones.

---

## 👨‍💻 Autor

** Alvarez Jesica**

GitHub:https://github.com/Js-Alvarez

LinkedIn: www.linkedin.com/in/alvarez-jesica

# Inventario
