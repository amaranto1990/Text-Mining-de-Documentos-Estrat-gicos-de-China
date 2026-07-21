"""Pruebas de humo para las funciones reutilizables del repositorio."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from auditoria_inteligencia_artificial import (  # noqa: E402
    concordancias,
    contar_campo_ia,
    normalizar_ia,
    tabla_campo_ia,
)
from preprocesamiento_recomendado import contiene_tech, normalizar_texto  # noqa: E402


def test_normalizacion_compuestos_y_ocr() -> None:
    assert normalizar_texto("AI and Big Data") == "artificial_intelligence and big_data"
    assert normalizar_texto("Al", corregir_abreviatura_ia=False) == "al"
    assert normalizar_texto("Al") == "artificial_intelligence"


def test_filtro_tecnologico() -> None:
    assert contiene_tech("The technology policy supports research.")
    assert not contiene_tech("The policy supports social welfare.")
    assert contiene_tech("Innovation requires research.", modo="ampliado")


def test_auditoria_ia() -> None:
    texto = "AI and artificial intelligence appear with machine learning; al remains unchanged."
    normalizado = normalizar_ia(texto)
    assert normalizado.count("artificial_intelligence") == 2
    assert " al " in f" {normalizado} "

    menciones, total, por_mil = contar_campo_ia(texto)
    assert menciones == 3
    assert total > 0
    assert por_mil > 0

    casos = concordancias("AI, Al and artificial intelligence are reviewed.")
    assert [caso["forma"] for caso in casos] == ["AI", "Al", "artificial intelligence"]


def test_tabla_campo_ia() -> None:
    tabla = tabla_campo_ia({8: "AI", 9: "No related term."}, rango=[8, 9])
    assert list(tabla.columns) == ["Plan", "Menciones_IA", "Total_tokens", "IA_por_1000"]
    assert tabla.loc[0, "Menciones_IA"] == 1


if __name__ == "__main__":
    test_normalizacion_compuestos_y_ocr()
    test_filtro_tecnologico()
    test_auditoria_ia()
    test_tabla_campo_ia()
    print("Pruebas de humo superadas.")
