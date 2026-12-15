"""Interfaz de línea de comandos de PyRecon.

FASE 1 — requisitos R1 y R2.
"""

import argparse
from pathlib import Path

PUERTOS_COMUNES = [
    21, 22, 25, 53, 80, 110, 143, 443, 445,
    3000, 3306, 5432, 8000, 8080, 8443,
]


def parsear_puertos(texto: str) -> list[int]:
    try:
        puertos = []
        for p in texto.split(","):
            trozo = p.strip()
            if "-" in trozo:
                inicio, fin = map(int, trozo.split("-"))
                if inicio > fin:
                    raise ValueError
                puertos.extend(range(inicio, fin + 1))
            else:
                puertos.append(int(trozo))

        if not puertos or any(not (1 <= p <= 65535) for p in puertos) or len(puertos) != len(set(puertos)):
            raise ValueError
        return sorted(puertos)
    except ValueError:
        raise ValueError("Puerto invalido")


def validar_url(url: str) -> str:
    url_limpia = url.strip()
    if url_limpia.lower().startswith(("http://", "https://")) and url_limpia.split("://", 1)[1]:
        return url_limpia
    raise ValueError("URL Invalida")


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="PyRecon: herramienta de reconocimiento web pasivo.",
        epilog=(
            "Ejemplo: pyrecon -u http://localhost:3000 -p 80,443 -o reporte.html\n"
            "Usar solo en sistemas propios o con autorización expresa."
        ),
    )
    parser.add_argument("-u", help="URL objetivo (http:// o https://). Obligatoria salvo con --compare.")
    parser.add_argument(
        "--compare", nargs=2, metavar=("ID_A", "ID_B"),
        help="Compara dos escaneos guardados. A es la base y B el nuevo.",
    )
    parser.add_argument("-p", help="Puertos o rangos (80,443,8000-8100). Por defecto: puertos comunes.")
    parser.add_argument("-d", help="Profundidad máxima de crawling. Por defecto: 2.")
    parser.add_argument("-m", help="Máximo de páginas. Por defecto: 30.")
    parser.add_argument("-o", help="Reporte .json o .html. Sin él, solo resumen por consola.")
    parser.add_argument("--db", help="Ruta de la base de datos SQLite. Por defecto: raíz del proyecto.")
    parser.add_argument("--port-timeout", type=float, default=0.5, help="Timeout por puerto en segundos. Por defecto: 0.5.")
    parser.add_argument("--http-timeout", type=float, default=5.0, help="Timeout HTTP en segundos. Por defecto: 5.")
    parser.add_argument("--insecure", action="store_true", help="No verificar el certificado SSL.")
    parser.add_argument("--verbose", action="store_true", help="Mostrar detalle de los errores.")
    return parser


def validar_argumentos(parser: argparse.ArgumentParser, args) -> None:
    """Validaciones que argparse no hace por nosotros (R2.2, R2.9)."""
    if args.compare is None:
        if not args.u:
            parser.error("Falta la URL objetivo: usa -u URL o --compare ID_A ID_B")
        try:
            validar_url(args.u)
        except ValueError as error:
            parser.error(str(error))

    if args.p:
        try:
            parsear_puertos(args.p)
        except ValueError as error:
            parser.error(str(error))

    try:
        profundidad = 2 if args.d is None else int(args.d)
    except ValueError:
        parser.error("-d debe ser un entero")
    if profundidad < 0:
        parser.error("-d debe ser mayor o igual que 0")

    try:
        maximo = 30 if args.m is None else int(args.m)
    except ValueError:
        parser.error("-m debe ser un entero")
    if maximo < 1:
        parser.error("-m debe ser al menos 1")

    if args.o:
        ruta = Path(args.o)
        if ruta.suffix.lower() not in {".json", ".html"}:
            parser.error("-o debe terminar en .json o .html")
        if not ruta.parent.exists():
            parser.error("La carpeta destino de -o no existe")


def main(argv: list[str] | None = None) -> int:
    parser = construir_parser()
    args = parser.parse_args(argv)
    validar_argumentos(parser, args)

    if args.compare:
        print(f"comparando escaneos: {args.compare[0]} vs {args.compare[1]}")
    else:
        print(f"analizando url: {args.u}")
    return 0


if __name__ == "__main__":
    main()
