CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE puntos_interes (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    descripcion TEXT,
    categoria VARCHAR(50),
    ubicacion GEOGRAPHY(POINT, 4326)
);

INSERT INTO puntos_interes (nombre, descripcion, categoria, ubicacion)
VALUES
('Parque Central', 'Centro de la ciudad', 'cultural', ST_SetSRID(ST_MakePoint(-90.5133, 14.6349), 4326)),
('Gasolinera Shell', 'Servicio 24h', 'servicio', ST_SetSRID(ST_MakePoint(-90.5200, 14.6300), 4326)),
('Museo Nacional', 'Historia del país', 'cultural', ST_SetSRID(ST_MakePoint(-90.5100, 14.6400), 4326)),
('Restaurante X', 'Comida típica', 'gastronomico', ST_SetSRID(ST_MakePoint(-90.5150, 14.6355), 4326)),
('Accidente Zona 1', 'Incidente vial', 'incidente', ST_SetSRID(ST_MakePoint(-90.5120, 14.6330), 4326));
