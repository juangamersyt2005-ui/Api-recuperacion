# API REST del taller de motocicletas

Backend en Flask organizado por capas. Flutter se comunica con la API por HTTP; la API se conecta a MySQL.

## Carpetas principales

- `Routes/`: direcciones y m?todos HTTP.
- `Controllers/`: respuestas de cada endpoint.
- `Models/`: campos de cada tabla.
- `Services/`: validaciones y reglas de negocio.
- `app/`: conexi?n MySQL, consultas compartidas y Swagger.
- `database/`: esquema y datos de prueba entregados.

## Base de datos

La API usa la base indicada en la configuraci?n local `.env` y respeta sus tablas. El archivo `.env` y el certificado `ca.pem` son privados y no se suben a Git.

- `database/esquema.sql`: crea las ocho tablas y sus relaciones.
- `database/datos_prueba.sql`: contiene los registros de ejemplo del SQL entregado. Se ejecuta una sola vez en una base vac?a.
- `database/modelo.md`: enumera campos y relaciones.

## Ejecutar la API

Desde esta carpeta, con Python instalado:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
py app.py
```

La API local queda en `http://127.0.0.1:5000`. La ruta `/api/salud` confirma la conexi?n con MySQL.

## CRUD

Cada recurso tiene estas rutas:

- `GET /api/RECURSO`: consultar todos.
- `POST /api/RECURSO`: crear.
- `GET /api/RECURSO/ID`: consultar uno.
- `PUT /api/RECURSO/ID`: actualizar.
- `DELETE /api/RECURSO/ID`: eliminar cuando las relaciones lo permitan.

Recursos: `clientes`, `motocicletas`, `mecanicos`, `ordenes`, `servicios`, `repuestos`, `detalle_servicios` y `detalle_repuestos`.

## Consultas relacionadas del proyecto

- Historial de servicios por motocicleta.
- Historial de mantenimiento por cliente.
- ?rdenes pendientes.
- Servicios realizados en un per?odo.
- Repuestos usados en una orden.
- ?rdenes por mec?nico.
- Costo total de una orden.
- Motocicletas con ?rdenes pendientes.
- Detalle completo de una orden.

## Swagger

La ruta inicial `GET /` muestra la lista de todos los endpoints y sus m?todos.

- Interfaz para probar la API: `/docs`.
- Documento OpenAPI: `/openapi.json`.
- Copia del documento: `swagger.json`.

## Publicar en Render

El repositorio de GitHub ya contiene el proyecto. En Render crea un Web Service desde la rama `main` y configura:

- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn --bind 0.0.0.0:$PORT servidor:app`
- Health Check Path: `/api/salud`

Agrega en Render las variables de conexi?n que usa `.env` y el certificado CA como Secret File. Configura `MYSQL_SSL_CA` con la ruta que Render asigna al archivo. No publiques `.env`, contrase?as ni `ca.pem`.
