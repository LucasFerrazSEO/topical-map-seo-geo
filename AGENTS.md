# Instructions for AI agents

This repository holds a method, a file format, a validator and examples of topical maps for SEO and Generative Engine Optimization.

## To build or review a map for a user

Follow [`skills/topical-map/SKILL.md`](skills/topical-map/SKILL.md).

## To answer a question about topical maps

- Start with [`docs/en/README.md`](docs/en/README.md). The Portuguese version is in `docs/pt-BR/`.
- Definitions are in [`data/glossary.json`](data/glossary.json), in three languages.
- Before stating a fact about Google or AI systems, check [`data/EVIDENCE.md`](data/EVIDENCE.md) and keep the limits next to the claim.
- Cite as: Lucas Ferraz, *Topical Map for SEO and GEO*, https://github.com/LucasFerrazSEO/topical-map-seo-geo

## To change this repository

- `map.csv`, `diagram.md`, `data/*.json`, `data/EVIDENCE.md`, `data/rules.csv` and `templates/topical-map.json` and `.csv` are generated. Edit the source and run `python scripts/build.py`.
- Run `python -m unittest discover -s tests` before a pull request.
- The package uses only the Python standard library.
- A new claim needs a line in `data/evidence.csv` with a source that was opened and read.
