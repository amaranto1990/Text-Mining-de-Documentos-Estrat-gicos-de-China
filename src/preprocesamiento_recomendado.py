"""Funciones de preprocesamiento para el análisis textual de planes quinquenales.

El módulo conserva dos capas de limpieza. La capa ``descriptivo`` mantiene el
vocabulario planificador; la capa ``contrastivo`` elimina además verbos de
programación muy generales para resaltar diferencias léxicas entre documentos.
La sustitución de ``Al`` por ``artificial_intelligence`` responde a una posible
confusión OCR y debe validarse con concordancias antes de interpretarse.
"""

from __future__ import annotations

import re
import unicodedata
from collections import Counter
from collections.abc import Mapping, Sequence
from typing import Literal

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

ModoPreprocesamiento = Literal["descriptivo", "contrastivo"]
ModoFiltroTecnologico = Literal["estricto", "ampliado"]

STOPWORDS_META = {
    "plan", "five", "year", "years", "chapter", "section", "part",
    "appendix", "table", "shall", "must", "including", "based", "key",
    "major",
}

STOPWORDS_PROGRAMATICAS = {
    "promote", "improve", "strengthen", "support", "ensure", "implement",
    "increase", "develop", "build", "establish", "accelerate", "continue",
    "enhance", "make",
}

# No se incluyen development, system, management, policy, national, government
# ni public: pueden ser históricamente significativos para el objeto de estudio.

LEMA_MANUAL = {
    "technologies": "technology",
    "technological": "technology",
    "applications": "application",
    "industries": "industry",
    "industrial": "industry",
    "innovative": "innovation",
    "digitization": "digitalization",
}

REEMPLAZOS_OCR = {
    "tcchnolog": "technolog",
    "tcchnical": "technical",
    "tesearch": "research",
    "patriotismv": "patriotism",
    "collectivismu": "collectivism",
}

COMPUESTOS = (
    (r"\bartificial\s+intelligence\b", "artificial_intelligence"),
    (r"\bmachine\s+learning\b", "machine_learning"),
    (r"\bdeep\s+learning\b", "deep_learning"),
    (r"\bneural\s+networks?\b", "neural_network"),
    (r"\bbig\s+data\b", "big_data"),
    (r"\bintelligent\s+manufacturing\b", "intelligent_manufacturing"),
    (r"\bresearch\s*(?:and|&)\s*development\b", "research_development"),
    (r"\br\s*(?:and|&)\s*d\b", "research_development"),
    (r"\bfive[-\s]year\b", "five_year"),
    (r"\bdigital\s+economy\b", "digital_economy"),
    (r"\bdigital\s+transformation\b", "digital_transformation"),
    (r"\bhigh[-\s]tech\b", "high_tech"),
    (r"\bscience\s+and\s+technology\b", "science_technology"),
    (r"\bcentral[-\s]local\b", "central_local"),
    (r"\bcross[-\s]disciplinary\b", "cross_disciplinary"),
    (r"\bdefen[cs]e[-\s]related\b", "defense_related"),
    (r"\bself[-\s]reliance\b", "self_reliance"),
    (r"\bindigenous\s+innovation\b", "indigenous_innovation"),
    (r"\bcore\s+technolog(?:y|ies)\b", "core_technology"),
    (r"\bhigh[-\s]quality\s+development\b", "high_quality_development"),
)

# Criterio estricto: términos inequívocamente tecnológicos o expresiones de I+D.
PATRON_TECH_ESTRICTO = re.compile(
    r"\b(?:technolog(?:y|ies|ical)|technical|high_tech|science_technology|"
    r"core_technology|biotechnology|software|internet|digitalization|"
    r"digital_economy|digital_transformation|artificial_intelligence|"
    r"machine_learning|deep_learning|neural_network|big_data|"
    r"intelligent_manufacturing|research_development)\b",
    flags=re.IGNORECASE,
)

# Criterio ampliado: exige dos señales secundarias distintas si no hay señal estricta.
PATRON_TECH_SECUNDARIO = re.compile(
    r"\b(?:innovation|engineering|industrialization|research|science|"
    r"experiment|genomics|application|breakthrough)\b",
    flags=re.IGNORECASE,
)

lemmatizer = WordNetLemmatizer()


def _stopwords_ingles() -> set[str]:
    """Obtiene stopwords de NLTK con un mensaje de instalación comprensible."""
    try:
        return set(stopwords.words("english"))
    except LookupError as exc:
        raise LookupError(
            "Faltan los recursos de NLTK. Ejecute: "
            "python -m nltk.downloader stopwords wordnet omw-1.4"
        ) from exc


def stopwords_para(modo: ModoPreprocesamiento = "descriptivo") -> set[str]:
    """Devuelve las palabras vacías correspondientes a cada capa analítica."""
    if modo == "descriptivo":
        return _stopwords_ingles() | STOPWORDS_META
    if modo == "contrastivo":
        return _stopwords_ingles() | STOPWORDS_META | STOPWORDS_PROGRAMATICAS
    raise ValueError("modo debe ser 'descriptivo' o 'contrastivo'")


