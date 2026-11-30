# API del Taller de Motocicletas

Proyecto para administrar clientes, motocicletas, mecánicos, órdenes de trabajo,
servicios y repuestos. La API organiza las capas por recurso, siguiendo la
estructura del proyecto de referencia:

- `Models/`: modelo y campos de cada tabla;
- `Services/`: operaciones y reglas de negocio de cada recurso y consulta;
- `Controllers/`: validación de la solicitud y preparación de respuestas;
- `Routes/`: Blueprints con los endpoints HTTP;
- `app/repositorios/`: consultas y transacciones MySQL compartidas;
- `app/`: configuración Flask, conexión y documentación OpenAPI.

## Preparar la base de datos

Consulta el modelo en database/modelo.md. La base contiene ocho tablas relacionadas.
Primero crea una base llamada
taller_motos. En Aiven, créala en Connect > Databases > Create database. En una
instalación local puedes ejecutar:

    CREATE DATABASE taller_motos CHARACTER SET utf8mb4;

Selecciona taller_motos y ejecuta en este orden:

1. database/esquema.sql
2. database/datos_prueba.sql

El primer archivo crea las tablas y relaciones. El segundo carga clientes,
motos, órdenes, servicios y repuestos para practicar las consultas.

## Ejecutar en el computador

Instala Python 3.10 o posterior y MySQL. Abre una terminal en esta carpeta:

    py -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    Copy-Item .env.example .env

Edita .env con el host, puerto, usuario, contraseña y nombre de base de datos.
Para MySQL local deja MYSQL_SSL_CA vacío. Inicia la API:

    py servidor.py

Abre http://127.0.0.1:5000/docs para ver Swagger. La dirección
http://127.0.0.1:5000/api/salud confirma si la API llega a MySQL.

## Crear MySQL en Aiven

1. En Aiven crea un servicio MySQL. Escoge una región cercana a la de Render.
2. Abre Connect > Databases y crea taller_motos.
3. En Overview copia Host, Port, User y Password. Guarda la contraseña en un
   lugar privado.
4. Descarga el certificado CA desde la sección de conexión.
5. En MySQL Workbench o DBeaver crea una conexión con esos datos y configura
   SSL con el certificado CA. Selecciona taller_motos.
6. Ejecuta database/esquema.sql y después database/datos_prueba.sql.
7. Comprueba que aparecen ocho tablas y que clientes tiene tres registros.

Aiven cifra el tráfico hacia MySQL. La API valida el certificado del servidor
cuando se configura MYSQL_SSL_CA con el archivo CA.

## Publicar en Render

Render toma el código desde un repositorio Git. Crea un repositorio nuevo para
esta carpeta Api taller. No subas .env ni la contraseña. Desde una terminal
abierta en Api taller, publica el código:

    git init
    git add .
    git commit -m "Primera version de la API del taller"
    git branch -M main
    git remote add origin DIRECCION_DE_TU_REPOSITORIO
    git push -u origin main

En Render:

1. Selecciona New > Web Service y conecta ese repositorio.
2. Usa Runtime Python 3.
3. Build Command: pip install -r requirements.txt
4. Start Command: gunicorn --bind 0.0.0.0:$PORT servidor:app
5. En Environment agrega MYSQL_HOST, MYSQL_PORT, MYSQL_USER, MYSQL_PASSWORD,
   MYSQL_DB y MYSQL_SSL_CA.
6. Sube el CA de Aiven en Environment > Secret Files, con nombre ca.pem.
   Configura MYSQL_SSL_CA como /etc/secrets/ca.pem.
7. Guarda y despliega. Cuando Render muestre la URL del servicio, abre
   TU-URL/api/salud y TU-URL/docs.

Para limitar quién puede conectarse a MySQL, consulta la pestaña Connect >
Outbound del servicio Render y agrega esos rangos IP a la lista permitida del
servicio Aiven. Aiven deja el filtro abierto por defecto; si lo cambias,
recuerda incluir todas las direcciones de salida de Render.

## Conectar Flutter

Desde la carpeta del proyecto Flutter, descarga primero la dependencia HTTP:

    flutter pub get

En Android Emulator, la dirección inicial de la aplicación apunta a la API local
del computador. Cuando Render esté activo, ejecuta la aplicación Flutter con la
URL del API:

    flutter run --dart-define=URL_API=https://TU-SERVICIO.onrender.com/api

Para compilar el instalador Android:

    flutter build apk --dart-define=URL_API=https://TU-SERVICIO.onrender.com/api

Flutter envía solicitudes HTTP a Flask. La aplicación no se conecta a MySQL.

## Guías oficiales

- [Conectar Python con Aiven MySQL](https://aiven.io/docs/products/mysql/howto/connect-with-python)
- [Certificados TLS de Aiven](https://aiven.io/docs/platform/concepts/tls-ssl-certificates)
- [Desplegar Flask en Render](https://render.com/docs/deploy-flask)
- [Variables de entorno de Render](https://render.com/docs/configure-environment-variables)
- [Direcciones de salida de Render](https://render.com/docs/outbound-ip-addresses)
- [Restringir IP en Aiven](https://aiven.io/docs/platform/howto/restrict-access)

## Endpoints y consultas

Los recursos clientes, motocicletas, mecanicos, ordenes, servicios, repuestos,
detalle_servicios y detalle_repuestos tienen GET de lista, GET de registro,
POST, PUT y DELETE. Todos aparecen en /docs.

Hay nueve consultas relacionadas:

- /api/consultas/motocicletas/1/historial
- /api/consultas/clientes/1/historial
- /api/consultas/ordenes/pendientes
- /api/consultas/servicios/periodo?desde=2026-01-01&hasta=2026-12-31
- /api/consultas/ordenes/1/repuestos
- /api/consultas/mecanicos/ordenes
- /api/consultas/ordenes/1/costo
- /api/consultas/motocicletas/pendientes
- /api/consultas/ordenes/1/detalle

## Reglas de negocio

Además de las relaciones entre las tablas, la API aplica estas reglas:

1. La placa de una motocicleta y el documento de un cliente o mecánico no se
   repiten.
2. Solo se puede asignar a una orden un mecánico activo.
3. No se agregan servicios inactivos a una orden.
4. El inventario no puede quedar negativo. Al usar, cambiar o quitar un repuesto,
   la existencia se actualiza en la misma transacción MySQL.
5. Una orden cerrada no admite cambios, detalles nuevos ni eliminación.
6. Las cantidades son mayores que cero y los precios no son negativos.
7. Una orden se cierra cuando tiene un mecánico asignado y al menos un servicio.
8. Los estados permitidos son pendiente, en_proceso y cerrada. Una orden atendida
   no vuelve a pendiente.
9. MySQL impide borrar registros que todavía tienen datos relacionados.
