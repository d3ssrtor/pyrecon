# Orden de implementación

**No pasar a la fase siguiente hasta que la anterior esté terminada y probada de verdad.** Al cerrar cada fase: `pytest` en verde + commit.

| Fase | Está lista cuando... |
| --- | --- |
| 1. CLI mínimo | Paquete instalable. Sin `-u` da error claro y no hace nada; `--help` legible; valores inválidos rechazados. |
| 2. Modelo `Finding` + SQLite | Creas un `Finding`, lo guardas con `scan_id` y lo recuperas. BD abierta en DB Browser. |
| 3. Escaneo de puertos | Contra `localhost` detecta puertos abiertos y los guarda. Host inexistente no crashea. Parseo con tests. |
| 4. Cabeceras HTTP + tecnologías | Contra Juice Shop genera findings de cabeceras y tecnologías. Timeout, 404 y SSL controlados. |
| 5. Crawler + formularios + CSRF | Recorre DVWA respetando `-d` y `-m`, sin repetir URLs ni salir del dominio. Detecta POST sin token. |
| 6. Reportes JSON/HTML + comparación | JSON y HTML se abren bien. `--compare` devuelve nuevos, resueltos y persistentes. |
| 7. Tests + empaquetado + documentación | `pytest` al 100%, instalación limpia, README probado desde cero y tag `v1.0.0`. |

## Laboratorio autorizado

```bash
docker run --rm -p 3000:3000 bkimminich/juice-shop
docker run --rm -p 8080:80 vulnerables/web-dvwa
```

Solo estos objetivos locales u otros propios/autorizados.
