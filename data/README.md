# Datos y trazabilidad del corpus

El repositorio no incluye copias de los textos de los planes quinquenales. Esta decisión separa el código analítico de los materiales cuya procedencia, edición, traducción y condiciones de reutilización pueden variar. La reproducción del análisis requiere que cada archivo añadido a esta carpeta esté documentado en un manifiesto.

## Estructura esperada

| Ruta | Contenido | Versionado |
|---|---|---|
| `data/raw/8_texto.txt` … `data/raw/15_texto.txt` | Textos base codificados en UTF-8, uno por plan. | No se sincronizan automáticamente; están ignorados por Git. |
| `data/corpus_manifest.csv` | Metadatos de procedencia y control de calidad de cada texto. | Debe versionarse cuando no incluya información restringida. |
| `data/processed/` | Datos derivados que puedan compartirse sin redistribuir el texto completo. | Solo tras revisar riesgos de derechos y trazabilidad. |

## Manifiesto mínimo

Copie `corpus_manifest.template.csv` como `corpus_manifest.csv` y complete una fila por documento. El manifiesto registra la cadena de custodia de cada texto y permite detectar si una nueva ejecución usa una edición distinta.

| Campo | Descripción |
|---|---|
| `plan` | Número del plan quinquenal, entre 8 y 15. |
| `periodo` | Intervalo temporal cubierto por el plan. |
| `titulo_fuente` | Título completo tal como aparece en la fuente. |
| `idioma` | Idioma del archivo utilizado en la extracción. |
| `tipo_version` | Original, traducción oficial, traducción académica u otra versión identificada. |
| `url_canonica` | Enlace estable a la fuente primaria o al registro bibliográfico. |
| `fecha_consulta` | Fecha de descarga o consulta, en formato ISO `AAAA-MM-DD`. |
| `metodo_extraccion` | Texto nativo, OCR, transcripción manual u otro método. |
| `revision_ocr` | Estado de la revisión manual de errores relevantes. |
| `sha256` | Huella criptográfica del archivo local, útil para verificar la versión analizada. |
| `condiciones_reutilizacion` | Nota factual sobre las condiciones observadas de acceso o reutilización. |
| `notas` | Cambios de formato, páginas omitidas, edición o cualquier incidencia. |

> **Buenas prácticas.** La transformación de `AI`, `Ai` o `Al` a `artificial_intelligence` debe ir precedida de una auditoría de concordancias. Las sustituciones deben ser visibles en el código, justificadas en el manifiesto y, cuando afecten a resultados sustantivos, contrastadas con la fuente escaneada o una edición fiable.

## Fuentes de partida

La NDRC dispone de una versión institucional en inglés del XIV Plan Quinquenal [1]. CNKI Overseas proporciona acceso de búsqueda a publicaciones, documentos gubernamentales y otros recursos académicos [2]. Estas referencias son puntos de localización y documentación; no certifican por sí solas que sea posible redistribuir los textos o las traducciones dentro de un repositorio público.

## Referencias

[1] [National Development and Reform Commission, *The Outline of the 14th Five-Year Plan for Economic and Social Development and Long-Range Objectives through the Year 2035*](https://en.ndrc.gov.cn/policies/202203/P020220315511326748336.pdf)

[2] [China National Knowledge Infrastructure, CNKI Overseas](https://oversea.cnki.net/index/)
