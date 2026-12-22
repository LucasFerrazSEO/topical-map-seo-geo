# Topical map file format, version 1.0

A topical map is one JSON file with a header, called `map`, and a list of topics, called `nodes`. Each node records a decision about one topic, including the topics that did not become pages.

| File | Role |
|---|---|
| This page | Meaning of each field and of each rule |
| [`topical-map.schema.json`](topical-map.schema.json) | JSON Schema, for editors and other tools |
| [`topical-map.json`](../templates/topical-map.json) | Blank template in JSON |
| [`topical-map.csv`](../templates/topical-map.csv) | Blank template for spreadsheets |

The schema checks the shape of the file. Rules that depend on more than one node, such as a parent that does not exist, are checked only by `topicalmap validate`.

## A small valid file

The bakery is fictional.

```json
{
  "$schema": "https://raw.githubusercontent.com/LucasFerrazSEO/topical-map-seo-geo/main/spec/topical-map.schema.json",
  "spec_version": "1.0",
  "map": {
    "name": "Quillby Bakery, a fictional shop",
    "fictional": true,
    "source_context": "Neighborhood bakery that earns money from custom cakes ordered in advance.",
    "central_entity": "Quillby Bakery (bakery)",
    "audience": "People who organize a party and need to order a cake",
    "language": "en",
    "market": "Portland, Oregon",
    "updated": "2026-12-22",
    "out_of_scope": [
      {"topic": "Cake recipes", "reason": "Who bakes at home does not order a cake."}
    ]
  },
  "nodes": [
    {
      "id": "custom-cakes",
      "title": "Custom cakes",
      "type": "pillar",
      "section": "core",
      "parent": null,
      "owner_query": "custom cakes portland",
      "query_network": ["custom cake price portland"],
      "intent": "commercial",
      "decision": "create",
      "reason": "It is the main product and has its own order process.",
      "status": "planned",
      "priority": 1,
      "business_value": "high",
      "entities": ["custom cake"],
      "attributes": ["price per serving", "order deadline"],
      "questions": ["How far in advance do I need to order?"],
      "unique_input": "Photos of cakes delivered and the price table of the shop",
      "links_to": [
        {"to": "cake-size-guide", "reason": "The reader has to choose a size before ordering"}
      ],
      "metrics": []
    },
    {
      "id": "cake-size-guide",
      "title": "Cake size guide",
      "type": "support",
      "section": "outer",
      "parent": "custom-cakes",
      "owner_query": "what size cake do i need",
      "intent": "informational",
      "decision": "create",
      "reason": "People ask this before they choose a bakery.",
      "questions": ["How many people does each size serve?"],
      "unique_input": "Servings per size, as cut in the shop",
      "links_to": [
        {"to": "custom-cakes", "reason": "Next step after choosing the size"}
      ]
    },
    {
      "id": "custom-cake-price",
      "title": "Custom cake price",
      "type": "support",
      "section": "core",
      "parent": "custom-cakes",
      "owner_query": "custom cake price portland",
      "intent": "commercial",
      "decision": "section",
      "target": "custom-cakes",
      "reason": "The shop has one price table, and it belongs to the order page."
    }
  ]
}
```

## Top level

| Field | Required | Value |
|---|---|---|
| `$schema` | No | Address of the JSON Schema |
| `spec_version` | Yes | The text `"1.0"` |
| `map` | Yes | Header object |
| `nodes` | Yes | List with at least one node |

Fields that are not listed on this page are refused at every level of the file.

## The map header

| Field | Required | Value | What it is for |
|---|---|---|---|
| `name` | Yes | Text | Identifies the map |
| `source_context` | Yes | Text | Who publishes the site, what it offers and how it earns money |
| `central_entity` | Yes | Text | The one thing the whole site is about |
| `audience` | Yes | Text | Who searches and what they need to decide |
| `language` | Yes | Language tag, such as `en`, `pt-BR` or `es-MX` | Language of the pages |
| `market` | Yes | Text | Country, region or city served |
| `fictional` | No | `true` or `false` | Marks a teaching example |
| `updated` | No | Date as `YYYY-MM-DD` | Last review |
| `out_of_scope` | No, with a warning when empty | List of objects with `topic` and `reason` | Subjects left out on purpose |

## Node fields

