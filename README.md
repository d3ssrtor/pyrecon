# PyRecon

Herramienta de **reconocimiento web pasivo** escrita en Python. Escanea puertos, analiza cabeceras HTTP, recorre enlaces y formularios, guarda hallazgos en SQLite y genera reportes JSON/HTML.

> ⚠️ **Aviso legal:** usar solo en sistemas propios o con autorización expresa. PyRecon no explota nada: solo conecta, lee y registra.

## Decisiones del proyecto

- **Idioma del código:** español. Nombres de variables, funciones, comentarios y mensajes de error en español de forma consistente.
- **Estructura:** layout `src/` con instalación editable. Así `python -m pyrecon.cli` funciona desde cualquier carpeta.

## Requisitos

- Python 3.10 o superior.

## Instalación

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -e .
pip install pytest            # desarrollo
```

## Uso

```bash
pyrecon -u http://localhost:3000
pyrecon -u http://localhost:3000 -p 80,443,3000 -d 2 -m 30 -o reporte.html
pyrecon -u http://localhost:3000 -o reporte.json
pyrecon --compare <scan_id_A> <scan_id_B>
```

También se puede ejecutar sin instalar el script:

```bash
python -m pyrecon.cli -u http://localhost:3000
```

## Flags

| Flag | Descripción | Por defecto |
| --- | --- | --- |
| `-u URL` | URL objetivo (`http://` o `https://`). Obligatoria salvo con `--compare`. | — |
| `-p PUERTOS` | Puertos o rangos: `80,443,8000-8100`. | 15 puertos comunes |
| `-d N` | Profundidad máxima de crawling. | `2` |
| `-m N` | Máximo de páginas a visitar. | `30` |
| `-o ARCHIVO` | Reporte `.json` o `.html`. Sin él, solo resumen por consola. | — |
| `--compare A B` | Compara dos escaneos guardados (A = base, B = nuevo). | — |
| `--db RUTA` | Ruta de la base de datos SQLite. | Raíz del proyecto |
| `--port-timeout S` | Timeout por puerto en segundos. | `0.5` |
| `--http-timeout S` | Timeout HTTP en segundos. | `5` |
| `--insecure` | No verificar el certificado SSL (solo si se pide explícitamente). | desactivado |
| `--verbose` | Mostrar detalle de errores. | desactivado |
| `--help` | Muestra la ayuda. | — |

## Estado del proyecto

- [x] Fase 1 — CLI mínimo
- [ ] Fase 2 — Modelo `Finding` + SQLite
- [ ] Fase 3 — Escaneo de puertos
- [ ] Fase 4 — Cabeceras HTTP + tecnologías
- [ ] Fase 5 — Crawler + formularios + CSRF
- [ ] Fase 6 — Reportes JSON/HTML + comparación
- [ ] Fase 7 — Tests, empaquetado y documentación

El detalle de cada fase está en `docs/fases.md`.

## Uso asistido por IA

Este proyecto se está desarrollando como ejercicio de aprendizaje con apoyo asistido de IA (OpenCode, modelo Big Pickle). La IA se usa como guía para explicar conceptos, revisar código y ayudar a estructurar el proyecto; las decisiones y la implementación las realiza el autor.
