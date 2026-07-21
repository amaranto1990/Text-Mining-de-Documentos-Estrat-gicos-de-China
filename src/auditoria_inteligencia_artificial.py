"""Auditoría reproducible del campo léxico de inteligencia artificial.

El módulo está diseñado para ejecutarse después de cargar el diccionario
``corpus`` en el cuaderno. Las grafías OCR potencialmente ambiguas se tratan de
forma conservadora: ``Al`` se sustituye solo cuando la persona investigadora ha
revisado previamente sus concordancias en el texto fuente.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping
from typing import Any

import matplotlib.pyplot as plt
import pandas as pd

# No se usa IGNORECASE: interesa distinguir una I mayúscula de una l minúscula.
PATRON_AUDITORIA = re.compile(r"\b(?:AI|Ai|Al|artificial intelligence)\b")

COMPUESTOS_IA = {
    r"\bartificial\s+intelligence\b": "artificial_intelligence",
    r"\bmachine\s+learning\b": "machine_learning",
    r"\bdeep\s+learning\b": "deep_learning",
    r"\bneural\s+networks?\b": "neural_network",
    r"\bbig\s+data\b": "big_data",
    r"\bintelligent\s+manufacturing\b": "intelligent_manufacturing",
    r"\bintelligent\s+systems?\b": "intelligent_system",
}

TERMINOS_IA = {
    "artificial_intelligence",
    "machine_learning",
    "deep_learning",
    "neural_network",
    "big_data",
    "intelligent_manufacturing",
    "intelligent_system",
    "robot",
    "robots",
    "robotics",
    "algorithm",
    "algorithms",
}


def concordancias(
    texto: str,
    patron: re.Pattern[str] | str = PATRON_AUDITORIA,
    ventana: int = 90,
    max_resultados: int | None = 20,
) -> list[dict[str, str]]:
    """Devuelve la grafía exacta y su contexto sin alterar el texto original."""
    if ventana < 0:
        raise ValueError("ventana debe ser no negativa")
    if max_resultados is not None and max_resultados < 1:
        raise ValueError("max_resultados debe ser positivo o None")

    resultados: list[dict[str, str]] = []
    for coincidencia in re.finditer(patron, texto):
        inicio = max(0, coincidencia.start() - ventana)
        fin = min(len(texto), coincidencia.end() + ventana)
        contexto = re.sub(r"\s+", " ", texto[inicio:fin]).strip()
        resultados.append({"forma": coincidencia.group(0), "contexto": contexto})
        if max_resultados is not None and len(resultados) >= max_resultados:
            break
    return resultados


def tabla_concordancias(
    corpus: Mapping[Any, str],
    rango: Iterable[Any] | None = None,
    ventana: int = 90,
    max_resultados: int | None = 20,
) -> pd.DataFrame:
    """Consolida las concordancias que justifican la normalización OCR elegida."""
    planes = list(corpus) if rango is None else list(rango)
    filas: list[dict[str, Any]] = []
    for plan in planes:
        if plan not in corpus:
            raise KeyError(f"El plan {plan!r} no existe en el corpus")
        for caso in concordancias(corpus[plan], ventana=ventana, max_resultados=max_resultados):
            filas.append({"Plan": plan, **caso})
    return pd.DataFrame(filas, columns=["Plan", "forma", "contexto"])


def normalizar_ia(texto: str, corregir_abreviatura_ocr: bool = True) -> str:
    """Conserva expresiones de IA como unidades léxicas antes de contar tokens.

    La opción ``corregir_abreviatura_ocr`` no afecta a ``artificial intelligence``
    escrito de forma completa. Solo convierte ``AI``, ``Ai`` o ``Al`` a la forma
    normalizada; debe aplicarse exclusivamente tras una revisión de concordancias.
    """
    if corregir_abreviatura_ocr:
        texto = re.sub(r"\b(?:AI|Ai|Al)\b", " artificial_intelligence ", texto)
    for patron, reemplazo in COMPUESTOS_IA.items():
        texto = re.sub(patron, reemplazo, texto, flags=re.IGNORECASE)
    return texto.lower()


def contar_campo_ia(
    texto: str,
    corregir_abreviatura_ocr: bool = True,
) -> tuple[int, int, float]:
    """Cuenta términos del campo de IA y devuelve frecuencia por 1.000 tokens."""
    texto_normalizado = normalizar_ia(texto, corregir_abreviatura_ocr)
    tokens = re.findall(r"\b[a-z]+(?:_[a-z]+)*\b", texto_normalizado)
    total = len(tokens)
    conteo = sum(token in TERMINOS_IA for token in tokens)
    return conteo, total, (conteo / total * 1000 if total else 0.0)


def tabla_campo_ia(
    corpus: Mapping[Any, str],
    rango: Iterable[Any] | None = None,
    corregir_abreviatura_ocr: bool = True,
) -> pd.DataFrame:
    """Crea la tabla de frecuencias de IA normalizada por tamaño documental."""
    planes = list(corpus) if rango is None else list(rango)
    filas: list[dict[str, Any]] = []
    for plan in planes:
        if plan not in corpus:
            raise KeyError(f"El plan {plan!r} no existe en el corpus")
        conteo, total, por_mil = contar_campo_ia(corpus[plan], corregir_abreviatura_ocr)
        filas.append(
            {
                "Plan": plan,
                "Menciones_IA": conteo,
                "Total_tokens": total,
                "IA_por_1000": por_mil,
            }
        )
    return pd.DataFrame(filas)


def graficar_campo_ia(
    tabla: pd.DataFrame,
    titulo: str = "Evolución del campo de inteligencia artificial",
):
    """Representa la evolución de las menciones por 1.000 tokens y devuelve la figura."""
    columnas = {"Plan", "IA_por_1000"}
    if not columnas.issubset(tabla.columns):
        raise ValueError("La tabla debe contener las columnas 'Plan' e 'IA_por_1000'")

    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.plot(tabla["Plan"], tabla["IA_por_1000"], marker="o", linewidth=2.2)
    ax.set_title(titulo)
    ax.set_xlabel("Plan quinquenal")
    ax.set_ylabel("Menciones por 1.000 tokens")
    ax.set_xticks(tabla["Plan"])
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    return fig, ax


__all__ = [
    "COMPUESTOS_IA",
    "PATRON_AUDITORIA",
    "TERMINOS_IA",
    "concordancias",
    "contar_campo_ia",
    "graficar_campo_ia",
    "normalizar_ia",
    "tabla_campo_ia",
    "tabla_concordancias",
]
