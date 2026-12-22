---
name: topical-map
description: Plan or review a topical map for SEO and Generative Engine Optimization (GEO). Use when the user wants to decide which pages a website should have, organize topics and keywords into pages, find duplicated or orphan pages in a content plan, or turn a keyword list into a site structure. Produces a map.json that follows an open format and passes a validator. Do not use to write the pages or to estimate search volume.
license: MIT
---

# Topical map

A topical map is a plan of the topics, entities and pages a website needs, with one owner page per search intent and the links between them. The value is in the decisions, including the pages that will not exist.

## Ground rules

- Never invent search volume, positions, traffic or competitors. A number enters `metrics` only with `source`, `date` and `origin` (`measured`, `derived` or `claimed`). Without a source, leave it out.
- Topics that come from your own knowledge are hypotheses. Say so and ask the user to confirm them.
- Never create one page per variation of a query, per synonym or per city without a local presence.
- Never promise rankings, traffic or citations by AI systems.
- Do not fill `unique_input` for the user. Ask what they have: data, photos, prices, process, experience.

## Steps

### 1. Understand the site

Ask only what the conversation and the files do not answer:

1. What does the business sell, and what brings most of the revenue?
2. Who searches, and what do they need to decide?
3. Which market and language?
4. Which pages exist today? Ask for the sitemap or the list of URLs.
5. What should stay out?

Write `source_context`, `central_entity`, `audience`, `market` and `out_of_scope` and confirm them before listing topics.

### 2. Collect topics

Prefer sources in this order: what the business sells, questions from real customers, a Search Console export, result pages read on a known date, competitor sites, related queries. Mark what you could not check.

### 3. Decide each topic

Stop at the first answer that decides:

1. Does it belong to this business and audience? If not, `skip`.
2. Is it a different goal or moment from the pages already in the map? If not, `section`.
3. Does the site already have a page for it? If so, `keep`, `improve` or `merge`.
4. Is there something of its own to add? If not, `section` or `skip`.
5. Can it be complete without repeating another page? If not, `section`.

What passes becomes `create`. Write a `reason` someone can understand in six months. `merge` and `section` also need `target`.

### 4. Write the map

Follow `spec/topical-map.schema.json`. For each page: one `owner_query`, `questions` it answers with a self-contained passage, `entities`, `attributes` it must state and `links_to` with a reason.

### 5. Validate

From the root of the repository:

```
python -m topicalmap validate map.json
```

Fix every error. For each warning, fix it or tell the user why it stays. Do not add filler text only to silence a warning.

### 6. Present

Show, in this order: the pages in order of priority, the topics that did not become pages with the reasons, and what still depends on the user. Offer the diagram:

```
python -m topicalmap render map.json
```

## Reviewing an existing map

Run `validate` first. Then look for what the validator cannot see: pages that answer the same goal with different words, reasons that say nothing, and an `out_of_scope` that avoids the hard decisions. With a Search Console export, run `python -m topicalmap coverage map.json --gsc export.csv`.

## References

- `docs/en/04-page-section-or-nothing.md`: the decision in detail
- `spec/SPEC.md`: every field and rule
- `examples/dental-clinic/`: a complete example
- `data/EVIDENCE.md`: what may be stated as fact, with the limits
