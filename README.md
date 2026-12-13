# Juego: Adivina el Número

## 1. Descripción del proyecto

El proyecto consiste en desarrollar un programa en Python capaz de adivinar el número que piensa una persona, utilizando un algoritmo de búsqueda binaria.

El usuario piensa un número entre 1 y 100 y el programa realiza diferentes intentos hasta encontrarlo, recibiendo indicaciones del usuario para saber si el número propuesto es mayor, menor o correcto.

## 2. Objetivo general

Desarrollar un programa en Python que permita adivinar un número mediante estructuras condicionales y repetitivas, aplicando los fundamentos de la lógica de programación.

## 3. Funcionamiento del programa

El programa sigue el siguiente procedimiento:

1. Muestra un menú principal con las opciones disponibles.
2. Permite comenzar el juego, consultar las instrucciones o salir.
3. Inicializa el intervalo de búsqueda entre 1 y 100.
4. Calcula un número intermedio entre los límites establecidos.
5. Solicita una respuesta: mayor, menor o correcto.
6. Valida la respuesta ingresada por el usuario.
7. Actualiza los límites del intervalo según la respuesta.
8. Repite el procedimiento hasta encontrar el número.
9. Muestra un mensaje de finalización y el número de intentos realizados.

## 4. Herramientas utilizadas

- **Lenguaje de programación:** Python.
- **Entorno de desarrollo:** Spyder.
- **Control de versiones:** GitHub.
- **Diagramas:** Representación gráfica de las funciones y la arquitectura del sistema.

## 5. Organización del proyecto

El repositorio está organizado en carpetas para diferenciar las versiones del programa:

- `version_1/`: contiene el código y el diagrama de la primera versión.
- `version_final/`: contiene el código organizado en dos archivos Python y los diagramas definitivos.
- `videos/version_1/`: contiene los enlaces a los videos de la primera versión.
- `videos/version_final/`: contiene los archivos de documentación con los enlaces a los videos de explicación y demostración de la versión final.
- `README.md`: contiene la documentación general del proyecto.

## 6. Versiones del proyecto

El proyecto tuvo una primera versión desarrollada en un solo archivo, denominado `adivina_el_numero.py`, que contenía toda la lógica del juego.

Posteriormente, se realizó una mejora en la organización del código, separándolo en dos archivos:

- `principal.py`: encargado de controlar el menú principal y la ejecución del programa.
- `funciones.py`: contiene las funciones que permiten mostrar las instrucciones, validar las respuestas y desarrollar el juego.

Esta modificación permitió organizar mejor el código, facilitar su comprensión y mejorar su mantenimiento.

**Nota:** Se conserva la primera versión como evidencia de la evolución del proyecto. La versión final corresponde a los archivos `principal.py` y `funciones.py`, ubicados en la carpeta `version_final/`.

## 7. Diagramas del proyecto

Los siguientes diagramas representan el funcionamiento de las principales partes del programa y la relación entre sus componentes.

- [Diagrama del menú principal](version_final/Diagrama_2_menu_principal.png)
- [Diagrama de la función mostrar instrucciones](version_final/Diagrama_Funcion_Instrucciones.png)
- [Diagrama de la función validar respuesta](version_final/Diagrama_Funcion_Respuesta.png)
- [Diagrama de la función jugar](version_final/Diagrama_Flujo_Funcion_Jugar.png)
- [Diagrama de arquitectura del sistema](version_final/Diagrama_Arquitectura_Adivina_El_Numero.png)

## 8. Conceptos de programación aplicados

- Variables y tipos de datos.
- Operadores aritméticos y relacionales.
- Estructuras condicionales (`if`, `elif`, `else`).
- Estructuras repetitivas (`while`).
- Funciones.
- Entrada y salida de datos (`input` y `print`).
- Validación de respuestas.
- Contador de intentos.
- Algoritmo de búsqueda binaria.

## 9. Cómo ejecutar el programa

1. Descargar o clonar el repositorio.
2. Abrir la carpeta `version_final/` en Spyder.
3. Verificar que los archivos `principal.py` y `funciones.py` estén en la misma carpeta.
4. Ejecutar el archivo `principal.py`.

## 10. Autor

Cristofer Herrera

Proyecto académico de Lógica de Programación.
Fecha de entrega: 13 de diciembre de 2026.

## 11. Videos de la versión final

### Video de explicación
Presentación de la estructura del proyecto, funcionamiento del código y explicación de los diagramas.

[Ver video de explicación](videos/version_final/video_explicacion.md)

### Video de demostración
Demostración práctica del funcionamiento del programa en Python.

[Ver video de demostración](videos/version_final/video_demostracion.md)
