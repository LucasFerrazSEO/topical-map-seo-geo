[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# Topical map para SEO y GEO

[![Contenido: CC BY 4.0](https://img.shields.io/badge/Contenido-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/topical-map-seo-geo/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/topical-map-seo-geo/actions/workflows/validate.yml)

Un **topical map**, o mapa temático, es el plan de los temas, entidades y páginas que un sitio necesita, con una página dueña por intención de búsqueda y los enlaces entre ellas. Este repositorio ofrece un método abierto para crear el suyo en SEO y Generative Engine Optimization (GEO), un formato de archivo, un validador, plantillas y ocho ejemplos resueltos.

Lo difícil de un topical map es decidir qué **no** merece una página. Ese es el enfoque aquí. Cada tema recibe una decisión, cada decisión tiene un motivo y el validador señala lo que no cuadra.

Creado y mantenido por Lucas Ferraz, especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo licencia MIT. Para citarlo, use **Cite this repository** en GitHub (`CITATION.cff`).

> ¿Busca relieve y altitud? Eso es un mapa topográfico. Esta página trata de la planificación de sitios web.

```mermaid
flowchart LR
  A["Dentista en Austin"]:::core --> B["Implantes dentales"]:::core
  A --> C["Dentista de urgencia"]:::core
  B --> D["Implante o puente"]:::outer
  C --> E["Dolor de muelas de noche"]:::outer
  F["Precio del implante"]:::out -. section .-> B
  G["Dentista abierto el sábado"]:::out -. merge .-> C
  H["Dentista en Round Rock"]:::out
  classDef core fill:#1f3a5f,stroke:#1f3a5f,color:#ffffff
  classDef outer fill:#dbe7f5,stroke:#1f3a5f,color:#10233b
  classDef out fill:#ffffff,stroke:#8a8a8a,color:#555555,stroke-dasharray:4 3
```

Los recuadros oscuros sostienen el negocio, los claros lo apoyan y los de línea discontinua son temas que no llegaron a ser página. El diagrama es parte del [ejemplo de la clínica dental](examples/dental-clinic/README.md) (en inglés).

## Contenido

- [Resumen](#resumen)
- [Empiece en tres pasos](#empiece-en-tres-pasos)
- [Página, sección o nada](#página-sección-o-nada)
- [Guía](#guía)
- [Plantillas](#plantillas)
- [Ejemplos](#ejemplos)
- [Validador](#validador)
- [Qué respalda la evidencia](#qué-respalda-la-evidencia)
- [Preguntas](#preguntas)
- [Limitaciones](#limitaciones)
- [Repositorios relacionados](#repositorios-relacionados)

## Resumen

| | |
|---|---|
| Qué es | Método abierto, formato de archivo, validador, plantillas y ejemplos de topical map |
| Para quién | Profesionales de SEO y GEO, responsables de contenido y quienes crean agentes de IA para planificar contenido |
| Problema que resuelve | Listas de palabras clave que se convierten en decenas de páginas parecidas y planes de contenido que nadie sabe explicar seis meses después |
| Qué incluye | 9 capítulos, un JSON Schema, una herramienta de línea de comandos con 12 reglas de contenido, 8 ejemplos, hoja de cálculo, glosario, tabla de evidencia y una skill para agentes |
| Requisitos | Ninguno para leer y usar las plantillas. Python 3.9 o posterior para el validador, sin otros paquetes |
| Idiomas | Guía en inglés y portugués de Brasil. README, instrucciones de la hoja de cálculo, hoja de decisión y glosario también en español |
| Limitaciones | No mide volumen de búsqueda y no crea el mapa por usted |
| Licencia | Contenido CC BY 4.0, código MIT |
| Autor | Lucas Ferraz |

## Empiece en tres pasos

1. **Describa el sitio.** Escriba quién lo publica, qué vende, quién busca y qué queda fuera. El capítulo [Before the map](docs/en/02-before-the-map.md) muestra respuestas buenas y malas.
2. **Decida los temas.** Abra la [hoja de cálculo](templates/topical-map.xlsx) y dé a cada tema una decisión y un motivo.
3. **Revise el mapa.** Ejecute el validador y corrija lo que encuentre.

```
git clone https://github.com/LucasFerrazSEO/topical-map-seo-geo
cd topical-map-seo-geo
python -m topicalmap init -o map.json
python -m topicalmap validate map.json
```

Si usa un asistente de IA que lee skills, indíquele [`skills/topical-map`](skills/topical-map/SKILL.md). La skill prohíbe inventar volumen de búsqueda.

## Página, sección o nada

Un tema merece una página cuando las personas lo buscan con un objetivo propio, el negocio tiene algo que decir y ninguna otra página del sitio ya lo responde.

| Decisión | Significado | ¿Es una página? |
|---|---|---|
| `create` | Página nueva | Sí |
| `keep` | La página existe y funciona | Sí |
| `improve` | La página existe y necesita trabajo | Sí |
| `merge` | La página existe y se integra en otra | No |
| `section` | El tema pasa a ser parte de otra página | No |
| `skip` | El tema queda fuera | No |

Las cinco preguntas que llevan a cada decisión están en [Page, section or nothing](docs/en/04-page-section-or-nothing.md) (en inglés) y en la [hoja de decisión](templates/decision-sheet.es.md) en español.

## Guía

Los capítulos están en inglés y en [portugués de Brasil](docs/pt-BR/README.md).

| # | Capítulo | Pregunta que responde |
|---|---|---|
| 1 | [What is a topical map](docs/en/01-what-is-a-topical-map.md) | ¿En qué se diferencia de un topic cluster, un silo o un mapa de palabras clave? |
| 2 | [Before the map](docs/en/02-before-the-map.md) | ¿Qué hay que decidir antes de listar temas? |
| 3 | [Research](docs/en/03-research.md) | ¿De dónde salen los temas y qué fuentes merecen confianza? |
| 4 | [Page, section or nothing](docs/en/04-page-section-or-nothing.md) | ¿Cuándo merece un tema su propia página? |
| 5 | [Structure and links](docs/en/05-structure-and-links.md) | ¿Cómo se conectan las páginas? |
| 6 | [The GEO layer](docs/en/06-geo-layer.md) | ¿Qué cambia cuando los sistemas de IA leen el sitio? |
| 7 | [Priority and publishing](docs/en/07-priority-and-publishing.md) | ¿Qué va primero? |
| 8 | [Measurement and maintenance](docs/en/08-measurement-and-maintenance.md) | ¿Cómo saber si el mapa sigue siendo válido? |
| 9 | [What the evidence supports](docs/en/09-what-the-evidence-supports.md) | ¿Qué se sabe, qué es opinión y qué no sabe nadie? |

## Plantillas

- **[Hoja de cálculo](templates/topical-map.xlsx):** listas desplegables y guía en inglés, portugués y español;
- **[CSV](templates/topical-map.csv) y [JSON](templates/topical-map.json):** las mismas columnas, para otras herramientas;
- **[Hoja de decisión](templates/decision-sheet.es.md):** un tema por hoja, en tres idiomas;
- **[Glosario](data/glossary.csv):** términos en tres idiomas, con el origen de cada concepto.

Los nombres de las columnas están en inglés en todos los formatos, porque el conversor depende de ellos.

## Ejemplos

| Ejemplo | Qué enseña |
|---|---|
| [Clínica dental](examples/dental-clinic/README.md) | Precios, horarios y ciudades cercanas sin páginas repetidas |
| [Despacho de abogados](examples/law-firm/README.md) | Temas jurídicos desde el punto de vista del trabajador |
| [Tienda en línea](examples/online-store/README.md) | Categorías, filtros y productos descatalogados |
| [Software como servicio](examples/saas/README.md) | Funciones, integraciones y comparaciones |
| [Fabricante B2B](examples/b2b-manufacturer/README.md) | Líneas de producto, aplicaciones y fichas técnicas |
| [Portal de contenido](examples/content-publisher/README.md) | Temas de temporada, noticias y artículos antiguos que se fusionan |
| [El tema topical map](examples/topical-map-topic/README.md) | Un mapa real, con resultados leídos en una fecha conocida |
| [Mapa con errores](examples/with-mistakes/README.md) | Qué encuentra cada regla del validador |

Los seis negocios son ficticios y no incluyen volumen de búsqueda. Los textos de los ejemplos están en inglés.

## Validador

`topicalmap` se ejecuta en su computadora, sin clave de API y sin enviar datos.

| Comando | Qué hace |
|---|---|
| `python -m topicalmap init` | Escribe un mapa en blanco |
| `python -m topicalmap validate map.json` | Revisa el mapa y termina con código 1 cuando hay un error |
| `python -m topicalmap convert map.json` | De JSON a CSV o de CSV a JSON |
| `python -m topicalmap render map.json --to html -o map.html` | Dibuja el mapa en Mermaid, Markdown o una página HTML con buscador |
| `python -m topicalmap coverage map.json --gsc export.csv` | Cruza el mapa con una exportación de Search Console, también en español |
| `python -m topicalmap diff old.json new.json` | Muestra lo que cambió entre dos versiones |

Parte de la salida para el [mapa con errores](examples/with-mistakes/README.md):

```
error   TM01  city-bikes: owner query "city bike" is also owned by commuter-bikes
error   TM03  city-bikes: metric "monthly searches" has no source
error   TM04  bike-insurance: decision "skip" has no reason
warning TM07  flat-tire: following its links never reaches a core page
```

Los campos y las reglas están en la [especificación](spec/SPEC.md) (en inglés). Para revisar el mapa en cada cambio, use la GitHub Action:

```yaml
- uses: actions/checkout@v7
- uses: LucasFerrazSEO/topical-map-seo-geo@v1
  with:
    map: content/map.json
```

## Qué respalda la evidencia

Cada afirmación de hecho de la guía apunta a una entrada de la [tabla de evidencia](data/EVIDENCE.md) (en inglés), que dice de dónde viene y qué no demuestra.

- **Una página por variación es un riesgo.** Google dice que crear contenido separado para cada variación de una búsqueda, incluidas las de fan-out, infringe su política de spam cuando el objetivo principal es manipular posiciones o respuestas de IA ([EV-02](data/EVIDENCE.md#ev-02)).
- **La cobertura amplia del sitio aparece junto a más citas.** En un estudio de un proveedor de software con 42 mapas, la correlación entre temas posicionados y citas fue de 0,51 en AI Overviews y de 0,33 en ChatGPT ([EV-10](data/EVIDENCE.md#ev-10)).
- **Cubrir todos los subtemas en una sola página, no.** En el estudio de otro proveedor, las páginas muy relevantes que cubrían del 26% al 50% de los subtemas fueron citadas el 38,2% de las veces en ChatGPT, y las que los cubrían todos, el 34,0% ([EV-11](data/EVIDENCE.md#ev-11)). La mayoría de las búsquedas de ese estudio tenía solo dos subtemas, así que no mide guías largas.

Los dos últimos parecen contradecirse, pero uno mide el sitio y el otro mide la página. Leídos juntos, sugieren repartir la cobertura entre páginas enfocadas. Es una interpretación basada en correlaciones, y el [capítulo 9](docs/en/09-what-the-evidence-supports.md) explica sus límites.

## Preguntas

### ¿Qué es un topical map en SEO?

Un topical map en SEO es un plan que lista los temas que un sitio debe cubrir, dice qué página responde a cada intención de búsqueda y muestra cómo se enlazan las páginas. Un buen mapa también registra los temas que quedaron fuera y el motivo.

### ¿Cómo se crea un topical map?

La creación de un topical map empieza por el negocio, con lo que vende, a quién y qué queda fuera. Después se reúnen temas de los clientes, de Search Console y de los resultados de búsqueda, se decide cuáles merecen página, se conectan con enlaces que tienen un motivo y se revisa el mapa a medida que llegan los datos.

### ¿Qué significa topical authority en SEO?

Topical authority es la idea informal de que un sitio es una fuente reconocida en un tema. Google no publica ninguna puntuación. El sistema que Google llama topic authority se usa en búsquedas de noticias ([EV-06](data/EVIDENCE.md#ev-06)), así que no conviene confundir los dos términos.

### ¿Cuántas páginas necesita un topical map?

Un topical map no tiene un número mínimo de páginas. Los ejemplos de este repositorio describen sitios pequeños, con menos de 15 temas cada uno. El número depende de cuántos objetivos distintos tiene el público y de cuántos puede responder el negocio con algo propio.

### ¿Puede la IA generar un topical map?

La IA puede sugerir temas y organizar una lista, y también puede inventar volumen de búsqueda y páginas que el negocio no necesita. Trate el resultado como una hipótesis. La skill de este repositorio pide los datos al usuario y ejecuta el validador al final.

## Limitaciones

- El validador revisa la coherencia del plan, no la calidad de las páginas;
- el aviso de similitud compara palabras, así que no detecta sinónimos y puede señalar objetivos distintos;
- `coverage` cruza las búsquedas por texto exacto;
- la mayoría de los estudios sobre IA citados aquí proviene de empresas que venden software relacionado y muestra correlación;
- ningún mapa garantiza posiciones, tráfico ni citas de sistemas de IA.

## Repositorios relacionados

- [serp-overlap](https://github.com/LucasFerrazSEO/serp-overlap): compara los resultados de dos búsquedas para decidir entre una página y dos;
- [gsc-cannibalization-finder](https://github.com/LucasFerrazSEO/gsc-cannibalization-finder): encuentra búsquedas repartidas entre páginas del mismo sitio;
- [internal-link-audit](https://github.com/LucasFerrazSEO/internal-link-audit): revisa los enlaces del sitio publicado;
- [seo-geo-templates](https://github.com/LucasFerrazSEO/seo-geo-templates): brief de contenido para cada página del mapa;
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): cómo medir citas en sistemas de IA;
- [prompts-visibilidade-ia](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia): prompts para medir la visibilidad en IA por sector.

## Cómo contribuir

La contribución más útil es un ejemplo de un sector que usted conoce. Vea [CONTRIBUTING.md](CONTRIBUTING.md) (en inglés). Los issues en español son bienvenidos.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, creación de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

Contenido bajo [CC BY 4.0](LICENSE). Código (`topicalmap/`, `scripts/`, `tests/`, `action.yml` y el JSON Schema) bajo [licencia MIT](LICENSE-CODE).