| Field | Required | Value | What it is for |
|---|---|---|---|
| `id` | Yes | Lower case letters, digits and single hyphens | Name used by `parent`, `target` and `links_to` |
| `title` | Yes | Text | Name of the topic for people |
| `type` | Yes | `pillar`, `cluster`, `support` | Level of the topic |
| `section` | Yes | `core`, `outer` | Whether the page carries the business or supports the pages that do |
| `parent` | No | An `id` or `null` | Position in the hierarchy |
| `owner_query` | Yes | Text | The one query the page owns on the site |
| `query_network` | No | List of texts | Other queries the same page answers |
| `intent` | Yes | `informational`, `commercial`, `transactional`, `navigational` | What the person wants to do |
| `decision` | Yes | `create`, `keep`, `improve`, `merge`, `section`, `skip` | What happens to the topic |
| `reason` | Depends on the decision | Text | Why the decision was taken |
| `target` | Depends on the decision | An `id` or `null` | Page that receives the content |
| `url` | No | Full URL, path or `null` | Address of the page |
| `status` | No | `planned`, `briefed`, `drafted`, `published` | Stage of the work |
| `priority` | No | Whole number from 1 to 5 | Order of the work, 1 is first |
| `business_value` | No | `high`, `medium`, `low` | Closeness to revenue |
| `entities` | No | List of texts | Things the page names |
| `attributes` | No | List of texts | Facts the page must state |
| `questions` | No, with a warning when empty on a page | List of texts | Questions answered with a self-contained passage |
| `unique_input` | No, with a warning when empty and the decision is `create` | Text | What the page has that the current results do not |
| `links_to` | No | List of objects with `to` and `reason` | Internal links and why the reader needs them |
| `metrics` | No | List of objects | Numbers about the topic |

## Decisions

| Decision | Is it a page? | `reason` | `target` | Meaning |
|---|---|---|---|---|
| `create` | Yes | Recommended | Not used | A new page |
| `keep` | Yes | Recommended | Not used | The page exists and stays as it is |
| `improve` | Yes | Recommended | Not used | The page exists and needs work |
| `merge` | No | Required | Required | The content of an existing page goes to another one |
| `section` | No | Required | Required | The topic becomes part of a page |
| `skip` | No | Required | Not used | The topic stays out |

The `target` has to be a node with the decision `create`, `keep` or `improve`.

## Metrics

Every number carries its origin. All five fields are required.

| Field | Value |
|---|---|
| `name` | What was measured |
| `value` | Number or text |
| `source` | Where the number came from, with the place and the tool |
| `date` | `YYYY-MM-DD` |
| `origin` | `measured`, `derived` or `claimed` |

- **`measured`:** you read the number directly in the source;
- **`derived`:** you calculated it from other numbers;
- **`claimed`:** someone else published it and you did not check it.

```json
{
  "name": "URLs shared with topical map seo",
  "value": 3,
  "source": "Comparison of the organic results of Google United States, read through SerpApi",
  "date": "2026-12-22",
  "origin": "derived"
}
```

## Validation rules

An error makes `validate` fail. A warning asks for a review and only fails with `--strict`. When a file breaks TM00, only TM00 and TM03 are reported, because the other rules need a well-formed file.

Queries are compared without case, accents and punctuation. "Page" below means a node with the decision `create`, `keep` or `improve`.

Each example shows the fields of one node after the correction, except in TM10, which shows the header. They all refer to the bakery file above.

### TM00 (error). The file follows the format

A field is missing, has an unknown name or has a value outside the list.

**Problem:** `"decision": "new"` in `cake-size-guide`.

```json
{"id": "cake-size-guide", "decision": "create"}
```

### TM01 (error). Each owner query belongs to one page

Two pages have the same `owner_query`. Give one of them another query, or merge them.

**Problem:** `cake-size-guide` also owns "custom cakes portland".

```json
{"id": "cake-size-guide", "owner_query": "what size cake do i need"}
```

### TM02 (error). Parents exist and do not form a cycle

The `parent` does not exist, is not a page although the child is, or leads back to the node itself.

**Problem:** `"parent": "cakes"` in `cake-size-guide`, and no node has this id.

```json
{"id": "cake-size-guide", "parent": "custom-cakes"}
```

### TM03 (error). Every number has a source, a date and an origin

**Problem:** the metric has only `name` and `value`.

```json
{
  "id": "cake-size-guide",
  "metrics": [
    {
      "name": "questions about size in the order notebook",
      "value": "asked in most orders",
      "source": "Order notebook of the shop",
      "date": "2026-12-22",
      "origin": "measured"
    }
  ]
}
```

### TM04 (error). Merge, section and skip say why, and where the content goes

**Problem:** `custom-cake-price` has the decision `section` and no `target`.

```json
{
  "id": "custom-cake-price",
  "target": "custom-cakes",
  "reason": "The shop has one price table, and it belongs to the order page."
}
```

### TM05 (error). Links point to nodes that are pages

The link goes to an id that does not exist, to a topic that is not a page or to the page itself.

**Problem:** `cake-size-guide` links to `custom-cake-price`, which is a section.

```json
{
  "id": "cake-size-guide",
  "links_to": [
    {"to": "custom-cakes", "reason": "The price table is on this page"}
  ]
}
```

### TM06 (warning). Child pages receive at least one link

A page with a `parent` receives no link from another page of the map. Pages without a parent are assumed to be in the navigation of the site.

**Problem:** `custom-cakes` has an empty `links_to`, so nothing leads to the size guide.

