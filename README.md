# Text Mining de Documentos Estratégicos de China

Este repositorio reúne los materiales computacionales asociados a un trabajo final de máster en **Historia Económica**. Su propósito es documentar un análisis exploratorio de la evolución del vocabulario tecnológico en los planes quinquenales chinos comprendidos entre el VIII y el XV, combinando lectura histórica contextualizada con minería de texto.

> **Alcance.** El repositorio publica el código, el cuaderno y una instantánea de resultados. No contiene el corpus textual original, cuya incorporación requiere comprobar individualmente la procedencia, la versión, las condiciones de reutilización y, cuando corresponda, las condiciones de una traducción.

## Consulta rápida de resultados

La versión estática de las tablas y visualizaciones disponibles en la última ejecución se puede abrir directamente en [**`docs/index.html`**](docs/index.html). En GitHub, esta carpeta está preparada para activar GitHub Pages desde la rama principal y el directorio `/docs`. Si se publica manualmente, siga la [guía de publicación sin terminal](GUIA_PUBLICACION_GITHUB.md).

| Recurso | Finalidad | Estado de publicación |
|---|---|---|
| [`notebooks/textminingplanesquinquenales_integrado.ipynb`](notebooks/textminingplanesquinquenales_integrado.ipynb) | Cuaderno interactivo con el flujo de análisis y resultados almacenados. | Público y editable. |
| [`docs/index.html`](docs/index.html) | Informe HTML estático para lectura sin ejecutar código. | Público mediante GitHub Pages. |
| [`src/preprocesamiento_recomendado.py`](src/preprocesamiento_recomendado.py) | Normalización, lematización, filtros tecnológicos y matrices TF-IDF/LDA. | Público y reutilizable. |
| [`src/auditoria_inteligencia_artificial.py`](src/auditoria_inteligencia_artificial.py) | Concordancias, auditoría OCR y frecuencias normalizadas del campo de inteligencia artificial. | Público y reutilizable. |
| [`data/README.md`](data/README.md) | Especificación de estructura, procedencia y documentación del corpus. | Público; no contiene los textos. |

## Pregunta analítica y diseño

La investigación considera cómo cambia el lenguaje de tecnología, innovación, digitalización e inteligencia artificial a través de los planes quinquenales. El análisis computacional **no sustituye** la interpretación histórica: sirve para hacer visibles patrones, localizar pasajes y organizar la lectura comparada de fuentes primarias.

El flujo conserva tres versiones del corpus. La versión original permite revisar grafías y errores de OCR; la versión normalizada preserva expresiones compuestas como `artificial_intelligence` o `research_development`; y las versiones descriptiva y contrastiva permiten diferenciar, respectivamente, la estructura general del discurso de los términos más distintivos entre planes.

| Etapa | Procedimiento | Precaución de interpretación |
|---|---|---|
| Preparación del corpus | Carga de ocho archivos UTF-8, reconstrucción de párrafos y normalización Unicode. | Registrar la edición, idioma, traducción y método de OCR de cada fuente. |
| Preprocesamiento | Stopwords, lematización y expresiones compuestas definidas de forma transparente. | Las listas léxicas son decisiones de investigación y deben justificarse. |
| Exploración léxica | Frecuencias, nubes de palabras, TF-IDF y longitud documental. | Normalizar por tamaño y contrastar resultados con los textos. |
| Análisis semántico | Embeddings de párrafos, clustering, similitud coseno, LDA y Word2Vec. | Considerar los resultados como exploratorios, no como evidencia causal autónoma. |
| Auditoría de IA | Concordancias previas a toda corrección de posibles errores OCR (`AI`/`Al`). | No convertir automáticamente grafías ambiguas sin validar sus contextos. |

## Reproducción local

Se recomienda utilizar Python 3.11 o superior en un entorno virtual aislado. Desde la raíz del repositorio, instale las dependencias y los recursos lingüísticos necesarios.

```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m nltk.downloader punkt punkt_tab stopwords wordnet omw-1.4 vader_lexicon
jupyter lab
```

A continuación, deposite en `data/raw/` los ocho archivos de texto con los nombres esperados: `8_texto.txt`, `9_texto.txt`, …, `15_texto.txt`. Abra el cuaderno desde JupyterLab y ejecute las celdas de arriba abajo. La configuración de la ruta del corpus utiliza `../data/raw` desde el directorio `notebooks/`.

> **Reproducibilidad estricta.** La vista HTML es una instantánea de resultados ya obtenidos. Para una repetición exacta, además del corpus debe conservarse el manifiesto de fuentes, las versiones de paquetes, las semillas de los modelos estocásticos y los ficheros intermedios. El cuaderno actual debe entenderse como una base analítica documentada, no como una garantía de replicación numérica exacta de modelos estocásticos en cualquier entorno.

## Datos y trazabilidad

Los textos primarios no se distribuyen con este repositorio. La carpeta [`data/`](data/) contiene un esquema de documentación para reconstruir el corpus de manera trazable. Para cada documento debe registrarse, como mínimo, el enlace canónico, fecha de acceso, edición, idioma, traductor si lo hubiera, método de extracción OCR, hash del archivo y condiciones de reutilización.

La National Development and Reform Commission (NDRC) publica, entre otros materiales, la versión inglesa institucional del XIV Plan Quinquenal [1]. CNKI Overseas ofrece un portal de búsqueda de publicaciones, documentos gubernamentales y otros recursos académicos [2]. La inclusión de una fuente en esos portales no equivale por sí sola a una licencia de redistribución; la comprobación de derechos sigue siendo necesaria.

## Referencias

[1] [National Development and Reform Commission, *The Outline of the 14th Five-Year Plan for Economic and Social Development and Long-Range Objectives through the Year 2035*](https://en.ndrc.gov.cn/policies/202203/P020220315511326748336.pdf)

[2] [China National Knowledge Infrastructure, CNKI Overseas](https://oversea.cnki.net/index/)
