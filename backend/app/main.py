from fastapi import FastAPI
from fastapi.responses import FileResponse
import psycopg2
import os

app = FastAPI()

# Conexión a la base de datos
def get_connection():
    return psycopg2.connect(
        host="db",
        database=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )

# Endpoint base
@app.get("/")
def root():
    return {"mensaje": "API funcionando"}

# Obtener todos los puntos
@app.get("/puntos")
def obtener_puntos():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, nombre, descripcion, categoria,
               ST_Y(ubicacion::geometry) AS lat,
               ST_X(ubicacion::geometry) AS lon
        FROM puntos_interes;
    """)

    resultados = cursor.fetchall()

    cursor.close()
    conn.close()

    puntos = []
    for fila in resultados:
        puntos.append({
            "id": fila[0],
            "nombre": fila[1],
            "descripcion": fila[2],
            "categoria": fila[3],
            "lat": fila[4],
            "lon": fila[5]
        })

    return puntos

# Crear punto
@app.post("/puntos")
def crear_punto(nombre: str, descripcion: str, categoria: str, lat: float, lon: float):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO puntos_interes (nombre, descripcion, categoria, ubicacion)
        VALUES (%s, %s, %s, ST_SetSRID(ST_MakePoint(%s, %s), 4326));
    """, (nombre, descripcion, categoria, lon, lat))

    conn.commit()

    cursor.close()
    conn.close()

    return {"mensaje": "Punto creado correctamente"}

# Puntos cercanos 
@app.get("/puntos-cercanos")
def puntos_cercanos(lat: float, lon: float, radio: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT nombre, descripcion, categoria
        FROM puntos_interes
        WHERE ST_DWithin(
            ubicacion::geography,
            ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography,
            %s
        );
    """, (lon, lat, radio))

    resultados = cursor.fetchall()

    cursor.close()
    conn.close()

    puntos = []
    for fila in resultados:
        puntos.append({
            "nombre": fila[0],
            "descripcion": fila[1],
            "categoria": fila[2]
        })

    return puntos  
#Filtrar por categoria 
@app.get("/puntos-categoria")
def puntos_por_categoria(categoria: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT nombre, descripcion, categoria
        FROM puntos_interes
        WHERE categoria = %s;
    """, (categoria,))

    resultados = cursor.fetchall()

    cursor.close()
    conn.close()

    puntos = []
    for fila in resultados:
        puntos.append({
            "nombre": fila[0],
            "descripcion": fila[1],
            "categoria": fila[2]
        })

    return puntos
# Mapa
@app.get("/mapa")
def ver_mapa():
    return FileResponse("index.html")
