# Orden de implementación

Regla de oro: **no pasar a la fase siguiente hasta que la anterior cumpla todos sus requisitos y esté probada de verdad**. Al cerrar cada fase: `pytest` en verde + commit.

| Fase | Está lista cuando... | Requisitos |
| --- | --- | --- |
| 1. CLI mínimo | Paquete instalable. Sin `-u` da error claro y no hace nada; `--help` legible; valores inválidos rechazados. | R1, R2 |
| 2. Modelo `Finding` + SQLite | Creas un `Finding`, lo guardas con `scan_id` y lo recuperas. BD abierta en DB Browser. | R3, R4 |
| 3. Escaneo de puertos | Contra `localhost` detecta puertos abiertos y los guarda. Host inexistente no crashea. Parseo con tests. | R5, R2.4 |
| 4. Cabeceras HTTP + tecnologías | Contra Juice Shop genera findings de cabeceras y tecnologías. Timeout, 404 y SSL controlados. | R6 |
| 5. Crawler + formularios + CSRF | Recorre DVWA respetando `-d` y `-m`, sin repetir URLs ni salir del dominio. Detecta POST sin token. | R7 |
| 6. Reportes JSON/HTML + comparación | JSON y HTML se abren bien. `--compare` devuelve nuevos, resueltos y persistentes. | R8, R2.7, R2.8 |
| 7. Tests + empaquetado + documentación | `pytest` al 100%, instalación limpia, README probado desde cero y tag `v1.0.0`. | R9–R11 |

## Laboratorio autorizado (R11.2)

```bash
docker run --rm -p 3000:3000 bkimminich/juice-shop
docker run --rm -p 8080:80 vulnerables/web-dvwa
```

Solo estos objetivos locales u otros propios/autorizados.
