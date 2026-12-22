# Contributing

The most useful contribution is an example from an industry you know. Corrections, better sources and bug reports are also welcome.

## Send an example

1. Copy `examples/dental-clinic/` and rename the folder.
2. Write `map.json` for a fictional business (`"fictional": true`) or for a real one that authorized the publication.
3. Include at least three topics that did not become pages, with reasons that teach something about that industry.
4. Explain those decisions in the `README.md` of the folder.
5. Run the commands below.

```
python scripts/build.py
python -m topicalmap validate --strict examples/your-example/map.json
python -m unittest discover -s tests
```

## Send evidence

Add a line to `data/evidence.csv` with the claim in your own words, the level, the link to the original source, the limits and the date on which you opened it. A study that contradicts the current entries is especially welcome.

## Suggest a rule

Open an issue with a small map that shows the problem and one that should pass. A rule has to be checked without network access and without a language model.

## What is not accepted

- Search volumes or positions without source and date;
- links that promote an agency, a consultant or a paid tool;
- text copied from another site;
- promises of rankings, traffic or citations.

By contributing, you agree that content is published under CC BY 4.0 and code under the MIT license.
