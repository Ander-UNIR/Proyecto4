# Proyecto 4 -- CI/CD con Flask y Docker

Autor: Ander Marin\
Repositorio: https://github.com/Ander-UNIR/Proyecto4/
Imagen Docker Hub: https://hub.docker.com/repository/docker/anderunir/proyecto4/

------------------------------------------------------------------------

## Descripción del proyecto

Este proyecto consiste en una aplicación backend desarrollada con
**Flask**, contenedorizada con **Docker** y desplegada mediante un
pipeline de **CI/CD con GitHub Actions**.

La aplicación responde con un mensaje de saludo cuando se accede a la
ruta raíz `/`.

El objetivo del proyecto es automatizar:

-   Construcción de la imagen Docker
-   Ejecución de pruebas automatizadas
-   Publicación de la imagen en Docker Hub

------------------------------------------------------------------------

## Tecnologías utilizadas

-   Python 3.12
-   Flask
-   Docker
-   GitHub Actions (CI/CD)
-   Docker Hub

------------------------------------------------------------------------

## Estructura del proyecto

    Proyecto4/
    │
    ├── app.py
    ├── requirements.txt
    ├── Dockerfile
    ├── README.md
    ├── tests/
    │   └── test_app.py
    └── .github/
        └── workflows/
            └── ci-cd.yml

------------------------------------------------------------------------

## Ejecución en local (sin Docker)

1. Crear entorno virtual:

``` bash
python -m venv .venv
```

2. Activar entorno (Windows):

``` bash
.\.venv\Scripts\activate
```

3. Instalar dependencias:

``` bash
pip install -r requirements.txt
```

4. Ejecutar la aplicación:

``` bash
python app.py
```

Acceder a: http://127.0.0.1:5000/

------------------------------------------------------------------------

## Ejecutar pruebas

``` bash
pytest -q
```

------------------------------------------------------------------------

## Construir y ejecutar con Docker (manual)

### Construir imagen

``` bash
docker build -t proyecto4 .
```

### Ejecutar contenedor

``` bash
docker run --rm -p 5000:5000 proyecto4
```

Acceder a: http://127.0.0.1:5000/

------------------------------------------------------------------------

## Imagen publicada en Docker Hub

La imagen se genera automáticamente mediante GitHub Actions y se publica
en:

anderunir/proyecto4:latest

Para descargarla:

``` bash
docker pull anderunir/proyecto4:latest
```

Para ejecutarla:

``` bash
docker run --rm -p 5000:5000 anderunir/proyecto4:latest
```

------------------------------------------------------------------------

## Pipeline CI/CD

El workflow configurado en `.github/workflows/ci-cd.yml` realiza
automáticamente:

1.  Checkout del código.
2.  Instalación de dependencias.
3.  Ejecución de pruebas con pytest.
4.  Construcción de imagen Docker.
5.  Login en Docker Hub mediante secrets.
6.  Push automático de la imagen con tag:
    -   latest
    -   commit SHA

El pipeline se ejecuta automáticamente al hacer push a la rama `main`.

------------------------------------------------------------------------

## Secrets configurados en GitHub

-   DOCKERHUB_USERNAME
-   DOCKERHUB_TOKEN

Estos secrets permiten autenticarse en Docker Hub desde el workflow.

------------------------------------------------------------------------

## Conclusión

Se ha implementado un flujo completo de integración y entrega 
continua (CI/CD), automatizando la construcción, prueba y
publicación de una aplicación Flask ejecutada dentro de un 
contenedor Docker.