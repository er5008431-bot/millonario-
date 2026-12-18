# millonario-
Mi propuesta es crear una herramienta de código abierto que ayude a otros programadores a detectar problemas, analizar código y mejorar sus proyectos.
Objetivo: reunir herramientas útiles para desarrolladores en una sola aplicación sencilla, rápida y gratuita.
Qué incluye?
Funcionalidad	Descripción
Project Summary	Analiza archivos y tamaños.
TODO Scanner	Encuentra tareas pendientes en el código.
Large Files	Detecta archivos demasiado grandes.
Tests	Pruebas automáticas.
README	Documentación en inglés.
MIT License	Licencia de código abierto.
Contributing	Guía para colaboradores.
[devkit-github-project.zip](https://github.com/user-attachments/files/36536315/devkit-github-project.zip)
python -m pip install -e .
devkit summary .
devkit todos .
devkit large-files . --min-size 1