```json
{
  "id": "custom-cakes",
  "links_to": [
    {"to": "cake-size-guide", "reason": "The reader has to choose a size before ordering"}
  ]
}
```

### TM07 (warning). Outer pages lead to a core page

Following the links from an outer page, directly or through other pages, never reaches a core page. The rule reads `links_to` and ignores `parent`.

**Problem:** `cake-size-guide` has no link.

```json
{
  "id": "cake-size-guide",
  "links_to": [
    {"to": "custom-cakes", "reason": "Next step after choosing the size"}
  ]
}
```

### TM08 (warning). New pages have something of their own to say

A node with the decision `create` has an empty `unique_input`.

**Problem:** `"unique_input": ""` in `cake-size-guide`.

```json
{"id": "cake-size-guide", "unique_input": "Servings per size, as cut in the shop"}
```

### TM09 (warning). Sibling pages do not own nearly the same query

Two pages with the same `parent` have owner queries that share 75% or more of their words, without counting common words such as "the" and "for". The limit is a review aid chosen by this project and can be changed with `--similarity`. It is not a number published by a search engine.

**Problem:** a new page, `cake-size-chart`, has the same parent as `cake-size-guide` and owns the query "what size of cake do i need". One page answers both, so the new one becomes a section.

```json
{
  "id": "cake-size-chart",
  "decision": "section",
  "target": "cake-size-guide",
  "reason": "The chart is the answer of the size guide."
}
```

### TM10 (warning). The map says what it leaves out

**Problem:** `out_of_scope` is empty.

```json
{
  "out_of_scope": [
    {"topic": "Cake recipes", "reason": "Who bakes at home does not order a cake."}
  ]
}
```

### TM11 (warning). A query is not claimed by two pages

The same query appears in the `query_network` of two pages, or is owned by one page and listed by another.

**Problem:** `cake-size-guide` lists "custom cake price portland", which already belongs to the network of `custom-cakes`.

```json
{"id": "cake-size-guide", "query_network": ["cake servings chart"]}
```

### TM12 (warning). Pages list the questions they answer

**Problem:** `"questions": []` in `cake-size-guide`.

```json
{"id": "cake-size-guide", "questions": ["How many people does each size serve?"]}
```

## CSV version

The CSV has one row per node and the node fields as columns, in the order used by the [template](../templates/topical-map.csv).

```
python -m topicalmap convert map.json -o map.csv
python -m topicalmap convert map.csv --header map.json -o map-new.json
```

| Content | How it is written in the cell |
|---|---|
| Lists of texts | Items separated by a vertical bar with spaces, as in `price per serving \| order deadline` |
| `links_to` | `id: reason`, with the same separator between links |
| `metrics` | The JSON list in one cell |
| Empty value | Empty cell |

- **Columns:** the seven required node fields must be present, the others may be missing, and an unknown column is refused;
- **Separator:** the file is written with commas, and a file with semicolons is also accepted when reading;
- **Encoding:** UTF-8, with or without a byte order mark;
- **Vertical bar:** it separates items, so it cannot be used inside a list item or a link reason;
- **Header:** the CSV does not store the `map` object, so pass a JSON map with `--header`, or fill in the `TODO` fields later;
- **Strict mode:** a CSV validated directly always receives the TM10 warning, because it has no header. Use the JSON file with `--strict`.

An existing output file is only replaced with `--force`.

## Use in the editor

Keep the `$schema` line of the example at the top of the file. Editors that support JSON Schema, such as Visual Studio Code, use it to suggest fields and to mark invalid values while you type. The first time, the editor may ask for permission to download the schema.

## Use in GitHub Actions

Save this file as `.github/workflows/topical-map.yml` in the repository that holds your map.

```yaml
name: topical map

on:
  push:
  pull_request:

permissions:
  contents: read

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: LucasFerrazSEO/topical-map-seo-geo@v1
        with:
          map: map.json
          strict: "true"
```

| Input | Required | Default | Value |
|---|---|---|---|
| `map` | Yes | | Path of the map in `.json` or `.csv`. Separate several paths with spaces, so a path cannot contain a space |
| `strict` | No | `"false"` | `"true"` makes warnings fail too |

Each finding appears as an annotation of the workflow.

## Exit codes of `validate`

| Code | Meaning |
|---|---|
| 0 | No error, and no warning when `--strict` is used |
| 1 | At least one error, or a warning with `--strict` |
| 2 | The file could not be read, or the command was used incorrectly |

## Versions of the specification

The specification and the tool have separate version numbers. The field `spec_version` refers to the specification, and the [`VERSION`](../VERSION) file refers to the tool.

- **Second number, as in 1.1:** new optional fields or new accepted values, so every 1.0 map keeps its meaning;
- **First number, as in 2.0:** a field removed, renamed, made mandatory or given another meaning;
- **Text corrections:** they do not change the number.

This release of the validator accepts only `"1.0"`.
