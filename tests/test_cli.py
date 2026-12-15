"""Contrato de la Fase 1. Estos tests definen lo que debe hacer tu CLI.

TDD: están ROJOS a propósito. Tu trabajo es implementar cli.py hasta que
estén en verde. Ningún test hace peticiones de red (R9.2).
"""

import pytest

from pyrecon.cli import parsear_puertos, validar_url, validar_argumentos, construir_parser


@pytest.mark.parametrize(
    "texto, esperado",
    [
        ("80", [80]),
        ("80,443", [80, 443]),
        ("8000-8002", [8000, 8001, 8002]),
        ("443,80,22", [22, 80, 443]),
    ],
)
def test_parsear_puertos_validos(texto, esperado):
    assert parsear_puertos(texto) == esperado


@pytest.mark.parametrize(
    "texto",
    ["80,,443", "100-50", "0", "70000", "abc", "", "80,80", "65536"],
)
def test_parsear_puertos_invalidos(texto):
    with pytest.raises(ValueError):
        parsear_puertos(texto)


@pytest.mark.parametrize(
    "url",
    ["http://localhost:3000", "https://ejemplo.com/ruta", "http://127.0.0.1"],
)
def test_validar_url_validas(url):
    assert validar_url(url) == url


@pytest.mark.parametrize(
    "url",
    ["ftp://ejemplo.com", "localhost:3000", "", "http://", "ejemplo.com"],
)
def test_validar_url_invalidas(url):
    with pytest.raises(ValueError):
        validar_url(url)


def _args(desde):
    parser = construir_parser()
    return parser, parser.parse_args(desde)


def test_sin_u_y_sin_compare_es_error():
    parser, args = _args([])
    with pytest.raises(SystemExit) as salida:
        validar_argumentos(parser, args)
    assert salida.value.code == 2


def test_compare_no_necesita_u():
    parser, args = _args(["--compare", "A", "B"])
    validar_argumentos(parser, args)  # no debe lanzar SystemExit


def test_url_invalida_es_error_de_uso():
    parser, args = _args(["-u", "ftp://ejemplo.com"])
    with pytest.raises(SystemExit):
        validar_argumentos(parser, args)


@pytest.mark.parametrize(
    "opciones",
    [
        ["-u", "http://localhost", "-d", "-1"],
        ["-u", "http://localhost", "-m", "0"],
        ["-u", "http://localhost", "-p", "70000"],
        ["-u", "http://localhost", "-o", "reporte.txt"],
    ],
)
def test_opciones_invalidas(opciones):
    parser, args = _args(opciones)
    with pytest.raises(SystemExit) as salida:
        validar_argumentos(parser, args)
    assert salida.value.code == 2


def test_help_no_lanza_traceback(capsys):
    parser = construir_parser()
    with pytest.raises(SystemExit) as salida:
        parser.parse_args(["--help"])
    assert salida.value.code == 0
    texto = capsys.readouterr().out
    assert "autorización" in texto
