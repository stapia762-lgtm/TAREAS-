#EVALUACION EN CONTACTO CON EL DOCENTE

SANTIAGO TAPIA

13/12/2026

PROYECTO GENERADOR SEGURO DE CONTRASEÑAS

INTRODUCCION.

En la actualidad, la tecnología forma parte fundamental de nuestra vida cotidiana, especialmente en el uso de plataformas digitales, redes sociales, aplicaciones y servicios en línea. Debido a esto, la protección de la información personal se ha convertido en una necesidad importante, ya que muchas personas utilizan contraseñas fáciles de recordar, pero también fáciles de adivinar, lo que puede poner en riesgo la seguridad de sus cuentas y datos personales.

Ante esta problemática, desarrollé el proyecto denominado Generador Seguro de Contraseñas, utilizando el lenguaje de programación Python y el entorno de desarrollo Visual Studio Code. Este programa tiene como finalidad facilitar la creación de contraseñas aleatorias y personalizadas, permitiendo al usuario seleccionar la longitud y los tipos de caracteres que desea incorporar, como letras mayúsculas, letras minúsculas, números y caracteres especiales.

Durante el desarrollo del proyecto apliqué conocimientos básicos de programación, como variables, funciones, estructuras condicionales, ciclos repetitivos, validaciones y utilización de bibliotecas. También incorporé el módulo secrets de Python, que permite generar valores aleatorios con características adecuadas para aplicaciones relacionadas con la seguridad informática.

Además, mediante la elaboración de los diagramas de casos de uso, flujo y arquitectura de software, pude comprender mejor la organización y el funcionamiento del programa antes de su implementación.

Con este proyecto busco demostrar cómo la programación puede convertirse en una herramienta útil para resolver problemas de la vida cotidiana, aportando una solución tecnológica que contribuya a mejorar los hábitos de seguridad digital y a proteger la información personal de los usuarios.

Objetivos del proyecto

Objetivo general:

Desarrollar un programa generador seguro de contraseñas mediante el lenguaje de programación Python, que permita crear claves aleatorias y personalizadas a través de diferentes opciones de configuración, contribuyendo a fortalecer la seguridad de las cuentas digitales y a reducir el uso de contraseñas débiles o fáciles de adivinar.

Objetivos específicos:

1. Diseñar y desarrollar un programa en Python que facilite la generación automática de contraseñas seguras.

2. Implementar opciones que permitan al usuario seleccionar la longitud de la contraseña, dentro de un rango establecido de 8 a 64 caracteres.

3. Incorporar diferentes categorías de caracteres, como letras mayúsculas, minúsculas, números y símbolos especiales, para personalizar las contraseñas.

4. Utilizar el módulo secrets de Python para generar caracteres aleatorios mediante un mecanismo apropiado para aplicaciones de seguridad informática.

5. Implementar funciones de validación que permitan controlar los datos ingresados por el usuario y evitar configuraciones incorrectas.

6. Aplicar estructuras condicionales, ciclos repetitivos y funciones para organizar el código y mejorar el funcionamiento del programa.

7. Facilitar la generación de nuevas contraseñas y mostrar los resultados de manera clara para el usuario.

8. Comprobar el funcionamiento del programa mediante pruebas que permitan identificar y corregir posibles errores durante su ejecución.

Explicación de las principales funcionalidades del código

El programa Generador Seguro de Contraseñas fue desarrollado en Python y está compuesto por diferentes instrucciones y funciones que trabajan conjuntamente para permitir la creación de contraseñas personalizadas.

A continuación, explico sus principales funcionalidades:

Importación de bibliotecas

Al inicio del código se utilizan dos bibliotecas:
- secrets: permite seleccionar valores aleatorios mediante mecanismos adecuados para aplicaciones relacionadas con la seguridad informática.
- string: proporciona conjuntos de caracteres, como letras mayúsculas, letras minúsculas y números.
Estas bibliotecas facilitan el proceso de generación de contraseñas sin necesidad de definir manualmente todos los caracteres disponibles.

Función para seleccionar opciones

Mediante la función seleccionar_opcion(mensaje) el programa solicita al usuario que responda preguntas indicando si desea incluir determinadas categorías de caracteres.

Esta función utiliza:

- input(): permite recibir información del usuario.
- strip(): elimina espacios innecesarios.
- lower(): convierte la respuesta a minúsculas.
- while True: repite la pregunta mientras la respuesta no sea válida.
- if: comprueba si la respuesta corresponde a las opciones permitidas.
De esta manera, el programa evita aceptar respuestas incorrectas y facilita la interacción con el usuario.

Función para generar contraseñas

La función generar_contrasena() constituye la parte principal del proyecto, porque se encarga de construir la contraseña de acuerdo con las preferencias seleccionadas.

Su funcionamiento consiste en:

1. Recibir la longitud deseada y las categorías de caracteres seleccionadas.
2. Crear un conjunto de caracteres disponibles.
3. Seleccionar al menos un carácter de cada categoría elegida.
4. Completar los caracteres restantes hasta alcanzar la longitud solicitada.
5. Mezclar aleatoriamente todos los caracteres para evitar un orden predecible.
6. Devolver la contraseña generada.
Para realizar este proceso se utilizan instrucciones como secrets.choice(), que selecciona caracteres aleatorios, y secrets.SystemRandom().shuffle(), que permite mezclar los elementos.

Esta funcionalidad garantiza que las categorías seleccionadas estén representadas en la contraseña generada.

Validación de la longitud de la contraseña

El programa solicita al usuario que ingrese la cantidad de caracteres que desea utilizar.

Se establece un rango permitido de entre 8 y 64 caracteres. Para controlar este dato se utilizan estructuras if, try y except.

