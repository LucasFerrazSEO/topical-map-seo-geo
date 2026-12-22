**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# Topical Map for SEO and GEO

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/topical-map-seo-geo/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/topical-map-seo-geo/actions/workflows/validate.yml)

A **topical map** is a plan of the topics, entities and pages a website needs, with one owner page per search intent and the links between them. This repository has an open method to build one for SEO and Generative Engine Optimization (GEO), a file format, a validator, templates and eight worked examples.

The hard part of a topical map is deciding what does **not** deserve a page. That is the focus here: every topic gets a decision, every decision gets a reason, and the validator points out what does not add up.

Created and maintained by Lucas Ferraz, SEO and Generative Engine Optimization specialist in Brazil, with content under CC BY 4.0 and code under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

> Looking for elevation and relief? That is a topographic map. This page is about planning websites.

```mermaid
flowchart LR
  A["Dentist in Austin"]:::core --> B["Dental implants"]:::core
  A --> C["Emergency dentist"]:::core
  B --> D["Implant or bridge"]:::outer
  C --> E["Toothache at night"]:::outer
  F["Dental implant cost"]:::out -. section .-> B
  G["Dentist open on Saturday"]:::out -. merge .-> C
  H["Dentist in Round Rock"]:::out
  classDef core fill:#1f3a5f,stroke:#1f3a5f,color:#ffffff
  classDef outer fill:#dbe7f5,stroke:#1f3a5f,color:#10233b
  classDef out fill:#ffffff,stroke:#8a8a8a,color:#555555,stroke-dasharray:4 3
```

Dark boxes carry the business, light boxes support them, and dashed boxes are topics that did not become pages. It is part of the [dental clinic example](examples/dental-clinic/README.md).

## Contents

