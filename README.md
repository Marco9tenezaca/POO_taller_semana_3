# Tarea Semana 3: Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Nombre:** Marco David Tenezaca Mainato

## Descripción de los programas desarrollados

El proyecto implementa un sistema básico para gestionar información de mascotas (`nombre`, `especie` y `edad`) mediante dos enfoques distintos en Python:

1. **Programación Tradicional (`1_programacion_tradicional/tradicional.py`):** Resuelve el registro y visualización de mascotas solicitando los datos por teclado y procesándolos mediante funciones (`registrar_mascota`, `mostrar_mascota`, `main`) y estructuras de datos simples, sin utilizar clases ni objetos.
2. **Programación Orientada a Objetos (`2_programacion_poo/mascota.py` y `2_programacion_poo/main.py`):** Modela la entidad mascota mediante la clase `Mascota` (con atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`), instanciando objetos en `main.py` para invocar su comportamiento.

## Reflexión sobre las diferencias entre Programación Tradicional y POO

- **Organización del código:** La programación tradicional organiza la lógica alrededor de funciones que operan sobre datos externos, lo cual resulta directo y rápido para scripts pequeños o tareas puntuales. En cambio, la POO agrupa los datos (atributos) y los comportamientos (métodos) dentro de una misma clase, facilitando la modularidad y el mantenimiento cuando el sistema crece.
- **Modelado del problema y reutilización:** Con clases y objetos, cada instancia representa una entidad concreta con su propio estado y acciones (como `mostrar_informacion()` y `hacer_sonido()`), lo que hace más natural extender funcionalidades o reutilizar componentes en otras partes del proyecto sin duplicar lógica.