Si el usuario introduce una longitud fuera del rango establecido o escribe un dato que no corresponde a un número entero, el programa muestra un mensaje de advertencia y solicita nuevamente la información.

Esto permite evitar errores y garantizar que la longitud ingresada cumpla con las condiciones establecidas.

Selección de los tipos de caracteres

El programa permite personalizar las contraseñas mediante cuatro categorías:
- Letras mayúsculas: A, B, C, D.
- Letras minúsculas: a, b, c, d.
- Números: 0, 1, 2, 3.
- Símbolos especiales: @, #, $, %, entre otros.
El usuario puede decidir cuáles desea incluir. Posteriormente, el programa comprueba que haya seleccionado al menos una categoría antes de continuar con la generación.

Generación y visualización de la contraseña
Una vez que el usuario ha ingresado una longitud válida y seleccionado las categorías de caracteres, el programa ejecuta la función generadora.

El resultado se presenta en pantalla mediante la instrucción print(), mostrando la contraseña que se ha creado.

Esta funcionalidad permite que el usuario obtenga rápidamente una contraseña personalizada sin tener que inventarla manualmente.

Generación de nuevas contraseñas

Finalmente, el programa pregunta al usuario si desea generar otra contraseña.

Mediante un ciclo while True, el sistema puede repetir el proceso de generación sin necesidad de cerrar y volver a ejecutar el programa.

Si el usuario responde que no desea continuar, el programa muestra un mensaje de despedida y finaliza su ejecución.

Relación del impacto tecnológico en la sociedad

Impacto tecnológico del proyecto
El desarrollo de mi proyecto Generador Seguro de Contraseñas representa una pequeña contribución tecnológica en el área de la seguridad informática, debido a que busca solucionar un problema que afecta a muchas personas en la actualidad: la utilización de contraseñas débiles o fáciles de adivinar.

Considero que este programa tiene un impacto positivo en la sociedad porque facilita la creación de contraseñas aleatorias y personalizadas, ayudando a los usuarios a mejorar la protección de sus cuentas digitales y de su información personal.

Entre los principales impactos que puede generar mi programa se encuentran los siguientes:

1. Fortalecimiento de la seguridad digital

El programa permite crear contraseñas que combinan diferentes tipos de caracteres, lo que puede dificultar que otras personas las adivinen. De esta manera, contribuye a mejorar la protección de las cuentas personales.

2. Protección de la información personal

Actualmente almacenamos información importante en correos electrónicos, redes sociales, plataformas educativas y otros servicios digitales. Mi programa ofrece una herramienta que facilita la creación de claves para proteger el acceso a estos espacios.

3. Ahorro de tiempo y facilidad de uso

El generador automatiza el proceso de creación de contraseñas, evitando que el usuario tenga que inventar manualmente una combinación de caracteres. Además, permite personalizar su longitud y composición de acuerdo con sus necesidades.

4. Promoción de buenos hábitos tecnológicos

Este proyecto también busca crear conciencia sobre la importancia de utilizar contraseñas diferentes, aleatorias y suficientemente largas, en lugar de recurrir a datos personales o combinaciones fáciles de recordar y adivinar.

5. Aplicación práctica de la programación

Mediante este proyecto demuestro que los conocimientos adquiridos en programación pueden utilizarse para desarrollar herramientas que respondan a necesidades reales de la sociedad. Además, permite comprender la relación que existe entre la tecnología, la seguridad informática y la protección de datos.

Beneficios que aporta mi programa a la sociedad

Considero que los principales beneficios de mi proyecto son:
- Facilita la creación de contraseñas aleatorias.
- Permite personalizar las claves según las preferencias del usuario.
- Reduce la necesidad de utilizar contraseñas creadas manualmente.
- Contribuye a mejorar los conocimientos sobre seguridad informática.
- Promueve una mayor responsabilidad en la protección de la información digital.
- Demuestra cómo una herramienta desarrollada con programación puede ayudar a resolver problemas cotidianos.

Reflexión 

Desde mi perspectiva, el desarrollo de este programa me permitió comprender que la tecnología no solamente sirve para crear aplicaciones complejas o automatizar grandes procesos, sino también para desarrollar soluciones sencillas que pueden generar beneficios en la vida cotidiana.

Aunque mi programa es una herramienta básica y no garantiza por sí solo la seguridad completa de las cuentas digitales, representa un aporte para fomentar mejores prácticas de protección de información.

También comprendí que, como futuro profesional del área de Ciencia de Datos, es importante desarrollar soluciones tecnológicas considerando no solamente su funcionamiento, sino también su utilidad, seguridad y beneficio para la sociedad.

Conclusión general del desarrollo del proyecto

El desarrollo de mi proyecto Generador Seguro de Contraseñas me permitió poner en práctica los conocimientos adquiridos durante mi formación académica, especialmente en el uso del lenguaje de programación Python. A través de este trabajo aprendí a utilizar variables, funciones, estructuras condicionales, ciclos repetitivos y bibliotecas especializadas para desarrollar un programa que responde a una necesidad relacionada con la seguridad informática.

Asimismo, comprendí la importancia de planificar y organizar un proyecto antes de comenzar a programar, mediante la identificación del problema, el establecimiento de objetivos y la elaboración de diagramas funcionales y de arquitectura.

Finalmente, considero que este proyecto representa una experiencia importante en mi formación como estudiante de Ingeniería en Ciencia de Datos, porque me permitió comprender cómo los conocimientos tecnológicos pueden aplicarse para resolver problemas reales y contribuir positivamente a la sociedad mediante herramientas que faciliten la protección de la información personal.