def normalizar_texto(texto: str, corregir_abreviatura_ia: bool = True) -> str:
    """Normaliza Unicode, corrige errores OCR definidos y agrupa expresiones compuestas.

    Parameters
    ----------
    texto:
        Texto de entrada sin tokenizar.
    corregir_abreviatura_ia:
        Si es ``True``, interpreta las grafías ``AI``, ``Ai`` y ``Al`` como la
        expresión ``artificial_intelligence``. La opción solo debe activarse
        después de revisar sus concordancias en el texto fuente.
    """
    texto = unicodedata.normalize("NFKC", texto)
    if corregir_abreviatura_ia:
        texto = re.sub(r"\b(?:AI|Ai|Al)\b", "artificial_intelligence", texto)
    texto = texto.lower()
    for error, correccion in REEMPLAZOS_OCR.items():
        texto = texto.replace(error, correccion)
    for patron, reemplazo in COMPUESTOS:
        texto = re.sub(patron, reemplazo, texto, flags=re.IGNORECASE)
    return texto


def preprocesar(
    texto: str,
    modo: ModoPreprocesamiento = "descriptivo",
    corregir_abreviatura_ia: bool = True,
) -> list[str]:
    """Tokeniza, lematiza y aplica la capa de limpieza seleccionada."""
    stop = stopwords_para(modo)
    texto_normalizado = normalizar_texto(texto, corregir_abreviatura_ia)
    tokens = re.findall(r"\b[a-z]+(?:_[a-z]+)*\b", texto_normalizado)

    salida: list[str] = []
    for token in tokens:
        if token in stop or len(token) <= 2:
            continue
        lema = LEMA_MANUAL.get(token, lemmatizer.lemmatize(token))
        if lema not in stop:
            salida.append(lema)
    return salida


def contiene_tech(
    parrafo: str,
    modo: ModoFiltroTecnologico = "estricto",
    corregir_abreviatura_ia: bool = True,
) -> bool:
    """Selecciona párrafos tecnológicos mediante palabras completas, no subcadenas."""
    if modo not in {"estricto", "ampliado"}:
        raise ValueError("modo debe ser 'estricto' o 'ampliado'")

    texto = normalizar_texto(parrafo, corregir_abreviatura_ia)
    if PATRON_TECH_ESTRICTO.search(texto):
        return True
    if modo == "estricto":
        return False
    senales = PATRON_TECH_SECUNDARIO.findall(texto)
    return len({senal.lower() for senal in senales}) >= 2


def auditar_tokens(corpus_tokens: Mapping[object, Sequence[str]], n: int = 50) -> dict[str, object]:
    """Devuelve tokens sospechosos y términos frecuentes para inspección manual."""
    if n < 1:
        raise ValueError("n debe ser un entero positivo")
    todos = [token for tokens in corpus_tokens.values() for token in tokens]
    frecuencia = Counter(todos)
    sospechosos = {
        token: conteo
        for token, conteo in frecuencia.items()
        if len(token) <= 2 or not re.fullmatch(r"[a-z]+(?:_[a-z]+)*", token)
    }
    return {
        "top": frecuencia.most_common(n),
        "sospechosos": sorted(sospechosos.items(), key=lambda elemento: -elemento[1]),
    }


def crear_tfidf(documentos: Sequence[str], modo: ModoPreprocesamiento = "contrastivo"):
    """Construye una matriz TF-IDF para la comparación de los ocho planes."""
    if len(documentos) < 2:
        raise ValueError("TF-IDF requiere al menos dos documentos")
    vectorizer = TfidfVectorizer(
        stop_words=sorted(stopwords_para(modo)),
        min_df=2,
        max_df=0.875,
        ngram_range=(1, 2),
        sublinear_tf=True,
        max_features=3000,
    )
    return vectorizer, vectorizer.fit_transform(documentos)


def crear_matriz_lda(textos: Sequence[str]):
    """Construye la matriz de términos para el LDA aplicado a párrafos."""
    if not textos:
        raise ValueError("La matriz LDA requiere al menos un texto")
    vectorizer = CountVectorizer(
        stop_words=sorted(stopwords_para("contrastivo")),
        min_df=10,
        max_df=0.85,
        ngram_range=(1, 2),
        max_features=5000,
    )
    return vectorizer, vectorizer.fit_transform(textos)


__all__ = [
    "COMPUESTOS",
    "LEMA_MANUAL",
    "PATRON_TECH_ESTRICTO",
    "PATRON_TECH_SECUNDARIO",
    "REEMPLAZOS_OCR",
    "STOPWORDS_META",
    "STOPWORDS_PROGRAMATICAS",
    "auditar_tokens",
    "contiene_tech",
    "crear_matriz_lda",
    "crear_tfidf",
    "normalizar_texto",
    "preprocesar",
    "stopwords_para",
]