- [At a glance](#at-a-glance)
- [Start in three steps](#start-in-three-steps)
- [Page, section or nothing](#page-section-or-nothing)
- [Guide](#guide)
- [Templates](#templates)
- [Examples](#examples)
- [Validator](#validator)
- [What the evidence supports](#what-the-evidence-supports)
- [Questions](#questions)
- [Limitations](#limitations)
- [Related repositories](#related-repositories)

## At a glance

| | |
|---|---|
| What it is | Open method, file format, validator, templates and examples of topical maps |
| Who it is for | SEO and GEO practitioners, content managers and people who build AI agents for content planning |
| Problem it solves | Keyword lists that become dozens of similar pages, and content plans that nobody can explain six months later |
| What it includes | 9 chapters, a JSON Schema, a command line tool with 12 content rules, 8 examples, a spreadsheet, a glossary, an evidence table and an agent skill |
| Requirements | None to read and use the templates. Python 3.9 or later for the validator, without other packages |
| Languages | English and Brazilian Portuguese. README, spreadsheet guide, decision sheet and glossary also in Spanish |
| Limitations | It does not measure search volume and does not generate the map for you |
| License | Content CC BY 4.0, code MIT |
| Author | Lucas Ferraz |

## Start in three steps

1. **Describe the site.** Write who publishes it, what it sells, who searches and what stays out. The chapter [Before the map](docs/en/02-before-the-map.md) shows good and bad answers.
2. **Decide the topics.** Open the [spreadsheet](templates/topical-map.xlsx) and give each topic a decision and a reason.
3. **Check the map.** Run the validator and fix what it finds.

```
git clone https://github.com/LucasFerrazSEO/topical-map-seo-geo
cd topical-map-seo-geo
python -m topicalmap init -o map.json
python -m topicalmap validate map.json
```

With an AI assistant that reads skills, point it to [`skills/topical-map`](skills/topical-map/SKILL.md). The skill forbids invented search volume.

## Page, section or nothing

A topic deserves a page when people search for it with a distinct goal, the business has something to say about it and no other page of the site already answers it.

| Decision | Meaning | Is it a page? |
|---|---|---|
| `create` | New page | Yes |
| `keep` | The page exists and works | Yes |
| `improve` | The page exists and needs work | Yes |
| `merge` | The page exists and goes into another one | No |
| `section` | The topic becomes part of another page | No |
| `skip` | The topic stays out | No |

The five questions that lead to each decision are in [Page, section or nothing](docs/en/04-page-section-or-nothing.md). There is also a [one-page sheet](templates/decision-sheet.md) to use with the team.

## Guide

| # | Chapter | Question it answers |
|---|---|---|
| 1 | [What is a topical map](docs/en/01-what-is-a-topical-map.md) | How is it different from a topic cluster, a silo or a keyword map? |
| 2 | [Before the map](docs/en/02-before-the-map.md) | What has to be decided before listing topics? |
| 3 | [Research](docs/en/03-research.md) | Where do topics come from, and which sources deserve trust? |
| 4 | [Page, section or nothing](docs/en/04-page-section-or-nothing.md) | When does a topic deserve a page? |
| 5 | [Structure and links](docs/en/05-structure-and-links.md) | How do the pages connect? |
| 6 | [The GEO layer](docs/en/06-geo-layer.md) | What changes when AI systems read the site? |
| 7 | [Priority and publishing](docs/en/07-priority-and-publishing.md) | What comes first? |
| 8 | [Measurement and maintenance](docs/en/08-measurement-and-maintenance.md) | How do I know whether the map still holds? |
| 9 | [What the evidence supports](docs/en/09-what-the-evidence-supports.md) | What is known, what is opinion and what nobody knows? |

## Templates

- **[Spreadsheet](templates/topical-map.xlsx):** drop-down lists and a guide in English, Portuguese and Spanish;
- **[CSV](templates/topical-map.csv) and [JSON](templates/topical-map.json):** the same columns, for other tools;
- **[Decision sheet](templates/decision-sheet.md):** one topic per sheet, in three languages;
- **[Glossary](data/glossary.csv):** terms in three languages, with the origin of each concept.

## Examples

| Example | What it teaches |
|---|---|
| [Dental clinic](examples/dental-clinic/README.md) | Prices, opening hours and nearby cities without repeated pages |
| [Law firm](examples/law-firm/README.md) | Legal topics, from the point of view of the worker |
| [Online store](examples/online-store/README.md) | Categories, filters and discontinued products |
| [Software as a service](examples/saas/README.md) | Features, integrations and comparisons |
| [B2B manufacturer](examples/b2b-manufacturer/README.md) | Product lines, applications and technical sheets |
| [Content publisher](examples/content-publisher/README.md) | Seasonal topics, news and old articles that merge |
| [The subject topical map](examples/topical-map-topic/README.md) | A real map, with results read on a known date |
| [Map with mistakes](examples/with-mistakes/README.md) | What each rule of the validator finds |

The six businesses are fictional and carry no search volume.

## Validator

`topicalmap` runs on your computer, without an API key and without sending data.

| Command | What it does |
|---|---|
| `python -m topicalmap init` | Writes a blank map |
| `python -m topicalmap validate map.json` | Checks the map and exits with code 1 when there is an error |
| `python -m topicalmap convert map.json` | JSON to CSV, or CSV to JSON |
| `python -m topicalmap render map.json --to html -o map.html` | Draws the map as Mermaid, Markdown or an HTML page with search |
| `python -m topicalmap coverage map.json --gsc export.csv` | Crosses the map with a Search Console export |
| `python -m topicalmap diff old.json new.json` | Shows what changed between two versions |

Part of the output for the [map with mistakes](examples/with-mistakes/README.md):

```
error   TM01  city-bikes: owner query "city bike" is also owned by commuter-bikes
error   TM03  city-bikes: metric "monthly searches" has no source
error   TM04  bike-insurance: decision "skip" has no reason
warning TM07  flat-tire: following its links never reaches a core page
```

The fields and the rules are in the [specification](spec/SPEC.md). To check the map on every change, use the GitHub Action:

```yaml
- uses: actions/checkout@v7
- uses: LucasFerrazSEO/topical-map-seo-geo@v1
  with:
    map: content/map.json
```

## What the evidence supports

Each factual claim in the guide points to an entry in the [evidence table](data/EVIDENCE.md), which says where it comes from and what it does not prove.

- **One page per variation is a risk.** Google says that creating separate content for every variation of a search, fan-out queries included, violates its spam policy when the main purpose is to manipulate rankings or AI responses ([EV-02](data/EVIDENCE.md#ev-02)).
- **Broad coverage of the site goes along with more citations.** In a study of 42 maps by a software vendor, the correlation between ranked coverage and citations was 0.51 in AI Overviews and 0.33 in ChatGPT ([EV-10](data/EVIDENCE.md#ev-10)).
- **Covering every subtopic in one page does not.** In another vendor study, highly relevant pages covering 26% to 50% of the subtopics were cited 38.2% of the time in ChatGPT, and those covering all of them, 34.0% ([EV-11](data/EVIDENCE.md#ev-11)). Most queries in that study had only two subtopics, so it does not measure long guides.

The last two seem to disagree, but one measures the site and the other measures the page. Read together, they suggest spreading coverage across focused pages. That is an interpretation based on correlations, and [chapter 9](docs/en/09-what-the-evidence-supports.md) discusses its limits.

## Questions

### What is a topical map in SEO?

A topical map in SEO is a plan that lists the topics a website should cover, says which page answers each search intent and shows how the pages link to each other. A good map also records the topics that were left out and the reason.

### How do I build a topical map?

Building a topical map starts with the business: what it sells, to whom and what stays out. Then collect topics from customers, Search Console and result pages, decide which ones deserve a page, connect the pages with links that have a reason and review the map as data arrives.

### What does topical authority mean in SEO?

Topical authority is the informal idea that a site is a recognized source on a subject. Google publishes no score for it. The system that Google calls topic authority is used for newsy queries ([EV-06](data/EVIDENCE.md#ev-06)), so the two terms should not be confused.

### How many pages does a topical map need?

A topical map has no minimum number of pages. The examples in this repository describe small sites with fewer than 15 topics each. The number depends on how many distinct goals the audience has and on how many of them the business can answer with something of its own.

### Can AI generate a topical map?

AI can suggest topics and organize a list, and it can also invent search volume and pages that the business does not need. Treat the output as a hypothesis. The skill in this repository asks the user for the facts and runs the validator at the end.

## Limitations

- The validator checks the consistency of the plan, not the quality of the pages;
- the similarity warning compares words, so it misses synonyms and may flag different goals;
- `coverage` matches queries by exact text;
- most AI studies cited here come from companies that sell related software and show correlation;
- no map guarantees rankings, traffic or citations by AI systems.

## Related repositories

- [serp-overlap](https://github.com/LucasFerrazSEO/serp-overlap): compares the results of two searches to decide between one page and two;
- [gsc-cannibalization-finder](https://github.com/LucasFerrazSEO/gsc-cannibalization-finder): finds queries split between pages of the same site;
- [internal-link-audit](https://github.com/LucasFerrazSEO/internal-link-audit): checks the links of the published site;
- [seo-geo-templates](https://github.com/LucasFerrazSEO/seo-geo-templates): content brief for each page of the map;
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): how to measure citations by AI systems;
- [prompts-visibilidade-ia](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia): prompts to measure visibility in AI by industry.

## Contributing

The most useful contribution is an example from an industry you know. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

Content under [CC BY 4.0](LICENSE). Code (`topicalmap/`, `scripts/`, `tests/`, `action.yml` and the JSON Schema) under the [MIT license](LICENSE-CODE).
