# Sistema de Registro de Puntos de Interés con Base de Datos Geoespacial

## Descripción del Proyecto

El presente proyecto consiste en el desarrollo de una aplicación web que permite registrar, consultar y visualizar puntos de interés (POI) con ubicación geográfica. Cada punto contiene información como nombre, descripción, categoría y coordenadas.

La solución se implementa utilizando contenedores Docker, donde cada componente del sistema se ejecuta de forma independiente. Esto permite una mejor organización, escalabilidad y facilidad de despliegue.

Además, el sistema incluye una visualización en mapa interactivo que permite observar los puntos registrados de manera similar a aplicaciones de mapas.

---

## Objetivo

Diseñar e implementar una aplicación que permita:

* Registrar puntos de interés con ubicación geográfica
* Consultar los puntos registrados
* Filtrar puntos por proximidad
* Visualizar los puntos en un mapa interactivo
* Ejecutar el sistema completo mediante Docker Compose

---

## Arquitectura del Sistema

El sistema está compuesto por los siguientes elementos:

Usuario (Navegador)
↓
Nginx (Proxy Reverso)
↓
Backend API (FastAPI)
↓
PostgreSQL + PostGIS (Base de datos)

---

## Tecnologías Utilizadas

* Backend: FastAPI (Python)
* Base de datos: PostgreSQL con extensión PostGIS
* Proxy web: Nginx
* Contenedores: Docker
* Orquestación: Docker Compose
* Frontend: HTML y JavaScript
* Librería de mapas: Leaflet
* Proveedor de mapas: OpenStreetMap

---

## Requisitos Previos

* Docker Desktop instalado
* WSL (en caso de usar Windows)
* Navegador web

---

## Instalación y Ejecución

1. Ubicarse en la carpeta del proyecto:

```bash
cd proyecto-poi
```

2. Crear el archivo `.env` con las siguientes variables:

```env
POSTGRES_DB=poi_db
POSTGRES_USER=poi_user
POSTGRES_PASSWORD=poi_password
DB_PORT=5432
```

3. Levantar los contenedores:

```bash
docker compose up -d --build
```

4. Detener los contenedores:

```bash
docker compose down
```

---

## Acceso a la Aplicación

* Endpoint base: http://localhost/
* Página principal: http://localhost
* Listado de puntos: http://localhost/puntos
* Búsqueda por proximidad: http://localhost/puntos-cercanos
* Visualización en mapa: http://localhost/mapa
* Documentación de la API: http://localhost/docs

---

## Funcionalidades Implementadas

Registro de puntos:
Permite agregar nuevos puntos de interés con nombre, descripción, categoría y coordenadas.

Listado de puntos:
Permite consultar todos los puntos almacenados en la base de datos.

Búsqueda por proximidad:
Se pueden obtener puntos cercanos a una ubicación específica usando un radio de búsqueda.

Ejemplo:

```
/puntos-cercanos?lat=14.6349&lon=-90.5133&radio=1000
```

Visualización en mapa:
Se implementa un mapa interactivo donde se muestran los puntos registrados mediante marcadores.

Registro desde el mapa:
El usuario puede hacer clic sobre el mapa, ingresar información y guardar un nuevo punto directamente.

Carga inicial de datos:
Se cargan 5 registros de ejemplo al iniciar el sistema mediante un script SQL.

Filtro por categoría:
Permite obtener puntos de interés según su categoría mediante un endpoint específico.

Ejemplo:

/puntos-categoria?categoria=cultural
---

## Persistencia de Datos

Se utiliza un volumen de Docker llamado:

```
db_data
```

Esto permite que los datos se mantengan aunque los contenedores sean eliminados.

---

## Comunicación entre Servicios

Los contenedores se comunican a través de una red personalizada llamada:

```
app_network
```

Esto permite que los servicios se conecten entre sí utilizando sus nombres internos.

---

## Uso de Funciones Geoespaciales

Se utiliza la extensión PostGIS para manejar información geográfica.

Se emplea la función:

```
ST_DWithin
```

Esta función permite determinar si dos ubicaciones se encuentran dentro de una distancia específica, facilitando la implementación de búsquedas geoespaciales basadas en proximidad.

---

## Estructura del Proyecto

```
proyecto-poi/
│
├── backend/
│   ├── Dockerfile
│   └── app/
│       ├── main.py
│       └── index.html
│
├── db/
│   └── init.sql
│
├── nginx/
│   └── nginx.conf
│
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## Dificultades Encontradas

* Problemas con la construcción de imágenes en Docker
* Configuración de conexión entre contenedores
* Manejo de coordenadas geoespaciales
* Integración del mapa con el backend

---

## Soluciones Aplicadas

* Limpieza de cache de Docker
* Uso de nombres de servicio para conexión interna
* Uso de funciones ST_X y ST_Y para obtener coordenadas
* Implementación de Leaflet para la visualización

---

## Demostración

Para la demostración se debe mostrar:

1. Ejecución del comando:

```
docker compose up -d --build
```

2. Acceso a la aplicación en el navegador
3. Visualización del mapa
4. Registro de un nuevo punto desde el mapa
5. Consulta de los endpoints
6. Detención de los contenedores

---

## Conclusión

El sistema desarrollado cumple con los requisitos establecidos, integrando una arquitectura basada en contenedores, una base de datos geoespacial y una interfaz visual interactiva. Además, se logró una correcta comunicación entre los servicios, persistencia de datos y una solución funcional aplicable a escenarios reales.

---

