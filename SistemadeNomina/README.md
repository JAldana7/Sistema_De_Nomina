Autor: Johan Aldana
Fecha: 10/04/2026
Fuente: Autoria propia

# Sistema de Nómina con Python

## Descripción

Este proyecto consiste en el desarrollo de un sistema de nómina utilizando Python, aplicando Programación Orientada a Objetos (POO) y una arquitectura organizada en capas (MVC).

El sistema permite gestionar empleados de diferentes tipos, calcular salarios y administrar bonificaciones de manera dinámica.

---

## Funcionalidades del sistema

- Inicio de sesión básico
- Registro de empleados:
  - Empleado de tiempo completo
  - Empleado por horas
  - Empleado por comisión
  - Empleado tiempo completo bonificado
- Cálculo automático de salarios
- Gestión de bonificaciones
- Visualización en tabla de empleados
- Detalles individuales por empleado
- Persistencia de datos mediante archivo JSON

---

## Conceptos aplicados

- Programación Orientada a Objetos (POO)
  - Encapsulamiento
  - Herencia
  - Polimorfismo
- Clases abstractas
- Sobrecarga de métodos (`mostrar_informacion`, `calcular_salario`)
- Arquitectura MVC (Model - View - Controller)
- Manejo de archivos JSON
- Interfaces gráficas con Tkinter

---

## Estructura del proyecto

- Ejercicio_3_SISTEMADENOMINA
 - controllers
   - login_controller.py
   - nomina_contoller.py
 - models
   - empleado.py
   - usuario.py
 - utils
   - helpers.py 
   - json_utils.py
 - views
   - login_view.py
   - app_nomina_view.py
 - empleados.json 
 - main.py


---

## Ejecución

1. Ejecutar el archivo principal:
    - main.py

2. Credenciales por defecto:
    - usuario: programacion
    - contraseña: programacion 